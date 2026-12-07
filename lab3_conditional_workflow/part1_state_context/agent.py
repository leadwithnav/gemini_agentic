"""
Lab 3 - Part 1: Workflow State & Context (ADK V2)

Concept:
A Python workflow node receives `(ctx: Context, node_input: str)`,
writes values into shared workflow state (`ctx.state[...]`),
and passes the input forward so downstream agents can read `{key}` placeholders.

Flow:
  START ──► save_request_context (writes ctx.state) ──► product_support_agent (reads {original_request})
"""

import sys
from pathlib import Path

from google.adk import Agent, Workflow, Context

_LAB_DIR = str(Path(__file__).resolve().parent.parent)
if _LAB_DIR not in sys.path:
    sys.path.insert(0, _LAB_DIR)

from tools import get_product_details

MODEL = "gemini-2.5-flash"


# ============================================================
# 1. PYTHON WORKFLOW NODE: WRITE TO SHARED STATE VIA CONTEXT
# ============================================================

def save_request_context(ctx: Context, node_input: str) -> str:
    """Save the user's request and desk metadata into shared workflow state."""
    ctx.state["original_request"] = node_input
    ctx.state["support_desk"] = "CME Internal Product Support Desk"
    ctx.state["access_mode"] = "READ-ONLY"
    return node_input


# ============================================================
# 2. DOWNSTREAM AGENT: READ FROM STATE USING {key} PLACEHOLDERS
# ============================================================

product_support_agent = Agent(
    name="product_support_agent",
    model=MODEL,
    instruction="""
You belong to: {support_desk} (Mode: {access_mode}).

The ORIGINAL USER REQUEST saved in workflow state is:
{original_request}

Steps:
1. Extract the CME product symbol (ES, NQ, CL, or GC) from {original_request}.
2. Call `get_product_details` for that symbol.
3. Return a concise summary (Product Name, Exchange, Contract Size, Status, Support Team).
4. Mention that this response is from {support_desk} in {access_mode} mode.

Never invent data. If the symbol is unknown, state what the tool returned.
""",
    tools=[get_product_details],
)


# ============================================================
# 3. ROOT WORKFLOW
# ============================================================

root_agent = Workflow(
    name="part1_state_context",
    edges=[
        ("START", save_request_context, product_support_agent),
    ],
)
