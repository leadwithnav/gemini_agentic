"""
In-memory exchange metadata dataset for the Lab 5 Student Challenge MCP Server.
"""

EXCHANGES = {
    "CME": {
        "exchange_code": "CME",
        "exchange_name": "Chicago Mercantile Exchange",
        "location": "Chicago",
        "description": "Offers futures and options across equity indices, FX, interest rates, and agriculture.",
    },
    "CBOT": {
        "exchange_code": "CBOT",
        "exchange_name": "Chicago Board of Trade",
        "location": "Chicago",
        "description": "Known for agricultural grains and U.S. Treasury financial futures.",
    },
    "NYMEX": {
        "exchange_code": "NYMEX",
        "exchange_name": "New York Mercantile Exchange",
        "location": "New York",
        "description": "Known primarily for energy futures such as Crude Oil (CL) and Natural Gas (NG).",
    },
    "COMEX": {
        "exchange_code": "COMEX",
        "exchange_name": "Commodity Exchange",
        "location": "New York",
        "description": "Known primarily for metals futures and options such as Gold (GC) and Silver (SI).",
    },
}
