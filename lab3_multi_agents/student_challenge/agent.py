"""
Lab 3 Student Challenge: CME Exchange Conditional Routing Workflow (ADK V2)

Target Flow:
  START
    │
    ▼
  save_original_request (writes ctx.state["original_request"])
    │
    ▼
  request_classifier (EXCHANGE_INFO | PRODUCT_LIST | GENERAL_EXCHANGE)
    │
    ▼
  route_request (returns Event(route=[category]))
    ├── EXCHANGE_INFO    ──► exchange_info_agent    (tools: [get_exchange_details])
    ├── PRODUCT_LIST     ──► product_list_agent     (tools: [list_products_by_exchange])
    └── GENERAL_EXCHANGE ──► general_exchange_agent (no tools)

Complete TODO 1 through TODO 4 below!
"""

from google.adk import Agent, Workflow, Event, Context

from .tools import get_exchange_details, list_products_by_exchange

MODEL = "gemini-2.5-flash"


# ============================================================
# TODO 1: Save the original user request into workflow state
#   - Set ctx.state["original_request"] = node_input
#   - Return node_input so the classifier receives it
# ============================================================

def save_original_request(ctx: Context, node_input: str) -> str:
    # TODO 1: Save node_input into ctx.state["original_request"]
    return node_input


# ============================================================
# Provided Request Classifier (Outputs ONE exact route string)
# ============================================================

request_classifier = Agent(
    name="request_classifier",
    model=MODEL,
    instruction="""
Classify the user's CME exchange question into EXACTLY ONE category:

- EXCHANGE_INFO: asking about an exchange's full name, location, or description (CME, CBOT, NYMEX, COMEX).
- PRODUCT_LIST: asking which products or symbols trade on a specific exchange.
- GENERAL_EXCHANGE: general greetings or broad questions not targeting a specific exchange lookup.

Return ONLY one of these exact strings:
EXCHANGE_INFO
PRODUCT_LIST
GENERAL_EXCHANGE
""",
    output_schema=str,
)


# ============================================================
# TODO 2: Implement the deterministic router function
#   - Normalize category = node_input.strip().upper()
#   - Return Event(route=[category])
# ============================================================

def route_request(node_input: str) -> Event:
    # TODO 2: Normalize node_input (`category = node_input.strip().upper()`)
    #         and return `Event(route=[category])`
    return Event(route=["GENERAL_EXCHANGE"])


# ============================================================
# TODO 3: Register the right tool on each specialist agent
# ============================================================

exchange_info_agent = Agent(
    name="exchange_info_agent",
    model=MODEL,
    instruction="""
You are the CME Exchange Information Specialist.
Original user request: {original_request?}

Extract the exchange code (CME, CBOT, NYMEX, or COMEX) and call `get_exchange_details`.
Return Exchange Name, Location, and Description concisely. Never invent data.
""",
    tools=[
        # TODO 3A: Register get_exchange_details
    ],
)

product_list_agent = Agent(
    name="product_list_agent",
    model=MODEL,
    instruction="""
You are the CME Product Catalog Specialist.
Original user request: {original_request?}

Extract the exchange code (CME, CBOT, NYMEX, or COMEX) and call `list_products_by_exchange`.
List the traded product symbols clearly. Never invent data.
""",
    tools=[
        # TODO 3B: Register list_products_by_exchange
    ],
)

general_exchange_agent = Agent(
    name="general_exchange_agent",
    model=MODEL,
    instruction="""
You are the CME Group General Exchange Assistant.
Original user request: {original_request?}

Give a brief, helpful reply and mention you can look up details or products
for CME, CBOT, NYMEX, and COMEX.
""",
)


# ============================================================
# TODO 4: Wire the Conditional Workflow Edges
#   Edge 1: ("START", save_original_request, request_classifier, route_request)
#   Edge 2: (route_request, {
#               "EXCHANGE_INFO": exchange_info_agent,
#               "PRODUCT_LIST": product_list_agent,
#               "GENERAL_EXCHANGE": general_exchange_agent,
#           })
# ============================================================

root_agent = Workflow(
    name="cme_exchange_conditional_routing",
    edges=[
        # TODO 4: Replace this placeholder edge with Edge 1 and Edge 2 above
        ("START", general_exchange_agent),
    ],
)
