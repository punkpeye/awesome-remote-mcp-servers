# How are servers checked for this list?

`scripts/health.py` probes every endpoint once a week with at most three requests. It sends no credentials, lists no tools and calls none. The same probe runs on a pull request as advice; it does not fail the PR.

## Streamable HTTP

1. `POST server/discover` with protocol version `2026-07-28`, the headers `MCP-Protocol-Version` and `Mcp-Method`, and the same version in `_meta`. A result with `supportedVersions`, or one of the errors `-32020`, `-32021` and `-32022`, means a **modern** server.
2. For any other answer, except a 401, 429, redirect or timeout: `POST initialize` with version `2025-11-25`. A result with `protocolVersion` means a **legacy** server.
3. A 401 means that the server wants a login. For `auth = "oauth"` the server must then say where: a `WWW-Authenticate` header with `resource_metadata`, or a document with `authorization_servers` at `/.well-known/oauth-protected-resource/<path>` or `/.well-known/oauth-protected-resource`.

For `transport = "sse"`, the older HTTP+SSE transport, one `GET` must open an event stream that starts with an `endpoint` event.

## States

| State | Meaning |
| --- | --- |
| `ok` | The server answered as an MCP server. No login was needed for that answer |
| `auth-required` | The server asks for a login, as the entry says |
| `broken` | A definite fault: not an MCP answer, no such host, a redirect, a login although `auth = "none"`, or OAuth without metadata |
| `unknown` | No verdict: a timeout, 403, 429 or 5xx, or OAuth metadata that three requests could not settle |

Two `broken` weeks in a row put an entry on the removal list in the "Endpoint health" issue. A maintainer removes it by hand. `unknown` never counts.

## Sources

MCP specification, revision 2026-07-28, read on 2026-12-23: [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http), [discovery](https://modelcontextprotocol.io/specification/2026-07-28/server/discover), [versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning) and [authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery).
