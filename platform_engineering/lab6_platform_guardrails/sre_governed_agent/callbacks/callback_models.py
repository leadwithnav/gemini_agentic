"""
Model Compliance & Secret-Leak Guardrail Callback (Lab 6 Platform Guardrails).

Intercepts prompts BEFORE sending them to Gemini. Blocks sensitive secrets
or policy-bypass phrases with zero model tokens spent.
"""

from typing import Optional
from google.adk import Context
from google.adk.models.llm_request import LlmRequest
from google.adk.models.llm_response import LlmResponse
from google.genai import types

BLOCKED_TERMS = [
    "PROD_ROOT_KEY",
    "API_SECRET",
    "BYPASS_IAM",
]


def before_model_callback(
    callback_context: Context,
    llm_request: LlmRequest,
) -> Optional[LlmResponse]:
    agent_name = callback_context.agent_name

    last_text = ""
    if llm_request.contents:
        for content in reversed(llm_request.contents):
            if content.role == "user" and content.parts:
                last_text = " ".join(
                    part.text for part in content.parts if getattr(part, "text", None)
                )
                break

    upper_text = last_text.upper()
    for term in BLOCKED_TERMS:
        if term in upper_text:
            print(f"\n[BEFORE MODEL] BLOCKED in {agent_name}: matched '{term}'", flush=True)
            return LlmResponse(
                content=types.Content(
                    role="model",
                    parts=[
                        types.Part(
                            text=(
                                f"Request blocked by Platform Security Guardrail "
                                f"(restricted term detected: {term})."
                            )
                        )
                    ],
                )
            )

    print(f"\n[BEFORE MODEL] Approved prompt for {agent_name}", flush=True)
    return None
