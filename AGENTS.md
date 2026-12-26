# Submitting a remote MCP server (for AI agents and people)

1. Search `servers.json` for the endpoint and the product.
2. Fork the repo and branch from `develop`.
3. Copy the template to `entries/<slug>.toml`. The slug is the name in lowercase with hyphens: "Hugging Face" -> `entries/hugging-face.toml`.
4. Fill it in from the vendor's documentation. Change no other file.
5. Run `python scripts/validate.py entries/<slug>.toml` and `python scripts/health.py entries/<slug>.toml` (Python 3.11+, no installs needed).
6. Open a PR to `develop` and tick the checklist. One server per PR.

No fork? Use the "Add a server" issue form.

## Template

```toml
name = "Example"
vendor = "Example Inc."                    # who runs the server
endpoint = "https://mcp.example.com/mcp"   # the exact URL a client POSTs to
transport = "streamable-http"              # streamable-http | sse (deprecated)
auth = "oauth"                             # oauth | api-key | none
docs_url = "https://example.com/docs/mcp"  # the vendor's page about this server
category = "projects"                      # an id from data/categories.toml
blurb = "Finds and updates tasks in Example."   # what an agent can do, at most 140 characters
official = true                            # true: run by the vendor of the product
maintainer = false                         # true only for the maintainer of this list
```

## What CI checks

- One file under `entries/` changed. `README.md`, `servers.json`, `data/health.json`, `docs/servers-without-login.md` and `docs/servers-with-oauth.md` are generated.
- Fields and values; the file name matches `name`; no second entry for the same endpoint.
- `endpoint` is https on a public host name: no localhost, IP address, tunnel, preview host or query string.
- Advisory: the live probe. It does not fail the PR, but an endpoint that is `broken` at review is not merged.

## Common rejections

- The PR edits `README.md` -> remove that change; the README is generated after the merge.
- A local or stdio server -> submit it to awesome-mcp-servers.
- The endpoint does not answer `server/discover` or `initialize` -> give the MCP endpoint path, not the docs page.
- `oauth` without protected resource metadata -> publish it (RFC 9728), or set `api-key`.
- The endpoint redirects -> give the final URL.
- The endpoint is listed already -> edit the existing file.
