# Setup by assistant

Select the connector in the [catalog](../README.md). Extract `snippets.zip` from the release and open the folder for your assistant. Review the snippet and add its named entry to the existing settings for that assistant. Preserve other settings. Use native sign-in if the connector needs OAuth.

| Assistant | Config target | Native setup |
| --- | --- | --- |
| PraisonAI | Use the PraisonAI connector command | `praisonai connectors add <id>`, then `praisonai connectors auth <id>` when required. |
| Claude Code | Project `.mcp.json` | Open the project in Claude Code and approve the named server if prompted. Run `claude mcp login <id>` or use `/mcp` for OAuth. [Claude Code MCP](https://code.claude.com/docs/en/mcp) |
| Cursor / Grok Build Agents Window | Project `.cursor/mcp.json` | Use the editor's MCP status and sign-in controls. [Grok Build Agents MCP](https://docs.grok.com/build/agents-window/mcp) |
| Grok Build Terminal UI | Project `.grok/config.toml` | Use the MCP panel to connect and authenticate. [Grok Build Terminal MCP](https://docs.grok.com/build/features/mcp-servers) |
| Gemini CLI | Project `.gemini/settings.json` | Trust the project through Gemini CLI if prompted, then run `gemini mcp list` to see its status. [Gemini CLI MCP](https://geminicli.com/docs/tools/mcp-server/) |
| Google Antigravity | Project `.agents/mcp_config.json` | Use the native MCP status and OAuth prompt. [Antigravity MCP](https://antigravity.google/docs/mcp) |
| OpenClaw | Its native config under `mcp.servers` | Streamable HTTP is explicit. Native sign-in may share the operator's account by default. [OpenClaw MCP transports](https://docs.openclaw.ai/cli/mcp/transports) |
| Hermes Agent | `mcp_servers` in `~/.hermes/config.yaml` | The YAML snippet uses YAML-compatible JSON syntax in the downloadable fragment. Keep native approval prompts on. [Hermes MCP](https://hermes-agent.nousresearch.com/docs/reference/mcp-config-reference) |
| Codex | Project `.codex/config.toml` or user `~/.codex/config.toml` | Use `codex mcp login <id>` where the vendor supports it. [Codex MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) |

Generate an individual config fragment locally with `python -m tools.catalog render openai-docs claude-code` after installing `requirements.txt`. The command prints to the terminal. Add the entry through your assistant's settings. To remove a connector, remove its entry and sign out through the same assistant.
