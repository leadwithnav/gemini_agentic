"""
Shared SRE Telemetry Dataset for Lab 2 (Sequential & Parallel Triage Workflows).
"""

METRICS = {
    "payments-api": {
        "error_rate_5xx_pct": 6.4,
        "p99_latency_ms": 1840,
        "pod_restarts_1h": 9,
        "status": "CRITICAL",
    },
    "checkout-svc": {
        "error_rate_5xx_pct": 0.2,
        "p99_latency_ms": 210,
        "pod_restarts_1h": 0,
        "status": "HEALTHY",
    },
    "auth-gateway": {
        "error_rate_5xx_pct": 0.05,
        "p99_latency_ms": 85,
        "pod_restarts_1h": 0,
        "status": "HEALTHY",
    },
}

ERROR_LOGS = {
    "payments-api": [
        "18:12:04 ERROR db.pool: Connection acquisition timed out after 5000ms (pool exhausted 50/50)",
        "18:12:19 ERROR http.handler: 503 Service Unavailable on POST /v1/charge",
        "18:13:01 WARN  kubelet: Readiness probe failed 3 times, restarting pod payments-api-7f9b",
    ],
    "checkout-svc": [
        "18:10:00 INFO http.handler: All health checks passing",
    ],
    "auth-gateway": [
        "18:05:12 INFO oidc.verifier: Key rotation verified cleanly",
    ],
}

DEPLOYMENTS = {
    "payments-api": {
        "release": "v4.12.0",
        "deployed_at": "2026-12-07 18:10 UTC",
        "author": "ci-cd-bot",
        "change": "Lowered DB connection pool timeout from 30s to 5s.",
    },
    "checkout-svc": {
        "release": "v2.8.3",
        "deployed_at": "2026-12-06 14:00 UTC",
        "author": "ci-cd-bot",
        "change": "Security patch for TLS library.",
    },
    "auth-gateway": {
        "release": "v3.1.0",
        "deployed_at": "2026-12-05 09:30 UTC",
        "author": "platform-release",
        "change": "OIDC key rotation.",
    },
}
