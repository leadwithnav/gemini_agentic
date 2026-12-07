"""
Shared Operational Support Tools for CME Internal Support Desk (Lab 2).
"""

from typing import Dict, Any, List

try:
    from data import PRODUCTS, INCIDENTS, get_product, get_incident
except ImportError:
    from .data import PRODUCTS, INCIDENTS, get_product, get_incident


def get_product_details(symbol: str) -> Dict[str, Any]:
    """Retrieve product specifications and primary support team for a CME futures symbol.

    Args:
        symbol: Futures ticker symbol (ES, NQ, CL, or GC).
    """
    clean = symbol.strip().upper()
    prod = get_product(clean)
    if not prod:
        return {"status": "error", "message": f"Product '{clean}' not found.", "is_simulated_data": True}
    return {"status": "success", "product": prod, "is_simulated_data": True}


def get_market_status(symbol: str) -> Dict[str, Any]:
    """Retrieve current operational market trading status (TRADING or HALTED) for a CME product.

    Args:
        symbol: Futures ticker symbol (ES, NQ, CL, or GC).
    """
    clean = symbol.strip().upper()
    prod = get_product(clean)
    if not prod:
        return {"status": "error", "message": f"Product '{clean}' not found.", "is_simulated_data": True}
    return {
        "status": "success",
        "symbol": clean,
        "name": prod["name"],
        "trading_status": prod["status"],
        "is_simulated_data": True,
    }


def list_incidents_by_product(symbol: str) -> List[Dict[str, Any]]:
    """List all support incident tickets associated with a CME product symbol.

    Args:
        symbol: Futures ticker symbol (ES, NQ, CL, or GC).
    """
    clean = symbol.strip().upper()
    return [
        {**inc, "is_simulated_data": True}
        for inc in INCIDENTS.values()
        if inc["symbol"].upper() == clean
    ]


def get_ticket_details(ticket_id: str) -> Dict[str, Any]:
    """Retrieve full details for a CME support incident ticket by ID.

    Args:
        ticket_id: Incident ticket ID (e.g., INC-101, INC-102, INC-103).
    """
    clean = ticket_id.strip().upper()
    inc = get_incident(clean)
    if not inc:
        return {"status": "error", "message": f"Ticket '{clean}' not found.", "is_simulated_data": True}
    return {"status": "success", "ticket": inc, "is_simulated_data": True}
