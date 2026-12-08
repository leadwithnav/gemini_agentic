"""
Lab 1 Student Challenge — Cloud Resource Security Inspector Agent.

Complete TODOs 1 and 2 below, then test with:
    adk run student_challenge "Is dev-sandbox-uploads compliant?"
"""

from google.adk import Agent
from .tools import check_bucket_security, get_iam_bindings

root_agent = Agent(
    name="cloud_security_inspector",
    model="gemini-2.5-flash",  # TODO 1: Verify or adjust Gemini model if needed
    description="TODO: Add a clear description for the Cloud Resource Security Inspector.",
    instruction="TODO: Instruct the agent to always use tools, flag NON_COMPLIANT buckets or roles/owner bindings, and never fabricate data.",
    tools=[
        # TODO 2: Register check_bucket_security and get_iam_bindings here
    ],
)
