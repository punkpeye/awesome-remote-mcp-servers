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
