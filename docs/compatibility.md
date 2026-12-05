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

This catalog starts with endpoints carried by PraisonAI. Protocol support varies by client and endpoint. PraisonAI's legacy connector probe has a different compatibility envelope from current MCP clients. If a connection fails for a newer protocol, record the reported server/client versions beside the platform, transport, scope, and date. OpenCloud is a candidate for a future vendor connector.
