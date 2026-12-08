"""
Lab 6 Student Challenge — Governed Cloud Infrastructure Operations Agent.

Complete the TODOs below to attach agent and tool callbacks to `infra_ops_agent`.
"""

from google.adk import Agent, Workflow, Context
from .tools.infra_tools import get_cluster_nodes, scale_deployment
from .callbacks.callback_agents import before_agent_callback, after_agent_callback
from .callbacks.callback_tools import before_tool_callback, after_tool_callback

MODEL = "gemini-2.5-flash"


def save_request_context(ctx: Context, node_input: str) -> str:
    ctx.state["original_request"] = node_input
    # Try testing with "platform_dev", "sre_admin", and "viewer"
    ctx.state["user_role"] = "platform_dev"
    return node_input


infra_ops_agent = Agent(
    name="infra_ops_agent",
    model=MODEL,
    instruction="""
You are a Cloud Infrastructure Operations Assistant.
ORIGINAL REQUEST: {original_request}
Use `get_cluster_nodes` to inspect cluster readiness and `scale_deployment` to scale workloads.
If a tool call returns BLOCKED, explain the exact policy error clearly to the engineer.
""",
    tools=[get_cluster_nodes, scale_deployment],
    # TODO 3A: Attach before_agent_callback and after_agent_callback
    # TODO 3B: Attach before_tool_callback and after_tool_callback
)

root_agent = Workflow(
    name="lab6_challenge_infra_guardrails",
    edges=[
        ("START", save_request_context, infra_ops_agent),
    ],
)
