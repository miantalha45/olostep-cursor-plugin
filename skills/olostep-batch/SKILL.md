---
name: olostep-batch
description: Scrape a list of URLs in one background job using Olostep (up to 100,000 URLs per batch through the API). Use when the user has a list of URLs to extract content from at once — product pages, job listings, pricing pages, changelogs, docs, or any set of known pages. Much faster than scraping one-by-one.
---

# Olostep Batch Scrape

Scrape a list of URLs in one background job. Pages are scraped in parallel with full browser rendering, anti-bot handling, and residential proxies.

## Why this matters

Scraping 50 pages one after another takes minutes and often fails halfway (rate limits, CAPTCHAs, IP bans). An Olostep batch scrapes them in parallel through its browser infrastructure and stores every page, fully rendered.

## When to use

- User has 3+ URLs they want content from (don't scrape them one by one)
- User has a list from a map and wants content from the matching pages
- User wants to compare several product, pricing, or competitor pages side by side
- User needs to build a dataset from a list of known URLs
- User wants to audit, analyse, or extract patterns across many pages

## Workflow

1. Collect URLs from the user (or from a previous `map_create` result).
2. Build `items`: `[{"url": "...", "custom_id": "pricing-1"}, ...]`. Use `custom_id` so you can match results back to the source.
3. Call `batch_create` with `items`. One tool call takes up to 10,000 URLs; for up to 100,000 URLs in one batch, use the Olostep API or SDKs (see the `olostep-integrate` skill).
4. The batch runs in the background, usually 5-8 minutes. Poll `batch_get` until `status` is `completed`.
5. `batch_items` lists the results (`custom_id`, `url`, `retrieve_id`). Read a page with `content_retrieve` and `content: "inline"`.
6. **Synthesise across the results**: compare, extract patterns, build tables, generate code. Summarise counts and read only the items you need.

## Real developer workflows

**"Compare pricing pages"**
> "Batch scrape the pricing pages of Vercel, Netlify, Render, Railway, and Fly.io and extract each plan name, price, and key limits"
→ Batch 5 URLs with a `custom_id` each → read each page → a comparison table.

**"Build a product dataset from Amazon"**
> "Here are 30 Amazon product URLs. Scrape them all and extract name, price, rating, and review count"
→ Batch with `parser: {"id": "@olostep/amazon-product"}` → structured JSON for every product.

**"Audit all docs pages for completeness"**
> "I mapped our docs site and got 45 URLs. Batch scrape all of them and tell me which pages are missing code examples"
→ Map first → feed the URLs into a batch → scan each page for code blocks → report gaps.

**"Extract every job listing"**
> "Scrape all 20 of these job posting URLs and give me a table of: title, company, salary range, required skills, location"
→ Batch all listings → extract fields from each → a markdown table or JSON array.

**"Dependency changelog audit"**
> "Scrape the changelogs for these 12 npm packages and flag any breaking changes in their latest major releases"
→ Batch all changelog URLs → scan for "BREAKING", "removed", "deprecated" → report per package.

**"Geo-targeted pricing comparison"**
> "Scrape this SaaS pricing page from the US, UK, and Italy to see if prices differ by region"
→ Three batches with `country: "US"`, `"GB"` and `"IT"` → compare results.

## Chain with other skills

- **map → batch**: The `map` skill finds the URLs on a site, you filter to the ones you need, then batch-scrape them. Good for docs sites, blogs, product catalogs.
- **search → batch**: Use the `olostep-search` skill to find relevant URLs, then batch-scrape the results for full content.
- **batch → code**: Batch-scrape API docs pages, then generate typed clients or integration code from them.

## Parameters
- **items**: Array of `{url, custom_id?}` objects (required)
- **country**: Country code for every page, e.g. `US`, `GB` (optional)
- **parser**: A parser applied to every page, e.g. `{"id": "@olostep/amazon-product"}` (optional)

## Tips
- **Always use `custom_id`**: it makes matching results to sources easy (e.g. `"custom_id": "vercel-pricing"`)
- For 1-2 URLs, use the `olostep-scrape` skill. For 3+, use a batch
- Confirm with the user before batching more than a few hundred URLs
- `batch_export` gives one download link for the whole batch; to save every page as files, suggest the Olostep CLI: `olostep batch items <batch_id> --save <dir>`
- Always synthesise across results (tables, comparisons, summaries); don't dump raw content
