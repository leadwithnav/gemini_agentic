"""
Simulated Platform Infrastructure Dataset for Lab 1 (SRE Diagnostic Agent).
"""

CLUSTERS = {
    "gke-prod-us": {
        "cluster": "gke-prod-us",
        "region": "us-central1",
        "status": "DEGRADED",
        "nodes_ready": "11/12",
        "cpu_utilization_pct": 88,
        "memory_utilization_pct": 82,
        "notes": "Node pool 'highmem-pool' has 1 node in NotReady state due to disk pressure.",
    },
    "gke-prod-eu": {
        "cluster": "gke-prod-eu",
        "region": "europe-west1",
        "status": "HEALTHY",
        "nodes_ready": "8/8",
        "cpu_utilization_pct": 42,
        "memory_utilization_pct": 51,
        "notes": "All nodes and control plane checks passing.",
    },
    "gke-staging-us": {
        "cluster": "gke-staging-us",
        "region": "us-central1",
        "status": "HEALTHY",
        "nodes_ready": "4/4",
        "cpu_utilization_pct": 29,
        "memory_utilization_pct": 35,
        "notes": "Staging workloads nominal.",
    },
}

SERVICE_METRICS = {
    "payments-api": {
        "service": "payments-api",
        "cluster": "gke-prod-us",
        "error_rate_5xx_pct": 6.4,
        "p99_latency_ms": 1840,
        "pod_restarts_1h": 9,
        "status": "CRITICAL",
    },
    "checkout-svc": {
        "service": "checkout-svc",
        "cluster": "gke-prod-us",
        "error_rate_5xx_pct": 0.2,
        "p99_latency_ms": 210,
        "pod_restarts_1h": 0,
        "status": "HEALTHY",
    },
    "auth-gateway": {
        "service": "auth-gateway",
        "cluster": "gke-prod-eu",
        "error_rate_5xx_pct": 0.05,
        "p99_latency_ms": 85,
        "pod_restarts_1h": 0,
        "status": "HEALTHY",
    },
}

RECENT_DEPLOYMENTS = {
    "payments-api": [
        {
            "release": "v4.12.0",
            "deployed_at": "2026-12-07 18:10 UTC",
            "deployed_by": "ci-cd-bot",
            "change_summary": "Updated DB connection pool timeout from 30s to 5s.",
        }
    ],
    "checkout-svc": [
        {
            "release": "v2.8.3",
            "deployed_at": "2026-12-06 14:00 UTC",
            "deployed_by": "ci-cd-bot",
            "change_summary": "Minor dependency security patch.",
        }
    ],
    "auth-gateway": [
        {
            "release": "v3.1.0",
            "deployed_at": "2026-12-05 09:30 UTC",
            "deployed_by": "platform-release",
            "change_summary": "Rotated OIDC signing keys.",
        }
    ],
}
