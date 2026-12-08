"""
MCP Toolset Client connecting Google ADK to the Platform Ops MCP Server (:8002/mcp).
"""

from google.adk.tools.mcp_tool import McpToolset, StreamableHTTPConnectionParams

mcp_connection_params = StreamableHTTPConnectionParams(
    url="http://127.0.0.1:8002/mcp"
)

ops_mcp_toolset = McpToolset(
    connection_params=mcp_connection_params
)
