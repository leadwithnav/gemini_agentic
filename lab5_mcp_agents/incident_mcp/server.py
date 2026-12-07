"""
CME Incident Management MCP Server (Lab 5)

Built with FastMCP over Streamable HTTP (http://127.0.0.1:8002/mcp).
Exposes business-level incident tools that any MCP-compatible AI agent
(Google ADK, Gemini CLI, IDEs, etc.) can discover and invoke dynamically.
"""

from mcp.server.fastmcp import FastMCP

try:
    from .data import INCIDENTS
except ImportError:
    from data import INCIDENTS


# ============================================================
# 1. INITIALIZE FASTMCP SERVER (Streamable HTTP on Port 8002)
# ============================================================

mcp = FastMCP(
    name="CME Incident Management MCP Server",
    host="127.0.0.1",
    port=8002,
    streamable_http_path="/mcp",
)


# ============================================================
# 2. DEFINE MCP TOOLS
# ============================================================

@mcp.tool()
def get_incident_by_id(incident_id: str) -> dict:
    """
    Retrieve details for a specific CME incident by its unique ID (e.g., 'INC-101').

    Use this tool when a user asks about a specific incident ticket ID
    and wants its status, severity, issue description, assigned team, or root cause.

    Args:
        incident_id: The unique incident identifier (e.g., 'INC-101', 'INC-104').

    Returns:
        A dictionary containing the incident details, or an error if not found.
    """
    clean_id = incident_id.strip().upper()
    print(f"[MCP Server] get_incident_by_id(incident_id='{clean_id}')", flush=True)

    for inc in INCIDENTS:
        if inc["incident_id"].upper() == clean_id:
            return {"found": True, "incident": inc}

    return {"found": False, "error": f"Incident '{clean_id}' not found."}


@mcp.tool()
def get_incidents_by_symbol(symbol: str) -> dict:
    """
    Retrieve all CME incidents associated with a trading product symbol (e.g., 'NQ', 'ES', 'CL', 'GC').

    Use this tool when a user asks about active or historical incidents, outages,
    or issues affecting a specific CME futures product symbol.

    Args:
        symbol: The CME futures product symbol (e.g., 'NQ', 'ES', 'CL', 'GC').

    Returns:
        A dictionary containing the matching incident count and list of incidents.
    """
    clean_symbol = symbol.strip().upper()
    print(f"[MCP Server] get_incidents_by_symbol(symbol='{clean_symbol}')", flush=True)

    matches = [inc for inc in INCIDENTS if inc["symbol"].upper() == clean_symbol]
    return {
        "symbol": clean_symbol,
        "count": len(matches),
        "incidents": matches,
    }


@mcp.tool()
def list_open_incidents() -> dict:
    """
    List all currently active CME incidents whose status is OPEN or INVESTIGATING.

    Use this tool when a user asks for all open incidents, active outages,
    or a summary of ongoing support issues across all CME products.

    Returns:
        A dictionary containing the count and list of active incidents.
    """
    print("[MCP Server] list_open_incidents()", flush=True)

    active = [
        inc for inc in INCIDENTS
        if inc["status"].upper() in {"OPEN", "INVESTIGATING"}
    ]
    return {
        "count": len(active),
        "incidents": active,
    }


# ============================================================
# 3. RUN MCP SERVER
# ============================================================

if __name__ == "__main__":
    print("Starting CME Incident Management MCP Server on http://127.0.0.1:8002/mcp", flush=True)
    mcp.run(transport="streamable-http")
