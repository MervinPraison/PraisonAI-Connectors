# PraisonAI Connectors

A connector lets your AI assistant use an external service through Model Context Protocol (MCP). Start with **OpenAI Docs** if you want a documentation example that does not require a vendor sign-in.

## Connect a service

1. Choose a service from the list below.
2. Download `snippets.zip` from the [latest release](https://github.com/MervinPraison/PraisonAI-Connectors/releases/latest), then select your assistant in [Setup by assistant](docs/install.md).
3. Add the connection, sign in if required, then check that the service and its tools appear.
4. Try a documented read-only request before enabling other actions.

In a PraisonAI installation with MCP support:

```sh
praisonai connectors catalog
praisonai connectors add openai-docs
praisonai connectors test openai-docs
```

For a service that uses OAuth, use your assistant's normal sign-in. In PraisonAI that is `praisonai connectors auth <id>`. Stored credentials stay within that assistant.

Browse the [connector folders](connectors/) or download `catalog.json` from [Releases](https://github.com/MervinPraison/PraisonAI-Connectors/releases). Each manifest names the service, links its setup guide, and records whether it needs sign-in.

[Compatibility status](docs/compatibility.md) · [Add a connector](CONTRIBUTING.md)
