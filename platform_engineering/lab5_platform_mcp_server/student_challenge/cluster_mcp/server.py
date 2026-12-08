"""
Lab 5 Student Challenge — SRE Runbook MCP Server Starter (Port 8003)

Complete TODOs 1–4 below, then start the server with:
    python student_challenge/cluster_mcp/server.py
"""

from mcp.server.fastmcp import FastMCP

try:
    from .data import RUNBOOKS
except ImportError:
    from data import RUNBOOKS

# TODO 1: Instantiate FastMCP named "SRE Runbook MCP Server" on host="127.0.0.1", port=8003, streamable_http_path="/mcp"
mcp = None


# TODO 2: Decorate with @mcp.tool(), write a clear docstring, and return runbook steps for `issue_key`
#         (normalized lowercase, e.g. 'oomkilled', 'db-pool-exhaustion', 'disk-pressure').
def get_runbook(issue_key: str) -> dict:
    """TODO 2: Document and implement runbook lookup."""
    pass


# TODO 3: Decorate with @mcp.tool(), write a clear docstring, and list all available runbook keys.
def list_runbooks() -> dict:
    """TODO 3: Document and implement listing all runbooks."""
    pass


if __name__ == "__main__":
    print("Starting SRE Runbook MCP Server on http://127.0.0.1:8003/mcp", flush=True)
    # TODO 4: Run mcp over transport="streamable-http"
    raise NotImplementedError("Complete TODOs 1–4 before starting the Runbook MCP Server.")
