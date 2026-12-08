"""
Lab 1: Deterministic SRE Diagnostic Tools.

Each function includes clear type annotations and docstrings so Gemini knows
exactly when to call it and what parameters to pass.
"""

from .data import CLUSTERS, SERVICE_METRICS, RECENT_DEPLOYMENTS


def check_cluster_health(cluster_name: str) -> dict:
    """
    Retrieve health status, node readiness, and resource utilization for a GKE cluster.

    Use this tool when an engineer asks about Kubernetes/GKE cluster health,
    node readiness, CPU/memory utilization, or node pressure issues.

    Args:
        cluster_name: GKE cluster name (e.g., 'gke-prod-us', 'gke-prod-eu', 'gke-staging-us').

    Returns:
        Dictionary with cluster health telemetry or an error if not found.
    """
    key = cluster_name.strip().lower()
    if key not in CLUSTERS:
        return {"found": False, "error": f"Cluster '{cluster_name}' not found."}
    return {"found": True, **CLUSTERS[key]}


def get_service_metrics(service_name: str) -> dict:
    """
    Retrieve live Golden Signals (5xx error rate, P99 latency, pod restarts) for a microservice.

    Use this tool when checking whether a service is experiencing errors,
    high latency, or CrashLoopBackOff / pod restarts.

    Args:
        service_name: Service name (e.g., 'payments-api', 'checkout-svc', 'auth-gateway').

    Returns:
        Dictionary containing Golden Signal metrics or an error if not found.
    """
    key = service_name.strip().lower()
    if key not in SERVICE_METRICS:
        return {"found": False, "error": f"Service '{service_name}' not found."}
    return {"found": True, **SERVICE_METRICS[key]}


def get_recent_deployments(service_name: str) -> dict:
    """
    List the most recent CI/CD deployments for a service.

    Use this tool during incident triage to check if a recent release
    may have introduced regressions or configuration changes.

    Args:
        service_name: Service name (e.g., 'payments-api', 'checkout-svc', 'auth-gateway').

    Returns:
        Dictionary with recent deployment records or an error if not found.
    """
    key = service_name.strip().lower()
    if key not in RECENT_DEPLOYMENTS:
        return {"found": False, "error": f"No deployment history found for '{service_name}'."}
    return {"found": True, "service": key, "deployments": RECENT_DEPLOYMENTS[key]}
