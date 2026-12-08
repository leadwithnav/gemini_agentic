"""
Lab 2 Student Challenge — Cloud Security Posture Audit Tools.
"""

IAM_AUDITS = {
    "prod-core": {"project": "prod-core", "high_risk_roles": [], "status": "PASS"},
    "dev-sandbox": {
        "project": "dev-sandbox",
        "high_risk_roles": ["user:temp-dev@ext.io -> roles/owner"],
        "status": "FAIL",
    },
}

FIREWALL_AUDITS = {
    "prod-core": {"project": "prod-core", "open_public_ports": [], "status": "PASS"},
    "dev-sandbox": {
        "project": "dev-sandbox",
        "open_public_ports": ["0.0.0.0/0 -> tcp:22 (SSH)", "0.0.0.0/0 -> tcp:5432 (Postgres)"],
        "status": "FAIL",
    },
}


def audit_iam_posture(project_id: str) -> dict:
    """Check a GCP project for over-privileged IAM bindings such as roles/owner."""
    key = project_id.strip().lower()
    if key not in IAM_AUDITS:
        return {"found": False, "error": f"Project '{project_id}' not found."}
    return {"found": True, **IAM_AUDITS[key]}


def audit_firewall_rules(project_id: str) -> dict:
    """Check a GCP project for overly permissive public firewall rules (0.0.0.0/0)."""
    key = project_id.strip().lower()
    if key not in FIREWALL_AUDITS:
        return {"found": False, "error": f"Project '{project_id}' not found."}
    return {"found": True, **FIREWALL_AUDITS[key]}
