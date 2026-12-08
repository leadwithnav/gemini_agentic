"""
Lab 6 Student Challenge — Infrastructure Tool Governance & Latency Callbacks.

Complete TODOs 1A–2 below to enforce RBAC, block unsafe production scaling,
and record execution latency in workflow state.
"""

import time
from typing import Any, Dict, Optional
from google.adk import Context

AUTHORIZED_ROLES = {
    "sre_admin": True,
    "platform_dev": True,
    "viewer": False,
}

MAX_REPLICAS = 10


def before_tool_callback(
    tool: Any,
    args: Dict[str, Any],
    tool_context: Context,
) -> Optional[Dict[str, Any]]:
    tool_name = getattr(tool, "name", str(tool))
    print(f"\n[BEFORE TOOL] Intercepting: {tool_name} args={args}", flush=True)

    # TODO 1A: Save start timestamp in tool_context.state using time.perf_counter()

    # TODO 1B: Check tool_context.state.get("user_role") against AUTHORIZED_ROLES.
    #          If unauthorized, return {"status": "BLOCKED", "error": ...}.

    # TODO 1C: When tool_name == "scale_deployment":
    #          - Block if args.get("env") == "prod" and user_role != "sre_admin"
    #          - Block if args.get("replicas", 0) > MAX_REPLICAS

    return None


def after_tool_callback(
    tool: Any,
    args: Dict[str, Any],
    tool_context: Context,
    tool_response: Any,
) -> Optional[Dict[str, Any]]:
    tool_name = getattr(tool, "name", str(tool))

    # TODO 2: Compute duration_ms from stored start time, save to
    #         tool_context.state["last_tool_duration_ms"], and print it.

    print(f"[AFTER TOOL] Completed: {tool_name}", flush=True)
    return None
