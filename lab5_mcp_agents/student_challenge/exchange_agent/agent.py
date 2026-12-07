"""
Lab 5 Student Challenge — Hybrid Exchange Support Agent (MCP + BigQuery, ADK V2)

Routes:
- EXCHANGE_INFO -> Custom Exchange MCP Server (Port 8003) [Complete TODO 6]
- PRODUCT_INFO  -> BigQuery (`cme_support.exchange_products`) [Pre-configured]
"""

from google.adk import Agent, Workflow, Event, Context

from .bigquery_tools import (
    MODEL,
    PROJECT_ID,
    DATASET_ID,
    bigquery_toolset,
)

# TODO 6A: Import exchange_mcp_toolset from .tools after completing TODO 5
# from .tools import exchange_mcp_toolset


# ============================================================
# 1. SAVE ORIGINAL REQUEST & BIGQUERY CONTEXT
# ============================================================

def save_original_request(ctx: Context, node_input: str) -> str:
    ctx.state["original_request"] = node_input
    ctx.state["project_id"] = PROJECT_ID
    ctx.state["dataset_id"] = DATASET_ID
    return node_input


# ============================================================
# 2. REQUEST CLASSIFIER
# ============================================================

request_classifier = Agent(
    name="request_classifier",
    model=MODEL,
    instruction="""
Classify the incoming CME support request into exactly ONE category.

EXCHANGE_INFO
Use when the request is about:
- exchange names, locations, descriptions, or listing all CME exchanges (CME, CBOT, NYMEX, COMEX)

PRODUCT_INFO
Use when the request is about:
- which products/futures trade on an exchange

Return ONLY one of:
EXCHANGE_INFO
PRODUCT_INFO
""",
    output_schema=str,
)


# ============================================================
# 3. ROUTER
# ============================================================

def route_request(node_input: str) -> Event:
    category = node_input.strip().upper()
    allowed_routes = {"EXCHANGE_INFO", "PRODUCT_INFO"}

    if category not in allowed_routes:
        raise ValueError(f"Unexpected classifier output: {category}")

    return Event(route=[category])


# ============================================================
# 4A. EXCHANGE INFORMATION AGENT (YOUR MCP SERVER)
# ============================================================

exchange_info_agent = Agent(
    name="exchange_info_agent",
    model=MODEL,
    instruction="""
You are an expert on CME Group exchanges (CME, CBOT, NYMEX, COMEX).

ORIGINAL USER REQUEST:
{original_request}

Use your MCP tools (`get_exchange_details` and `list_all_exchanges`) to answer
questions about exchange names, locations, and descriptions.
Never invent exchange details not returned by the MCP Server.
""",
    tools=[
        # TODO 6B: Register exchange_mcp_toolset here
    ],
)


# ============================================================
# 4B. PRODUCT INFORMATION AGENT (BIGQUERY - PRE-CONFIGURED)
# ============================================================

product_info_agent = Agent(
    name="product_info_agent",
    model=MODEL,
    instruction="""
You are a CME product catalog specialist.

ORIGINAL USER REQUEST:
{original_request}

Google Cloud Project: {project_id}
BigQuery Dataset: {dataset_id}

Query ONLY `{project_id}.{dataset_id}.exchange_products` using SELECT only.
Return the matching exchange and product symbols/names from BigQuery.
Never invent data not returned by BigQuery.
""",
    tools=[bigquery_toolset],
)


# ============================================================
# 5. ROOT WORKFLOW (ADK V2)
# ============================================================

root_agent = Workflow(
    name="cme_hybrid_exchange_workflow",
    edges=[
        ("START", save_original_request, request_classifier, route_request),
        (
            route_request,
            {
                "EXCHANGE_INFO": exchange_info_agent,
                "PRODUCT_INFO": product_info_agent,
            },
        ),
    ],
)
