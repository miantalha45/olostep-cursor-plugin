---
name: olostep-scrape
description: Scrape a single webpage and extract its content as clean markdown, HTML, JSON, or text using Olostep. Use when the user shares a URL and wants to read it, extract content from it, understand its structure, use it as context for coding, or turn a page into data. Handles JavaScript-rendered pages, SPAs, and bot-protected sites automatically.
---

# Olostep Scrape

Extract clean, LLM-ready content from any URL, including JavaScript-heavy SPAs, bot-protected sites and geo-restricted pages. No Puppeteer, no proxy config, no CAPTCHA solving: Olostep handles it.

## Why this matters

Most scraping fails on modern sites: JavaScript doesn't render, CAPTCHAs block you, content varies by country. Olostep runs a full browser with residential proxies and anti-bot handling built in. You get the content a real user sees, in the format you need.

## When to use

- User pastes a URL and says "read this", "summarise this", "use this as context"
- User wants to pull content from a docs page to write code against that API
- User wants to extract structured data from a product page, job listing, or pricing page
- User needs page content from a JS-heavy SPA (React, Next.js, Vue) that raw HTTP can't reach
- User wants geo-specific content (e.g. UK pricing vs US pricing)

## Workflow

1. Call `scrape_create` with `url_to_scrape`. Set `content: "inline"` to get the page text in the reply; without it the tool returns hosted links and sizes only. `max_chars` caps the text (default 4,000, up to 20,000).
2. Keep the default `formats: ["markdown"]`: it is the cleanest for reasoning and code generation.
3. For JS-heavy pages (React, Next.js, Vue, Svelte apps), set `wait_before_scraping: 3000` to let the page render.
4. For structured product data, add `"json"` to `formats` with a `parser` (e.g. `{"id": "@olostep/amazon-product"}`).
5. For geo-targeted content, set `country` (e.g. `GB` for UK pricing).
6. After scraping, **act on the content**: write code from it, extract fields, summarise, compare.

## Real developer workflows

**"Read the docs and write the integration"**
> "Scrape https://docs.stripe.com/api/payment_intents and write me a TypeScript function to create a payment intent"
-> Scrape as markdown with `content: "inline"` -> parse the endpoint spec -> write a typed function with error handling.

**"What changed in this release?"**
> "Scrape https://github.com/vercel/next.js/releases and tell me what breaking changes are in the latest version"
-> Scrape the releases page -> extract version notes -> flag breaking changes relevant to the user's stack.

**"Get product data from Amazon"**
> "Scrape this Amazon product page and extract the price, rating, and feature bullets"
-> `formats: ["json"]` with `parser: {"id": "@olostep/amazon-product"}` -> clean structured data.

**"See what users in the UK see"**
> "Scrape https://example.com/pricing with country GB and tell me the UK pricing"
-> Set `country: "GB"` -> the request goes through a UK residential proxy -> the page UK users see.

**"Read a JS-heavy SPA"**
> "Scrape this React dashboard at https://app.example.com/public/stats"
-> Set `wait_before_scraping: 5000` -> the browser waits for React to hydrate -> the fully rendered content.

**"Pull a job listing for my cover letter"**
> "Scrape this job posting and write a cover letter paragraph highlighting the matching skills from my resume"
-> Scrape the listing -> extract requirements and qualifications -> generate tailored content.

## Chain with other skills

- **scrape -> code**: Scrape docs, then write an integration (see the `olostep-docs-to-code` skill).
- **map -> scrape**: Use the `olostep-map` skill to find the right page, then scrape it.
- **search -> scrape**: Use the `olostep-search` skill to find relevant URLs, then scrape the best one for full content.
- **scrape -> batch**: Scrape one page to confirm the format, then use the `olostep-batch` skill for the rest.

## Parameters
- **url_to_scrape**: URL to scrape (required)
- **content**: `"inline"` to return the page text here; default `"links"` returns hosted links and sizes only
- **max_chars**: With `content: "inline"`, the most characters of page text to return (default 4,000, up to 20,000)
- **formats**: `markdown` (default), `html`, `text`, `json`, `raw_pdf`, `screenshot`. `json` needs a `parser` or `llm_extract`
- **wait_before_scraping**: ms to wait for JS rendering, 0-60,000 (use 3000-5000 for SPAs)
- **country**: Country code for geo-targeted content, e.g. `US`, `GB`, `CA`, `IT`, `JP`
- **parser**: A parser for structured extraction, e.g. `{"id": "@olostep/amazon-product"}`
- **llm_extract**: `{"schema": {...}}` or `{"prompt": "..."}` to pull specific fields as JSON

## Tips
- Always **act on** the scraped content; don't just return raw markdown to the user
- For JS-heavy pages, `wait_before_scraping: 3000` is usually enough; use 5000 for very slow SPAs
- The `country` parameter routes through residential proxies: use it for pricing, localised content, or region-locked pages
- Every result has a `retrieve_id`: `content_retrieve` reads the stored page again for free
- Hosted links are public for about 7 days; share them only with the user who asked
- If you need 3+ URLs, switch to the `olostep-batch` skill; for a whole site, use the `olostep-crawl` skill
