# How do I connect a remote MCP server?

You need the endpoint from the list. Paste it exactly, with its path: many endpoints end in `/mcp`, some do not. Some vendors run one endpoint per region; the linked docs page lists them.

## Claude Code

| Login | Command |
| --- | --- |
| None | `claude mcp add --transport http deepwiki https://mcp.deepwiki.com/mcp` |
| OAuth | `claude mcp add --transport http linear https://mcp.linear.app/mcp`, then run `/mcp` and sign in |
| API key | Add `--header "Authorization: Bearer YOUR_KEY"`; the vendor's docs give the exact header or URL parameter |

## Clients with a JSON file

```json
{
  "mcpServers": {
    "linear": {
      "type": "http",
      "url": "https://mcp.linear.app/mcp"
    }
  }
}
```

Claude Code reads this from `.mcp.json`. Without `type` it treats the entry as a local server. VS Code uses the key `servers` instead of `mcpServers`, in `.vscode/mcp.json`. For other clients, look up the key names in their documentation.

## Before you connect

- Prefer the vendor's own server. The list marks it "official".
- Give the sign-in page only the permissions the task needs. Some vendors have a read-only endpoint, for example Linear and Buildkite (`/mcp/readonly`).
- Keep API keys in environment settings, not in a file you commit.
- Text that a server returns can contain instructions. Do not let a client act on it without your approval.
