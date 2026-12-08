"""
Lab 2 Student Challenge — Parallel Cloud Posture Audit Workflow (ADK V2)

Goal:
Run `iam_auditor` and `firewall_auditor` in parallel, converge at `audit_join`,
and synthesize a security posture summary in `posture_synthesizer`.

Complete TODOs 1A–1D and TODO 2 below.
"""

from google.adk import Agent, Workflow
from google.adk.workflow import JoinNode
from .tools import audit_iam_posture, audit_firewall_rules

MODEL = "gemini-2.5-flash"

iam_auditor = Agent(
    name="iam_auditor",
    model=MODEL,
    instruction="Extract the GCP project ID from the request and audit its IAM bindings using your tool.",
    tools=[
        # TODO 1A: Register audit_iam_posture
    ],
    # TODO 1B: Set output_key="iam_report"
)

firewall_auditor = Agent(
    name="firewall_auditor",
    model=MODEL,
    instruction="Extract the GCP project ID from the request and audit its firewall rules using your tool.",
    tools=[
        # TODO 1C: Register audit_firewall_rules
    ],
    # TODO 1D: Set output_key="firewall_report"
)

audit_join = JoinNode(name="audit_join")

posture_synthesizer = Agent(
    name="posture_synthesizer",
    model=MODEL,
    instruction="""
Synthesize a concise Cloud Security Posture Report from the two parallel audits below.

IAM Audit:
{iam_report}

Firewall Audit:
{firewall_report}

State overall posture (PASS or FAIL) and list concrete remediation actions for any FAIL findings.
""",
)

root_agent = Workflow(
    name="cloud_posture_parallel_audit",
    edges=[
        # TODO 2: Wire START -> parallel (iam_auditor, firewall_auditor) -> audit_join -> posture_synthesizer
        ("START", posture_synthesizer),
    ],
)
