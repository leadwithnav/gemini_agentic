"""
Lab 8: Configuring LLM Parameters & Thought Tokens in Google ADK

A single, focused ADK Agent showing how `types.GenerateContentConfig` and
`types.ThinkingConfig` control:
  - temperature        (creativity vs. determinism)
  - max_output_tokens  (hard cap on answer length & cost)
  - thinking_budget    (max internal "thought" tokens Gemini can spend)
  - include_thoughts   (whether reasoning summaries appear in ADK Web Events)
"""

from pathlib import Path

from dotenv import load_dotenv
from google.adk.agents import Agent
from google.genai import types


# Load lab8_llm_config/.env or workspace root .env
_LAB_DIR = Path(__file__).resolve().parents[1]
for candidate in (_LAB_DIR / ".env", *(_p / ".env" for _p in _LAB_DIR.parents)):
    if candidate.exists():
        load_dotenv(dotenv_path=candidate, override=False)
        break


# ============================================================
# LLM CONFIGURATION — Edit these values during the lab!
# ============================================================
# Quick experiment presets to try:
#
# 1) FAST & DETERMINISTIC (Thinking OFF):
#    temperature=0.0, max_output_tokens=150,
#    thinking_config=types.ThinkingConfig(thinking_budget=0, include_thoughts=False)
#
# 2) DEEP REASONING (Thinking ON — default below):
#    temperature=0.2, max_output_tokens=1024,
#    thinking_config=types.ThinkingConfig(thinking_budget=2048, include_thoughts=True)
#
# 3) CREATIVE BRAINSTORMING (High Temperature):
#    temperature=1.2, max_output_tokens=400,
#    thinking_config=types.ThinkingConfig(thinking_budget=0, include_thoughts=False)

LLM_CONFIG = types.GenerateContentConfig(
    # Randomness: 0.0 = repeatable/factual, 0.2 = focused, 1.0+ = creative
    temperature=0.2,

    # Hard cap on generated output tokens (controls latency & cost)
    max_output_tokens=1024,

    # Control Gemini's internal reasoning ("thought") tokens:
    #   thinking_budget = 0     -> disable thinking (lowest latency & token cost)
    #   thinking_budget = 2048  -> allow up to 2048 thought tokens
    #   thinking_budget = -1    -> let Gemini decide dynamically
    #   include_thoughts = True -> expose thought summaries in ADK Web Events
    thinking_config=types.ThinkingConfig(
        thinking_budget=2048,
        include_thoughts=True,
    ),
)


# ============================================================
# SINGLE ADK AGENT
# ============================================================

root_agent = Agent(
    name="llm_config_agent",
    model="gemini-2.5-flash",
    description="Single ADK agent for experimenting with Gemini LLM & thinking configs.",
    instruction="""
You are a helpful AI assistant used to demonstrate Gemini LLM configuration
parameters (temperature, max_output_tokens, and thinking tokens).

Answer the user's request clearly and concisely.
""",
    generate_content_config=LLM_CONFIG,
)
