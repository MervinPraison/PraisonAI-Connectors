# Connector sources and drift checks

PraisonAI stores the endpoint and setup link for a vendor-hosted MCP service. Your assistant connects to that service and uses its native authentication. Each connector manifest stays usable for offline lookup and snippet builds.

Run these commands from this repository after installing its requirements.

```sh
python -m tools.catalog source github
python -m tools.catalog source-status github
python -m tools.catalog source-status --all
```

`source` reads the local manifest and shows the vendor setup guide alongside the exact MCP Registry record when there is a pin. `source-status` reads the pinned and latest records from the official registry. It never connects to a connector endpoint, signs in, or changes a manifest. `--all` checks every connector with a publisher pin.

| Result | Meaning |
| --- | --- |
| `current` | Both records are active and list the exact endpoint, transport, and publisher repository, with the same required request headers. The latest version can differ from the pin. |
| `review-required` | A record was deprecated or the publisher, endpoint, transport, or required request headers differ. Check the vendor’s setup guide before updating the manifest or pin. |
| `unavailable` | The registry lookup or response validation failed. Retry before treating the entry as changed. |
| `docs-only` | Use the vendor setup guide. This connector has no reviewed registry pin yet. |

The status command exits with code 1 on `review-required` or `unavailable`. Catalog builds and pull request checks validate pins locally and use no registry connection.

A registry pin identifies a version of publisher metadata. A hosted service can deploy a server update behind the same URL. The registry verifies publisher namespaces and does not verify ownership of a remote endpoint, so confirm it against the vendor’s setup guide. Use client-specific instructions for OAuth registration, tokens, regional endpoints, and provider plugins. For example, GitHub’s registry record lists a token header and GitHub documents a separate OAuth setup for supported clients. [Official MCP Registry API](https://github.com/modelcontextprotocol/registry/blob/main/docs/reference/api/official-registry-api.md) · [Ownership verification](https://modelcontextprotocol.io/registry/remote-servers) · [GitHub MCP setup](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/README.md)

Where the publisher distributes a local package, use its supported installation method. Package release or image digest pinning applies to that local artifact. This catalog currently generates configurations for hosted Streamable HTTP endpoints.
