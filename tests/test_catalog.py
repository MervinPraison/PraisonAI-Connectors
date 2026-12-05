import json
import tempfile
import unittest
from pathlib import Path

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
                        self.assertEqual(parsed["mcp"]["servers"][key], {"url": url, "transport": "streamable-http"})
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
        for url in ("http://example.org/mcp", "https://example.org/mcp?a=b", "https://example.org:8443/path"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                validated_url(url)

    def test_release_build_is_deterministic(self):
        def contents(folder):
            return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()}

        with tempfile.TemporaryDirectory() as one, tempfile.TemporaryDirectory() as two:
            first, second = Path(one), Path(two)
            build(self.catalog, first)
            build(self.catalog, second)
            self.assertEqual(contents(first), contents(second))
            self.assertIn("catalog.json", (first / "SHA256SUMS").read_text())
