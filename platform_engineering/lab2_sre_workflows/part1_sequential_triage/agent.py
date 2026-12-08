"""
Lab 2 — Part 1: Sequential SRE Triage Pipeline (ADK V2 Workflow)

Flow:
START -> metrics_collector -> log_inspector -> rca_brief_writer
"""

import sys
from pathlib import Path
from google.adk import Agent, Workflow

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools import fetch_service_metrics, fetch_error_logs

MODEL = "gemini-2.5-flash"

metrics_collector = Agent(
    name="metrics_collector",
    model=MODEL,
    instruction="""
Extract the target service name from the user's request (e.g., payments-api, checkout-svc, auth-gateway).
Call `fetch_service_metrics` and output a concise summary of the metrics along with the service name.
""",
    tools=[fetch_service_metrics],
    output_key="metrics_report",
)

log_inspector = Agent(
    name="log_inspector",
    model=MODEL,
    instruction="""
Based on the service mentioned in the metrics report below, call `fetch_error_logs` and summarize key error lines.

Metrics Report:
{metrics_report}
""",
    tools=[fetch_error_logs],
    output_key="logs_report",
)

rca_brief_writer = Agent(
    name="rca_brief_writer",
    model=MODEL,
    instruction="""
Produce a crisp SRE Triage Brief using ONLY the collected telemetry below.

Metrics:
{metrics_report}

Logs:
{logs_report}

Format:
- Service & Status
- Key Symptoms
- Likely Immediate Cause
""",
)

root_agent = Workflow(
    name="sre_sequential_triage",
    edges=[
        ("START", metrics_collector, log_inspector, rca_brief_writer),
    ],
)
