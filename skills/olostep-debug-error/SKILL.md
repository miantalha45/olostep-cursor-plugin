---
name: olostep-debug-error
description: Search the web for a specific error message or bug using Olostep. Use when the user pastes an error stack trace, says their code is failing, or asks how to fix a bug that requires looking up recent GitHub issues, StackOverflow threads, or framework documentation.
---

# Olostep Debug Error

Turn obscure error messages into working fixes by searching the live web and reading the actual solutions in GitHub issues, StackOverflow threads, or official docs.

## When to use

- User pastes a stack trace or terminal error and asks "how do I fix this?"
- User is facing a bug with a library version the AI wasn't trained on
- User asks if there is an open GitHub issue for a bug they found
- User is stuck and standard debugging hasn't worked

## Workflow

1. Extract the core error message, framework, and version (if known) from the user's context.
2. Call `search_create` with the exact error message plus the framework and version.
   *Example query: "[exact error message] [framework] v[version]"*
   Set `options.include_domains` to `["github.com", "stackoverflow.com"]` or the framework's docs domain to focus the results.
3. Read the most promising GitHub issue, StackOverflow thread, or docs page with `scrape_create` (`content: "inline"`) to find the accepted solution or workaround.
4. If the results don't point to a clear source, `answer_create` with the error and context gives a researched answer with sources.
5. Explain the root cause of the error based on what you read.
6. Give the exact code fix or terminal commands the user needs to resolve it.

## Real developer workflows

**"Fix a weird build error"**
> "I'm getting 'Error: x is not defined' when running npm run build on Next.js 14. Help me fix it."
→ `search_create` finds a GitHub issue → `scrape_create` reads the issue for the maintainer's workaround → apply the fix to the user's code.

**"Find out if a bug is a known issue"**
> "My Supabase auth listener is firing twice on login. Is this a known bug?"
→ `search_create` with `include_domains: ["github.com"]` → scrape the matching issue → report its status and any community workarounds.

**"Resolve peer dependency conflicts"**
> "npm ERR! ERESOLVE unable to resolve dependency tree for React 19 and Framer Motion"
→ Search for the compatibility issue → scrape the relevant PR or discussion → advise on the correct version bump or the `--legacy-peer-deps` flag.

## Tools to use

### `search_create`
- **query**: The exact error message with framework and version
- **options.include_domains**: Focus on issue trackers, forums, or the framework's docs

### `scrape_create`
- **url_to_scrape**: The GitHub issue, forum thread, or docs page found by the search
- **content**: `"inline"` to read the page text

### `answer_create`
- **task**: The error and its context, when a direct answer with sources is more useful than links

## Tips
- Prioritise GitHub issues and official framework forums when debugging.
- Don't just paste the scraped text; turn the solution into a fix for the user's codebase.
- If an issue is still open with no fix, tell the user and suggest the most upvoted workaround.
