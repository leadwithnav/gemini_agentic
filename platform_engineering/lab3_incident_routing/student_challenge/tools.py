"""
Lab 3 Student Challenge — Cloud Platform Ticket Tools (IAM & Network Firewall).
"""

IAM_ROLES = {
    "prod-payments": {"project": "prod-payments", "admins": ["sre-lead@company.com"], "service_accounts": 4},
    "dev-sandbox": {"project": "dev-sandbox", "admins": ["contractor@ext.io"], "service_accounts": 2},
}

FIREWALL_RULES = {
    "vpc-prod": {"vpc": "vpc-prod", "ingress_rules": ["allow-https-443 (LB only)", "deny-all-ssh"]},
    "vpc-dev": {"vpc": "vpc-dev", "ingress_rules": ["allow-ssh-22 (0.0.0.0/0 - WARNING)"]},
}


def inspect_project_iam(project_id: str) -> dict:
    """Inspect IAM admin principals and service account count for a GCP project."""
    key = project_id.strip().lower()
    if key not in IAM_ROLES:
        return {"found": False, "error": f"Project '{project_id}' not found."}
    return {"found": True, **IAM_ROLES[key]}


def inspect_vpc_firewall(vpc_name: str) -> dict:
    """Inspect ingress firewall rules configured on a GCP VPC network."""
    key = vpc_name.strip().lower()
    if key not in FIREWALL_RULES:
        return {"found": False, "error": f"VPC '{vpc_name}' not found."}
    return {"found": True, **FIREWALL_RULES[key]}
