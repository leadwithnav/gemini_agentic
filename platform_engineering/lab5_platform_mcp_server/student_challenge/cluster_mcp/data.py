"""
Lab 5 Student Challenge — Runbook & Cluster Status Dataset.
"""

RUNBOOKS = {
    "oomkilled": {
        "issue": "OOMKilled",
        "severity": "HIGH",
        "steps": [
            "Inspect pod memory limits via `kubectl describe pod <pod>`.",
            "Compare container RSS usage against memory requests/limits in Cloud Monitoring.",
            "Increase memory limit or roll back recent memory-leaking release.",
        ],
    },
    "db-pool-exhaustion": {
        "issue": "db-pool-exhaustion",
        "severity": "CRITICAL",
        "steps": [
            "Check Cloud SQL active connections vs max_connections.",
            "Verify recent deployment did not lower connection timeout or leak connections.",
            "Rollback offending release or temporarily scale read replicas.",
        ],
    },
    "disk-pressure": {
        "issue": "disk-pressure",
        "severity": "MEDIUM",
        "steps": [
            "Run `kubectl describe node <node>` to verify DiskPressure condition.",
            "Prune unused container images or expand boot disk size in node pool template.",
        ],
    },
}
