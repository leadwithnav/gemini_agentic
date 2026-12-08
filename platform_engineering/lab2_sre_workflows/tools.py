"""
Shared Diagnostic Tools for Lab 2 SRE Workflows.
"""

try:
    from .data import METRICS, ERROR_LOGS, DEPLOYMENTS
except ImportError:
    from data import METRICS, ERROR_LOGS, DEPLOYMENTS


def fetch_service_metrics(service_name: str) -> dict:
    """Fetch Golden Signal metrics (5xx rate, P99 latency, restarts) for a service."""
    key = service_name.strip().lower()
    if key not in METRICS:
        return {"found": False, "error": f"No metrics found for '{service_name}'."}
    return {"found": True, "service": key, **METRICS[key]}


def fetch_error_logs(service_name: str) -> dict:
    """Fetch recent Cloud Logging error entries for a service."""
    key = service_name.strip().lower()
    if key not in ERROR_LOGS:
        return {"found": False, "error": f"No logs found for '{service_name}'."}
    return {"found": True, "service": key, "logs": ERROR_LOGS[key]}


def fetch_latest_deployment(service_name: str) -> dict:
    """Fetch the most recent CI/CD deployment release metadata for a service."""
    key = service_name.strip().lower()
    if key not in DEPLOYMENTS:
        return {"found": False, "error": f"No deployment found for '{service_name}'."}
    return {"found": True, "service": key, **DEPLOYMENTS[key]}
