"""
Lab 2 — Part 2: Parallel SRE Incident Triage with JoinNode (ADK V2 Workflow)

Flow:
                 ┌──► metrics_agent     (metrics_report)    ──┐
START ───────────┼──► logs_agent        (logs_report)       ──┼──► triage_join ──► rca_synthesizer
                 └──► deployment_agent  (deployment_report) ──┘
"""

import sys
from pathlib import Path
from google.adk import Agent, Workflow
from google.adk.workflow import JoinNode

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools import (
    fetch_service_metrics,
    fetch_error_logs,
    fetch_latest_deployment,
)

MODEL = "gemini-2.5-flash"

metrics_agent = Agent(
    name="metrics_agent",
    model=MODEL,
    instruction="Extract the service name from the request and call `fetch_service_metrics`. Summarize results concisely.",
    tools=[fetch_service_metrics],
    output_key="metrics_report",
)

logs_agent = Agent(
    name="logs_agent",
    model=MODEL,
    instruction="Extract the service name from the request and call `fetch_error_logs`. Summarize any errors concisely.",
    tools=[fetch_error_logs],
    output_key="logs_report",
)

deployment_agent = Agent(
    name="deployment_agent",
    model=MODEL,
    instruction="Extract the service name from the request and call `fetch_latest_deployment`. Summarize release and changes concisely.",
    tools=[fetch_latest_deployment],
    output_key="deployment_report",
)

triage_join = JoinNode(name="triage_join")

rca_synthesizer = Agent(
    name="rca_synthesizer",
    model=MODEL,
    instruction="""
You are an Incident Commander writing a Root Cause Analysis (RCA) Executive Brief.
Correlate all 3 parallel telemetry streams below into ONE actionable brief.

Metrics:
{metrics_report}

Logs:
{logs_report}

Latest Deployment:
{deployment_report}

Format:
1. Incident Severity & Service
2. Correlated Evidence (Metrics + Logs + Recent Deployment)
3. Recommended Mitigation (e.g., rollback release if correlated)
""",
)

root_agent = Workflow(
    name="sre_parallel_triage_workflow",
    edges=[
        ("START", (metrics_agent, logs_agent, deployment_agent), triage_join, rca_synthesizer),
    ],
)
