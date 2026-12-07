"""
Model Input Guardrail Callback (Lab 6).

Demonstrates `before_model_callback`: intercepts prompts BEFORE they are sent
to Gemini. If a restricted phrase is detected, returns an LlmResponse directly
to short-circuit the LLM call (zero model tokens spent).
"""

from typing import Optional
from google.adk import Context
from google.adk.models.llm_request import LlmRequest
from google.adk.models.llm_response import LlmResponse
from google.genai import types

BLOCKED_KEYWORDS = [
    "INSIDER_TRADE",
    "SECRET_KEY",
    "BYPASS_COMPLIANCE",
]


def before_model_callback(
    callback_context: Context,
    llm_request: LlmRequest,
) -> Optional[LlmResponse]:
    """Inspect outgoing LLM prompt and block restricted compliance terms."""
    agent_name = callback_context.agent_name

    # Inspect the latest user message in the request contents
    last_text = ""
    if llm_request.contents:
        for content in reversed(llm_request.contents):
            if content.role == "user" and content.parts:
                last_text = " ".join(
                    part.text for part in content.parts if getattr(part, "text", None)
                )
                break

    upper_text = last_text.upper()
    for keyword in BLOCKED_KEYWORDS:
        if keyword in upper_text:
            print(
                f"\n[BEFORE MODEL] BLOCKED prompt in {agent_name}: matched '{keyword}'",
                flush=True,
            )
            return LlmResponse(
                content=types.Content(
                    role="model",
                    parts=[
                        types.Part(
                            text=(
                                f"Request blocked by CME Compliance Guardrail "
                                f"(restricted term detected: {keyword})."
                            )
                        )
                    ],
                )
            )

    print(f"\n[BEFORE MODEL] Prompt approved for {agent_name}", flush=True)
    return None
