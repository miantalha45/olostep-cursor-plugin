---
name: olostep-crawl
description: Autonomously crawl an entire website by following links from a starting URL using Olostep. Use when the user wants to ingest an entire docs site, blog, knowledge base, or any multi-page site as context for coding, writing, analysis, or building a knowledge base.
---

# Olostep Crawl

Discover and scrape a website by following links from a start URL. Every page is rendered in a full browser with anti-bot handling, which suits docs, blogs, and knowledge bases.

## Why this matters

Collecting pages from a docs site by hand is tedious and incomplete. A crawl starts at a URL, follows links, renders every page (even JS-heavy ones), and stores clean content for each, so you get a site's knowledge in one job.

## When to use

- User wants to learn a library by ingesting its docs
- User wants all blog posts or articles from a site as context
- User is preparing content for a RAG pipeline or knowledge base
- User wants to audit pages across a site (content completeness, consistency, SEO)
- User wants a full picture of another product's documentation or marketing

## Workflow

1. Call `crawl_create` with `start_url` and `max_pages`. Use `max_pages: 10` unless the user says otherwise, and **ask before going above 20**. `max_pages` also caps the cost (1 credit per page).
2. To stay in one section, set `include_urls` (e.g. `["/docs/**"]`) and `exclude_urls`.
3. The crawl runs in the background, usually 1-10 minutes. Poll `crawl_get` until `status` is `completed`.
4. `crawl_pages` lists the crawled pages (`url` and `retrieve_id`). Read a page with `content_retrieve` and `content: "inline"`.
5. After crawling, **synthesise the collected content**; don't dump it raw. Read individual pages only when needed.

## Real developer workflows

**"Learn this library from its docs"**
> "Crawl https://tanstack.com/query/latest/docs/overview and give me a cheat sheet of the key hooks, patterns, and gotchas"
→ Crawl 15-20 pages → read the key ones → a concise reference with code snippets.

**"Generate working examples from docs"**
> "Crawl the Resend docs and write me 5 practical TypeScript examples: send email, send with template, add attachment, send to list, check delivery status"
→ Crawl → read each endpoint's page → copy-paste-ready examples.

**"Build a knowledge base for my team"**
> "Crawl our internal docs at https://docs.internal.co and create a structured summary of every service, its owner, and its API endpoints"
→ Crawl 30-50 pages → extract service names, owners, endpoint lists → a services.json or markdown index.

**"Compare API docs"**
> "Crawl https://docs.example.com/api and compare their API capabilities with ours: what do they have that we don't?"
→ Crawl → list all endpoints and features → compare against the user's API → identify gaps.

**"Content audit before a redesign"**
> "Crawl our marketing site and give me every page URL, its title, word count, and whether it has a CTA"
→ Crawl up to 50 pages → extract metadata from each → a structured table.

**"Prepare context for a refactor"**
> "Crawl our architecture docs and summarise the auth system before I refactor it"
→ Crawl → pick the pages about auth → extract design decisions, data flow, dependencies.

## Chain with other skills

- **map → crawl**: Use the `olostep-map` skill first to see all URLs, then crawl one section. Avoids spending credits on irrelevant pages.
- **crawl → code**: Crawl the docs, then write integration code from them (see the `olostep-docs-to-code` skill).
- **crawl → batch**: If a crawl is too broad, map the site and batch-scrape only the URLs you need (see the `olostep-batch` skill).

## Parameters
- **start_url**: Starting URL for the crawl (required)
- **max_pages**: Most pages to crawl; also the most credits it can spend (required)
- **max_depth**: How many links deep to follow
- **include_urls** / **exclude_urls**: Path globs to follow or skip; excludes win over includes
- **include_subdomain**: Also follow subdomains
- **scrape_options**: How each page is scraped, e.g. `{"formats": ["markdown"]}`

## Tips
- **Start small**: 10 pages is usually enough for a focused docs section. Ask before going to 50+.
- Always **synthesise** after crawling: a summary, cheat sheet, comparison, or structured data.
- To save every page as files, suggest the Olostep CLI: `olostep crawl pages <crawl_id> --save <dir>`
- For a **known list** of URLs, the `olostep-batch` skill is better: you control exactly which pages are scraped.
- For a **single page**, use the `olostep-scrape` skill.
