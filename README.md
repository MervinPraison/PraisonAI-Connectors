# PraisonAI Connectors

A connector lets your AI assistant use an external service through Model Context Protocol (MCP). Start with **OpenAI Docs** if you want a documentation example that does not require a vendor sign-in.

## Connect a service

1. Choose a service in the [connector directory](docs/catalog.md) and note its connector ID.
2. Download `snippets.zip` from the [latest release](https://github.com/MervinPraison/PraisonAI-Connectors/releases/latest), then select your assistant in [Setup by assistant](docs/install.md). If the release lacks your connector, [render its snippet from the checkout](docs/install.md#render-a-snippet-from-the-checkout).
3. Add the connection, sign in if required, then check that the service and its tools appear.
4. Try a documented read-only request before enabling other actions.

In a PraisonAI installation with MCP support:

```sh
praisonai connectors catalog
praisonai connectors add openai-docs
praisonai connectors test openai-docs
```

For a service that uses OAuth, use your assistant's normal sign-in. In PraisonAI that is `praisonai connectors auth <id>`. Stored credentials stay within that assistant.

For a connector that is missing from your PraisonAI installation's catalog, use the [custom URL setup](docs/install.md#add-a-connector-by-url-in-praisonai). To download the machine-readable catalog, choose `catalog.json` in [Releases](https://github.com/MervinPraison/PraisonAI-Connectors/releases).

The assistant connects directly to the vendor’s MCP endpoint. From a checkout, use `python -m tools.catalog source <id>` to find the reviewed endpoint and setup guide. Maintainers can check the entries with publisher registry pins using `python -m tools.catalog source-status --all`. See [Source and drift checks](docs/sources.md).

[Compatibility status](docs/compatibility.md) · [Add a connector](CONTRIBUTING.md)
