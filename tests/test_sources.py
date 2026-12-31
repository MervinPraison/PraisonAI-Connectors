import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from urllib.error import URLError
from unittest.mock import patch

from tools.catalog import ROOT, load_catalog, load_json, main
from tools.sources import OFFICIAL, load_sources, registry_url, source_details, source_status


CONNECTOR = {"id": "example", "transport": "streamable-http", "url": "https://example.org/mcp",
             "auth": "oauth", "docs_url": "https://example.org/docs"}
SOURCE = {"name": "org.example/mcp", "version": "1.0.0", "repository": "Example/mcp"}


def record(version="1.0.0", status="active", url=CONNECTOR["url"], repository="Example/mcp", latest=False):
    return {
        "server": {
            "name": SOURCE["name"], "version": version,
            "repository": {"source": "github", "url": f"https://github.com/{repository}"},
            "remotes": [{"type": "streamable-http", "url": url}],
        },
        "_meta": {OFFICIAL: {"status": status, "isLatest": latest}},
    }


class SourceTests(unittest.TestCase):
    def test_sources_point_to_catalog_connectors(self):
        catalog = load_catalog(ROOT)
        sources = load_sources(ROOT, catalog, load_json)
        self.assertTrue({"atlassian", "github", "posthog"} <= sources.keys())
        self.assertTrue(sources.keys() <= catalog.keys())
        self.assertEqual(source_details(CONNECTOR, SOURCE)["registry"]["review_url"],
                         "https://registry.modelcontextprotocol.io/v0.1/servers/org.example%2Fmcp/versions/1.0.0")
        self.assertTrue(registry_url(SOURCE["name"], "1.0.0+test").endswith("/versions/1.0.0%2Btest"))

    def test_github_publisher_case_is_preserved(self):
        name = "io.github.Example-Org/mcp"
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            directory = root / "upstreams"
            directory.mkdir()
            (directory / "example.json").write_text(json.dumps({**SOURCE, "name": name}), encoding="utf-8")
            source = load_sources(root, {"example": CONNECTOR}, load_json)["example"]
            self.assertEqual(source["name"], name)
            self.assertIn("/io.github.Example-Org%2Fmcp/", registry_url(source["name"], source["version"]))

    def test_invalid_sidecars_fail_offline(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            catalog = {"example": CONNECTOR}
            self.assertEqual(load_sources(root, catalog, load_json), {})
            directory = root / "upstreams"
            directory.mkdir()
            manifest = directory / "example.json"
            for invalid in ({"version": "latest"}, {"name": "org.example/../mcp"},
                            {"repository": "https://example.org/another/repo"}, {"url": CONNECTOR["url"]}):
                with self.subTest(invalid=invalid):
                    manifest.write_text(json.dumps({**SOURCE, **invalid}), encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, r"example\.json"):
                        load_sources(root, catalog, load_json)
            manifest.write_text(json.dumps(SOURCE), encoding="utf-8")
            self.assertEqual(load_sources(root, catalog, load_json), {"example": SOURCE})
            with self.assertRaisesRegex(ValueError, "connector ID"):
                load_sources(root, {}, load_json)

    @patch("tools.sources.fetch_record")
    def test_version_advances_without_endpoint_drift(self, fetch):
        second = record("1.1.0", repository="example/mcp.git", latest=True)
        second["server"]["remotes"].append({"type": "streamable-http", "url": "https://example.org/v2"})
        fetch.side_effect = [record(), second]
        result = source_status(CONNECTOR, SOURCE)
        self.assertEqual(result["status"], "current")
        self.assertEqual(result["latest_version"], "1.1.0")
        self.assertEqual(result["registry"]["version"], "1.0.0")
        self.assertEqual(result["url"], CONNECTOR["url"])
        self.assertEqual(result["auth"], "oauth")
        self.assertEqual([call.args for call in fetch.call_args_list],
                         [(SOURCE["name"], "1.0.0"), (SOURCE["name"], "latest")])

    @patch("tools.sources.fetch_record")
    def test_drift_or_deprecation_never_replaces_the_endpoint(self, fetch):
        checks = (
            (record("2.0.0", url="https://example.org/new", latest=True), "omits"),
            (record("2.0.0", repository="Different/mcp", latest=True), "publisher repository"),
            (record("2.0.0", status="deprecated", latest=True), "deprecated"),
        )
        for latest, reason in checks:
            with self.subTest(reason=reason):
                fetch.side_effect = [record(), latest]
                result = source_status(CONNECTOR, SOURCE)
                self.assertEqual(result["status"], "review-required")
                self.assertIn(reason, result["reason"])
                self.assertEqual(result["url"], CONNECTOR["url"])

    @patch("tools.sources.fetch_record")
    def test_failed_lookup_and_docs_only_are_distinct(self, fetch):
        self.assertEqual(source_status(CONNECTOR, None)["status"], "docs-only")
        fetch.assert_not_called()
        fetch.side_effect = URLError("unreachable")
        failed = source_status(CONNECTOR, SOURCE)
        self.assertEqual(failed["status"], "unavailable")
        self.assertIn("pinned registry record", failed["reason"])
        fetch.side_effect = [record("9.9.9")]
        self.assertEqual(source_status(CONNECTOR, SOURCE)["status"], "unavailable")

    @patch("tools.sources.fetch_record")
    def test_deprecated_pin_and_unverified_latest_are_distinct(self, fetch):
        fetch.return_value = record(status="deprecated")
        self.assertEqual(source_status(CONNECTOR, SOURCE)["status"], "review-required")
        fetch.side_effect = [record(), record("1.1.0")]
        self.assertEqual(source_status(CONNECTOR, SOURCE)["status"], "unavailable")

    @patch("tools.sources.fetch_record")
    def test_source_cli_is_offline_and_status_reports_failure(self, fetch):
        output = io.StringIO()
        with patch.object(sys, "argv", ["catalog", "source", "github"]), redirect_stdout(output):
            self.assertEqual(main(), 0)
        self.assertEqual(json.loads(output.getvalue())["registry"]["name"], "io.github.github/github-mcp-server")
        fetch.assert_not_called()

        fetch.side_effect = URLError("unreachable")
        output = io.StringIO()
        with patch.object(sys, "argv", ["catalog", "source-status", "--all"]), redirect_stdout(output):
            self.assertEqual(main(), 1)
        results = json.loads(output.getvalue())
        self.assertTrue(all(item["status"] == "unavailable" for item in results))
        self.assertEqual({item["id"] for item in results}, set(load_sources(ROOT, load_catalog(ROOT), load_json)))

    @patch("tools.sources.fetch_record")
    def test_required_header_drift_does_not_change_auth(self, fetch):
        pinned = record()
        pinned["server"]["remotes"][0]["headers"] = [{"name": "Authorization", "isSecret": True}]
        latest = record("1.1.0", latest=True)
        latest["server"]["remotes"][0]["headers"] = [
            {"name": "authorization", "isSecret": True, "isRequired": True},
        ]
        fetch.side_effect = [pinned, latest]
        result = source_status(CONNECTOR, SOURCE)
        self.assertEqual(result["status"], "review-required")
        self.assertIn("required request headers", result["reason"])
        self.assertEqual(result["auth"], CONNECTOR["auth"])
