"""
Live Platform Ops / PagerDuty Alert Dataset for Lab 5 MCP Server.
"""

ALERTS = [
    {
        "alert_id": "ALT-501",
        "service": "payments-api",
        "cluster": "gke-prod-us",
        "summary": "5xx error rate exceeded 5% SLO threshold (currently 6.4%)",
        "severity": "SEV1",
        "status": "FIRING",
        "assigned_team": "Payments SRE",
        "runbook_url": "https://runbooks.internal/payments-api/db-pool-exhaustion",
    },
    {
        "alert_id": "ALT-502",
        "service": "payments-api",
        "cluster": "gke-prod-us",
        "summary": "High pod restart count (9 restarts in 1h) due to OOMKilled",
        "severity": "SEV2",
        "status": "ACKNOWLEDGED",
        "assigned_team": "Kubernetes Platform",
        "runbook_url": "https://runbooks.internal/gke/oomkilled-remediation",
    },
    {
        "alert_id": "ALT-503",
        "service": "checkout-svc",
        "cluster": "gke-prod-us",
        "summary": "Certificate expiring in 14 days",
        "severity": "SEV3",
        "status": "RESOLVED",
        "assigned_team": "Security Platform",
        "runbook_url": "https://runbooks.internal/tls/cert-manager-renewal",
    },
    {
        "alert_id": "ALT-504",
        "service": "dev-sandbox",
        "cluster": "gke-staging-us",
        "summary": "Public SSH firewall rule detected (0.0.0.0/0 -> tcp:22)",
        "severity": "SEV1",
        "status": "FIRING",
        "assigned_team": "Cloud Security",
        "runbook_url": "https://runbooks.internal/security/revoke-public-ssh",
    },
]
