"""
Lab 5 Student Challenge — MCP Client Toolset Configuration

Goal:
Connect your ADK Exchange Agent to your custom Exchange MCP Server
running on Streamable HTTP at http://127.0.0.1:8003/mcp.
"""

from google.adk.tools.mcp_tool import (
    McpToolset,
    StreamableHTTPConnectionParams,
)

# ============================================================
# TODO 5: CONFIGURE STREAMABLE HTTP CONNECTION & MCP TOOLSET
# ============================================================
# 1. Create StreamableHTTPConnectionParams pointing to http://127.0.0.1:8003/mcp
# 2. Instantiate McpToolset(connection_params=...) and assign it to exchange_mcp_toolset

mcp_connection_params = None  # TODO 5A: StreamableHTTPConnectionParams(...)

exchange_mcp_toolset = None   # TODO 5B: McpToolset(...)
