---
name: olostep-extract-schema
description: Scrape a webpage with Olostep and extract specific structured data matching a TypeScript interface, JSON schema, or database model. Use when the user wants to turn a website (like a product list, directory, or article) into clean, structured JSON or seed data.
---

# Olostep Extract Schema

Turn an unstructured webpage into JSON or TypeScript objects that match the user's exact schema.

## When to use

- User provides a URL and a TypeScript interface and says "Extract all the products on this page to match this interface."
- User wants to populate a database or create seed data from a real website.
- User is building a directory or aggregator and needs profiles, pricing, or features in a JSON file.
- User wants to convert an unstructured blog post or news article into a structured metadata object.

## Workflow

1. Review the TypeScript interface, JSON schema, or data shape the user wants.
2. **A few named fields from one page**: call `extraction_run` with the `url`, an `instruction` (what to extract, in plain words) and an optional `schema` (a JSON Schema whose top level is an object). The data comes back in `json_content` as a JSON string.
3. **Many items on one page, or a shape you want to control**: scrape the page with `scrape_create` (`content: "inline"`, `max_chars: 20000`); markdown is easiest to parse. Then map the content to the schema yourself.
4. **Several pages** (like a list of profiles): use `batch_create`, poll `batch_get` until it completes, then read each item with `content_retrieve` (`content: "inline"`). See the `olostep-batch` skill.
5. Map the data strictly to the requested schema.
6. Output the result as a raw JSON code block, or write it to a `.json` or `.ts` file in the user's workspace if requested.

## Real developer workflows

**"Generate database seed data"**
> "Scrape this YC startup directory page and generate a JSON array matching my `Startup` Prisma schema: `{ name: string, description: string, batch: string, website: string }`. Write it to `seed.json`."
→ Scrape the page as markdown → parse it into the exact JSON shape → create the file.

**"Extract e-commerce products"**
> "Batch scrape these 5 Amazon product URLs and give me an array of objects with `title`, `price`, `rating`, and `inStock` boolean."
→ `batch_create` with `parser: {"id": "@olostep/amazon-product"}` → read each item → return the structured array.

**"Parse article metadata"**
> "Scrape this news article and extract the `author`, `publishDate`, `mainTopics` (array of strings), and a 2-sentence `summary`."
→ `extraction_run` with those fields in the `schema` → return the JSON.

## Tools to use

### `extraction_run`: fields from one page
- **url**: The page (required)
- **instruction**: What to extract, in plain words (required)
- **schema**: Optional JSON Schema for the result

### `scrape_create` or `batch_create`: the page content, to map yourself
- **url_to_scrape** / **items**: The target URL(s)
- **content**: `"inline"` on `scrape_create` (or `content_retrieve` for batch items) to read the page text
- **wait_before_scraping**: `3000` for e-commerce or directory sites that load data in the browser

## Tips
- Markdown strips the HTML noise, so fields are easier and cheaper to extract accurately.
- If data is missing from the page, use `null` or omit the field as the user's schema defines. Never invent data.
- For many URLs, use a batch rather than scraping one by one.
