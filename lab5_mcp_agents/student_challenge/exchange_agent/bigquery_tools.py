"""
BigQuery Tools Initialization & Authentication for Lab 5 Student Challenge.

Pre-configured read-only BigQueryToolset for querying `cme_support.exchange_products`.
Do NOT modify this file.
"""

import os
from pathlib import Path
import google.auth
from dotenv import load_dotenv

from google.adk.tools.bigquery import (
    BigQueryCredentialsConfig,
    BigQueryToolset,
)
from google.adk.tools.bigquery.config import (
    BigQueryToolConfig,
    WriteMode,
)

# Load nearest workspace .env file
for parent in Path(__file__).resolve().parents:
    env_file = parent / ".env"
    if env_file.exists():
        load_dotenv(dotenv_path=env_file)
        break
else:
    load_dotenv()

MODEL = "gemini-2.5-flash"
DATASET_ID = "cme_support"

application_default_credentials, detected_project_id = google.auth.default()

PROJECT_ID = (
    os.getenv("GOOGLE_CLOUD_PROJECT")
    or os.getenv("GCLOUD_PROJECT")
    or detected_project_id
)

if not PROJECT_ID:
    raise RuntimeError(
        "Unable to determine Google Cloud project ID.\n"
        "Set GOOGLE_CLOUD_PROJECT in .env or configure ADC."
    )

credentials_config = BigQueryCredentialsConfig(
    credentials=application_default_credentials
)

tool_config = BigQueryToolConfig(
    write_mode=WriteMode.BLOCKED
)

bigquery_toolset = BigQueryToolset(
    credentials_config=credentials_config,
    bigquery_tool_config=tool_config,
    tool_filter=[
        "get_table_info",
        "execute_sql",
    ],
)
