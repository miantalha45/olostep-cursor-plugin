---
name: olostep-setup
description: Connect Cursor to Olostep. Use when the user is setting up Olostep for the first time, the olostep MCP server is not connected, or tool calls fail with an authentication error. Never request an API key in chat.
---

# Olostep Setup

Get the Olostep MCP server connected in Cursor so all Olostep skills work.

## Steps

1. **Sign in**: The plugin uses Olostep's hosted MCP server (`https://use.olostep.com/mcp`), which signs in with the user's Olostep account. There is no API key to copy. In Cursor, open **Settings → MCP** (or **Customize**), find the **olostep** server and click **Needs login** (or its connect option). A browser window opens where the user signs in to Olostep, or creates a free account with 500 credits, and approves the connection.

2. **Confirm the connection**: Back in Cursor, the olostep server shows as connected with its tools listed.

3. **Verify it works**: Call `credits_balance` and tell the user their balance. Then suggest a first task:
   - `/olostep-scrape` a URL to confirm scraping works
   - `/olostep-search` a question to confirm search works

## API-key fallback

If sign-in isn't possible (for example, the browser window is blocked), the user can run Olostep's API-key MCP server locally instead. Never ask them to paste the key into chat. They create a key at https://www.olostep.com/dashboard/api-keys, set `OLOSTEP_API_KEY` in the environment that launches Cursor, then add this to their private `.cursor/mcp.json` or `~/.cursor/mcp.json` and reload Cursor:

```json
{
  "mcpServers": {
    "olostep": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "olostep-mcp"],
      "env": {
        "OLOSTEP_API_KEY": "${env:OLOSTEP_API_KEY}"
      }
    }
  }
}
```

That server has fewer tools, with different names (for example `scrape_website`, `search_web` and `answers`), and no account tools. The Olostep skills are written for the sign-in server, so use the closest matching tool. See https://docs.olostep.com/integrations/mcp-server for its tool list.

## Troubleshooting

- **The server says to sign in, or tools return "Sign in to use…"**: Click **Needs login** next to olostep in Cursor's MCP settings and finish the sign-in in the browser.
- **401 with an API key on `use.olostep.com`**: that server accepts sign-in only. Use the API-key fallback above for keys.
- **Wrong account**: Log out of the olostep server in Cursor's MCP settings, then sign in again with the right account.
- **Sign-in window doesn't open**: Reload Cursor (**Developer: Reload Window**) and try again.
- **Tools not appearing**: Confirm the olostep server is listed and enabled in Cursor's MCP settings.
- **"npx not found"** (API-key fallback only): Node.js is not installed. Install it from https://nodejs.org.

## What you get

Once connected, use the matching Olostep skills or slash commands. Start with `/olostep-scrape`, `/olostep-search`, or `/olostep-docs-to-code`. The `olostep-account` skill answers questions about credits, usage and API keys.

## Links
- Create an account: https://www.olostep.com/auth
- Documentation: https://docs.olostep.com
- MCP server docs: https://docs.olostep.com/integrations/mcp-server
