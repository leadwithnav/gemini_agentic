"""
Lab 3 — Part 1: Workflow State & Context (ADK V2)

Demonstrates how a Python workflow node uses `Context` (`ctx.state`) to preserve
the original alert prompt and inject environment metadata before downstream agents run.
"""

from google.adk import Agent, Workflow, Context

MODEL = "gemini-2.5-flash"


def capture_alert_context(ctx: Context, node_input: str) -> str:
    """Save the incoming SRE alert and deterministic platform metadata into workflow state."""
    ctx.state["original_alert"] = node_input
    ctx.state["environment"] = "production-us-central1"
    ctx.state["oncall_team"] = "Platform SRE Primary"
    return node_input


alert_summarizer = Agent(
    name="alert_summarizer",
    model=MODEL,
    instruction="""
You are an SRE On-Call Assistant.

Use the workflow state values injected upstream:
- Original Alert: {original_alert}
- Environment: {environment}
- On-Call Team: {oncall_team}

Produce a 3-bullet intake ticket summary referencing the exact environment and on-call team.
""",
)

root_agent = Workflow(
    name="part1_sre_state_context",
    edges=[
        ("START", capture_alert_context, alert_summarizer),
    ],
)
