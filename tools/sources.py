"""Review publisher metadata in the official MCP Registry."""
import json
import re
from urllib.parse import quote
from urllib.request import HTTPRedirectHandler, Request, build_opener

REGISTRY = "https://registry.modelcontextprotocol.io/v0.1/servers"
OFFICIAL = "io.modelcontextprotocol.registry/official"
NAME = re.compile(r"[A-Za-z0-9]+(?:[.-][A-Za-z0-9]+)+/[a-z0-9][a-z0-9._-]*")
VERSION = re.compile(r"[A-Za-z0-9][A-Za-z0-9._+-]{0,127}")
REPOSITORY = re.compile(r"[A-Za-z0-9-]{1,39}/[A-Za-z0-9._-]{1,100}")
MAX_RESPONSE_BYTES = 512 * 1024


def load_sources(root, catalog, load_json):
    directory = root / "upstreams"
    if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
        raise ValueError(f"{directory}: expected a real upstream directory")
    sources = {}
    for path in sorted(directory.glob("*")):
        try:
            if path.suffix != ".json" or path.is_symlink() or not path.is_file():
                raise ValueError("expected a regular upstream JSON file")
            if path.stem not in catalog:
                raise ValueError("filename must match a connector ID")
            source = load_json(path)
            if not isinstance(source, dict) or source.keys() != {"name", "version", "repository"}:
                raise ValueError("expected name, version, and repository fields")
            for key, pattern in (("name", NAME), ("version", VERSION), ("repository", REPOSITORY)):
                if not isinstance(source[key], str) or not pattern.fullmatch(source[key]):
                    raise ValueError(f"invalid registry {key}")
            if len(source["name"]) > 256 or source["version"].lower() == "latest":
                raise ValueError("expected a full registry name and exact version")
            if source["repository"].split("/")[-1] in {".", ".."}:
                raise ValueError("expected the publisher's GitHub repository")
        except (OSError, ValueError) as exc:
            raise ValueError(f"{path}: {exc}") from exc
        sources[path.stem] = source
    return sources


def registry_url(name, version):
    return f"{REGISTRY}/{quote(name, safe='')}/versions/{quote(version, safe='')}"


def source_details(connector, source):
    result = {
        "id": connector["id"], "url": connector["url"], "auth": connector["auth"],
        "docs_url": connector["docs_url"],
    }
    if source:
        result["registry"] = {
            **source, "review_url": registry_url(source["name"], source["version"]),
        }
    return result


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def fetch_record(name, version):
    request = Request(registry_url(name, version), headers={"Accept": "application/json"})
    with build_opener(NoRedirect()).open(request, timeout=8) as response:
        raw = response.read(MAX_RESPONSE_BYTES + 1)
    if len(raw) > MAX_RESPONSE_BYTES:
        raise ValueError("registry response exceeds the size limit")
    return json.loads(raw.decode("utf-8"))


def inspect_record(record, source, requested_version):
    if not isinstance(record, dict):
        raise ValueError("unexpected registry response")
    server = record.get("server")
    metadata = record.get("_meta")
    if not isinstance(server, dict) or not isinstance(metadata, dict):
        raise ValueError("registry response is missing server or official metadata")
    official = metadata.get(OFFICIAL)
    if not isinstance(official, dict) or official.get("status") not in ("active", "deprecated", "deleted"):
        raise ValueError("registry response has an unknown publication status")
    version = server.get("version")
    if (
        server.get("name") != source["name"]
        or not isinstance(version, str)
        or not VERSION.fullmatch(version)
        or version.lower() == "latest"
        or (requested_version != "latest" and version != requested_version)
        or (requested_version == "latest" and official.get("isLatest") is not True)
    ):
        raise ValueError("registry response does not match the requested server and version")
    remotes = server.get("remotes", [])
    if not isinstance(remotes, list) or any(not isinstance(remote, dict) for remote in remotes):
        raise ValueError("invalid registry remote list")
    return server, official["status"], remotes


def required_headers(remote):
    headers = remote.get("headers", [])
    if not isinstance(headers, list) or any(
        not isinstance(header, dict)
        or not isinstance(header.get("name"), str)
        or not re.fullmatch(r"[!#$%&'*+.^_\x60|~0-9A-Za-z-]+", header["name"])
        or not isinstance(header.get("isRequired", False), bool)
        for header in headers
    ):
        raise ValueError("invalid registry remote headers")
    return frozenset(header["name"].lower() for header in headers if header.get("isRequired"))


def source_status(connector, source):
    result = source_details(connector, source)
    if not source:
        return {**result, "status": "docs-only"}
    result["latest_version"] = None
    pinned_headers = None
    for version, label in ((source["version"], "pinned"), ("latest", "latest")):
        try:
            server, status, remotes = inspect_record(fetch_record(source["name"], version), source, version)
        except (OSError, ValueError) as exc:
            return {**result, "status": "unavailable", "reason": f"{label} registry record: {exc}"}
        if label == "latest":
            result["latest_version"] = server["version"]
        repository = server.get("repository")
        expected = f"https://github.com/{source['repository']}".casefold()
        if (
            not isinstance(repository, dict)
            or repository.get("source") != "github"
            or not isinstance(repository.get("url"), str)
            or repository["url"].rstrip("/").casefold() not in {expected, expected + ".git"}
        ):
            return {**result, "status": "review-required", "reason": f"{label} publisher repository differs"}
        if status != "active":
            return {**result, "status": "review-required", "reason": f"{label} record is {status}"}
        matching = [
            remote for remote in remotes
            if remote.get("type") == connector["transport"] and remote.get("url") == connector["url"]
        ]
        if not matching:
            return {**result, "status": "review-required", "reason": f"{label} record omits the reviewed endpoint"}
        try:
            headers = {required_headers(remote) for remote in matching}
        except ValueError as exc:
            return {**result, "status": "unavailable", "reason": f"{label} registry record: {exc}"}
        if pinned_headers is None:
            pinned_headers = headers
        elif headers != pinned_headers:
            return {**result, "status": "review-required", "reason": "required request headers changed"}
    return {**result, "status": "current"}
