"""
Lab 5: Hybrid Platform Engineering Agent (MCP Server + BigQuery, ADK V2)

Routes:
- LIVE_ALERTS    -> Custom Platform Ops MCP Server (http://127.0.0.1:8002/mcp)
- FINOPS_BILLING -> BigQuery (platform_ops.cloud_billing)
- AUDIT_SECURITY -> BigQuery (platform_ops.audit_logs)
"""

from google.adk import Agent, Workflow, Event, Context
from .tools import ops_mcp_toolset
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
- LIVE_ALERTS: firing alerts, PagerDuty tickets (ALT-501), active outages, runbooks
- FINOPS_BILLING: cloud spend, budgets, cost drivers, over-budget projects
- AUDIT_SECURITY: IAM changes, firewall audit logs, security events

Return ONLY one of: LIVE_ALERTS, FINOPS_BILLING, AUDIT_SECURITY
""",
    output_schema=str,
)


def route_request(node_input: str) -> Event:
    category = node_input.strip().upper()
    if category not in {"LIVE_ALERTS", "FINOPS_BILLING", "AUDIT_SECURITY"}:
        raise ValueError(f"Unexpected route: {category}")
    return Event(route=[category])


live_alerts_agent = Agent(
    name="live_alerts_agent",
    model=MODEL,
    instruction="""
You are the Live Incident Alert Specialist connected to the Platform Ops MCP Server.
ORIGINAL REQUEST: {original_request}

Use your MCP tools (`get_alert_by_id`, `get_alerts_by_service`, `list_active_alerts`) to fetch live alert details.
Include alert ID, severity, status, summary, assigned team, and runbook URL. Never invent alert data.
""",
    tools=[ops_mcp_toolset],
)

finops_billing_agent = Agent(
    name="finops_billing_agent",
    model=MODEL,
    instruction="""
You are the Cloud FinOps Specialist.
ORIGINAL REQUEST: {original_request}
Query ONLY `{project_id}.{dataset_id}.cloud_billing` using SELECT only.
""",
    tools=[bigquery_toolset],
)

audit_security_agent = Agent(
    name="audit_security_agent",
    model=MODEL,
    instruction="""
You are the Security Audit Specialist.
ORIGINAL REQUEST: {original_request}
Query ONLY `{project_id}.{dataset_id}.audit_logs` using SELECT only.
""",
    tools=[bigquery_toolset],
)

root_agent = Workflow(
    name="lab5_platform_mcp_bigquery_router",
    edges=[
        ("START", save_original_request, request_classifier, route_request),
        (
            route_request,
            {
                "LIVE_ALERTS": live_alerts_agent,
                "FINOPS_BILLING": finops_billing_agent,
                "AUDIT_SECURITY": audit_security_agent,
            },
        ),
    ],
)
