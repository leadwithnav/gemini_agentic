"""
Lab 4 Student Challenge — GKE Fleet & SLO Error Budget BigQuery Agent (ADK V2)

Complete TODOs 4–6 below after finishing student_challenge/bigquery_tools.py.
"""

from google.adk import Agent, Workflow, Event, Context
from .bigquery_tools import MODEL, PROJECT_ID, DATASET_ID, bigquery_toolset


def save_original_request(ctx: Context, node_input: str) -> str:
    ctx.state["original_request"] = node_input
    # TODO 4: Store PROJECT_ID and DATASET_ID in ctx.state ("project_id" and "dataset_id")
    return node_input


request_classifier = Agent(
    name="request_classifier",
    model=MODEL,
    instruction="""
Classify into ONE exact label:
- GKE_INVENTORY: cluster versions, node counts, regions, upgrade channels
- SLO_BUDGETS: error budgets, SLO targets, burn rate status

Return ONLY one of: GKE_INVENTORY, SLO_BUDGETS
""",
    output_schema=str,
)


def route_request(node_input: str) -> Event:
    category = node_input.strip().upper()
    if category not in {"GKE_INVENTORY", "SLO_BUDGETS"}:
        raise ValueError(f"Unexpected route: {category}")
    return Event(route=[category])


gke_inventory_agent = Agent(
    name="gke_inventory_agent",
    model=MODEL,
    instruction="""
You are the GKE Fleet Inventory Specialist.
ORIGINAL REQUEST: {original_request}
Query ONLY `{project_id}.{dataset_id}.gke_clusters` using SELECT only.
""",
    tools=[
        # TODO 5: Register bigquery_toolset
    ],
)

slo_budget_agent = Agent(
    name="slo_budget_agent",
    model=MODEL,
    instruction="""
You are the SRE SLO & Error Budget Specialist.
ORIGINAL REQUEST: {original_request}
Query ONLY `{project_id}.{dataset_id}.slo_budgets` using SELECT only.
""",
    tools=[
        # TODO 6: Register bigquery_toolset
    ],
)

root_agent = Workflow(
    name="lab4_challenge_gke_slo_router",
    edges=[
        ("START", save_original_request, request_classifier, route_request),
        (
            route_request,
            {
                "GKE_INVENTORY": gke_inventory_agent,
                "SLO_BUDGETS": slo_budget_agent,
            },
        ),
    ],
)
