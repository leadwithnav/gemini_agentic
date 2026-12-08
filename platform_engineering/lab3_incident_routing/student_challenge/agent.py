"""
Lab 3 Student Challenge — Conditional Cloud Platform Ticket Router (ADK V2)

Routes:
- IAM_ACCESS       -> iam_specialist (inspect_project_iam)
- NETWORK_FIREWALL -> network_specialist (inspect_vpc_firewall)
- GENERAL_PLATFORM -> general_platform_agent (no tools)

Complete TODOs 1–4 below.
"""

from google.adk import Agent, Workflow, Event, Context
from .tools import inspect_project_iam, inspect_vpc_firewall

MODEL = "gemini-2.5-flash"


def save_original_request(ctx: Context, node_input: str) -> str:
    # TODO 1: Preserve node_input in ctx.state["original_request"]
    return node_input


ticket_classifier = Agent(
    name="ticket_classifier",
    model=MODEL,
    instruction="""
Classify the platform ticket into ONE exact label:
- IAM_ACCESS: IAM roles, project admins, service accounts, permissions
- NETWORK_FIREWALL: VPC networks, firewall rules, ingress ports, SSH access
- GENERAL_PLATFORM: greetings or general questions about what this assistant does

Return ONLY one of: IAM_ACCESS, NETWORK_FIREWALL, GENERAL_PLATFORM
""",
    output_schema=str,
)


def route_ticket(node_input: str) -> Event:
    # TODO 2: Normalize node_input, validate against allowed routes, and return Event(route=[category])
    return Event(route=["GENERAL_PLATFORM"])


iam_specialist = Agent(
    name="iam_specialist",
    model=MODEL,
    instruction="You are the Cloud IAM Specialist. ORIGINAL REQUEST: {original_request}. Use your tool to inspect IAM bindings.",
    tools=[
        # TODO 3A: Register inspect_project_iam
    ],
)

network_specialist = Agent(
    name="network_specialist",
    model=MODEL,
    instruction="You are the Cloud Network Security Specialist. ORIGINAL REQUEST: {original_request}. Use your tool to inspect VPC firewall rules.",
    tools=[
        # TODO 3B: Register inspect_vpc_firewall
    ],
)

general_platform_agent = Agent(
    name="general_platform_agent",
    model=MODEL,
    instruction="You are a helpful Cloud Platform assistant. Explain that you can inspect GCP IAM permissions and VPC firewall rules.",
)

root_agent = Workflow(
    name="cloud_ticket_conditional_router",
    edges=[
        # TODO 4: Wire START -> save_original_request -> ticket_classifier -> route_ticket -> {3 branches}
        ("START", general_platform_agent),
    ],
)
