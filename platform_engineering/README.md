# Platform Engineering Track — Agentic AI with Google ADK

A hands-on 7-lab curriculum designed specifically for **Platform Engineers, SREs, Cloud Infrastructure, and DevOps teams** using **Google ADK (V2)**, **BigQuery**, **FastMCP**, and **Vertex AI**.

## Lab Roadmap

| Lab | Folder | Focus | Key ADK Concepts |
| :--- | :--- | :--- | :--- |
| **Lab 0** | `lab0_platform_setup/` | Environment Setup & First SRE Agent | `venv`, `gcloud auth`, Vertex AI `.env`, `adk create`, `adk run`, `adk web` |
| **Lab 1** | `lab1_infra_tools_agent/` | SRE Diagnostic Agent | Custom Python tools, docstrings as tool contracts, structured dict responses |
| **Lab 2** | `lab2_sre_workflows/` | Sequential & Parallel Incident Triage | ADK V2 `Workflow`, parallel fan-out, `JoinNode`, `output_key`, runtime Graph |
| **Lab 3** | `lab3_incident_routing/` | Conditional SRE Alert Router | `Context` (`ctx.state`), classifier agent, `Event(route=[...])`, conditional edges |
| **Lab 4** | `lab4_finops_bigquery/` | FinOps Billing & Audit Log Agents | `BigQueryToolset`, `WriteMode.BLOCKED`, `tool_filter`, deterministic table coordinates |
| **Lab 5** | `lab5_platform_mcp_server/` | Platform Ops MCP Server + Hybrid Agent | `FastMCP` (Streamable HTTP), `@mcp.tool()`, `McpToolset` + `BigQueryToolset` |
| **Lab 6** | `lab6_platform_guardrails/` | Platform Guardrails & HITL Remediation | `before_agent`, `before_model`, `before_tool`, `after_tool`, `require_confirmation=True` |

## Quick Start
1. Open `lab0_platform_setup/Lab0.html` in your browser to complete one-time environment setup.
2. Follow `Lab1.html` through `Lab6.html` in order — each lab includes runnable examples plus a hands-on **Student Challenge**.
