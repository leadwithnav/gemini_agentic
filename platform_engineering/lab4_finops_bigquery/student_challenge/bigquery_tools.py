"""
Lab 4 Student Challenge — Read-Only BigQuery Toolset Starter.

Complete TODOs 1–3 below to configure ADC credentials, enforce WriteMode.BLOCKED,
and expose only get_table_info and execute_sql.
"""

import os
from pathlib import Path
import google.auth
from dotenv import load_dotenv

from google.adk.tools.bigquery import BigQueryCredentialsConfig, BigQueryToolset
from google.adk.tools.bigquery.config import BigQueryToolConfig, WriteMode

for parent in Path(__file__).resolve().parents:
    env_file = parent / ".env"
    if env_file.exists():
        load_dotenv(dotenv_path=env_file)
        break
else:
    load_dotenv()

MODEL = "gemini-2.5-flash"
DATASET_ID = "platform_ops"

application_default_credentials, detected_project_id = google.auth.default()
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT") or os.getenv("GCLOUD_PROJECT") or detected_project_id

# TODO 1: Create BigQueryCredentialsConfig using application_default_credentials
credentials_config = None

# TODO 2: Create BigQueryToolConfig enforcing WriteMode.BLOCKED
tool_config = None

# TODO 3: Create BigQueryToolset with credentials_config, tool_config, and tool_filter=["get_table_info", "execute_sql"]
bigquery_toolset = None
