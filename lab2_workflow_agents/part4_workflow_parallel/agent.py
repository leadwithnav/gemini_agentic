"""
Lab 2 - Part 4: Modern ADK V2 Workflow (Parallel Fan-Out -> JoinNode -> Gather)

Replaces deprecated `ParallelAgent` + `SequentialAgent` with a single `Workflow`
using a parallel tuple + `JoinNode`.

Flow:
                       START
                         │
        ┌────────────────┼────────────────┐
        ▼                ▼                ▼
  product_spec     market_status    incident_check
        └────────────────┼────────────────┘
                         ▼
                 health_check_join  (JoinNode waits for all 3 branches)
                         │
                         ▼
              health_report_synthesizer
"""

import sys
from pathlib import Path

from google.adk import Agent, Workflow
from google.adk.workflow import JoinNode

_LAB_DIR = str(Path(__file__).resolve().parent.parent)
if _LAB_DIR not in sys.path:
    sys.path.insert(0, _LAB_DIR)

from tools import (
    get_product_details,
    get_market_status,
    list_incidents_by_product,
)

MODEL_NAME = "gemini-2.5-flash"

# Branch A: Product specifications
product_spec_agent = Agent(
    name="product_spec_agent",
    model=MODEL_NAME,
    description="Fetches CME contract specifications and support team.",
    instruction="""
Extract the CME product symbol (ES, NQ, CL, or GC) from the user's request
and call `get_product_details`. Return the factual result concisely.
""",
    tools=[get_product_details],
    output_key="product_details",
)

# Branch B: Operational market status
market_status_agent = Agent(
    name="market_status_agent",
    model=MODEL_NAME,
    description="Fetches simulated TRADING/HALTED market status.",
    instruction="""
Extract the CME product symbol (ES, NQ, CL, or GC) from the user's request
and call `get_market_status`. Return the current trading status concisely.
""",
    tools=[get_market_status],
    output_key="market_status",
)

# Branch C: Incident tickets
incident_check_agent = Agent(
    name="incident_check_agent",
    model=MODEL_NAME,
    description="Fetches all support incidents for the product.",
    instruction="""
Extract the CME product symbol (ES, NQ, CL, or GC) from the user's request
and call `list_incidents_by_product`. Summarize any tickets found concisely.
""",
    tools=[list_incidents_by_product],
    output_key="incident_report",
)

# JoinNode: Waits for all 3 parallel branches to finish before continuing
health_check_join = JoinNode(name="health_check_join")

# Gather: Synthesize all 3 parallel outputs into one executive report
health_report_synthesizer = Agent(
    name="health_report_synthesizer",
    model=MODEL_NAME,
    description="Merges parallel investigation outputs into a single 360° CME Health Check.",
    instruction="""
Merge these 3 parallel investigation results into ONE clean 360° Health Check Report:

1. PRODUCT SPECS:
{product_details}

2. MARKET STATUS:
{market_status}

3. INCIDENTS:
{incident_report}

Include:
- Overall Health Indicator (HEALTHY if TRADING with no OPEN/INVESTIGATING incidents, ATTENTION REQUIRED otherwise)
- Key Product Specs & Assigned Support Team
- Current Trading Status & Active Incidents
- Disclaimer: Simulated training data (read-only).

Base every fact strictly on the outputs above.
""",
)

# Modern ADK V2 Parallel + Sequential Workflow (replaces ParallelAgent + SequentialAgent)
root_agent = Workflow(
    name="cme_workflow_parallel",
    edges=[
        (
            "START",
            (
                product_spec_agent,
                market_status_agent,
                incident_check_agent,
            ),
            health_check_join,
            health_report_synthesizer,
        ),
    ],
)
