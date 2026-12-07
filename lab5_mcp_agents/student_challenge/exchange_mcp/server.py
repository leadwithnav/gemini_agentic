"""
Lab 5 Student Challenge — CME Exchange Information MCP Server

Goal:
Build your own FastMCP server over Streamable HTTP (http://127.0.0.1:8003/mcp)
that exposes CME Group exchange metadata tools from data.py.

Complete TODOs 1–4 below, then run:
    python student_challenge/exchange_mcp/server.py
"""

from mcp.server.fastmcp import FastMCP

try:
    from .data import EXCHANGES
except ImportError:
    from data import EXCHANGES


# ============================================================
# TODO 1: INITIALIZE THE FASTMCP SERVER
# ============================================================
# Create a FastMCP instance named "CME Exchange MCP Server" configured for:
# - host="127.0.0.1"
# - port=8003
# - streamable_http_path="/mcp"

mcp = None  # TODO 1: Replace None with FastMCP(...)


# ============================================================
# TODO 2: EXPOSE get_exchange_details AS AN MCP TOOL
# ============================================================
# Decorate with @mcp.tool() and add a clear docstring describing the tool
# and its `exchange_code` argument (CME, CBOT, NYMEX, COMEX).
# Look up the normalized uppercase code in EXCHANGES and return either:
# - {"found": True, "exchange": EXCHANGES[code]}
# - {"found": False, "error": f"Exchange '{code}' not found."}

def get_exchange_details(exchange_code: str) -> dict:
    """TODO 2: Write docstring and implement exchange lookup."""
    pass


# ============================================================
# TODO 3: EXPOSE list_all_exchanges AS AN MCP TOOL
# ============================================================
# Decorate with @mcp.tool() and add a clear docstring.
# Return {"count": len(EXCHANGES), "exchanges": list(EXCHANGES.values())}.

def list_all_exchanges() -> dict:
    """TODO 3: Write docstring and return all available exchanges."""
    pass


# ============================================================
# TODO 4: START THE MCP SERVER OVER STREAMABLE HTTP
# ============================================================

if __name__ == "__main__":
    print("Starting CME Exchange MCP Server on http://127.0.0.1:8003/mcp", flush=True)
    # TODO 4: Call mcp.run(...) with transport="streamable-http"
    raise NotImplementedError("Complete TODOs 1–4 in exchange_mcp/server.py before running.")
