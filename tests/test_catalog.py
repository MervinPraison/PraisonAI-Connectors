import hashlib
import json
import re
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from jsonschema import Draft202012Validator

from tools.catalog import ROOT, TARGETS, build, load_catalog, render, unique_keys, validated_url

try:
    import tomllib
except ModuleNotFoundError:
    tomllib = None


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog(ROOT)

    def test_seed_connectors(self):
        self.assertTrue({
            "atlassian", "cloudflare", "deepwiki", "github", "linear", "notion",
            "openai-docs", "sentry", "stripe", "vercel",
        } <= self.catalog.keys())
        self.assertEqual(self.catalog["openai-docs"]["auth"], "none")
        self.assertEqual(self.catalog["linear"]["auth"], "oauth")

    def test_directory_links_cover_each_connector_once(self):
        guide = (ROOT / "docs" / "catalog.md").read_text(encoding="utf-8")
        links = re.findall(r"\]\(\.\./connectors/([^/]+)/connector\.json\)", guide)
        self.assertCountEqual(links, self.catalog.keys())

    def test_every_renderer_selects_the_host_endpoint_shape(self):
        for manifest in self.catalog.values():
            for target in TARGETS:
                with self.subTest(target=target, connector=manifest["id"]):
                    extension, rendered = render(manifest, target)
                    key = manifest["id"]
                    url = manifest["url"]
                    if extension == "toml":
                        if tomllib:
                            self.assertEqual(tomllib.loads(rendered), {"mcp_servers": {key: {"url": url}}})
                        else:
                            self.assertEqual(rendered, f'[mcp_servers.{key}]\nurl = "{url}"\n')
                        continue
                    parsed = json.loads(rendered)
                    if target == "openclaw":
                        expected = {"url": url, "transport": "streamable-http"}
                        if manifest["auth"] == "oauth":
                            expected["auth"] = "oauth"
                        self.assertEqual(parsed["mcp"]["servers"][key], expected)
                    elif target == "hermes":
                        entry = parsed["mcp_servers"][key]
                        self.assertEqual(entry["trust"], "untrusted")
                        self.assertEqual(entry.get("auth"), "oauth" if manifest["auth"] == "oauth" else None)
                    else:
                        field = {"gemini-cli": "httpUrl", "antigravity": "serverUrl"}.get(target, "url")
                        entry = parsed["mcpServers"][key]
                        self.assertEqual(entry[field], url)
                        self.assertNotIn("headers", entry)

    def test_duplicate_fields_and_bad_urls_fail(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            json.loads('{"id":"example","id":"again"}', object_pairs_hook=unique_keys)
        for url in (
            "http://example.org/mcp", "https://example.org/mcp?a=b", "https://example.org:8443/path",
            "https://example..org/mcp", "https://example.org:/mcp", "https://example.org/mcp?",
            "https://example.org/mcp#", "https://example.org/docs%2", "https://example.org/with space",
        ):
            with self.subTest(url=url), self.assertRaises(ValueError):
                validated_url(url)

    def test_unicode_urls_generate_valid_toml(self):
        endpoint = "https://example.org:443/docs/📘"
        validated_url(endpoint)
        for target in ("codex", "grok-terminal"):
            _, output = render({**self.catalog["openai-docs"], "url": endpoint}, target)
            self.assertIn(endpoint, output)
            if tomllib:
                self.assertEqual(tomllib.loads(output)["mcp_servers"]["openai-docs"]["url"], endpoint)

    def test_schema_rejects_invalid_names_and_blank_labels(self):
        validator = Draft202012Validator(json.loads((ROOT / "schema/connector.schema.json").read_text("utf-8")))
        for patch in ({"id": "sample\n"}, {"label": "  "}, {"description": "\t"}):
            with self.subTest(patch=patch):
                self.assertFalse(validator.is_valid({**self.catalog["openai-docs"], **patch}))

    def test_release_build_is_deterministic(self):
        def contents(folder):
            return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()}

        with tempfile.TemporaryDirectory() as one, tempfile.TemporaryDirectory() as two:
            first, second = Path(one), Path(two)
            build(self.catalog, first)
            build(dict(reversed(self.catalog.items())), second)
            self.assertEqual(contents(first), contents(second))
            published = json.loads((first / "catalog.json").read_text(encoding="utf-8"))
            self.assertEqual(published, {
                "schema_version": 1,
                "connectors": [self.catalog[key] for key in sorted(self.catalog)],
            })
            expected_checksums = [
                f"{hashlib.sha256((first / name).read_bytes()).hexdigest()}  {name}"
                for name in ("catalog.json", "snippets.zip")
            ]
            self.assertEqual((first / "SHA256SUMS").read_text().splitlines(), expected_checksums)
            expected_snippets = {}
            for connector_id, manifest in self.catalog.items():
                for target in TARGETS:
                    extension, rendered = render(manifest, target)
                    expected_snippets[f"snippets/{target}/{connector_id}.{extension}"] = rendered.encode("utf-8")
            with ZipFile(first / "snippets.zip") as archive:
                self.assertCountEqual(archive.namelist(), expected_snippets.keys())
                for name, data in expected_snippets.items():
                    with self.subTest(snippet=name):
                        self.assertEqual(archive.read(name), data)
                        self.assertEqual((first / name).read_bytes(), data)

    def test_reused_output_rejects_stale_snippets(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            build(self.catalog, output)
            catalog = dict(self.catalog)
            catalog.pop("linear")
            original_checksums = (output / "SHA256SUMS").read_bytes()
            with self.assertRaisesRegex(ValueError, "stale"):
                build(catalog, output)
            self.assertEqual((output / "SHA256SUMS").read_bytes(), original_checksums)
