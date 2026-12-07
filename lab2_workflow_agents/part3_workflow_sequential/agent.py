"""
Lab 2 - Part 3: Modern ADK V2 Workflow (Sequential Flow)

Replaces deprecated `SequentialAgent` with `Workflow(edges=[...])`.

Flow:
  START ──► product_lookup_agent ──► incident_lookup_agent ──► briefing_writer_agent
"""

import sys
from pathlib import Path

from google.adk import Agent, Workflow

_LAB_DIR = str(Path(__file__).resolve().parent.parent)
if _LAB_DIR not in sys.path:
    sys.path.insert(0, _LAB_DIR)

from tools import get_product_details, list_incidents_by_product

MODEL_NAME = "gemini-2.5-flash"

# Step 1: Resolve product details
product_lookup_agent = Agent(
    name="product_lookup_agent",
    model=MODEL_NAME,
    description="Looks up CME futures product metadata for a requested symbol.",
    instruction="""
Identify the CME product symbol (ES, NQ, CL, or GC) from the user's request
and call `get_product_details`.
Return the factual product details clearly (symbol, name, exchange, contract size,
trading status, and primary support team). Never invent data.
""",
    tools=[get_product_details],
    output_key="product_info",
)

# Step 2: Check incidents for that product
incident_lookup_agent = Agent(
    name="incident_lookup_agent",
    model=MODEL_NAME,
    description="Checks active or historical incidents for the resolved CME product.",
    instruction="""
Product information retrieved in Step 1:
{product_info}

Extract the product symbol from above and call `list_incidents_by_product`.
Summarize any incidents found (Ticket ID, Title, Priority, Status, Assigned Team).
If no incidents exist, state that explicitly.
""",
    tools=[list_incidents_by_product],
    output_key="incident_info",
)

# Step 3: Write the final structured CME Support Briefing
briefing_writer_agent = Agent(
    name="briefing_writer_agent",
    model=MODEL_NAME,
    description="Formats product and incident findings into a concise CME Support Briefing.",
    instruction="""
Combine the gathered findings into ONE concise CME Support Briefing:

PRODUCT DETAILS:
{product_info}

INCIDENT REPORT:
{incident_info}

Include:
1. Product Summary
2. Active Incidents
3. Recommended Support Team Contact
4. Disclaimer: Simulated training data (read-only).

Do NOT invent any facts not present above.
""",
)

# Modern ADK V2 Sequential Workflow (replaces deprecated SequentialAgent)
root_agent = Workflow(
    name="cme_workflow_sequential",
    edges=[
        (
            "START",
            product_lookup_agent,
            incident_lookup_agent,
            briefing_writer_agent,
        ),
    ],
)
