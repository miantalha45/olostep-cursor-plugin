# Olostep Plugin for Cursor

**Live web search, scraping and crawling API for AI. Get structured, LLM-ready data from any site. Scale to 1M requests with 10 parallel batches at low cost.**

[Olostep](https://www.olostep.com) is web data infrastructure for AI agents and enterprise AI workflows. Its APIs provide live web search, scraping and crawling to extract, clean and structure data from the web. This plugin brings Olostep's web scraping, crawling, search, and AI-powered answers directly into Cursor.

## Why Olostep

- Web data infrastructure for developers and enterprises
- Scales to hundreds of millions to billions of requests per customer per month
- The most performant, reliable and cost-effective API on the market
- Used by the fastest-growing AI companies

From extracting data from a handful of URLs to crawling hundreds of millions of pages, Olostep gives developers and AI companies reliable, scalable and highly cost-effective access to clean, structured web data.

## Features

- **Scrape** — Extract content from any webpage as markdown, HTML, JSON, or text
- **Search** — Search the web and get structured results
- **Crawl** — Autonomously discover and scrape entire websites
- **Map** — Discover all URLs on a site for analysis and planning
- **Batch** — Scrape up to 100k URLs in parallel
- **AI Answers** — Get AI-powered answers with citations from live web data
- **Docs-to-code** — Turn current API and library documentation into implementation-ready code

All with automatic JavaScript rendering, anti-bot handling, and proxy rotation built in.

## Installation

### From the Cursor Marketplace

1. In Cursor, open **Customize** in the sidebar and search for **Olostep**, or open the Olostep page on the [Cursor Marketplace](https://cursor.com/marketplace) and select **Add to Cursor**.
2. Select **Install** and choose a project or user scope.
3. Sign in to Olostep as described in [Setup and authentication](#setup-and-authentication).

### From source

1. Clone this repository into `~/.cursor/plugins/local/olostep`. Copy the files rather than symlinking; Cursor skips symlinked plugin folders.
2. Restart Cursor, or run **Developer: Reload Window**.
3. Open **Customize** and confirm the Olostep skills, commands, and MCP server are listed.

## Setup and authentication

The plugin connects to Olostep's hosted MCP server (`https://use.olostep.com/mcp`) and signs in with your Olostep account. No API key or Node.js is needed.

1. In Cursor, open **Settings → MCP** (or **Customize**) and find the **olostep** server.
2. Click **Needs login** and sign in with your Olostep account (or create a free one, with 500 credits) in the browser window that opens.
3. Return to Cursor. The olostep server shows as connected with its tools. Ask "How many Olostep credits do I have left?" to check it works.

Your sign-in stays in Cursor's OAuth session; nothing is stored in this repository. Never paste an API key into an agent chat.

### Manual MCP setup with an API key

If sign-in isn't available in your environment, run Olostep's API-key MCP server locally instead. Get a key at [olostep.com/dashboard/api-keys](https://www.olostep.com/dashboard/api-keys), set `OLOSTEP_API_KEY` in the environment that launches Cursor, then add this private configuration to either `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (global):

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

Restart Cursor and confirm that the Olostep MCP server is enabled. This server has fewer tools, with different names, and no account tools; see the [MCP server docs](https://docs.olostep.com/integrations/mcp-server).

### Troubleshooting

- **"Sign in to use…" or "needs authentication"**: click **Needs login** next to olostep in Cursor's MCP settings and finish the sign-in.
- **401 when using an API key with `use.olostep.com`**: that server accepts sign-in only. Use the manual API-key setup above.
- **Sign-in window doesn't open**: reload Cursor (**Developer: Reload Window**) and try again.

## Available Skills

| Skill | Description |
|-------|-------------|
| `olostep-setup` | Connect Cursor to Olostep (sign in with your Olostep account) |
| `olostep-account` | Check credits, usage, API keys, plan and team |
| `olostep-scrape` | Extract content from a single webpage |
| `olostep-search` | Search the web for information |
| `olostep-crawl` | Crawl an entire website from a start URL |
| `olostep-map` | Discover all URLs on a website |
| `olostep-batch` | Batch scrape a list of URLs (up to 100k per batch through the API) |
| `olostep-answers` | Get AI-powered answers with citations |
| `olostep-docs-to-code` | Build code from current API or library documentation |
| `olostep-debug-error` | Research current errors and known fixes |
| `olostep-research` | Perform cited, multi-source technical research |
| `olostep-extract-schema` | Extract structured data matching a schema or type |
| `olostep-migrate-code` | Update code from a migration guide or changelog |
| `olostep-integrate` | Add the Olostep SDK to your codebase |

## Slash Commands

| Command | Description |
|---------|-------------|
| `/olostep-setup` | Connect Olostep by signing in, no credentials in chat |
| `/olostep-scrape` | Scrape a webpage and return useful content |
| `/olostep-search` | Search the live web for current information |
| `/olostep-docs-to-code` | Use current documentation to write implementation-ready code |

## MCP Tools

The main tools available in Cursor chat:

| Tool | Description |
|------|-------------|
| `scrape_create` | Scrape one page as markdown, HTML, text or JSON |
| `search_create` | Search the web, optionally with each result's content |
| `answer_create` | Answer a question from the live web, with sources |
| `extraction_run` | Extract named fields from a page as JSON |
| `map_create` | List the URLs on a site |
| `crawl_create`, `crawl_get`, `crawl_pages` | Crawl a site and read its pages |
| `batch_create`, `batch_get`, `batch_items` | Scrape a list of URLs in one background job |
| `content_retrieve` | Read a scraped, crawled or batched page again, for free |
| `credits_balance`, `credits_history` | Credit balance and daily usage |
| `api_keys_list`, `api_keys_create` | Your API keys (values stay in the dashboard) |

The server also has tools for monitors, research agents, billing and team.

## Usage Examples

**Scrape a webpage:**
> "Scrape https://example.com and give me the main content"

**Search the web:**
> "Search for the latest Next.js caching docs and summarize them"

**Crawl a site:**
> "Crawl https://docs.example.com up to 50 pages and summarize the content"

**Map a site:**
> "Map https://example.com and find all blog URLs"

**Batch scrape:**
> "Scrape all these 20 product URLs and extract the price and title from each"

**AI Answers:**
> "What does the Vercel Pro plan cost per month? Return JSON with plan and price fields."

**Account:**
> "How many Olostep credits do I have left?"

**Docs-to-code:**
> "Read the current Stripe Payment Intents documentation and write a typed TypeScript helper that creates a payment intent."

## About Olostep

[Olostep](https://www.olostep.com) is web data infrastructure for AI. It provides live web search, scraping and crawling API to extract and structure data, used in production by AI companies to give their agents fresh, LLM-ready web data at scale.

## Links

- [Olostep Website](https://www.olostep.com)
- [API Documentation](https://docs.olostep.com)
- [Create an account](https://www.olostep.com/auth)
- [MCP server docs](https://docs.olostep.com/integrations/mcp-server)
- [Cursor MCP documentation](https://cursor.com/docs/mcp)

## License

MIT License — see [LICENSE](LICENSE) for details.
