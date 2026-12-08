"""
Lab 5 Student Challenge — Hybrid Runbook (MCP) + GKE Fleet (BigQuery) Agent.

Routes:
- RUNBOOK_HELP  -> Your Runbook MCP Server (:8003/mcp) [Complete TODO 6]
- GKE_INVENTORY -> BigQuery (`platform_ops.gke_clusters`) [Pre-configured]
"""

from google.adk import Agent, Workflow, Event, Context
from .bigquery_tools import MODEL, PROJECT_ID, DATASET_ID, bigquery_toolset

# TODO 6A: Import runbook_mcp_toolset from .tools after completing TODO 5
# from .tools import runbook_mcp_toolset


def save_original_request(ctx: Context, node_input: str) -> str:
    ctx.state["original_request"] = node_input
    ctx.state["project_id"] = PROJECT_ID
    ctx.state["dataset_id"] = DATASET_ID
    return node_input


request_classifier = Agent(
    name="request_classifier",
    model=MODEL,
    instruction="""
Classify into ONE exact label:
- RUNBOOK_HELP: remediation steps, runbooks, OOMKilled, db-pool-exhaustion, disk-pressure
- GKE_INVENTORY: cluster node counts, regions, Kubernetes versions, upgrade channels

Return ONLY one of: RUNBOOK_HELP, GKE_INVENTORY
""",
    output_schema=str,
)


def route_request(node_input: str) -> Event:
    category = node_input.strip().upper()
    if category not in {"RUNBOOK_HELP", "GKE_INVENTORY"}:
        raise ValueError(f"Unexpected route: {category}")
    return Event(route=[category])


runbook_agent = Agent(
    name="runbook_agent",
    model=MODEL,
    instruction="""
You are the SRE Runbook Specialist.
ORIGINAL REQUEST: {original_request}
Use your MCP tools (`get_runbook`, `list_runbooks`) to return actionable remediation steps.
Never invent steps not returned by the Runbook MCP Server.
""",
    tools=[
        # TODO 6B: Register runbook_mcp_toolset here
    ],
)

gke_inventory_agent = Agent(
    name="gke_inventory_agent",
    model=MODEL,
    instruction="""
You are the GKE Fleet Inventory Specialist.
ORIGINAL REQUEST: {original_request}
Query ONLY `{project_id}.{dataset_id}.gke_clusters` using SELECT only.
""",
    tools=[bigquery_toolset],
)

root_agent = Workflow(
    name="lab5_challenge_runbook_gke_router",
    edges=[
        ("START", save_original_request, request_classifier, route_request),
        (
            route_request,
            {
                "RUNBOOK_HELP": runbook_agent,
                "GKE_INVENTORY": gke_inventory_agent,
            },
        ),
    ],
)
