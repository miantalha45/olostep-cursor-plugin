---
name: olostep-answers
description: Get AI-powered answers with citations from live web data using Olostep. Use when the user needs up-to-date facts, competitive intelligence, pricing comparisons, structured data from the web, or wants web-sourced answers in a specific JSON shape they can use directly in code or docs.
---

# Olostep AI Answers

Ask a question, get an answer researched from live web sources, with citations and optional structured JSON you can paste straight into code.

## Why this matters

Instead of scraping individual pages and parsing them yourself, you describe what you want to know and the shape you want the answer in. Olostep searches the web, reads the sources, and returns an answer with its sources, optionally as JSON.

## When to use

- User needs **current** information (pricing, versions, status, rankings, team, funding)
- User wants a few facts from the web in a JSON shape they define
- User is comparing tools, libraries, or services and needs a cited comparison
- User wants to fact-check a claim with current sources
- User asks anything that starts with "what's the current...", "is X still...", "compare...", "find me..."

## Workflow

1. Call `answer_create` with the user's question as `task`.
2. Pass a `json_schema` when the user needs structured, comparable, or code-ready output.
3. The answer is in `result.json_content` (a JSON string), with its sources. Present the answer and cite the sources.
4. Fields the web could not confirm come back as `NOT_FOUND`. Say so instead of guessing.
5. Offer to scrape any cited source for more detail (see the `olostep-scrape` skill).

## The power of `json_schema`

`json_schema` turns `answer_create` from Q&A into structured data extraction. You define the shape: an object whose keys are the fields you want, with empty values. Olostep fills it with live web data.

```
// A single object with specific data points
task: "Company info for Linear"
json_schema: {"ceo": "", "founded": "", "funding_total": "", "employees": ""}

// A short list inside the object
task: "Top 5 product analytics tools for a B2B SaaS"
json_schema: {"tools": [], "best_for_startups": "", "best_for_enterprise": ""}

// A version check
task: "Latest stable version of Next.js"
json_schema: {"version": "", "release_date": ""}
```

Keep the shape small and mostly flat. Deeply nested shapes and long lists are less reliable; for a list of items from one page (a price table, latest posts), scrape that page instead.

## Real developer workflows

**"Populate a comparison table in my app"**
> "Get the Pro plan price for Vercel, Netlify, and Render as JSON I can use in my React component"
→ `answer_create` with `json_schema: {"vercel_pro": "", "netlify_pro": "", "render_pro": ""}` → a JSON object you can use in code.

**"Is this library still maintained?"**
> "Is Zustand still actively maintained? What's the latest version and when was it released?"
→ `answer_create` with `json_schema: {"maintained": "", "latest_version": "", "released": ""}` → live data with citations.

**"Get company data for my CRM"**
> "Find the CEO, founding year, employee count, and last funding round for Linear.app"
→ `answer_create` with a schema of those four fields → data with sources.

**"Compare before choosing a tool"**
> "Compare Prisma, Drizzle, and Kysely for a serverless TypeScript project — which should I pick?"
→ `answer_create` with `json_schema: {"recommended": "", "reason": "", "tradeoffs": []}` → a cited recommendation.

**"Research for a blog post"**
> "What are the most common mistakes developers make with React Server Components?"
→ `answer_create` returns a cited answer drawn from several posts and discussions.

**"Tech stack research"**
> "What tech stack does Figma use for real-time collaboration?"
→ `answer_create` draws on engineering blog posts, job postings, and talks → a technical breakdown with sources.

## Chain with other skills

- **answers → scrape**: Get a quick answer with citations, then scrape a cited source for the full page.
- **answers → batch**: Research a topic, then batch-scrape all cited sources for more detail.
- **answers → code**: Get structured technical data, then use it to write code (comparison component, config file, feature matrix).

## Parameters
- **task**: Question or research task (required)
- **json_schema**: The shape of the answer: an object with the fields you want and empty values, e.g. `{"name": "", "price": "", "features": []}`

## Tips
- Use `json_schema` when the output needs to be structured, compared, or used in code
- Share citation URLs with the user so they can verify and explore further
- `answer_get` reads a past answer again for free
- When the user wants the sources themselves rather than an answer, use `search_create` (see the `olostep-search` skill)
- Works well for: pricing, versions, status, team info, tech stacks, market data, tool comparisons
