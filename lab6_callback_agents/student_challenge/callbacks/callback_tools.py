"""
Lab 6 Student Challenge — Before-Tool & After-Tool Callbacks

Goal:
Add RBAC authorization, allowed-exchange validation, and latency tracking
around custom exchange tool calls.
"""

import time
from typing import Any, Dict, Optional
from google.adk import Context

AUTHORIZED_USERS = {
    "alice": True,
    "bob": True,
    "guest": False,
}

ALLOWED_EXCHANGES = {"CME", "CBOT", "NYMEX", "COMEX"}


# ============================================================
# BEFORE TOOL CALLBACK
# ============================================================

def before_tool_callback(
    tool: Any,
    args: Dict[str, Any],
    tool_context: Context,
) -> Optional[Dict[str, Any]]:
    tool_name = getattr(tool, "name", str(tool))
    print(f"\n[BEFORE TOOL] Intercepting: {tool_name} args={args}", flush=True)

    # TODO 1A: Record tool start time in tool_context.state using time.perf_counter()

    # TODO 1B: Check tool_context.state.get("user_id") against AUTHORIZED_USERS.
    #          If unauthorized, return {"status": "BLOCKED", "error": ...} to stop execution.

    # TODO 1C: Validate args.get("exchange") (normalized uppercase) is in ALLOWED_EXCHANGES.
    #          If not allowed, return {"status": "BLOCKED", "error": ...}.

    return None


# ============================================================
# AFTER TOOL CALLBACK
# ============================================================

def after_tool_callback(
    tool: Any,
    args: Dict[str, Any],
    tool_context: Context,
    tool_response: Any,
) -> Optional[Dict[str, Any]]:
    tool_name = getattr(tool, "name", str(tool))

    # TODO 2: Read start time from tool_context.state, compute duration in ms,
    #         store it in tool_context.state["last_tool_duration_ms"], and print it.

    print(f"[AFTER TOOL] Completed: {tool_name}", flush=True)
    return None
