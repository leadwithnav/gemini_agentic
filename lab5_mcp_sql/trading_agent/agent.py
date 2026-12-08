"""
Lab 5 (SQL): Trading Analytics Agent using Managed Cloud SQL MCP

Connects a Google ADK agent directly to Google Cloud's Managed Read-Only
Cloud SQL MCP Server (https://sqladmin.googleapis.com/mcp/readonly).
"""

import os
from pathlib import Path

import google.auth
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools.mcp_tool.mcp_session_manager import (
    StreamableHTTPConnectionParams,
)
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.auth.transport.requests import Request


# Load lab5_mcp_sql/.env or workspace root .env
_LAB_DIR = Path(__file__).resolve().parents[1]
for candidate in (_LAB_DIR / ".env", *(_p / ".env" for _p in _LAB_DIR.parents)):
    if candidate.exists():
        load_dotenv(dotenv_path=candidate, override=False)
        break


# 1. Google Cloud configuration
INSTANCE_ID = "trading-postgres"
DATABASE_NAME = "trading_db"
MCP_URL = "https://sqladmin.googleapis.com/mcp/readonly"


# 2. Obtain Google Cloud credentials
credentials, detected_project = google.auth.default(
    scopes=[
        "https://www.googleapis.com/auth/cloud-platform",
    ]
)
credentials.refresh(Request())

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT") or detected_project
if not PROJECT_ID:
    raise RuntimeError(
        "Set GOOGLE_CLOUD_PROJECT in .env or run 'gcloud config set project <PROJECT_ID>'."
    )


# 3. Configure the MCP client
cloudsql_tools = McpToolset(
    connection_params=StreamableHTTPConnectionParams(
        url=MCP_URL,
        headers={
            "Authorization": f"Bearer {credentials.token}",
            "x-goog-user-project": PROJECT_ID,
        },
        timeout=60,
    ),
    tool_filter=[
        "list_instances",
        "get_instance",
        "execute_sql_readonly",
    ],
)


# 4. Create the ADK agent
root_agent = Agent(
    name="cloudsql_trading_agent",
    model="gemini-2.5-flash",
    description="Trading analytics agent using Cloud SQL MCP",
    instruction=f"""
You are a trading data analytics assistant.

Project: {PROJECT_ID}
Cloud SQL instance: {INSTANCE_ID}
Database: {DATABASE_NAME}

The trades table contains:
trade_id, product, quantity, price, status, trade_date.

Use the Cloud SQL MCP tools to answer questions.

Generate PostgreSQL SELECT queries when required.

Use execute_sql_readonly to retrieve actual data.

Use IAM database authentication.

Never insert, update, or delete records.

Never fabricate query results.

Explain the results in simple business language.
""",
    tools=[cloudsql_tools],
)
