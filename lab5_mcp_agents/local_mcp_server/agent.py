from google.adk.agents import Agent
from google.adk.tools.mcp_tool import (
    McpToolset,
    StdioConnectionParams,
)


postgres_mcp = McpToolset(
    connection_params=StdioConnectionParams(
        server_params={
            "command": "cmd",
            "args": [
                "/c",
                "npx",
                "-y",
                "@modelcontextprotocol/server-postgres",
                "postgresql://postgres:postgres@localhost:5432/mydb",
            ],
        },
    )
)


root_agent = Agent(
    name="postgres_agent",
    model="gemini-2.5-flash",
    description="An agent that can query a PostgreSQL database.",
    instruction="""
    You are a PostgreSQL database assistant.

    You can inspect the database schema and execute read-only SQL
    queries using the PostgreSQL MCP tools.

    When answering database questions:
    1. Inspect the schema when necessary.
    2. Generate appropriate SQL.
    3. Execute the SQL using the PostgreSQL MCP tool.
    4. Explain the result clearly.

    Never invent database results.
    """,
    tools=[
        postgres_mcp,
    ],
)
