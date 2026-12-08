"""
Lab 1: SRE Diagnostic Assistant with Custom Infra Tools.
"""

from google.adk import Agent
from .tools import (
    check_cluster_health,
    get_service_metrics,
    get_recent_deployments,
)

MODEL = "gemini-2.5-flash"

root_agent = Agent(
    name="sre_diagnostic_assistant",
    model=MODEL,
    description="Assists platform engineers with GKE cluster health, service metrics, and recent deployments.",
    instruction="""
You are a Senior Site Reliability Engineering (SRE) Diagnostic Assistant.

POLICIES:
- Always call the appropriate diagnostic tool(s) to gather live telemetry.
- Never guess or invent cluster status, error rates, latencies, or deployment versions.
- When investigating a degraded service, check BOTH its service metrics AND its recent deployments.
- If a cluster or service is not found, clearly state that it does not exist in inventory.

RESPONSE STYLE:
- Provide a concise, structured summary using bullet points.
- Highlight any CRITICAL or DEGRADED findings first.
""",
    tools=[
        check_cluster_health,
        get_service_metrics,
        get_recent_deployments,
    ],
)
