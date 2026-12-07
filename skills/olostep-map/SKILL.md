---
name: olostep-map
description: Discover and list all URLs on a website using Olostep. Use when the user wants to see what pages exist on a site, find specific sections (docs, blog, API reference), audit a site's structure, or get a URL list to feed into batch or crawl.
---

# Olostep Map

List the URLs on a website without downloading their content. The reconnaissance step before scraping, crawling, or batch processing.

## Why this matters

You can't scrape what you can't find. Map gives you an inventory of a site's pages, ranked by keyword and narrowed by URL pattern, so you know what's there before spending crawl or batch credits.

## When to use

- User wants to know what pages exist on a site before committing to a scrape or crawl
- User wants to find specific sections: all blog posts, all API reference pages, all pricing pages
- User wants to understand a site's structure and content organisation
- User needs a URL list to feed into a batch or crawl
- User says "find all the pages about X on this site"

## Workflow

1. Call `map_create` with the site `url`.
2. Use `search_query` to rank URLs by relevance to a keyword.
3. Use `include_urls` / `exclude_urls` globs to narrow by path structure.
4. The tool returns the total count and the first URLs (`limit`, default 100, up to 1,000). Don't try to list a whole large site here.
5. Group URLs by section (e.g. `/docs/`, `/blog/`, `/api/`) when presenting results.
6. **Always suggest a next step**: scrape one URL, batch-scrape a subset, or crawl a section.

## Real developer workflows

**"Find the right docs page"**
> "Map https://docs.stripe.com and find all pages about webhooks"
→ `map_create` with `search_query: "webhooks"` → webhook-related URLs ranked by relevance → the user picks one → scrape it.

**"Discover all blog posts"**
> "Map https://vercel.com/blog and list all blog posts"
→ `map_create` with `include_urls: ["/blog/**"]` → the blog post URLs → offer to batch-scrape them for content analysis.

**"Understand another company's site"**
> "Map https://example.com and tell me what sections they have"
→ Map the site → group URLs by path segment (`/docs/`, `/pricing/`, `/blog/`, `/changelog/`) → summarise the content areas.

**"Find all API reference pages"**
> "Map https://docs.example.com and list only the API reference pages, not the guides"
→ `include_urls: ["/api-reference/**"]`, `exclude_urls: ["/guides/**"]` → a clean list of reference pages.

**"Plan before crawling"**
> "I want to scrape the entire Tailwind CSS docs. Map it first so I know what I'm dealing with."
→ Map → see the URLs across `/docs/`, `/blog/`, `/showcase/` → the user picks `/docs/` → feed those into a batch or crawl.

**"Audit our own site"**
> "Map our marketing site and count how many pages we have per section"
→ Map → group by path → count per section → surface orphaned or unexpected pages.

## Chain with other skills

- **map → batch**: Map a site → filter to the URLs you care about → batch-scrape them (see the `olostep-batch` skill). Best for known sites with many pages.
- **map → crawl**: Map first to understand the structure, then crawl one section with `include_urls` set to it (see the `olostep-crawl` skill).
- **map → scrape**: Map to find the right page, then scrape just that one.

## Parameters
- **url**: Site URL to map (required)
- **search_query**: Keyword to rank URLs by relevance
- **include_urls** / **exclude_urls**: Path globs to keep or skip, e.g. `["/blog/**", "/docs/**"]`
- **top_n**: Most URLs to find
- **limit**: How many of the found URLs to return here (default 100, up to 1,000)
- **include_subdomain**: Also list subdomains

## Tips
- **Always suggest a next step**: the value is in what you do with the URLs (scrape, batch, crawl)
- `search_query` ranks every URL by relevance to your keyword, so the best pages come first
- Use `include_urls` / `exclude_urls` to be precise, e.g. include `/docs/api/**` and exclude `/docs/legacy/**`
- For the full list of a large site as a file, suggest the Olostep CLI: `olostep map <url> --save <dir>`
- Map is faster than crawling: it finds URLs without downloading page content
