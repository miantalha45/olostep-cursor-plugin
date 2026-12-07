"""
Shared fixtures and configuration for plugin integrity tests.
"""
import os
import re
from pathlib import Path

import pytest

PLUGIN_ROOT = Path(__file__).parent.parent
SKILLS_DIR = PLUGIN_ROOT / "skills"

# Tools listed by Olostep's sign-in MCP server (https://use.olostep.com/mcp)
KNOWN_MCP_TOOLS = {
    "account_info",
    "affiliate_dashboard",
    "agents_get",
    "agents_list",
    "agents_request",
    "agents_run",
    "agents_run_get",
    "agents_runs",
    "answer_create",
    "answer_get",
    "api_keys_create",
    "api_keys_list",
    "api_keys_manage",
    "batch_create",
    "batch_export",
    "batch_export_status",
    "batch_get",
    "batch_items",
    "batch_list",
    "batch_update",
    "billing_auto_refill",
    "billing_checkout",
    "billing_invoices",
    "billing_payment_add",
    "billing_payment_default",
    "billing_plans",
    "billing_portal",
    "billing_subscription",
    "billing_topups",
    "content_retrieve",
    "crawl_create",
    "crawl_get",
    "crawl_list",
    "crawl_pages",
    "credits_balance",
    "credits_history",
    "credits_reward_claim",
    "credits_rewards",
    "docs_search",
    "enrichment_extract",
    "enrichment_run",
    "extraction_run",
    "feedback",
    "integrations_config",
    "integrations_list",
    "integrations_request",
    "map_create",
    "monitors_create",
    "monitors_events",
    "monitors_get",
    "monitors_list",
    "monitors_logs",
    "monitors_pause",
    "monitors_planning",
    "monitors_resume",
    "monitors_run",
    "monitors_run_get",
    "monitors_share",
    "monitors_snapshot",
    "monitors_update",
    "read_skill",
    "scrape_create",
    "scrape_get",
    "search_create",
    "search_get",
    "support_contact",
    "support_resources",
    "team_domain_invite",
    "team_info",
    "team_invite",
    "team_invites",
    "team_members",
    "team_rename",
    "team_switch_preflight",
    "usage_export",
    "usage_requests",
}

# Parameter names that were valid in old SDK versions but are now wrong
STALE_PARAMS = [
    "json_schema=",       # → json_format=
]

# Tool names of the API-key server (mcp.olostep.com) or removed tools. Skills use
# the sign-in server's names; only olostep-setup mentions these, for the fallback.
STALE_MCP_TOOLS = [
    "google_search",
    "scrape_website",
    "get_webpage_content",
    "search_web",
    "create_map",
    "get_website_urls",
    "create_crawl",
    "get_crawl_results",
    "batch_scrape_urls",
    "get_batch_results",
]

# A tool name in backticks, e.g. `scrape_create`, `credits_balance`
# (parameters such as `search_query` are not tools).
TOOL_PARAMS = {"search_query"}
MCP_REF_PATTERN = re.compile(
    r"`((?:scrape|search|answer|map|crawl|batch|content|extraction|credits|usage|api_keys|billing|team|account|monitors|agents|enrichment|integrations|docs|read|support)_[a-z_]+)`"
)

# Code block patterns
PYTHON_BLOCK_RE = re.compile(r"```python\n(.*?)```", re.DOTALL)
TS_BLOCK_RE = re.compile(r"```typescript\n(.*?)```", re.DOTALL)
JS_BLOCK_RE = re.compile(r"```(?:js|javascript)\n(.*?)```", re.DOTALL)


def all_skill_files():
    return sorted(SKILLS_DIR.glob("*/SKILL.md"))


@pytest.fixture(scope="session")
def api_key():
    key = os.getenv("OLOSTEP_API_KEY")
    if not key:
        pytest.skip("OLOSTEP_API_KEY not set — skipping live tests")
    return key
