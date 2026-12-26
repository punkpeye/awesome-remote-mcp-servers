# Contributing

The steps and the template are in [AGENTS.md](AGENTS.md). This page is the selection policy.

## Selection criteria

- It is a hosted MCP server that other people can connect to over HTTP.
- The vendor names the endpoint in its documentation, or in its record in the [official MCP registry](https://registry.modelcontextprotocol.io).
- The probe finds it `ok` or `auth-required`, and `auth` in the entry is right.
- One entry per product. A vendor with several products may have several entries.
- The blurb says what an agent can do with it, in your own words.

Not accepted: local stdio servers, packages and Docker images; endpoints on tunnels, IP addresses or free preview hosts; marketing blurbs; a second entry for one product. We ask for no star, badge or backlink, and take no sponsors or ads.

## Review

- A correct one-file PR passes `pr.yml`. The review target is 48 hours.
- The maintainer compares the endpoint and the login with the vendor's page or registry record.
- PRs are merged with a merge commit, never squashed. A red PR is closed after 7 days without a fix.
- After the merge, `render.yml` rebuilds the generated files.
- A weekly job probes every endpoint and updates one "Endpoint health" issue. The rules are in [docs/how-servers-are-checked.md](docs/how-servers-are-checked.md).

## Maintainer setup (once)

```sh
gh api -X PUT repos/NHTanvir/awesome-remote-mcp-servers/actions/permissions/fork-pr-contributor-approval \
  -f approval_policy=first_time_contributors_new_to_github
gh repo edit NHTanvir/awesome-remote-mcp-servers --add-topic awesome,awesome-list,mcp,mcp-servers,mcp-server,remote-mcp,remote-mcp-servers,remote-mcp-server \
  --add-topic model-context-protocol,awesome-mcp,awesome-mcp-servers,hosted-mcp,streamable-http,oauth,ai-agents,mcp-directory \
  --description "awesome-remote-mcp-servers is a curated list of hosted remote MCP servers: endpoint, transport and auth per entry, each probed weekly against the MCP spec"
```

The first command lets `pr.yml` run on most first-time contributors' PRs without a click. The second is needed because awesome-lint fails without a description and the topics `awesome` and `awesome-list`. Merge only when `pr.yml` is green. Do not make it a required check, because `render.yml` pushes the generated files straight to `develop`.

## Development

```sh
uv sync
uv run ruff check . && uv run mypy && uv run pytest
uv run python scripts/validate.py
uv run python scripts/health.py
uv run python scripts/render.py
```
