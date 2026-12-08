"""
Lab 1 Student Challenge — Cloud Security Resource Inspector Tools.

Complete the TODO docstrings below so Gemini knows when and how to invoke each tool.
"""

BUCKETS = {
    "prod-payments-archive": {
        "bucket": "prod-payments-archive",
        "public_access": False,
        "encryption": "CMEK (Cloud KMS)",
        "uniform_bucket_level_access": True,
        "compliance_status": "COMPLIANT",
    },
    "dev-sandbox-uploads": {
        "bucket": "dev-sandbox-uploads",
        "public_access": True,
        "encryption": "Google-managed",
        "uniform_bucket_level_access": False,
        "compliance_status": "NON_COMPLIANT",
    },
}

IAM_BINDINGS = {
    "prod-platform": [
        {"member": "serviceAccount:gke-workload@prod.iam.gserviceaccount.com", "role": "roles/logging.logWriter"},
        {"member": "group:sre-oncall@company.com", "role": "roles/viewer"},
    ],
    "dev-sandbox": [
        {"member": "user:contractor@external.io", "role": "roles/owner"},
    ],
}


def check_bucket_security(bucket_name: str) -> dict:
    """TODO: Write a clear docstring describing what this tool checks and document `bucket_name`."""
    key = bucket_name.strip().lower()
    if key not in BUCKETS:
        return {"found": False, "error": f"Bucket '{bucket_name}' not found."}
    return {"found": True, **BUCKETS[key]}


def get_iam_bindings(project_id: str) -> dict:
    """TODO: Write a clear docstring describing what this tool returns and document `project_id`."""
    key = project_id.strip().lower()
    if key not in IAM_BINDINGS:
        return {"found": False, "error": f"Project '{project_id}' not found."}
    return {"found": True, "project_id": key, "bindings": IAM_BINDINGS[key]}
