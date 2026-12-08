"""
Lab 4: Read-Only FinOps Billing & Security Audit Log BigQuery Router (ADK V2).
"""

from google.adk import Agent, Workflow, Event, Context
from .bigquery_tools import MODEL, PROJECT_ID, DATASET_ID, bigquery_toolset


def save_original_request(ctx: Context, node_input: str) -> str:
    ctx.state["original_request"] = node_input
    ctx.state["project_id"] = PROJECT_ID
    ctx.state["dataset_id"] = DATASET_ID
    return node_input


request_classifier = Agent(
    name="request_classifier",
    model=MODEL,
    instruction="""
Classify the platform engineering request into ONE exact label:
- FINOPS_BILLING: cloud spend, costs, budgets, cost drivers, over-budget projects
- AUDIT_SECURITY: IAM changes, firewall edits, audit logs, security events, actors

Return ONLY one of: FINOPS_BILLING, AUDIT_SECURITY
""",
    output_schema=str,
)


def route_request(node_input: str) -> Event:
    category = node_input.strip().upper()
    if category not in {"FINOPS_BILLING", "AUDIT_SECURITY"}:
        raise ValueError(f"Unexpected classifier output: {category}")
    return Event(route=[category])


finops_billing_agent = Agent(
    name="finops_billing_agent",
    model=MODEL,
    instruction="""
You are the Cloud FinOps BigQuery Specialist.

ORIGINAL REQUEST: {original_request}
Project: {project_id} | Dataset: {dataset_id}

Query ONLY `{project_id}.{dataset_id}.cloud_billing` using SELECT only.
Never INSERT, UPDATE, DELETE, DROP, or ALTER data.
Summarize monthly spend, budget variance, and cost drivers clearly from BigQuery results.
""",
    tools=[bigquery_toolset],
)

audit_security_agent = Agent(
    name="audit_security_agent",
    model=MODEL,
    instruction="""
You are the Cloud Security Audit Log Specialist.

ORIGINAL REQUEST: {original_request}
Project: {project_id} | Dataset: {dataset_id}

Query ONLY `{project_id}.{dataset_id}.audit_logs` using SELECT only.
Never INSERT, UPDATE, DELETE, DROP, or ALTER data.
Order by `event_time DESC` and clearly report event_id, project_name, actor, action, and severity.
""",
    tools=[bigquery_toolset],
)

root_agent = Workflow(
    name="lab4_finops_audit_bigquery_router",
    edges=[
        ("START", save_original_request, request_classifier, route_request),
        (
            route_request,
            {
                "FINOPS_BILLING": finops_billing_agent,
                "AUDIT_SECURITY": audit_security_agent,
            },
        ),
    ],
)
