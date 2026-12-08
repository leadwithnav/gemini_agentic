"""
Lab 5: Platform Ops Alert Management MCP Server (FastMCP, Streamable HTTP :8002/mcp)

Exposes operational PagerDuty/Alerting tools over the universal MCP standard.
"""

from mcp.server.fastmcp import FastMCP

try:
    from .data import ALERTS
except ImportError:
    from data import ALERTS

mcp = FastMCP(
    name="Platform Ops Alert MCP Server",
    host="127.0.0.1",
    port=8002,
    streamable_http_path="/mcp",
)


@mcp.tool()
def get_alert_by_id(alert_id: str) -> dict:
    """
    Retrieve details for a specific platform alert by ID (e.g., 'ALT-501').

    Args:
        alert_id: Unique alert identifier (e.g., 'ALT-501', 'ALT-504').
    """
    clean_id = alert_id.strip().upper()
    print(f"[Ops MCP] get_alert_by_id(alert_id='{clean_id}')", flush=True)
    for alert in ALERTS:
        if alert["alert_id"].upper() == clean_id:
            return {"found": True, "alert": alert}
    return {"found": False, "error": f"Alert '{clean_id}' not found."}


@mcp.tool()
def get_alerts_by_service(service_name: str) -> dict:
    """
    Retrieve all alerts associated with a microservice or environment (e.g., 'payments-api', 'dev-sandbox').

    Args:
        service_name: Target service name (e.g., 'payments-api', 'checkout-svc', 'dev-sandbox').
    """
    clean_svc = service_name.strip().lower()
    print(f"[Ops MCP] get_alerts_by_service(service_name='{clean_svc}')", flush=True)
    matches = [a for a in ALERTS if a["service"].lower() == clean_svc]
    return {"service": clean_svc, "count": len(matches), "alerts": matches}


@mcp.tool()
def list_active_alerts() -> dict:
    """
    List all currently FIRING or ACKNOWLEDGED platform alerts across all clusters.
    """
    print("[Ops MCP] list_active_alerts()", flush=True)
    active = [a for a in ALERTS if a["status"].upper() in {"FIRING", "ACKNOWLEDGED"}]
    return {"count": len(active), "alerts": active}


if __name__ == "__main__":
    print("Starting Platform Ops Alert MCP Server on http://127.0.0.1:8002/mcp", flush=True)
    mcp.run(transport="streamable-http")
