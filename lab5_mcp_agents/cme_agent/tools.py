"""
MCP Toolset Configuration for CME Incident Management (Lab 5).

Connects Google ADK agents to our custom CME Incident MCP Server
running on Streamable HTTP at http://127.0.0.1:8002/mcp.
"""

from google.adk.tools.mcp_tool import McpToolset, StreamableHTTPConnectionParams

# Configure Streamable HTTP connection to the CME Incident MCP Server
mcp_connection_params = StreamableHTTPConnectionParams(
    url="http://127.0.0.1:8002/mcp"
)

# Instantiate ADK McpToolset to dynamically discover & invoke MCP Server tools
incident_mcp_toolset = McpToolset(
    connection_params=mcp_connection_params
)
