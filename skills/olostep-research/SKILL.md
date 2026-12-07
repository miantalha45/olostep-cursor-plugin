---
name: olostep-research
description: Do thorough, cited web research to help the user make a decision. Compare tools, libraries, or services. Evaluate competitors. Research tech stacks, market data, or architecture patterns. Use when the user needs a well-sourced answer before making a technical, product, or business decision.
---

# Olostep Research

Do thorough, multi-source web research and present the findings as structured, actionable intelligence. This is the skill for when the user needs to make a decision and wants real data, not opinions from stale training data.

## Why this matters

Developers and product teams make many "which tool should we use?" and "should we build or buy?" decisions, and they are expensive to get wrong. This skill uses live web data to give cited, structured, current answers instead of guesses from training data that may be months old.

## When to use

- User is choosing between tools, libraries, frameworks, or services
- User wants to understand competitors' features, pricing, positioning, or tech stack
- User is evaluating build vs buy for a component
- User needs market data, adoption stats, or trend information
- User wants to fact-check a technical claim or marketing statement
- User says "help me decide", "what should I use", "compare X vs Y", "is X worth it"

## Research methodology

1. **Quick answer**: `answer_create` with a `json_schema` for a structured, cited answer.
2. **Find sources**: `search_create` to find the pages worth reading, optionally with their content (`options.scrape_options`).
3. **Deep dive**: `scrape_create` with `content: "inline"` on the most relevant sources.
4. **Multi-site comparison**: `batch_create` on each option's pricing, features, or docs pages.
5. **Site-specific research**: `map_create` with a `search_query` to find relevant pages within one site.
6. **Synthesise and recommend**: Present findings as a table, structured JSON, or a clear recommendation. **Always end with a recommendation**; don't just list facts.

## Real developer workflows

**"Help me pick a tool"**
> "Compare Prisma, Drizzle, and Kysely for a serverless TypeScript API. Which should I use?"
→ `answer_create` with `json_schema: {"recommended": "", "reason": "", "serverless_notes": "", "tradeoffs": []}` → scrape each project's docs for the details that matter → a clear recommendation for the user's serverless constraint.

**"Competitive intelligence"**
> "What do the top three tools in our category offer, what do they charge, and where are the gaps?"
→ `search_create` to find the players → `batch_create` on each one's pricing and features pages → a detailed comparison with gap analysis.

**"Build vs buy"**
> "Should I build my own auth system or use a hosted auth provider? What are the trade-offs for a B2B SaaS with SSO?"
→ `answer_create` with a schema covering cost, SSO support, migration difficulty and lock-in → scrape each provider's SSO docs → a recommendation.

**"Is this production-ready?"**
> "Is Bun production-ready for replacing Node in our API?"
→ `answer_create` → then scrape the release notes and open-issue pages it cites → a structured risk assessment.

**"Tech stack deep dive"**
> "What stack does Figma use for real-time collaboration? I'm building something similar."
→ `search_create` for their engineering posts → scrape the posts → a technical breakdown of the architecture.

**"Market sizing"**
> "How many developers use Tailwind CSS? I'm deciding whether to build a Tailwind component library."
→ `answer_create` with `json_schema: {"npm_weekly_downloads": "", "github_stars": "", "survey_usage": "", "sources": []}` → cited data points.

**"Vendor evaluation"**
> "We're choosing a vector database. Compare Pinecone, Weaviate, Qdrant, and Milvus for a RAG pipeline with 10M documents."
→ `answer_create` for a capabilities overview → `batch_create` on each vendor's pricing page → a comparison against the user's scale.

**"Architecture research"**
> "How do serverless platforms handle function cold starts? What techniques should I use?"
→ `search_create` with `options.scrape_options` for engineering posts → extract patterns, techniques and benchmarks → recommendations the user can apply.

## Chain with other skills

- **research → scrape**: Get the quick answer, then scrape cited sources for full detail.
- **research → batch**: Compare several options by batch-scraping their key pages.
- **research → docs-to-code**: Research which library to use, then follow the `olostep-docs-to-code` skill to integrate it.
- **research → crawl**: For deep technical research, crawl an engineering blog or docs section.

## Tools

### Core: `answer_create`
- **task**: The research question; be specific and include constraints (required)
- **json_schema**: The shape of the answer, so it's directly usable (recommended)

### Supporting (for deep dives)
- `search_create`: Find sources on a topic, optionally with their content
- `scrape_create`: Read one source in full (`content: "inline"`)
- `batch_create`: Compare several sites side by side (pricing, features, docs)
- `map_create`: Find specific pages within one site (e.g. a pricing or changelog page)

## Tips
- **Use a `json_schema`**: structured output makes comparisons fair and useful
- **Always end with a recommendation**: users want a decision, not just a list of facts
- For competitive research, **scrape the actual pricing and features pages**: a researched answer gives a good overview but can miss fine print
- Share citation URLs so users can verify and explore further
- For "is X ready" questions, look for commit activity, open issue count, production case studies, and the latest release date
- Use `country` on scrape or batch when comparing regional pricing or availability
