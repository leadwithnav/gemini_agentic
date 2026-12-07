"""
Lab 5: Hybrid MCP + BigQuery Multi-Agent Router (ADK V2)

Builds directly on Lab 4:
- PRODUCT_SUPPORT       -> BigQuery (cme_support.products)
- MARKET_STATUS_SUPPORT -> BigQuery (cme_support.market_status)
- INCIDENT_SUPPORT      -> Custom MCP Server (http://127.0.0.1:8002/mcp)
"""

from google.adk import Agent, Workflow, Event, Context

from .tools import incident_mcp_toolset
from .bigquery_tools import MODEL, PROJECT_ID, DATASET_ID, bigquery_toolset


# ============================================================
# 1. SAVE ORIGINAL REQUEST + INFRASTRUCTURE CONTEXT
# ============================================================

def save_original_request(ctx: Context, node_input: str) -> str:
    """Save the user prompt and deterministic BigQuery coordinates in state."""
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

INCIDENT_SUPPORT
Use when the request is about:
- existing incidents, open incidents, or outages
- reported issues or support tickets (e.g., INC-101)
- problems affecting a product

MARKET_STATUS_SUPPORT
Use when the request is about:
- current trading status (trading, halted, closed)

PRODUCT_SUPPORT
Use when the request is about:
- product specifications, contract size, asset class, or support team

Return ONLY one of:
INCIDENT_SUPPORT
MARKET_STATUS_SUPPORT
PRODUCT_SUPPORT
""",
    output_schema=str,
)


# ============================================================
# 3. ROUTER
# ============================================================

def route_request(node_input: str) -> Event:
    """Convert classifier label into an ADK V2 conditional workflow route."""
    category = node_input.strip().upper()
    allowed_routes = {
        "INCIDENT_SUPPORT",
        "MARKET_STATUS_SUPPORT",
        "PRODUCT_SUPPORT",
    }

    if category not in allowed_routes:
        raise ValueError(f"Unexpected classifier output: {category}")

    return Event(route=[category])


# ============================================================
# 4A. INCIDENT SUPPORT AGENT (Custom MCP Server)
# ============================================================

incident_support_agent = Agent(
    name="incident_support_agent",
    model=MODEL,
    instruction="""
You are the CME Incident Support specialist.

ORIGINAL USER REQUEST:
{original_request}

Use your MCP tools to look up live incident information:
- Call `get_incident_by_id` when the user provides a ticket ID (e.g., INC-101).
- Call `get_incidents_by_symbol` when the user asks about a product symbol (e.g., NQ, ES, CL, GC).
- Call `list_open_incidents` when the user asks for all active/open incidents.

Summarize the results clearly (Incident ID, Symbol, Issue, Status, Severity, Assigned Team).
Never invent incident data that was not returned by the MCP Server.
""",
    tools=[incident_mcp_toolset],
)


# ============================================================
# 4B. MARKET STATUS SUPPORT AGENT (BigQuery - from Lab 4)
# ============================================================

market_status_support_agent = Agent(
    name="market_status_support_agent",
    model=MODEL,
    instruction="""
You are the CME Market Status Support specialist.

ORIGINAL USER REQUEST:
{original_request}

Google Cloud Project: {project_id}
BigQuery Dataset: {dataset_id}

Query ONLY `{project_id}.{dataset_id}.market_status` using SELECT only.
Retrieve symbol, trading_status, status_reason, and last_updated
(ordered by last_updated DESC LIMIT 1) for the requested symbol.
Never invent data not returned by BigQuery.
""",
    tools=[bigquery_toolset],
)


# ============================================================
# 4C. PRODUCT SUPPORT AGENT (BigQuery - from Lab 4)
# ============================================================

product_support_agent = Agent(
    name="product_support_agent",
    model=MODEL,
    instruction="""
You are the CME Product Support specialist.

ORIGINAL USER REQUEST:
{original_request}

Google Cloud Project: {project_id}
BigQuery Dataset: {dataset_id}

Query ONLY `{project_id}.{dataset_id}.products` using SELECT only.
Retrieve symbol, product_name, asset_class, contract_size, currency, and
primary_support_team for the requested product symbol (LIMIT 1).
Never invent data not returned by BigQuery.
""",
    tools=[bigquery_toolset],
)


# ============================================================
# 5. ROOT WORKFLOW
# ============================================================

root_agent = Workflow(
    name="lab5_mcp_bigquery_router",
    edges=[
        ("START", save_original_request, request_classifier, route_request),
        (
            route_request,
            {
                "INCIDENT_SUPPORT": incident_support_agent,
                "MARKET_STATUS_SUPPORT": market_status_support_agent,
                "PRODUCT_SUPPORT": product_support_agent,
            },
        ),
    ],
)
