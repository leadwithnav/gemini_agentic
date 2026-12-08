"""
Agent Lifecycle Audit Callbacks (Lab 6 Platform Guardrails).
"""

from typing import Optional
from google.adk import Context
from google.genai import types


def before_agent_callback(callback_context: Context) -> Optional[types.Content]:
    print(f"\n[BEFORE AGENT] Starting: {callback_context.agent_name}", flush=True)
    return None


def after_agent_callback(callback_context: Context) -> Optional[types.Content]:
    print(f"[AFTER AGENT] Finished: {callback_context.agent_name}", flush=True)
    return None
