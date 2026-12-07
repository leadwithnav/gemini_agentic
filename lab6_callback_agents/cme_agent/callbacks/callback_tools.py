"""
Before-Tool and After-Tool Callbacks for Security Governance & Observability (Lab 6).

Flow:
Gemini -> before_tool_callback -> Tool Execution -> after_tool_callback -> Gemini
           ├── Record start time                      ├── Calculate latency (ms)
           ├── RBAC user permission check             └── Save metrics in ctx.state
           └── SQL guardrails (SELECT + allowed tables)
"""

import time
from typing import Any, Dict, Optional

from google.adk import Context


# ============================================================
# SIMULATED PERMISSION TABLE (Replace with IAM / OPA / RBAC)
# ============================================================

AUTHORIZED_USERS = {
    "alice": True,
    "bob": True,
    "guest": False,
}

ALLOWED_TABLES = {
    "PRODUCTS",
    "MARKET_STATUS",
    "INCIDENTS",
}


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def block(error_message: str) -> Dict[str, Any]:
    """Return a dict to short-circuit and block tool execution."""
    return {
        "status": "BLOCKED",
        "error": error_message,
    }


def get_tool_name(tool: Any) -> str:
    return getattr(tool, "name", str(tool))


def check_permission(tool_name: str, ctx: Context) -> Optional[str]:
    """Verify the current user_id in workflow state is authorized."""
    user_id = ctx.state.get("user_id", "unknown")
    if not AUTHORIZED_USERS.get(user_id, False):
        print(f"[PERMISSION] DENIED user='{user_id}' on tool='{tool_name}'", flush=True)
        return f"User '{user_id}' is not authorized to invoke '{tool_name}'."
    print(f"[PERMISSION] ALLOWED user='{user_id}' on tool='{tool_name}'", flush=True)
    return None


def check_sql_guardrails(tool_name: str, args: Dict[str, Any]) -> Optional[str]:
    """Enforce read-only SELECT and table allow-list checks on execute_sql."""
    if tool_name != "execute_sql":
        return None

    sql = (args or {}).get("query", "").strip()
    sql_upper = sql.upper()

    if not sql_upper.startswith("SELECT"):
        print(f"[GUARDRAIL] BLOCKED non-SELECT SQL: {sql}", flush=True)
        return "Only SELECT queries are allowed."

    if not any(table in sql_upper for table in ALLOWED_TABLES):
        print(f"[GUARDRAIL] BLOCKED unauthorized table in SQL: {sql}", flush=True)
        return f"Only approved tables are allowed: {sorted(ALLOWED_TABLES)}"

    print("[GUARDRAIL] SQL check PASSED", flush=True)
    return None


# ============================================================
# BEFORE TOOL CALLBACK
# ============================================================

def before_tool_callback(
    tool: Any,
    args: Dict[str, Any],
    tool_context: Context,
) -> Optional[Dict[str, Any]]:
    """Intercept tool calls before execution for RBAC + SQL governance."""
    tool_name = get_tool_name(tool)
    print(f"\n[BEFORE TOOL] Intercepting: {tool_name}", flush=True)
    tool_context.state[f"tool_start_time:{tool_name}"] = time.perf_counter()

    permission_error = check_permission(tool_name, tool_context)
    if permission_error:
        return block(permission_error)

    guardrail_error = check_sql_guardrails(tool_name, args)
    if guardrail_error:
        return block(guardrail_error)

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
    """Measure and log tool execution latency after completion."""
    tool_name = get_tool_name(tool)
    start_time = tool_context.state.get(f"tool_start_time:{tool_name}")

    if start_time is not None:
        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
        tool_context.state["last_tool_duration_ms"] = duration_ms
        print(f"[AFTER TOOL] Completed: {tool_name} ({duration_ms} ms)", flush=True)
    else:
        print(f"[AFTER TOOL] Completed: {tool_name}", flush=True)

    return None
