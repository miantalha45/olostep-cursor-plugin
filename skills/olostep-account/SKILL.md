---
name: olostep-account
description: Check the user's Olostep credits, usage, API keys, plan and team from the conversation. Use when the user asks how many credits they have left, what they used, wants an API key, or asks about their plan, invoices or team. Needs the sign-in MCP server (use.olostep.com/mcp).
---

# Olostep Account

Answer questions about the user's Olostep account from live data: credits, usage, API keys, plan, invoices and team. These tools are on the sign-in server (`https://use.olostep.com/mcp`); see the `olostep-setup` skill.

## When to use

- "How many credits do I have left?" or "When do my credits expire?"
- "What did I use this month?"
- "Create an API key for staging" or "Which API keys do I have?"
- "What plan am I on?", "Show my invoices", "Who is on my team?"

## Workflow

1. **Read before acting.** Use the read tools below and answer from their results. Never guess a balance, plan or date.
2. For anything not covered here (monitors, parsers, research agents, billing changes), call `read_skill` with `dashboard` and follow it.
3. **Ask before any change.** Tools that change the account run as soon as they are called; pass `preview: true` first to show the user what would happen.

## Read tools

| The user wants | Use |
| --- | --- |
| Credit balance, plan and expiry | `credits_balance` |
| Daily credit usage | `credits_history` (`start_date`, `end_date`, default last 30 days) |
| Recent API requests | `usage_requests` |
| Their API keys | `api_keys_list` (names and `key_id`, never key values) |
| Plan and subscription | `billing_subscription`, `billing_plans` |
| Invoices | `billing_invoices` |
| Team and members | `team_info`, `team_members` |
| Account details | `account_info` |

## Changes

- **New API key**: `api_keys_create` with `api_key_name`. The key value is shown on the API keys page (`api_keys_manage` gives the link), not in the conversation.
- **Cards, invoices or subscription**: `billing_portal` returns a secure link to manage them in the browser.
- **Revoking keys or cancelling a plan** may be switched off on the server. Then send the user to the dashboard: https://www.olostep.com/dashboard/api-keys

## Tips

- Never ask for or repeat passwords, card details or key values
- Share the dashboard link when the user is better served by the page: https://www.olostep.com/dashboard
- If something fails or is missing, `feedback` sends a note to the Olostep team
