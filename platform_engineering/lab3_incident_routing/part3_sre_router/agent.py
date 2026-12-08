"""
Lab 3 — Part 3: Complete Conditional SRE Triage Router (ADK V2)

Combines Part 1 (Context & State) + Part 2 (Classifier & Conditional Routing)
with real SRE diagnostic tools for Kubernetes, Databases, and FinOps.
"""

import sys
from pathlib import Path
from google.adk import Agent, Workflow, Event, Context

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools import get_k8s_pod_status, get_database_health, get_team_cloud_spend

MODEL = "gemini-2.5-flash"


def save_original_request(ctx: Context, node_input: str) -> str:
    """Preserve the original alert prompt before the classifier overwrites node_input."""
    ctx.state["original_request"] = node_input
    return node_input


alert_classifier = Agent(
    name="alert_classifier",
    model=MODEL,
    instruction="""
Classify the SRE request into ONE exact label:
- KUBERNETES_OPS: GKE pods, CrashLoopBackOff, OOMKilled, replicas, deployments
- DATABASE_OPS: Cloud SQL, PostgreSQL, DB CPU, connection pool saturation
- FINOPS_COST: cloud spend, billing spikes, budgets, unattached disks

Return ONLY one of: KUBERNETES_OPS, DATABASE_OPS, FINOPS_COST
""",
    output_schema=str,
)


def route_alert(node_input: str) -> Event:
    category = node_input.strip().upper()
    if category not in {"KUBERNETES_OPS", "DATABASE_OPS", "FINOPS_COST"}:
        raise ValueError(f"Unexpected route: {category}")
    return Event(route=[category])


k8s_specialist = Agent(
    name="k8s_specialist",
    model=MODEL,
    instruction="""
You are the Kubernetes Operations specialist.
ORIGINAL REQUEST: {original_request}
Call `get_k8s_pod_status` for the service mentioned and summarize pod health and issues concisely.
""",
    tools=[get_k8s_pod_status],
)

db_specialist = Agent(
    name="db_specialist",
    model=MODEL,
    instruction="""
You are the Database Reliability specialist.
ORIGINAL REQUEST: {original_request}
Call `get_database_health` for the database mentioned and summarize CPU, connections, and status concisely.
""",
    tools=[get_database_health],
)

finops_specialist = Agent(
    name="finops_specialist",
    model=MODEL,
    instruction="""
You are the Cloud FinOps specialist.
ORIGINAL REQUEST: {original_request}
Call `get_team_cloud_spend` for the project mentioned and summarize spend, budget, and anomalies concisely.
""",
    tools=[get_team_cloud_spend],
)

root_agent = Workflow(
    name="part3_complete_sre_router",
    edges=[
        ("START", save_original_request, alert_classifier, route_alert),
        (
            route_alert,
            {
                "KUBERNETES_OPS": k8s_specialist,
                "DATABASE_OPS": db_specialist,
                "FINOPS_COST": finops_specialist,
            },
        ),
    ],
)
