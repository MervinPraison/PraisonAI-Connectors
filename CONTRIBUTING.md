# Add a connector

1. Create `connectors/<id>/connector.json` using an existing manifest as a template. Use a stable lowercase name such as `example-docs`.
2. Link the vendor's setup guide and use the published HTTPS MCP endpoint. Set `auth` to `oauth` if the vendor requires native sign-in, or `none` if it documents public access.
3. Run the commands below. Include the exact client version and transport if you test a live connection.
4. Add the new manifest link to its category in the [connector directory](docs/catalog.md). Record a setup caveat there when users need a particular account scope, region, or client registration.

```sh
python -m pip install -r requirements.txt
python -m tools.catalog check
python -m unittest discover -s tests
python -m tools.catalog build --output dist
```

The build writes `catalog.json`, snippets by platform, and `SHA256SUMS`. The catalog is sorted by connector ID and can be bundled in consumers for offline lookup. Credentials and host approval policies belong in client settings. Keep vendor branding and private setup information out of the manifests.

If a connector ID was removed or renamed, use a fresh output directory. Catalog validation checks the manifest and URL syntax offline. Use the vendor documentation to verify that the endpoint is public and that the authentication mode applies to the client.

## Record publisher metadata

When the vendor documents an official MCP Registry listing, check that its publisher repository, exact Streamable HTTP URL, and transport match the vendor setup guide. Save the complete registry name, exact version, and publisher GitHub repository in `upstreams/<id>.json`. Run `python -m tools.catalog source-status <id>` to check the reviewed and the latest records before accepting the pin. Review any change to required request headers with the vendor setup guide. Keep both the endpoint and client authentication based on the vendor’s setup instructions. See [Source and drift checks](docs/sources.md).
