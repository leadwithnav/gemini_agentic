"""
Agent Lifecycle Callbacks (Lab 6).

Logs when an agent begins and finishes execution without altering its output.
Return None to let normal agent execution continue.
"""

from typing import Optional
from google.adk import Context
from google.genai import types


def before_agent_callback(callback_context: Context) -> Optional[types.Content]:
    """Runs immediately before an agent starts executing."""
    agent_name = callback_context.agent_name
    print(f"\n[BEFORE AGENT] Starting: {agent_name}", flush=True)
    return None


def after_agent_callback(callback_context: Context) -> Optional[types.Content]:
    """Runs immediately after an agent finishes executing."""
    agent_name = callback_context.agent_name
    print(f"[AFTER AGENT] Finished: {agent_name}", flush=True)
    return None
