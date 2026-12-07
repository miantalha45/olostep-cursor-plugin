---
name: olostep-search
description: Search the web using Olostep for live, up-to-date information. Three tools for different needs — search_create (live web results, optionally with each page's content), answer_create (a researched answer with sources), and map_create (find pages within one site). Use when the user needs current data, comparisons, or facts the AI's training data may not have.
---

# Olostep Search

Search the live web and get results, answers, or specific pages within a site. Three tools for different needs.

## Why this matters

AI training data goes stale. When a user asks "which library is best" or "what does X cost", they need **today's answer**, not last year's. Olostep searches the live web, can read the result pages in the same call, and can return a researched answer with sources.

## When to use

- User asks "what is the best X for Y": needs live rankings, not stale training data
- User wants to compare tools, libraries, or services with current pricing
- User needs a fact that may have changed since the AI's cutoff (versions, status, pricing, team)
- User wants to find specific pages within a documentation site or company site
- User asks a question that starts with "is X still...", "what's the latest...", "has Y changed..."

## Which tool to use

| Need | Tool | Why |
|------|------|-----|
| Pages on a topic (links, titles, descriptions) | `search_create` | Live web results; set `options.scrape_options` to get each page's content too |
| A direct answer, fact-check, or comparison | `answer_create` | Researches the web and returns an answer with sources, optionally as JSON |
| Pages within one specific site | `map_create` | The site's URLs ranked by your `search_query` |

## Workflow

**For finding pages on a topic:**
1. Call `search_create` with the `query`.
2. To limit the sources, set `options.include_domains` or `options.exclude_domains` (bare hosts like `nextjs.org`).
3. To read the results in the same call, set `options.scrape_options: {"formats": ["markdown"]}`. Each scraped page costs extra credits.
4. Present titles and URLs; offer to scrape any result in full (see the `olostep-scrape` skill).

**For a researched answer:**
1. Call `answer_create` with the user's question as `task`.
2. If the result goes into code, a table, or a comparison, pass a `json_schema` (see the `olostep-answers` skill).
3. Present the answer with its sources.

**For finding pages within a specific site:**
1. Call `map_create` with the site `url` and a `search_query`.
2. The URLs come back ranked by relevance (`limit`, default 100).
3. Offer to scrape the most relevant result for full content.

## Real developer workflows

**"Find the best library for this"**
> "What's the best React drag-and-drop library in 2026?"
→ `answer_create` with `json_schema: {"libraries": [], "recommended": "", "reason": ""}` → a live, cited recommendation.

**"What's the current price?"**
> "What do Vercel, Netlify, and Render charge for a Pro plan?"
→ `answer_create` with `json_schema: {"vercel_pro": "", "netlify_pro": "", "render_pro": ""}` → live pricing with sources.

**"Is this still maintained?"**
> "Is moment.js still maintained? What should I use instead?"
→ `answer_create` returns current status and recommended alternatives with sources.

**"Find the right docs page"**
> "Search the Supabase docs for row-level security examples"
→ `map_create` on `https://supabase.com/docs` with `search_query: "row level security"` → ranked URLs → scrape the top one.

**"Get the top results for a topic"**
> "Search for 'best headless CMS 2026' and give me the top 10 results"
→ `search_create` with `options.limit: 10` → titles, URLs and descriptions.

**"Read what the top results say"**
> "Search for Postgres connection pooling guides and summarise the advice"
→ `search_create` with `options.scrape_options: {"formats": ["markdown"]}` → each result's content in one call → summarise.

## Chain with other skills

- **search → scrape**: Use `search_create` to find URLs, then the `olostep-scrape` skill for the best ones in full.
- **search → docs-to-code**: Search for the docs URL, then follow the `olostep-docs-to-code` skill to write the integration.
- **search → batch**: Get a list of URLs from search results, then use the `olostep-batch` skill to scrape all of them.

## Parameters

### `search_create`: live web results
- **query**: What to search for (required)
- **options.limit**: Number of results, 1-25 (default 12)
- **options.include_domains** / **options.exclude_domains**: Only return, or never return, these domains
- **options.scrape_options**: `{"formats": ["markdown"]}` to also get each result page's content

### `answer_create`: a researched answer with sources
- **task**: Question or research task (required)
- **json_schema**: The shape of the answer: an object whose keys are the fields you want, with empty values

### `map_create`: find pages within a specific site
- **url**: Site to search within (required)
- **search_query**: What to find
- **include_urls** / **exclude_urls**: Path globs such as `/docs/**`

## Tips
- Use `search_create` when the user wants sources; use `answer_create` when they want the answer itself
- For raw Google results, scrape a Google search URL with the `@olostep/google-search` parser (see the `olostep-scrape` skill)
- Use `map_create` when the user already knows which site to search: it's faster and more precise than a broad web search
- `search_get` and `answer_get` read a past search or answer again for free
- Always offer to scrape cited URLs if the user wants more detail on any result
