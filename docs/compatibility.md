# Compatibility status

The offline tests validate the catalog and parse the emitted JSON and TOML. They also verify that each renderer selects the documented transport shape and that OAuth stays in the client setup flow. The [platform guide](install.md) records documented setup paths. Live vendor and account-specific OAuth results are separate from config validation.

## Verified checks

| Host | Connector | Result | Date |
| --- | --- | --- | --- |
| PraisonAI monorepo build based on `83ca459ab` | OpenAI Docs | The public MCP probe connected and listed five tools. | 2026-12-05 |
| MCP Python SDK bundled in the PraisonAI test environment | OpenAI Docs | Negotiated MCP `2025-11-25`, listed five tools, and returned documentation from a read-only search. | 2026-12-05 |
| Codex CLI `0.172.0-alpha.2` | OpenAI Docs | The generated TOML loaded as a Streamable HTTP connection in an isolated profile. | 2026-12-05 |
| Gemini CLI `0.72.0` | OpenAI Docs | The generated JSON loaded in a trusted project. `gemini mcp list` reported Connected. | 2026-12-05 |
| OpenClaw `2026.12.3` | OpenAI Docs | The generated JSON loaded. `openclaw mcp probe openai-docs` listed five tools. | 2026-12-05 |
| OpenClaw `2026.12.3` | Linear | The native configuration recognized the OAuth mode. Account sign-in was outside this check. | 2026-12-05 |
| Hermes Agent `0.23.6` | OpenAI Docs | The published snippet passed `hermes mcp test openai-docs` and listed five tools. | 2026-12-05 |
| Claude Code `2.1.337` | OpenAI Docs | The generated JSON loaded and the client requested native project approval. | 2026-12-05 |

## Expanded catalog checks

On 2026-12-05, MCP Python SDK `1.30.0` initialized and listed tools on these public endpoints. A fresh OpenClaw `2026.12.3` profile loaded the generated snippets and reported the same tool counts with no diagnostics.

| Connector | Negotiated protocol in Python MCP SDK | Tools listed in both clients |
| --- | --- | --- |
| AWS Knowledge | `2025-03-26` | 5 |
| Exa | `2025-11-25` | 2 |
| Firecrawl keyless | `2025-11-25` | 3 |
| Microsoft Learn | `2025-06-18` | 3 |
| Mintlify Docs | `2025-11-25` | 3 |
| Twilio Docs | `2025-11-25` | 2 |

The Microsoft Learn documentation search also returned official documentation in a read-only call. PraisonAI `4.8.7` with MCP `0.2.6` listed three Microsoft Learn tools after adding the connector by URL.

During credential-free discovery, Buildkite, CircleCI, GitLab, Grafana Cloud, Heroku, Netlify, Render, Composio Connect, Make, and Zapier returned authentication challenges. Composio Connect and Zapier returned OAuth authorization metadata. Make's authorization metadata request returned HTTP 403 from the test environment. DigitalOcean and Railway returned HTTP 403 on the initial request, so their live checks remain inconclusive. See the [connector directory](catalog.md) for documented setup, including Render's registered client ID. Signed-in OAuth and account-specific tool access remain unverified for the new entries.

The catalog retains the ten original PraisonAI presets alongside the expanded entries. Installed PraisonAI versions may include an earlier catalog. Protocol support varies by client and endpoint. PraisonAI's legacy connector probe sends a fixed `2025-06-18` revision. When reporting a connection issue, include the host and version, negotiated protocol, authentication mode, and scope.

## Priority additions

On 2026-12-05, MCP Python SDK `1.30.0` initialized and listed three tools each on Hugging Face and Redis Docs. Both negotiated MCP `2025-11-25`. A fresh OpenClaw `2026.12.3` profile loaded the generated configuration and listed the same tools without diagnostics.

Calendly, Datadog US1, Dropbox, Klaviyo, PagerDuty, Superhuman Docs, Todoist, Typeform, and Upstash returned HTTP 401 with a Bearer challenge and a protected-resource metadata URL. Jotform returned HTTP 401 and its documented OAuth metadata returned HTTP 200. The Figma endpoint could not be reached through the test environment's network proxy. Use Figma's documented supported-client setup. Signed-in OAuth remains unverified for these additions.

Shopify Shop's endpoint returned an MCP error during the generic client's anonymous discovery. The documented ngrok Docs endpoint returned HTTP 410. Both remain outside this expansion.
