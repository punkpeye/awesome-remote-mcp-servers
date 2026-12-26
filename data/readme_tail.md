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
