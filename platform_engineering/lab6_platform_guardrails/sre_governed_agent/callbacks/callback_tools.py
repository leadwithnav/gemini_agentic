"""
Tool Governance & Latency Observability Callbacks (Lab 6 Platform Guardrails).
"""

import time
from typing import Any, Dict, Optional
from google.adk import Context

AUTHORIZED_ROLES = {
    "sre_admin": True,
    "finops_analyst": True,
    "viewer": False,
}

ALLOWED_TABLES = {
    "CLOUD_BILLING",
    "AUDIT_LOGS",
}


def block(error_message: str) -> Dict[str, Any]:
    return {"status": "BLOCKED", "error": error_message}


def get_tool_name(tool: Any) -> str:
    return getattr(tool, "name", str(tool))


def check_permission(tool_name: str, ctx: Context) -> Optional[str]:
    role = ctx.state.get("user_role", "unknown")
    if not AUTHORIZED_ROLES.get(role, False):
        print(f"[RBAC] DENIED role='{role}' on tool='{tool_name}'", flush=True)
        return f"Role '{role}' is not authorized to invoke '{tool_name}'."
    print(f"[RBAC] ALLOWED role='{role}' on tool='{tool_name}'", flush=True)
    return None


def check_sql_guardrails(tool_name: str, args: Dict[str, Any]) -> Optional[str]:
    if tool_name != "execute_sql":
        return None

    sql = (args or {}).get("query", "").strip()
    sql_upper = sql.upper()

    if not sql_upper.startswith("SELECT"):
        print(f"[GUARDRAIL] BLOCKED non-SELECT SQL: {sql}", flush=True)
        return "Only SELECT queries are permitted by platform policy."

    if not any(table in sql_upper for table in ALLOWED_TABLES):
        print(f"[GUARDRAIL] BLOCKED unapproved table in SQL: {sql}", flush=True)
        return f"Only approved tables may be queried: {sorted(ALLOWED_TABLES)}"

    print("[GUARDRAIL] SQL check PASSED", flush=True)
    return None


def before_tool_callback(
    tool: Any,
    args: Dict[str, Any],
    tool_context: Context,
) -> Optional[Dict[str, Any]]:
    tool_name = get_tool_name(tool)
    print(f"\n[BEFORE TOOL] Intercepting: {tool_name}", flush=True)
    tool_context.state[f"tool_start_time:{tool_name}"] = time.perf_counter()

    if err := check_permission(tool_name, tool_context):
        return block(err)

    if err := check_sql_guardrails(tool_name, args):
        return block(err)

    return None


def after_tool_callback(
    tool: Any,
    args: Dict[str, Any],
    tool_context: Context,
    tool_response: Any,
) -> Optional[Dict[str, Any]]:
    tool_name = get_tool_name(tool)
    start_time = tool_context.state.get(f"tool_start_time:{tool_name}")

    if start_time is not None:
        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
        tool_context.state["last_tool_duration_ms"] = duration_ms
        print(f"[AFTER TOOL] Completed: {tool_name} ({duration_ms} ms)", flush=True)
    else:
        print(f"[AFTER TOOL] Completed: {tool_name}", flush=True)

    return None
