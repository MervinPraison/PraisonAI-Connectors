"""Validate, render, and build the remote MCP connector catalog."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZIP_STORED, ZipFile, ZipInfo

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
HOST = re.compile(r"(?=.{1,253}$)[a-z0-9][a-z0-9.-]*\.[a-z]{2,63}", re.IGNORECASE)


def unique_keys(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"duplicate JSON field: {key}")
        result[key] = value
    return result


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def validated_url(value):
    parsed = urlsplit(value)
    if (
        parsed.scheme != "https"
        or not parsed.hostname
        or not HOST.fullmatch(parsed.hostname)
        or parsed.port not in {None, 443}
        or parsed.username is not None
        or parsed.query
        or parsed.fragment
        or "\\" in value
        or any(char.isspace() or ord(char) < 32 for char in value)
    ):
        raise ValueError("expected a public HTTPS URL without credentials, query, or fragment")


def load_catalog(root):
    validator = Draft202012Validator(load_json(root / "schema" / "connector.schema.json"))
    catalog = {}
    for folder in sorted((root / "connectors").iterdir()):
        path = folder / "connector.json"
        if folder.is_symlink() or path.is_symlink() or not folder.is_dir():
            raise ValueError(f"{folder}: expected a connector directory with a regular manifest")
        try:
            manifest = load_json(path)
            error = next(validator.iter_errors(manifest), None)
            if error:
                field = ".".join(map(str, error.path)) or "manifest"
                raise ValueError(f"{field}: {error.message}")
            connector_id = manifest["id"]
            if connector_id != folder.name or connector_id in catalog:
                raise ValueError("connector ID must be unique and match its folder")
            for field in ("url", "docs_url"):
                try:
                    validated_url(manifest[field])
                except ValueError as exc:
                    raise ValueError(f"{field}: {exc}") from exc
        except (OSError, ValueError) as exc:
            raise ValueError(f"{path}: {exc}") from exc
        catalog[connector_id] = manifest
    if not catalog:
        raise ValueError("Add at least one connector under connectors/")
    return catalog


def json_text(data):
    return json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


# The two TOML clients use the same section. JSON strings are valid TOML here,
# and the ID uses the validated lowercase slug format.
TOML_TARGETS = {"codex", "grok-terminal"}
URL_KEYS = {"cursor": "url", "gemini-cli": "httpUrl", "antigravity": "serverUrl"}
TARGETS = sorted(TOML_TARGETS | URL_KEYS.keys() | {"claude-code", "hermes", "openclaw"})


def render(manifest, target):
    connector_id, url = manifest["id"], manifest["url"]
    if target in TOML_TARGETS:
        return "toml", f"[mcp_servers.{connector_id}]\nurl = {json.dumps(url)}\n"
    if target == "openclaw":
        return "json", json_text({"mcp": {"servers": {
            connector_id: {"url": url, "transport": "streamable-http"},
        }}})
    if target == "hermes":
        entry = {"url": url, "trust": "untrusted"}
        if manifest["auth"] == "oauth":
            entry["auth"] = "oauth"
        return "yaml", json_text({"mcp_servers": {connector_id: entry}})
    entry = {"type": "http", "url": url} if target == "claude-code" else {URL_KEYS[target]: url}
    return "json", json_text({"mcpServers": {connector_id: entry}})


def build(catalog, output):
    payload = {"schema_version": 1, "connectors": list(catalog.values())}
    files = {Path("catalog.json"): json_text(payload)}
    for connector_id, manifest in catalog.items():
        for target in TARGETS:
            extension, content = render(manifest, target)
            files[Path("snippets", target, f"{connector_id}.{extension}")] = content
    checksums = []
    for path, content in sorted(files.items(), key=lambda item: item[0].as_posix()):
        data = content.encode("utf-8")
        address = output / path
        address.parent.mkdir(parents=True, exist_ok=True)
        address.write_bytes(data)
        if path == Path("catalog.json"):
            checksums.append(f"{hashlib.sha256(data).hexdigest()}  {path.name}")
    bundle = output / "snippets.zip"
    with ZipFile(bundle, "w") as archive:
        for path, content in sorted(files.items(), key=lambda item: item[0].as_posix()):
            if path.parts[0] != "snippets":
                continue
            entry = ZipInfo(path.as_posix())
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, content.encode("utf-8"), compress_type=ZIP_STORED)
    checksums.append(f"{hashlib.sha256(bundle.read_bytes()).hexdigest()}  {bundle.name}")
    (output / "SHA256SUMS").write_bytes(("\n".join(checksums) + "\n").encode())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check")
    commands.add_parser("build").add_argument("--output", type=Path, default=Path("dist"))
    renderer = commands.add_parser("render")
    renderer.add_argument("id")
    renderer.add_argument("target", choices=TARGETS)
    args = parser.parse_args()
    try:
        catalog = load_catalog(ROOT)
        if args.command == "render":
            if args.id not in catalog:
                raise ValueError(f"unknown connector {args.id!r}. Available: {', '.join(catalog)}")
            print(render(catalog[args.id], args.target)[1], end="")
            return 0
        if args.command == "build":
            build(catalog, args.output)
    except (OSError, ValueError) as exc:
        print(f"Connectors: {exc}", file=sys.stderr)
        return 1
    print(f"{len(catalog)} connector(s) {'validated' if args.command == 'check' else 'built'}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
