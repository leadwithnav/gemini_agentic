"""
Lab 3 - Part 2: Request Classifier & Conditional Routing (ADK V2)

Concept:
1. An LLM classifier outputs ONE exact category label (`output_schema=str`).
2. A deterministic Python router converts that label into `Event(route=[category])`.
3. Workflow edges execute ONLY the matching branch.

Flow:
  START ──► request_classifier ──► route_request
                                       ├── INCIDENT_SUPPORT      ──► incident_branch
                                       ├── MARKET_STATUS_SUPPORT ──► market_status_branch
                                       └── PRODUCT_SUPPORT       ──► product_branch
"""

from google.adk import Agent, Workflow, Event

MODEL = "gemini-2.5-flash"


# ============================================================
# 1. REQUEST CLASSIFIER (LLM DECIDES THE CATEGORY)
# ============================================================

request_classifier = Agent(
    name="request_classifier",
    model=MODEL,
    instruction="""
Classify the incoming CME support request into EXACTLY ONE category:

- INCIDENT_SUPPORT: existing incidents, reported issues, support tickets, or problems.
- MARKET_STATUS_SUPPORT: current trading status, halted markets, or whether a product is trading.
- PRODUCT_SUPPORT: product specs, contract size, exchange, or general futures info.

Return ONLY one of these exact strings:
INCIDENT_SUPPORT
MARKET_STATUS_SUPPORT
PRODUCT_SUPPORT
""",
    output_schema=str,
)


# ============================================================
# 2. DETERMINISTIC ROUTER (CONVERTS LABEL -> GRAPH ROUTE)
# ============================================================

def route_request(node_input: str) -> Event:
    """Convert the classifier's label into a conditional graph route."""
    category = node_input.strip().upper()
    return Event(route=[category])


# ============================================================
# 3. CONDITIONAL BRANCH HANDLERS (ONLY ONE EXECUTES!)
# ============================================================

def incident_branch(node_input: str) -> Event:
    return Event(
        message=(
            "[ROUTED TO: INCIDENT_SUPPORT]\n"
            f"Input received by branch: '{node_input}'\n"
            "Next in Part 3: we will preserve {original_request} in state so "
            "an incident specialist agent can look up the ticket automatically!"
        )
    )


def market_status_branch(node_input: str) -> Event:
    return Event(
        message=(
            "[ROUTED TO: MARKET_STATUS_SUPPORT]\n"
            f"Input received by branch: '{node_input}'\n"
            "Next in Part 3: we will preserve {original_request} in state so "
            "a market status specialist agent can query live status automatically!"
        )
    )


def product_branch(node_input: str) -> Event:
    return Event(
        message=(
            "[ROUTED TO: PRODUCT_SUPPORT]\n"
            f"Input received by branch: '{node_input}'\n"
            "Next in Part 3: we will preserve {original_request} in state so "
            "a product specialist agent can fetch contract specs automatically!"
        )
    )


# ============================================================
# 4. ROOT CONDITIONAL WORKFLOW
# ============================================================

root_agent = Workflow(
    name="part2_classifier_routing",
    edges=[
        ("START", request_classifier, route_request),
        (
            route_request,
            {
                "INCIDENT_SUPPORT": incident_branch,
                "MARKET_STATUS_SUPPORT": market_status_branch,
                "PRODUCT_SUPPORT": product_branch,
            },
        ),
    ],
)
