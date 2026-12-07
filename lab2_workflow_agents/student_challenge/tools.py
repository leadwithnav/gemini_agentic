"""
Lab 2 Student Challenge: Provided Tools for CME Exchange Briefing Workflow.

Do NOT modify this file — both tools are ready to use:
- get_exchange_details(exchange)
- list_products_by_exchange(exchange)
"""

from typing import Dict, Any

EXCHANGES = {
    "CME": {
        "name": "Chicago Mercantile Exchange",
        "location": "Chicago",
        "description": "Offers futures and options across equity index, FX, and interest rates.",
    },
    "CBOT": {
        "name": "Chicago Board of Trade",
        "location": "Chicago",
        "description": "Known for agricultural commodities (corn, wheat) and US Treasuries.",
    },
    "NYMEX": {
        "name": "New York Mercantile Exchange",
        "location": "New York",
        "description": "Known primarily for energy products such as Crude Oil and Natural Gas.",
    },
    "COMEX": {
        "name": "Commodity Exchange",
        "location": "New York",
        "description": "Known primarily for precious and base metals such as Gold and Silver.",
    },
}

EXCHANGE_PRODUCTS = {
    "CME": ["ES", "NQ", "6E"],
    "CBOT": ["ZC", "ZW"],
    "NYMEX": ["CL", "NG"],
    "COMEX": ["GC", "SI"],
}


def get_exchange_details(exchange: str) -> Dict[str, Any]:
    """Retrieve metadata (name, location, description) for a CME Group exchange.

    Args:
        exchange: Exchange code (CME, CBOT, NYMEX, or COMEX).
    """
    code = exchange.strip().upper()
    if code not in EXCHANGES:
        return {"found": False, "error": f"Exchange '{code}' not found.", "supported": list(EXCHANGES.keys())}
    return {"found": True, "exchange": code, **EXCHANGES[code]}


def list_products_by_exchange(exchange: str) -> Dict[str, Any]:
    """List the simulated futures product symbols traded on a CME Group exchange.

    Args:
        exchange: Exchange code (CME, CBOT, NYMEX, or COMEX).
    """
    code = exchange.strip().upper()
    if code not in EXCHANGE_PRODUCTS:
        return {"found": False, "error": f"Exchange '{code}' not found.", "supported": list(EXCHANGE_PRODUCTS.keys())}
    return {"found": True, "exchange": code, "products": EXCHANGE_PRODUCTS[code]}
