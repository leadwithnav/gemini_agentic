"""
Student Challenge — Agent Lifecycle Callbacks (Lab 6)

Ready to attach to exchange_info_agent and product_info_agent in student_challenge/agent.py.
"""

from typing import Optional
from google.adk import Context
from google.genai import types


def before_agent_callback(callback_context: Context) -> Optional[types.Content]:
    agent_name = callback_context.agent_name
    print(f"\n[BEFORE AGENT] Starting: {agent_name}", flush=True)
    return None


def after_agent_callback(callback_context: Context) -> Optional[types.Content]:
    agent_name = callback_context.agent_name
    print(f"[AFTER AGENT] Finished: {agent_name}", flush=True)
    return None
