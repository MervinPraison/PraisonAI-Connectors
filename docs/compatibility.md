# Compatibility status

The offline tests validate the catalog and parse the emitted JSON and TOML. They also verify that each renderer selects the documented transport shape and that OAuth stays in the client setup flow. The [platform guide](install.md) records documented setup paths. Live vendor and account-specific OAuth results are separate from config validation.

This catalog starts with endpoints carried by PraisonAI. Protocol support varies by client and endpoint. PraisonAI's legacy connector probe has a different compatibility envelope from current MCP clients. If a connection fails for a newer protocol, record the reported server/client versions beside the platform, transport, scope, and date. OpenCloud is a candidate for a future vendor connector.
