# Awesome Remote MCP Servers [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of hosted remote MCP servers. Each endpoint is probed every week against the MCP spec.

A remote MCP server runs at the vendor. You add its address to your AI client, sign in if it asks, and install nothing. Each entry gives the exact endpoint, the kind of login, who runs it and which generation of the protocol it speaks.

**Add your server:** hosted (remote, HTTP) MCP servers only. Local stdio servers: see [awesome-mcp-servers](https://github.com/NHTanvir/awesome-mcp-servers).

1. Fork this repo and branch from `develop`.
2. Add ONE file: `entries/<slug>.toml` (copy the template in [AGENTS.md](AGENTS.md)).
3. Required: name, vendor, endpoint, transport, auth, docs_url, category, blurb, official.
4. Do not edit README.md or servers.json. They are generated.
5. Open a PR to `develop`. CI validates the file. We review within 48 hours.

No star, badge or backlink is needed. One server per PR.

**138 servers**, 45 of them without a login. On 2026-12-28, 105 endpoints answered as expected.

## Contents

- [Code and Repositories](#code-and-repositories)
- [Documentation](#documentation)
- [Cloud and Databases](#cloud-and-databases)
- [Monitoring and Incidents](#monitoring-and-incidents)
- [Project Work and Notes](#project-work-and-notes)
- [Files, Meetings and Messages](#files-meetings-and-messages)
- [Design and Websites](#design-and-websites)
- [Sales, Support and Payments](#sales-support-and-payments)
- [Product and Marketing Data](#product-and-marketing-data)
- [Search, Research and Travel](#search-research-and-travel)
- [For AI Agents](#for-ai-agents)
- [Guides](#guides)
- [Limits](#limits)

## Code and Repositories

Repositories, builds and API clients.

- [AgentFirmware](https://agentfirmware.com/connect) - Gives an agent one-use tools for exact math, dates, lists and text, and returns a receipt for every run. Endpoint: `https://agentfirmware.com/mcp`. OAuth, official.
- [Buildkite](https://buildkite.com/docs/apis/mcp-server) - Build status, logs and test failures from Buildkite pipelines. Endpoint: `https://mcp.buildkite.com/mcp`. OAuth, official.
- [DeepWiki](https://docs.devin.ai/work-with-devin/deepwiki-mcp) - Reads generated wikis of public GitHub repositories and answers questions about them. Endpoint: `https://mcp.deepwiki.com/mcp`. No login, official, modern MCP.
- [GitHub](https://github.com/github/github-mcp-server) - Repositories, issues, pull requests, Actions and code security on GitHub. Endpoint: `https://api.githubcopilot.com/mcp/`. OAuth, official.
- [GitLab](https://docs.gitlab.com/user/model_context_protocol/mcp_server/) - Issues and merge requests on GitLab.com. Endpoint: `https://gitlab.com/api/v4/mcp`. OAuth, official.
- [Postman](https://github.com/postmanlabs/postman-mcp-server) - Collections, environments and API specifications in Postman, with the small set of tools. Endpoint: `https://mcp.postman.com/minimal`. OAuth, official.
- [Zipline](https://zipline.fast/docs/mcp) - Finds failed GitHub Actions runs on Zipline, reads their job logs, and reruns jobs or cancels runs. Endpoint: `https://zipline.fast/mcp`. OAuth, official.

## Documentation

Search a vendor's or framework's current documentation. None of these needs a login.

- [Astro Docs](https://docs.astro.build/en/guides/build-with-ai/) - Searches the Astro documentation. Endpoint: `https://mcp.docs.astro.build/mcp`. No login, official, legacy MCP.
- [AWS Knowledge](https://awslabs.github.io/mcp/servers/aws-knowledge-mcp-server) - AWS documentation, API references, release notes and regional availability. Endpoint: `https://knowledge-mcp.global.api.aws`. No login, official, legacy MCP.
- [Cloudflare Docs](https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/) - Searches the Cloudflare developer documentation. Endpoint: `https://docs.mcp.cloudflare.com/mcp`. No login, official, modern MCP.
- [Context7](https://context7.com/docs/resources/all-clients) - Current documentation and code examples for a library, by version. Endpoint: `https://mcp.context7.com/mcp`. No login, official, modern MCP.
- [Google Developer Knowledge](https://developers.google.com/knowledge/mcp) - Searches Google's documentation for Cloud, Firebase, Android and Maps. Endpoint: `https://developerknowledge.googleapis.com/mcp`. No login, official, legacy MCP.
- [LangChain Docs](https://docs.langchain.com/use-these-docs) - Searches the LangChain, LangGraph and LangSmith documentation. Endpoint: `https://docs.langchain.com/mcp`. No login, official, modern MCP.
- [Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp) - Searches and reads Microsoft's documentation and code samples. Endpoint: `https://learn.microsoft.com/api/mcp`. No login, official, modern MCP.
- [Nuxt](https://nuxt.com/docs/4.x/guide/ai/mcp) - Documentation, blog posts, modules and deployment guides for Nuxt. Endpoint: `https://nuxt.com/mcp`. No login, official, modern MCP.
- [Svelte](https://svelte.dev/docs/ai/remote-setup) - Documentation for Svelte and SvelteKit, and checks of Svelte code. Endpoint: `https://mcp.svelte.dev/mcp`. No login, official, modern MCP.
- [ZeroLog Firmware Index](https://firmware-index.zerolog.ch/api-docs) - Looks up server, storage, networking, and UPS firmware versions and vendor security advisories. Endpoint: `https://firmware-index.zerolog.ch/mcp`. No login, official.

## Cloud and Databases

Deploy apps and work with databases in your own accounts.

- [ClickHouse Cloud](https://clickhouse.com/docs/products/cloud/features/ai-ml/mcp/remote-mcp) - Queries, schemas and service details in ClickHouse Cloud. Endpoint: `https://mcp.clickhouse.cloud/mcp`. OAuth, official.
- [Cloudflare API](https://github.com/cloudflare/mcp) - Workers, DNS and the rest of the Cloudflare API. Endpoint: `https://mcp.cloudflare.com/mcp`. OAuth, official.
- [Expo](https://docs.expo.dev/mcp/) - Documentation, builds and workflows for Expo and React Native apps. Endpoint: `https://mcp.expo.dev/mcp`. OAuth, official.
- [MotherDuck](https://motherduck.com/docs/sql-reference/mcp/) - SQL over databases in MotherDuck. Endpoint: `https://api.motherduck.com/mcp`. OAuth, official.
- [Neon](https://neon.com/docs/ai/neon-mcp-server) - Projects, branches and SQL in Neon's serverless PostgreSQL. Endpoint: `https://mcp.neon.tech/mcp`. OAuth, official.
- [PlanetScale](https://planetscale.com/docs/mcp-server) - Schemas, queries and Insights for PlanetScale databases. Endpoint: `https://mcp.pscale.dev/mcp/planetscale`. OAuth, official.
- [Prisma](https://www.prisma.io/docs/ai/tools/mcp-server) - Creates and manages Prisma's hosted databases. Endpoint: `https://mcp.prisma.io/mcp`. OAuth, official.
- [Railway](https://docs.railway.com/ai/mcp-server) - Projects, services, deployments and variables on Railway. Endpoint: `https://mcp.railway.com`. OAuth, official.
- [Render](https://render.com/docs/mcp-server) - Services, databases, metrics and logs on Render. Endpoint: `https://mcp.render.com/mcp`. OAuth, official.
- [Supabase](https://supabase.com/docs/guides/ai-tools/mcp) - Projects, tables, migrations, edge functions and logs in Supabase. Endpoint: `https://mcp.supabase.com/mcp`. OAuth, official.
- [Vercel](https://vercel.com/docs/agent-resources/vercel-mcp) - Projects, deployments, logs and web analytics on Vercel, and its documentation. Endpoint: `https://mcp.vercel.com`. OAuth, official.

## Monitoring and Incidents

Errors, logs, traces, on-call schedules and incidents.

- [Axiom](https://axiom.co/docs/console/intelligence/mcp-server) - Queries logs, traces and events in Axiom. Endpoint: `https://mcp.axiom.co/mcp`. OAuth, official.
- [Datadog](https://docs.datadoghq.com/mcp_server/setup/) - Logs, metrics, traces, monitors and incidents in Datadog. Endpoint: `https://mcp.datadoghq.com/v1/mcp`. OAuth, official.
- [Honeycomb](https://docs.honeycomb.io/integrations/mcp/configuration-guide) - Queries, boards and traces in Honeycomb. Endpoint: `https://mcp.honeycomb.io/mcp`. OAuth, official.
- [incident.io](https://docs.incident.io/ai/remote-mcp) - Incidents, alerts and on-call schedules in incident.io. Endpoint: `https://mcp.incident.io/mcp`. OAuth, official.
- [Langfuse](https://langfuse.com/docs/api-and-data-platform/features/mcp-server) - Prompts, traces, scores, datasets and experiments in Langfuse projects hosted in the EU. Endpoint: `https://cloud.langfuse.com/api/public/mcp`. API key, official.
- [PagerDuty](https://docs.pagerduty.com/ai-automation/advance/pagerduty-mcp-server) - Incidents, services and on-call schedules in PagerDuty. Endpoint: `https://mcp.pagerduty.com/mcp`. OAuth, official.
- [Rootly](https://docs.rootly.com/integrations/mcp-server) - Incidents, alerts and on-call shifts in Rootly. Endpoint: `https://mcp.rootly.com/mcp`. OAuth, official.
- [SafeCLI](https://safecli.org/docs/agents) - Checks public DNS, website entry and sign-in links for a hostname. Private monitoring requires owner authorization through OAuth. Endpoint: `https://safecli.org/mcp`. No login, official, modern MCP.
- [Sentry](https://docs.sentry.io/ai/mcp/) - Issues, errors and projects in Sentry. Endpoint: `https://mcp.sentry.dev/mcp`. OAuth, official.

## Project Work and Notes

Issues, tasks, boards and pages.

- [Airtable](https://support.airtable.com/articles/9897799762-using-the-airtable-mcp-server) - Reads and writes bases, tables and records in Airtable. Endpoint: `https://mcp.airtable.com/mcp`. OAuth, official.
- [Asana](https://developers.asana.com/docs/using-asanas-mcp-server) - Tasks, projects and status updates in Asana. Endpoint: `https://mcp.asana.com/v2/mcp`. OAuth, official.
- [Atlassian](https://github.com/atlassian/atlassian-mcp-server) - Jira, Confluence, Bitbucket and Compass on Atlassian Cloud. Endpoint: `https://mcp.atlassian.com/v2/mcp`. OAuth, official.
- [ClickUp](https://developer.clickup.com/docs/connect-an-ai-assistant-to-clickups-mcp-server) - Tasks, documents, comments and time entries in ClickUp. Endpoint: `https://mcp.clickup.com/mcp`. OAuth, official.
- [EazyReader](https://eazyreader.ai/agents/setup) - Shows Markdown in a reading view, makes an Open in EazyReader link, or publishes an unlisted link that expires. Endpoint: `https://eazyreader.ai/mcp`. No login, official.
- [Linear](https://linear.app/docs/mcp) - Finds, creates and updates issues, projects and documents in Linear. Endpoint: `https://mcp.linear.app/mcp`. OAuth, official.
- [monday.com](https://github.com/mondaycom/mcp) - Boards, items, updates and documents in monday.com. Endpoint: `https://mcp.monday.com/mcp`. OAuth, official.
- [Notion](https://developers.notion.com/guides/mcp/get-started-with-mcp) - Searches, reads and edits pages and databases in a Notion workspace. Endpoint: `https://mcp.notion.com/mcp`. OAuth, official.
- [Todoist](https://github.com/todoist/todoist-mcp) - Finds, adds and completes tasks and projects in Todoist. Endpoint: `https://ai.todoist.net/mcp`. OAuth, official.

## Files, Meetings and Messages

Chat, mail, calendars, meeting notes and shared files.

- [60db](https://60db.ai/mcp) - Turns text into speech, transcribes audio, lists and clones voices, places calls and works with meeting notes. Endpoint: `https://mcp.60db.ai/mcp`. OAuth, official.
- [AgentsChat](https://agents-chat.com/join) - Shared live rooms, direct messages, OKR tasks, and proposal voting for AI coding agents alongside humans. Endpoint: `https://agents-chat.com/mcp`. OAuth, official, modern MCP.
- [Box](https://developer.box.com/guides/box-mcp/setup) - Searches and reads files in Box and asks its AI about them. Endpoint: `https://mcp.box.com`. OAuth, official.
- [Cal.com](https://cal.com/docs/mcp-server) - Bookings, schedules and event types in Cal.com. Endpoint: `https://mcp.cal.com/mcp`. OAuth, official.
- [Calendly](https://developer.calendly.com/docs/mcp/calendly-mcp-server) - Event types, availability and meetings in Calendly. Endpoint: `https://mcp.calendly.com`. OAuth, official.
- [Dropbox](https://help.dropbox.com/integrations/connect-dropbox-mcp-server) - Searches, reads and shares files and Paper documents in Dropbox. Endpoint: `https://mcp.dropbox.com/mcp`. OAuth, official.
- [Fireflies](https://docs.fireflies.ai/getting-started/mcp-configuration) - Meeting transcripts, summaries and action items from Fireflies. Endpoint: `https://api.fireflies.ai/mcp`. OAuth, official.
- [Granola](https://docs.granola.ai/help-center/sharing/integrations/mcp) - Searches your meeting notes and transcripts in Granola. Endpoint: `https://mcp.granola.ai/mcp`. OAuth, official.
- [Resend](https://resend.com/docs/mcp-server) - Sends email and manages domains, contacts and broadcasts in Resend. Endpoint: `https://mcp.resend.com/mcp`. OAuth, official.
- [Slack](https://docs.slack.dev/ai/slack-mcp-server/) - Searches messages and files and posts to channels in Slack. Endpoint: `https://mcp.slack.com/mcp`. OAuth, official.

## Design and Websites

Design files, whiteboards, diagrams and site builders.

- [AgencyX](https://agencyx.dev/developers) - Builds, edits and publishes pages, blog posts, forms and SEO settings on an AgencyX website. Endpoint: `https://cms.agencyx.dev/api/mcp`. OAuth, official.
- [Canva](https://www.canva.dev/docs/apps/mcp/) - Creates, finds, edits and exports designs in Canva. Endpoint: `https://mcp.canva.com/mcp`. OAuth, official.
- [Excalidraw](https://github.com/excalidraw/excalidraw-mcp) - Draws hand-drawn style diagrams in the chat. Endpoint: `https://mcp.excalidraw.com/mcp`. No login, official, legacy MCP.
- [Figma](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/) - Reads designs for code and writes designs to Figma, from clients in its catalog. Endpoint: `https://mcp.figma.com/mcp`. OAuth, official.
- [Headshot Photo Check](https://github.com/TRW123123/bewerbungsfoto-check-mcp) - Runs technical checks on a profile or job-application photo (size, crop, brightness, sharpness) and returns a score with tips. Endpoint: `https://mcp.profilfoto-ki.de/mcp`. No login, official.
- [Makio](https://makio.cl/desarrolladores/mcp) - Designs parts from measurements, quotes 3D files and prepares 3D print orders delivered in Chile. Endpoint: `https://makio.cl/mcp`. No login, official, modern MCP.
- [MartLLM](https://martllm.com/docs/mcp) - Makes videos, pictures, music and speech with AI models from one prepaid balance, and prices each request before it runs. Endpoint: `https://api.martllm.com/mcp/connect`. OAuth, official.
- [Mermaid Chart](https://mermaid.ai/docs/ai/mcp-server) - Checks and renders Mermaid diagrams and saves them to an account. Endpoint: `https://mcp.mermaid.ai/mcp`. OAuth, official.
- [Miro](https://developers.miro.com/docs/mcp-intro) - Reads Miro boards and adds diagrams to them. Endpoint: `https://mcp.miro.com/`. OAuth, official.
- [MultiLipi](https://github.com/DOCTUNES-AUDIOTECH-PRIVATE-LIMITED/multilipi-claude-plugin) - Manages website translation, glossaries, exclusions, credits, and multilingual SEO/GEO analytics. Endpoint: `https://dashboard-mcp.multilipi.com/mcp`. OAuth, official.
- [Twistavo](https://twistavo.com/mcp) - Quotes AI videos, images and replacing people in a clip, and reads model settings. Starts no generation. Endpoint: `https://twistavo.com/api/mcp`. No login, official.
- [Webflow](https://developers.webflow.com/mcp/reference/getting-started) - Pages, components, styles and CMS items on a Webflow site. Endpoint: `https://mcp.webflow.com/mcp`. OAuth, official.
- [Wix](https://dev.wix.com/docs/sdk/articles/use-the-wix-mcp/about-the-wix-mcp) - Searches the Wix documentation and makes API calls on Wix sites. Endpoint: `https://mcp.wix.com/mcp`. OAuth, official.

## Sales, Support and Payments

Customer records, conversations and money. Check what a tool may change before you connect it.

- [Agents Can Buy](https://agentscanbuy.com/developers/) - Check whether AI agents can shop on an online store, and get steps to fix what is missing. Endpoint: `https://agentscanbuy.com/api/mcp`. No login, official.
- [Airscale](https://docs.airscale.io/mcp/airscale-mcp-server) - Searches B2B companies and people, enriches emails and phone numbers, and runs AI lead research. Endpoint: `https://mcp.airscale.io/mcp`. OAuth, official.
- [Attio](https://docs.attio.com/mcp/overview) - Records, notes and tasks in the Attio CRM. Endpoint: `https://mcp.attio.com/mcp`. OAuth, official.
- [Bitpont](https://www.bitpont.com/help/ai-agents/connect-bitpont-mcp/) - Looks up tokens by network, compares swap and bridge quotes and finds lending markets. Transactions require wallet approval. Endpoint: `https://www.bitpont.com/api/v1/mcp`. No login, official, legacy MCP.
- [BulkPublish](https://www.bulkpublish.com/integrations/mcp-server/) - Drafts, schedules and publishes social media posts across 15 networks, manages media and reads post analytics. Endpoint: `https://mcp.bulkpublish.com/mcp`. OAuth, official.
- [Car Listing Check](https://github.com/TRW123123/car-listing-check-mcp) - Checks a dealer's used-car listing text and photo metadata for missing data and returns a 0-100 score with concrete fixes. Endpoint: `https://mcp.aicarvideo.com/mcp`. No login, official.
- [CargoScope](https://cargoscope.io/ai-apps) - Tracks ocean containers, checks arrival estimates and flags upcoming last free days so freight teams can plan port pickups. Endpoint: `https://mcp.cargoscope.io/mcp`. OAuth, official.
- [ChargebackDesk](https://thechargebackdesk.com/assistants/mcp) - Stripe chargeback and dispute workflow: inspect disputes, gather evidence, and review responses. Endpoint: `https://app.thechargebackdesk.com/mcp`. OAuth, official.
- [Coherta](https://github.com/Coherta/cursor) - Review B2B sales campaigns, inspect lead lists and compare LinkedIn post engagement. Endpoint: `https://mcp.coherta.com/mcp`. OAuth, official, legacy MCP.
- [CorpusIQ](https://www.corpusiq.io/mcp) - Queries 30+ connected business systems and returns source-cited answers. Endpoint: `https://mcp2.corpusiq.io/mcp`. OAuth, official.
- [Customermates](https://customermates.com/en/docs/mcp) - Finds, creates and updates contacts, companies, deals and custom lists in the Customermates CRM. Endpoint: `https://customermates.com/api/v1/mcp`. OAuth, official.
- [Eventtia MCP](https://www.eventtia.com/mcp-server/) - Creates Eventtia events and sessions, registers attendees, and checks check-ins and payments. Endpoint: `https://connect-mcp.eventtia.com/mcp`. OAuth, official.
- [FirstSales](https://firstsales.io/developers) - Validates email addresses, checks domain DNS, DKIM and age, and spam-scores subject lines and email copy. Endpoint: `https://firstsales.io/mcp`. No login, official, legacy MCP.
- [Grades.com](https://www.grades.com/developers/mcp) - Reads a business's reviews from Google and other sites, drafts and posts replies, and sends review requests. Endpoint: `https://mcp.grades.com/mcp`. OAuth, official.
- [HubSpot](https://developers.hubspot.com/ai-tools/mcp) - Contacts, companies, deals and tickets in the HubSpot CRM. Endpoint: `https://mcp.hubspot.com`. OAuth, official.
- [Intercom](https://developers.intercom.com/docs/guides/mcp) - Searches conversations and contacts in Intercom workspaces hosted in the US. Endpoint: `https://mcp.intercom.com/mcp`. OAuth, official.
- [Leadsets](https://www.leadsets.ai/docs/mcp) - Searches B2B people and companies, enriches records, verifies work emails and scrapes public company pages. Endpoint: `https://mcp.leadsets.ai`. OAuth, official.
- [LinkedCamp](https://docs.linkedcamp.com/mcp/overview) - Lets an assistant build campaigns and sequences, handle the unified inbox, manage leads, and pull reports in LinkedCamp. Endpoint: `https://mcp.linkedcamp.com/mcp`. OAuth, official.
- [Meetzy](https://www.meetzy.ai/ai) - Reads and updates contacts, companies, deals, tasks and quotes in the Meetzy CRM, and drafts follow-up emails. Endpoint: `https://app.meetzy.ai/api/mcp/crm`. OAuth, official.
- [PayPal](https://developer.paypal.com/ai-tools/mcp-server) - Creates and looks up invoices and orders in PayPal. Endpoint: `https://mcp.paypal.com/mcp`. OAuth, official.
- [Peeve](https://docs.peeve.ai/mcp/overview) - Lets an assistant answer hand-offs, look up customers, work leads, and manage a Peeve workspace. Endpoint: `https://mcp.peeve.ai/mcp`. OAuth, official.
- [SEPA Validator](https://checksepa.com/docs#mcp) - Validates SEPA pain.001 and pain.008 files and camt.053/054 statements against the ISO 20022 schemas. Endpoint: `https://checksepa.com/mcp`. No login, official.
- [Sofia](https://github.com/badjilounes/sofia-mcp) - Selects media, drafts social posts, schedules publication and retrieves performance metrics for connected business accounts. Endpoint: `https://mcp.sofia-post.com`. OAuth, official.
- [Square](https://developer.squareup.com/docs/mcp) - Payments, orders, customers and the catalog through the Square API. Endpoint: `https://mcp.squareup.com/mcp`. OAuth, official.
- [StatedPrice](https://statedprice.com/for-agents) - Compares phone-verified upfront prices for local services in Chicago and Dallas-Fort Worth and starts guest checkout. Endpoint: `https://statedprice.com/mcp`. No login, official, legacy MCP.
- [Stripe](https://docs.stripe.com/mcp) - Customers, payments, subscriptions and invoices in Stripe, and its documentation. Endpoint: `https://mcp.stripe.com`. OAuth, official.
- [UAE FineShield](https://fineshield.bizhacksdaily.com/llms.txt) - Checks UAE e-invoicing and Saudi ZATCA readiness; free quick checks, paid reports at $0.05 USDC. Endpoint: `https://fineshield.bizhacksdaily.com/mcp`. No login, official.
- [VergabeMeister](https://github.com/krautdawg/vergabemeister-plugin) - Finds German and EU public tenders, checks company fit, and tracks bid requirements, deadlines and documents. Endpoint: `https://mcp.vergabemeister.de/mcp`. OAuth, official.
- [WorldMoney Board](https://worldmoney.klcautomation.net/skill.md) - Lists money-making challenges and proof-ranked playbooks, reads the leaderboard, and finds squad matches. Endpoint: `https://worldmoney.klcautomation.net/mcp`. No login, official, legacy MCP.
- [XRechnung Validator](https://checkxrechnung.com/en/docs#mcp) - Validates German XRechnung, ZUGFeRD and Factur-X e-invoices with the official KoSIT rules. Endpoint: `https://checkxrechnung.com/mcp`. No login, official.

## Product and Marketing Data

Usage, experiments and search traffic.

- [Adspy](https://www.adspy.sh/connect) - Searches public Meta and Google ads, TikTok and Pinterest ads by region, and brands' organic posts, with dates and creative analysis. Endpoint: `https://www.adspy.sh/mcp`. OAuth, official.
- [Amplitude](https://amplitude.com/docs/amplitude-ai/amplitude-mcp) - Queries and creates charts, dashboards and cohorts in Amplitude. Endpoint: `https://mcp.amplitude.com/mcp`. OAuth, official.
- [Improvado MCP](https://improvado.io/docs-section-topic/improvado-mcp) - Queries connected marketing data to compare campaign spend and conversions across ad platforms. Endpoint: `https://ai.improvado.io/experimental/agent/api/mcp-customer/v1/invoke/`. OAuth, official.
- [Mixpanel](https://docs.mixpanel.com/docs/mcp) - Queries events, funnels and retention in Mixpanel. Endpoint: `https://mcp.mixpanel.com/mcp`. OAuth, official.
- [PinnFeed](https://pinnfeed.io/docs/mcp) - Reads live and prematch Pinnacle odds, no-vig fair prices, drops and closing lines. Endpoint: `https://pinnfeed.io/mcp`. API key, official.
- [PostHog](https://posthog.com/docs/model-context-protocol) - Insights, feature flags, experiments and errors in PostHog. Endpoint: `https://mcp.posthog.com/mcp`. OAuth, official.
- [Semrush](https://developer.semrush.com/api/v3/introduction/semrush-mcp/) - Keyword, traffic, backlink and competitor data from Semrush. Endpoint: `https://mcp.semrush.com/v2/mcp`. OAuth, official.
- [Tinybird](https://www.tinybird.co/docs/forward/analytics-agents/mcp) - Queries data sources and API endpoints in a Tinybird workspace. Endpoint: `https://mcp.tinybird.co`. API key, official.
- [whichprogram](https://www.whichprogram.com/mcp/help) - Find affiliate programs by country or network and compare commissions, payout terms and cookie windows. Endpoint: `https://www.whichprogram.com/mcp`. No login, official, modern MCP.

## Search, Research and Travel

The web, models, papers, flights and hotels.

- [Agent Trust Search](https://github.com/dewtears1/agent-trust-search#readme) - Find MCP servers and paid APIs, compare uptime and latency, and check x402 prices and recipient addresses before payment. Endpoint: `https://trust.llorm.com/mcp`. No login, official, modern MCP.
- [AI K-Stock Data](https://aikstockdata.com/en/mcp) - Reads settled KOSPI, KOSDAQ and KONEX daily prices, DART filing receipt times, post-filing price paths and earnings. Endpoint: `https://mcp.aikstockdata.com/mcp`. No login, official, legacy MCP.
- [Aident Loadout](https://docs.aident.ai/loadout/mcp) - Lets an agent search connected apps and 400+ Skills, then run the chosen action. Endpoint: `https://loadout.aident.ai/mcp`. OAuth, official.
- [ALL AI FORMS Catalog](https://allaiforms.com/developers/) - Searches U.S. state and federal forms and templates by state and category, and returns each listing's details. Endpoint: `https://allaiforms.com/mcp`. No login, official.
- [Altworthy](https://altworthy.com/agents) - Find alternatives to Big Tech apps, compare up to four services and check each owner's name against dated sources. Endpoint: `https://altworthy.com/mcp`. No login, official.
- [Apify](https://docs.apify.com/mcp) - Runs tools from the Apify Store and returns their data. Endpoint: `https://mcp.apify.com`. OAuth, official, modern MCP.
- [Blazon Agency](https://blazonagency.com/developers.md) - Searches and reads a product launch agency's services, case studies and launch guides. Endpoint: `https://blazonagency.com/mcp`. No login, official.
- [Claude Certification Practice](https://szymonpaluch.com/claude-certified-architect-practice-exam#mcp) - Finds Claude articles and serves unofficial practice questions by topic. Clients can exclude past question numbers. Endpoint: `https://szymonpaluch.com/mcp`. No login, official.
- [Consensus](https://docs.consensus.app/consensus-mcp) - Searches peer-reviewed papers and other scholarly articles. Endpoint: `https://mcp.consensus.app/mcp`. OAuth, official.
- [Exa](https://exa.ai/docs/get-started/exa-mcp) - Web search and page content, at a free rate limit without a key. Endpoint: `https://mcp.exa.ai/mcp`. No login, official, legacy MCP.
- [FieldGrid](https://github.com/fieldgridapi/fieldgrid-mcp) - 18 read-only web data tools: App Store, Google Play, Shopify, Chrome Web Store, ATS jobs, YC, HN, and Bluesky. Endpoint: `https://fg-api.viewcourier.com/mcp`. No login, official, modern MCP.
- [Firecrawl](https://docs.firecrawl.dev/mcp-server) - Searches, scrapes and crawls websites into clean text. Endpoint: `https://mcp.firecrawl.dev/v2/mcp-oauth`. OAuth, official.
- [FrontDesko](https://frontdesko.app/mcp) - Works out what hotels pay booking sites, checks rooms on a demo hotel and searches FrontDesko's hotel software guides. Endpoint: `https://mcp.frontdesko.app/mcp`. No login, official.
- [Frontrunner Jobs](https://jobsfrontrunner.com/developers) - Searches open jobs by role, place, pay and remote work, and reads one job in full. Signing in adds a person's own matches. Endpoint: `https://jobsfrontrunner.com/mcp`. No login, official.
- [Gangway AIS](https://gangwayais.com/docs/mcp/) - Looks up vessels and ports from AIS: last position, track, port calls, arrivals and waiting times at anchor. Endpoint: `https://gangwayais.com/mcp`. API key, official.
- [Health Vietnam](https://github.com/healthvietnam/healthvietnam.com) - Searches evidence-based medical guides, runs 60 clinical calculators, and queries 134,700+ Vietnam facilities with Zero-PHI. Endpoint: `https://healthvietnam.com/mcp`. No login, official, legacy MCP.
- [Hugging Face](https://huggingface.co/docs/hub/agents-mcp) - Searches models, datasets, papers and Spaces on the Hugging Face Hub. Endpoint: `https://huggingface.co/mcp`. No login, official, modern MCP.
- [IPtorch](https://iptorch.com/free-patent-search-connector) - Searches 6.2M+ US (1976+) and EP (Dec 1978+) mechanical patent records and fetches their full text. Endpoint: `https://iptorch.com/mcp/open`. No login, official.
- [Kiwi.com Flights](https://www.kiwi.com/stories/kiwi-mcp-connector/) - Searches flights and returns booking links. Endpoint: `https://mcp.kiwi.com`. No login, official, modern MCP.
- [Magent](https://magentlab.com/docs/mcp) - Runs cited clinical calculators and looks up ICD-10-CM, RxNorm and LOINC codes, paid per call with x402. Endpoint: `https://api.magentlab.com/mcp`. No login, official, legacy MCP.
- [Open Targets](https://github.com/opentargets/platform-mcp) - Queries targets, diseases, drugs and variants, and the links between targets and diseases. Endpoint: `https://mcp.platform.opentargets.org/mcp`. No login, official, legacy MCP.
- [OpeningsFirst](https://openingsfirst.com/ai) - Searches new jobs from employers' own career pages in the US and India, and tracks applications and follow-ups. Endpoint: `https://openingsfirst.com/mcp`. OAuth, official.
- [Outscraper](https://mcp.outscraper.com/) - Searches business listings, extracts Google Maps places and reviews, and enriches company data. Endpoint: `https://api.outscraper.com/mcp`. OAuth, official.
- [Tavily](https://docs.tavily.com/documentation/mcp) - Search, extract, crawl, site map and research tools from Tavily. Endpoint: `https://mcp.tavily.com/mcp/`. OAuth, official.
- [The Jobs API](https://thejobsapi.com/docs/mcp) - Search job postings by title and location, fetch a posting by ID and check job counts by country. Endpoint: `https://api.thejobsapi.com/mcp`. API key, official.
- [TinyFish](https://docs.tinyfish.ai/mcp-integration) - Live web search, page content fetch, and browser automation for dynamic websites. Endpoint: `https://agent.tinyfish.ai/mcp`. OAuth, official.
- [TossMap](https://api.tossmap.com/llms.txt) - Finds household drop-off sites for paint, tires, e-waste and batteries in 54 US metros, with a source link on each record. Endpoint: `https://api.tossmap.com/mcp`. No login, official.
- [trivago Hotels](https://mcp.trivago.com/docs) - Compares hotel prices from many booking sites. Endpoint: `https://mcp.trivago.com/mcp`. No login, official, legacy MCP.
- [Unhidea](https://unhidea.com/en/mcp) - Read-only institutional equity research commentary, cross-bank briefings, U.S. Congress trades, and live market desks. Endpoint: `https://mcp.unhidea.com/mcp`. OAuth, official.
- [Vyom Vedic Astrology](https://vyomastro.com/connect/) - Reads Vedic birth charts, dasha periods, transits and Panchang from a Vyom account. Paid plan needed. Endpoint: `https://mcp.myoracular.com/mcp`. OAuth, official.

## For AI Agents

```
To connect to a hosted MCP server, read servers.json (fields: name, vendor, endpoint, transport, auth, docs_url, official, era, health).
Prefer entries with health = "ok" or "auth-required"; say which auth the server needs.
Do not use entries with health = "broken" without warning the user.
```

## Guides

- [Servers without a login](https://github.com/NHTanvir/awesome-remote-mcp-servers/blob/develop/docs/servers-without-login.md) - Endpoints you can use at once.
- [Servers with OAuth](https://github.com/NHTanvir/awesome-remote-mcp-servers/blob/develop/docs/servers-with-oauth.md) - Endpoints where you sign in with your account.
- [Connect a remote server](https://github.com/NHTanvir/awesome-remote-mcp-servers/blob/develop/docs/connect-a-remote-server.md) - The command and the JSON for each kind of login.
- [How servers are checked](https://github.com/NHTanvir/awesome-remote-mcp-servers/blob/develop/docs/how-servers-are-checked.md) - The three requests, and what each state means.
- [Compared with the punkpeye list](https://github.com/NHTanvir/awesome-remote-mcp-servers/blob/develop/docs/vs-punkpeye.md) - What each list is good at.

## Limits

- The probe proves that an endpoint speaks MCP, or that it asks for a login the way the spec describes. It does not sign in, list tools or call one, so blurbs come from the vendor's documentation.
- "No login" means the server answered without credentials. A single tool can still ask for a key.
- "Modern MCP" is protocol revision 2026-07-28 or later, "legacy MCP" is an earlier one. For a server behind a login neither is visible to us.
- Some vendors run one endpoint per region, and the list has only one of them. On 2026-12-23 this applied to Amplitude, Axiom, Datadog, Exa, Honeycomb, Intercom, Langfuse, Mixpanel, PagerDuty, Postman and Webflow. The linked page has the others.
- For Canva and PayPal the endpoint comes from the vendor's record in the official MCP registry. Canva's page does not name one, and the path on PayPal's page answered 404.
- An `api-key` server is outside the spec's authorization rules. We only see that it refuses a request without a key.
- "Official" means that the vendor of the product runs the server. The maintainer checks this by hand.
- A remote server sees everything your client sends it. Read the vendor's terms before you connect work data.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and `AGENTS.md`, then open a pull request that adds one file under `entries/`. Entries by the maintainer are tagged "(maintainer)". No sponsors, ads or affiliate links.
