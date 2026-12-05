# Setup by assistant

Choose a connector in the [catalog](../README.md), then extract `snippets.zip` from the [latest release](https://github.com/MervinPraison/PraisonAI-Connectors/releases/latest). For example, Cursor users can open `snippets/cursor/openai-docs.json`. In an existing Cursor settings file, place the `openai-docs` entry inside the existing `mcpServers` object alongside any other servers. If you are creating the file, use the whole snippet. OAuth and personal access token settings depend on the service and the client.

| Assistant | Config target | Native setup |
| --- | --- | --- |
| PraisonAI | Use the PraisonAI connector command | `praisonai connectors add <id>`, then `praisonai connectors auth <id>` when required. |
| Claude Code | Project `.mcp.json` | Open the project in Claude Code and approve the named server if prompted. Run `claude mcp login <id>` or use `/mcp` for OAuth. [Claude Code MCP](https://code.claude.com/docs/en/mcp) |
| Cursor / Grok Build Agents Window | Project `.cursor/mcp.json` | Use the editor's MCP status and sign-in controls. [Grok Build Agents MCP](https://docs.grok.com/build/agents-window/mcp) |
| Grok Build Terminal UI | Project `.grok/config.toml` | Use the MCP panel to connect and authenticate. [Grok Build Terminal MCP](https://docs.grok.com/build/features/mcp-servers) |
| Gemini CLI | Project `.gemini/settings.json` | Trust the project through Gemini CLI if prompted, then run `gemini mcp list` to see its status. [Gemini CLI MCP](https://geminicli.com/docs/tools/mcp-server/) |
| Google Antigravity | Project `.agents/mcp_config.json` | Use the native MCP status and OAuth prompt. [Antigravity MCP](https://antigravity.google/docs/mcp) |
| OpenClaw | Its native config under `mcp.servers` | Check with `openclaw mcp probe openai-docs`. OAuth entries declare their native auth mode. Where supported, use `openclaw mcp login <id>` for a personal instance. Check the native operator or requester scope before connecting a shared instance. [OpenClaw MCP transports](https://docs.openclaw.ai/cli/mcp/transports) |
| Hermes Agent | `mcp_servers` in `~/.hermes/config.yaml` | The downloadable fragment uses YAML-compatible JSON syntax. Check with `hermes mcp test openai-docs` and keep native approval prompts on. [Hermes MCP](https://hermes-agent.nousresearch.com/docs/reference/mcp-config-reference) |
| Codex | Project `.codex/config.toml` or user `~/.codex/config.toml` | Use `codex mcp login <id>` where the vendor supports it. [Codex MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) |

The GitHub remote connector requires a personal access token in Claude Code and Cursor according to GitHub's client guides. Follow the vendor's client-specific setup and keep the token in native secret settings or an environment variable referenced by the client. [GitHub MCP setup](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/README.md)

Generate an individual config fragment locally with `python -m tools.catalog render openai-docs claude-code` after installing `requirements.txt`. The command prints to the terminal. Add the entry through your assistant's settings. To remove a connector, remove its entry and sign out through the same assistant.
