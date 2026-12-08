"""
Shared SRE Operational Dataset for Lab 3 (Conditional Alert Routing).
"""

K8S_WORKLOADS = {
    "payments-api": {"namespace": "prod-payments", "ready_pods": "2/5", "issue": "OOMKilled on 3 replicas", "status": "CRITICAL"},
    "checkout-svc": {"namespace": "prod-checkout", "ready_pods": "4/4", "issue": "None", "status": "HEALTHY"},
}

DATABASES = {
    "payments-db": {"engine": "Cloud SQL PostgreSQL 15", "cpu_pct": 94, "active_connections": "495/500", "status": "CRITICAL"},
    "users-db": {"engine": "Cloud SQL PostgreSQL 15", "cpu_pct": 31, "active_connections": "82/500", "status": "HEALTHY"},
}

FINOPS_SPEND = {
    "prod-payments": {"team": "Payments Platform", "monthly_spend_usd": 48200, "budget_usd": 35000, "anomaly": "+37.7% spike from unattached Persistent Disks"},
    "prod-checkout": {"team": "Checkout Core", "monthly_spend_usd": 19400, "budget_usd": 22000, "anomaly": "Within budget"},
}
