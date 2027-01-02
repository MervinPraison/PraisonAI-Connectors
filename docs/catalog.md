# Find a connector

Choose a service below, then use its connector ID in the [setup guide for your assistant](install.md). Each linked manifest contains the service description, endpoint, authentication mode, and vendor setup link. The downloadable snippets follow the structure your assistant expects. [Compatibility results](compatibility.md) show which connections were checked.

## Documentation and search

- [OpenAI Docs](../connectors/openai-docs/connector.json) · [Microsoft Learn](../connectors/microsoft-learn/connector.json) · [AWS Knowledge](../connectors/aws-knowledge/connector.json) · [Twilio Docs](../connectors/twilio-docs/connector.json) · [Mintlify Docs](../connectors/mintlify-docs/connector.json)
- [DeepWiki](../connectors/deepwiki/connector.json) · [Context7](../connectors/context7/connector.json) · [Exa](../connectors/exa/connector.json) · [Firecrawl](../connectors/firecrawl/connector.json) · [Tavily](../connectors/tavily/connector.json)
- [Hugging Face](../connectors/hugging-face/connector.json) · [Redis Docs](../connectors/redis-docs/connector.json)

Exa and Firecrawl use their public, limited routes. Context7 uses its dedicated OAuth route. Twilio Docs provides documentation lookup. For Apify, choose the Actor you intend to use and confirm its input and billing before running it. [Exa setup](https://exa.ai/mcp) · [Firecrawl setup](https://docs.firecrawl.dev/mcp-server) · [Apify setup](https://docs.apify.com/mcp)

Hugging Face uses its public discovery endpoint. For private repositories or account tools, generate credentials and client settings through Hugging Face. Redis Docs searches public Redis documentation without accessing your Redis instance. [Hugging Face setup](https://huggingface.co/docs/hub/agents-mcp) · [Redis Docs setup](https://redis.io/docs/latest/develop/setup/build-with-an-agent/)

## Code, builds, and cloud

- [GitHub](../connectors/github/connector.json) · [GitLab](../connectors/gitlab/connector.json) · [Buildkite](../connectors/buildkite/connector.json) · [CircleCI](../connectors/circleci/connector.json) · [Depot](../connectors/depot/connector.json)
- [Cloudflare](../connectors/cloudflare/connector.json) · [DigitalOcean](../connectors/digitalocean/connector.json) · [Floo](../connectors/floo/connector.json) · [Heroku](../connectors/heroku/connector.json) · [Netlify](../connectors/netlify/connector.json) · [Railway](../connectors/railway/connector.json) · [Render](../connectors/render/connector.json) · [Vercel](../connectors/vercel/connector.json)
- [Datadog US1](../connectors/datadog-us1/connector.json) · [Grafana Cloud](../connectors/grafana-cloud/connector.json) · [LogBrew](../connectors/logbrew/connector.json) · [PagerDuty](../connectors/pagerduty/connector.json) · [Sentry](../connectors/sentry/connector.json)

GitLab requires access for your instance or top-level group and the `mcp` OAuth scope. Buildkite offers separate API token endpoints for clients that use them. Grafana Cloud asks you to select a stack during sign-in. Render requires a registered OAuth client. Use its official plugin for Claude Code or Cursor, or add it in Codex with `codex mcp add render --url https://mcp.render.com/mcp --oauth-client-id codex`. For GitHub, see the client-specific authentication note in the [setup guide](install.md). Start by inspecting a build, deployment, or dashboard in the project you selected. [GitLab setup](https://docs.gitlab.com/user/model_context_protocol/mcp_server/) · [Buildkite setup](https://buildkite.com/docs/apis/mcp-server/remote/configuring-ai-tools) · [Grafana Cloud setup](https://grafana.com/docs/grafana-cloud/ai-tools/mcp-servers/cloud-mcp/) · [Render setup](https://render.com/docs/mcp-server)

Floo sign-in uses your organization role and approval policies. Start by listing apps in a development organization. For unattended clients, follow Floo’s API key setup and keep the key in client settings. [Floo setup](https://getfloo.com/docs/guides/mcp)

Use the Datadog URL for your organization's site. The generated Datadog entry uses US1. PagerDuty's generated entry uses the US endpoint. For EU accounts, use PagerDuty's EU endpoint, and follow its app installation or registered OAuth client instructions. [Datadog sites](https://docs.datadoghq.com/mcp_server/setup/) · [PagerDuty setup](https://docs.pagerduty.com/ai-automation/advance/pagerduty-mcp-server)

## Databases

- [Aiven](../connectors/aiven/connector.json) · [ClickHouse Cloud](../connectors/clickhouse/connector.json) · [Neon](../connectors/neon/connector.json) · [Prisma](../connectors/prisma/connector.json) · [Supabase](../connectors/supabase/connector.json) · [Upstash](../connectors/upstash/connector.json)

Use a development account, workspace, or database branch for your first connection. Aiven and Supabase document options for project or service scoping and read-only access. Configure those options in your client using the vendor guide before relying on them. ClickHouse Cloud requires MCP to be enabled for the database service. [Aiven scopes](https://aiven.io/docs/tools/mcp-server) · [Supabase scopes](https://supabase.com/docs/guides/ai-tools/mcp) · [ClickHouse Cloud setup](https://clickhouse.com/docs/products/cloud/features/ai-ml/mcp/remote-mcp)

## Projects, collaboration, and messaging

- [Atlassian](../connectors/atlassian/connector.json) · [Linear](../connectors/linear/connector.json) · [Notion](../connectors/notion/connector.json)
- [Airtable](../connectors/airtable/connector.json) · [ClickUp](../connectors/clickup/connector.json) · [monday.com](../connectors/monday/connector.json) · [Miro](../connectors/miro/connector.json)
- [Calendly](../connectors/calendly/connector.json) · [Dropbox](../connectors/dropbox/connector.json) · [Eventtia](../connectors/eventtia/connector.json) · [Klarr](../connectors/klarr/connector.json) · [Superhuman Docs](../connectors/superhuman-docs/connector.json) · [Todoist](../connectors/todoist/connector.json)
- [Apollo](../connectors/apollo/connector.json) · [Atomic Mail](../connectors/atomic-mail/connector.json) · [Resend](../connectors/resend/connector.json)

To find a customer’s original email in [Atomic Mail](https://docs.atomicmail.ai/mcp-remote), choose the agent inbox at sign-in. PraisonAI requests both `mail.read` and `mail.send`. For inbox search, grant only `mail.read` on the consent screen. Allow `mail.send` only if the agent should send or reply to email.

Choose the intended workspace, board, or base during sign-in. ClickUp supports Client ID Metadata Documents and dynamic registration. Airtable documents dynamic registration and a personal access token alternative for clients that need it. Apollo requires model training to be disabled in your AI client. Resend's documented scope for reads is `full_access`, so keep read and send actions scoped through your client. Start with reading a record, board, or delivery status. [ClickUp setup](https://developer.clickup.com/docs/connect-an-ai-assistant-to-clickups-mcp-server) · [Airtable setup](https://support.airtable.com/articles/9897799762-using-the-airtable-mcp-server) · [Apollo setup](https://docs.apollo.io/docs/apollo-mcp) · [Resend OAuth scopes](https://resend.com/docs/guides/building-a-resend-oauth-client)

Calendly requires a client with OAuth dynamic registration. Dropbox provides dynamic registration for its trusted clients and documents separate OAuth app setup for other clients. Superhuman Docs is the current service for teams migrating from Coda MCP. Choose limited access to the intended docs, folders, and workspaces during consent. [Calendly setup](https://developer.calendly.com/docs/mcp/calendly-mcp-server) · [Dropbox supported clients](https://help.dropbox.com/integrations/connect-dropbox-mcp-server) · [Superhuman Docs setup](https://help.superhuman.com/hc/en-us/articles/46210076980365-Connect-to-the-Superhuman-Docs-MCP)

## Sites, content, and analytics

- [Cloudinary Assets](../connectors/cloudinary-assets/connector.json) · [Contentful](../connectors/contentful/connector.json) · [Figma](../connectors/figma/connector.json) · [MartLLM](../connectors/martllm/connector.json) · [Sanity](../connectors/sanity/connector.json) · [Webflow](../connectors/webflow/connector.json) · [WordPress.com](../connectors/wordpress-com/connector.json)
- [Amplitude](../connectors/amplitude/connector.json) · [Mixpanel](../connectors/mixpanel/connector.json) · [PostHog](../connectors/posthog/connector.json) · [Improvado MCP](../connectors/improvado/connector.json)

Contentful requires the MCP app in the target space and environment. Webflow authorizes access to selected sites through its MCP Bridge app. WordPress.com offers a read-only consent choice. For Amplitude and Mixpanel, choose the endpoint for your account's region when required. Mixpanel may require an organization administrator to enable MCP. For Sanity on Gemini CLI or Zed, use the vendor's CLI setup for the alternate credential flow. The Improvado catalog entry uses `ai.improvado.io` for accounts created on that domain. Standard customers use the same path on `report.improvado.io`. Organizations with a custom Improvado domain use their own sign-in domain. Improvado MCP can make changes when the user's role permits them. Keep approval prompts enabled. [Improvado setup](https://improvado.io/docs-section-topic/improvado-mcp) · [Contentful setup](https://www.contentful.com/developers/docs/mcp/model-context-protocol-mcp-server/) · [Webflow setup](https://developers.webflow.com/mcp/reference/getting-started) · [WordPress.com permissions](https://developer.wordpress.com/docs/mcp/) · [Amplitude](https://www.amplitude.com/docs/amplitude-ai/amplitude-mcp/other-clients) · [Mixpanel](https://docs.mixpanel.com/docs/mcp) · [Sanity setup](https://www.sanity.io/docs/ai/mcp-server)

Figma requires a client in its supported catalog. Follow its installation instructions for your assistant. Figma recommends its official plugin for the Codex app. [Figma supported clients](https://developers.figma.com/docs/figma-mcp-server/) · [Figma setup](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/)

MartLLM signs in through OAuth with dynamic client registration, so no API key goes into client settings. Its tools spend your prepaid balance on each picture, video, song, voice-over or 3D model they make. The `quote` tool shows a price first, but a quoted price is not a limit. On the image, video, music, speech and 3D tools, send `max_cost` to cap the cost; in `start_videos` and `image_to_video` it caps each video, not the whole call. Some tools act in your other accounts and can schedule recurring spending: they build Facebook ad campaigns (created paused), post to connected services, call other services with keys you save on MartLLM, and the Ads Studio tools can make new ads on a schedule, each run billed to your balance. `studio_make_ad`, `studio_schedule_ads` and several other Ads Studio tools take `dry_run`, which shows the price without spending (per run and per month for a schedule). `studio_chat` has no `dry_run`: each reply is billed, and it makes ads when you confirm a plan or set `make_now`. Pause or delete scheduled ads at `martllm.com/dashboard/studio/scheduled`. You can set how much each app may spend a month, or disconnect it, on the Connected apps page (`martllm.com/dashboard/apps`). Keep approval prompts enabled. [MartLLM setup](https://martllm.com/docs/mcp)

## Forms and marketing

- [Jotform](../connectors/jotform/connector.json) · [Typeform](../connectors/typeform/connector.json) · [Klaviyo](../connectors/klaviyo/connector.json)

Jotform offers a `readOnly` OAuth scope for reviewing forms and submissions. The Typeform snippet uses its default data center. Use its regional URL for an EU account and check the OAuth client requirements. Klaviyo access depends on your account role, and its guide covers choosing separate connections for multiple accounts. [Jotform setup](https://www.jotform.com/developers/mcp/) · [Typeform regions and auth](https://www.typeform.com/developers/mcp/core-concepts/) · [Klaviyo setup](https://developers.klaviyo.com/en/docs/connect_to_the_klaviyo_mcp_server)

## Automation and payments

- [Apify](../connectors/apify/connector.json) · [Composio Connect](../connectors/composio-connect/connector.json) · [Make](../connectors/make/connector.json) · [Zapier](../connectors/zapier/connector.json) · [Stripe](../connectors/stripe/connector.json)

For Make, choose the organization and scenarios your assistant should use. For Zapier, sign in through the client's supported connection flow, then choose which actions the Zapier server exposes. For Composio Connect, sign in and authorize each underlying app you intend to use. Keep generated session URLs and credentials in your client settings. Use a test account for payments and keep the client's approval prompts enabled. [Make setup](https://developers.make.com/mcp-server/connect-using-oauth) · [Zapier setup](https://docs.zapier.com/mcp/get-started/connect/codex) · [Composio Connect](https://docs.composio.dev/docs/composio-connect) · [Stripe setup](https://docs.stripe.com/mcp)

## Services with custom setup

Use the provider's setup guide when you need an account-specific URL, registered OAuth app, API key, or local server. The following are common examples for which one shared URL and generic sign-in would omit required settings.

| Service or type | Setup requirement |
| --- | --- |
| Slack, Asana, Box, Zoom and Google Workspace | Confirm registered app credentials, allowed callback URLs, tenant approval, and any permission prompts the client must support. [Slack](https://docs.slack.dev/ai/slack-mcp-server/) · [Asana](https://developers.asana.com/docs/connecting-mcp-clients-to-asanas-v2-server) · [Box](https://developer.box.com/guides/box-mcp/setup) · [Zoom](https://developers.zoom.us/docs/mcp/) · [Google Workspace](https://developers.google.com/workspace/guides/configure-mcp-servers) |
| Azure DevOps, Snowflake, Databricks and Zendesk | Get the organization- or account-specific URL and use the provider's approved authentication flow. [Azure DevOps](https://learn.microsoft.com/en-us/azure/devops/mcp-server/remote-mcp-server) · [Snowflake](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-mcp) · [Databricks](https://docs.databricks.com/aws/en/generative-ai/mcp/connect-clients) · [Zendesk](https://support.zendesk.com/hc/en-us/articles/11400026079130-Connecting-external-AI-agents-to-the-Zendesk-MCP-server-or-Zendesk-AI-agents-EAP) |
| Terraform and Perplexity | Set the provider's bearer credential in your assistant's supported authentication settings. [Terraform](https://developer.hashicorp.com/terraform/mcp-server/deploy/remote-mcp) · [Perplexity](https://github.com/perplexityai/modelcontextprotocol) |
| n8n, Activepieces and Pipedream | Use the instance URL or user-scoped connection assigned through the provider. [n8n](https://docs.n8n.io/connect/connect-to-n8n-mcp-server/) · [Activepieces](https://www.activepieces.com/docs/mcp/overview) · [Pipedream](https://mcp.pipedream.com/developers) |
| Playwright, Chrome DevTools and Brave Search | Follow the instructions for the provider's local server package. [Playwright](https://playwright.dev/docs/getting-started-mcp) · [Chrome DevTools](https://github.com/ChromeDevTools/chrome-devtools-mcp) · [Brave Search](https://github.com/brave/brave-search-mcp-server) |
| HubSpot and Docusign | Use the platform's listed connector or the vendor's registered OAuth app setup for a custom client. [HubSpot](https://developers.hubspot.com/docs/apps/developer-platform/build-apps/integrate-with-the-remote-hubspot-mcp-server) · [Docusign](https://developers.docusign.com/platform/mcp-server/custom-connectors/) |
| Shopify Shop | Use the vendor's Shop MCP guide for product discovery and buyer-approved checkout. [Shopify Shop MCP](https://shopify.dev/docs/agents/shop-mcp) |
