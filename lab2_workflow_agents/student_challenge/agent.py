"""
Lab 2 Student Challenge: Build a Parallel -> Join -> Synthesize Workflow (ADK V2)

Target Graph:
                          START
                            │
             ┌──────────────┴──────────────┐
             ▼                             ▼
    exchange_info_agent          exchange_products_agent
   (output_key="exchange_info") (output_key="exchange_products")
             └──────────────┬──────────────┘
                            ▼
                      exchange_join  (JoinNode)
                            │
                            ▼
                   briefing_synthesizer

Complete TODO 1 and TODO 2 below!
"""

from google.adk import Agent, Workflow
from google.adk.workflow import JoinNode

from .tools import (
    get_exchange_details,
    list_products_by_exchange,
)

MODEL_NAME = "gemini-2.5-flash"

# ============================================================
# TODO 1: Complete the two parallel specialist agents
#   - Add `tools=[get_exchange_details]` and `output_key="exchange_info"`
#   - Add `tools=[list_products_by_exchange]` and `output_key="exchange_products"`
# ============================================================

exchange_info_agent = Agent(
    name="exchange_info_agent",
    model=MODEL_NAME,
    description="Fetches CME exchange name, location, and description.",
    instruction="""
Extract the exchange code (CME, CBOT, NYMEX, or COMEX) from the user's request
and call `get_exchange_details`. Return the factual details concisely.
""",
    tools=[
        # TODO 1A: Register get_exchange_details
    ],
    # TODO 1B: Add output_key="exchange_info"
)

exchange_products_agent = Agent(
    name="exchange_products_agent",
    model=MODEL_NAME,
    description="Lists futures product symbols traded on a CME exchange.",
    instruction="""
Extract the exchange code (CME, CBOT, NYMEX, or COMEX) from the user's request
and call `list_products_by_exchange`. Return the product list concisely.
""",
    tools=[
        # TODO 1C: Register list_products_by_exchange
    ],
    # TODO 1D: Add output_key="exchange_products"
)

# JoinNode waits for BOTH parallel agents before running the synthesizer
exchange_join = JoinNode(name="exchange_join")

# Provided Synthesizer (reads both state keys)
briefing_synthesizer = Agent(
    name="briefing_synthesizer",
    model=MODEL_NAME,
    description="Combines parallel exchange findings into one executive summary.",
    instruction="""
Create a concise CME Exchange Briefing using ONLY the facts below:

EXCHANGE DETAILS:
{exchange_info?}

TRADED PRODUCTS:
{exchange_products?}

Include:
- Exchange Name & Location
- Overview Description
- Traded Product Symbols
- Disclaimer: Simulated training data (read-only).

If the exchange was not found, state that clearly without inventing details.
""",
)

# ============================================================
# TODO 2: Wire the ADK V2 Workflow edges:
#   ("START", (exchange_info_agent, exchange_products_agent), exchange_join, briefing_synthesizer)
# ============================================================

root_agent = Workflow(
    name="cme_exchange_briefing_workflow",
    edges=[
        # TODO 2: Replace the placeholder edge below with the parallel fan-out -> join -> synthesizer chain
        ("START", briefing_synthesizer),
    ],
)
