"""
Lab 2 - Part 2: ParallelAgent + Synthesizer (360° CME Product Health Check)

Flow (Fan-Out / Gather):
                      User Request
                           ↓
         ┌─────────────────┼─────────────────┐
         ▼                 ▼                 ▼
  product_spec_agent  market_status_agent  incident_check_agent   (ParallelAgent)
  (product_details)     (market_status)      (incident_report)
         └─────────────────┼─────────────────┘
                           ▼
              health_report_synthesizer                           (SequentialAgent)
"""

import sys
from pathlib import Path

from google.adk.agents import Agent, ParallelAgent, SequentialAgent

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
    description="Fetches live simulated TRADING/HALTED market status.",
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

# Fan-Out: Execute all 3 independent checks concurrently
parallel_health_checks = ParallelAgent(
    name="parallel_health_checks",
    description="Runs product specs, market status, and incident lookups concurrently.",
    sub_agents=[
        product_spec_agent,
        market_status_agent,
        incident_check_agent,
    ],
)

# Gather: Synthesize all 3 parallel outputs into one executive report
health_report_synthesizer = Agent(
    name="health_report_synthesizer",
    model=MODEL_NAME,
    description="Merges parallel investigation outputs into a single 360° CME Health Check.",
    instruction="""
You are the CME Support Desk Synthesizer.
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

# Root Pipeline: Parallel Fan-Out -> Sequential Gather
root_agent = SequentialAgent(
    name="cme_parallel_health_check_pipeline",
    description="Runs 3 CME checks in parallel, then synthesizes a unified health report.",
    sub_agents=[
        parallel_health_checks,
        health_report_synthesizer,
    ],
)
