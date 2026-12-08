"""
Lab 3 — Part 2: Alert Classifier & Conditional Routing (ADK V2)

Demonstrates `request_classifier` + `route_request` returning `Event(route=[category])`
so ONLY the matching operational branch executes.
"""

from google.adk import Agent, Workflow, Event

MODEL = "gemini-2.5-flash"

alert_classifier = Agent(
    name="alert_classifier",
    model=MODEL,
    instruction="""
Classify the incoming platform engineering request into ONE exact label:
- KUBERNETES_OPS (pods, GKE, OOMKilled, CrashLoopBackOff, deployments)
- DATABASE_OPS (Cloud SQL, PostgreSQL, connection pools, DB CPU)
- FINOPS_COST (cloud billing, spend spikes, budgets, idle disks)

Return ONLY the single label.
""",
    output_schema=str,
)


def route_alert(node_input: str) -> Event:
    """Emit an ADK V2 routing event matching one conditional branch."""
    category = node_input.strip().upper()
    allowed = {"KUBERNETES_OPS", "DATABASE_OPS", "FINOPS_COST"}
    if category not in allowed:
        raise ValueError(f"Unexpected category: {category}")
    return Event(route=[category])


k8s_handler = Agent(name="k8s_handler", model=MODEL, instruction="Respond with: '[ROUTED TO KUBERNETES_OPS] Ready to inspect GKE pods and deployments.'")
db_handler = Agent(name="db_handler", model=MODEL, instruction="Respond with: '[ROUTED TO DATABASE_OPS] Ready to inspect Cloud SQL health and pools.'")
finops_handler = Agent(name="finops_handler", model=MODEL, instruction="Respond with: '[ROUTED TO FINOPS_COST] Ready to analyze cloud spend and budgets.'")

root_agent = Workflow(
    name="part2_sre_alert_router",
    edges=[
        ("START", alert_classifier, route_alert),
        (
            route_alert,
            {
                "KUBERNETES_OPS": k8s_handler,
                "DATABASE_OPS": db_handler,
                "FINOPS_COST": finops_handler,
            },
        ),
    ],
)
