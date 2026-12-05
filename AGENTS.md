# PraisonAI Connectors

- Add one manifest under `connectors/<id>/connector.json`. Keep the ID stable and equal to the folder name.
- Reuse the existing MCP transport and host-native sign-in. Keep credentials and authorization settings in client configuration.
- Verify the vendor's published HTTPS endpoint and link its setup documentation. Record a tested host, version, and auth mode before claiming runtime or OAuth support.
- Run `python -m tools.catalog check` and `python -m unittest discover -s tests` before committing.
- Release artifacts from trusted tagged commits. Keep pull request validation offline.
