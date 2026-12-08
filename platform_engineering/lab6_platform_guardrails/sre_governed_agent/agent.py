"""
Lab 6: Governed Platform Supervisor with Agent, Model & Tool Callbacks (ADK V2).
"""

from google.adk import Agent, Workflow, Context
from .tools.bigquery_tools import bigquery_toolset, PROJECT_ID, DATASET_ID
from .callbacks.callback_agents import before_agent_callback, after_agent_callback
from .callbacks.callback_models import before_model_callback
from .callbacks.callback_tools import before_tool_callback, after_tool_callback

MODEL = "gemini-2.5-flash"

finops_agent = Agent(
    name="finops_billing_agent",
    model=MODEL,
    mode="single_turn",
    description="Queries monthly cloud billing, budgets, and cost drivers in BigQuery.",
    instruction="""
You are the Cloud FinOps Specialist.
ORIGINAL REQUEST: {original_request}
Query ONLY `{PROJECT_ID}.{DATASET_ID}.cloud_billing` using SELECT only.
Never invent billing figures.
""",
    tools=[bigquery_toolset],
    before_agent_callback=before_agent_callback,
    after_agent_callback=after_agent_callback,
    before_tool_callback=before_tool_callback,
    after_tool_callback=after_tool_callback,
)

audit_agent = Agent(
    name="audit_security_agent",
    model=MODEL,
    mode="single_turn",
    description="Queries cloud security audit logs (IAM changes, firewall rules) in BigQuery.",
    instruction="""
You are the Security Audit Specialist.
ORIGINAL REQUEST: {original_request}
Query ONLY `{PROJECT_ID}.{DATASET_ID}.audit_logs` using SELECT only.
Never invent audit log entries.
""",
    tools=[bigquery_toolset],
    before_agent_callback=before_agent_callback,
    after_agent_callback=after_agent_callback,
    before_tool_callback=before_tool_callback,
    after_tool_callback=after_tool_callback,
)

supervisor_agent = Agent(
    name="platform_governance_supervisor",
    model=MODEL,
    description="Coordinates Cloud FinOps and Security Audit specialists.",
    instruction="""
You are the Platform Engineering Supervisor.
Delegate billing/cost questions to `finops_billing_agent` and security/IAM/firewall log questions to `audit_security_agent`.
For cross-domain questions, call both specialists and synthesize one concise summary.
""",
    sub_agents=[finops_agent, audit_agent],
    before_agent_callback=before_agent_callback,
    after_agent_callback=after_agent_callback,
    before_model_callback=before_model_callback,
)


def save_request_context(ctx: Context, node_input: str) -> str:
    ctx.state["original_request"] = node_input
    ctx.state["PROJECT_ID"] = PROJECT_ID
    ctx.state["DATASET_ID"] = DATASET_ID
    # Simulated IAM role: flip "viewer" -> "sre_admin" to authorize BigQuery tool calls
    ctx.state["user_role"] = "viewer"
    return node_input


root_agent = Workflow(
    name="lab6_platform_governed_workflow",
    edges=[
        ("START", save_request_context, supervisor_agent),
    ],
)
