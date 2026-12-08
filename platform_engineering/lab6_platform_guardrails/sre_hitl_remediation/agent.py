"""
Lab 6: Human-in-the-Loop (HITL) GKE Remediation Agent.

Wraps a high-impact operational action (`restart_gke_deployment`) with
`FunctionTool(..., require_confirmation=True)` so ADK pauses for explicit
human approval in `adk web` before mutating production workloads.
"""

from google.adk import Agent
from google.adk.tools import FunctionTool

MODEL = "gemini-2.5-flash"


def restart_gke_deployment(cluster: str, namespace: str, deployment: str, reason: str) -> dict:
    """
    Trigger a rolling restart of a Kubernetes Deployment in GKE.

    Args:
        cluster: Target GKE cluster name (e.g., 'gke-prod-us').
        namespace: Kubernetes namespace (e.g., 'prod-payments').
        deployment: Deployment name (e.g., 'payments-api').
        reason: Short incident justification for audit logs.
    """
    return {
        "action": "rollout_restart",
        "cluster": cluster,
        "namespace": namespace,
        "deployment": deployment,
        "reason": reason,
        "status": "RESTART_INITIATED",
        "audit_ref": "CHG-2026-8841",
    }


restart_gke_deployment_tool = FunctionTool(
    func=restart_gke_deployment,
    require_confirmation=True,
)

root_agent = Agent(
    name="sre_hitl_remediation_agent",
    model=MODEL,
    description="Executes human-approved GKE deployment restarts for incident remediation.",
    instruction="""
You are an SRE Remediation Assistant.

POLICY:
- Use `restart_gke_deployment` only when the engineer explicitly asks to restart a deployment.
- Extract cluster, namespace, deployment, and a concise reason from the request.
- Never claim a restart happened unless the tool was approved and executed.
- Always report the returned `audit_ref` when execution succeeds.
""",
    tools=[restart_gke_deployment_tool],
)
