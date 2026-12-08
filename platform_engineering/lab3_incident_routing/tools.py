"""
Shared SRE Specialist Tools for Lab 3.
"""

try:
    from .data import K8S_WORKLOADS, DATABASES, FINOPS_SPEND
except ImportError:
    from data import K8S_WORKLOADS, DATABASES, FINOPS_SPEND


def get_k8s_pod_status(service_name: str) -> dict:
    """Inspect GKE pod readiness and container restart reasons for a service."""
    key = service_name.strip().lower()
    if key not in K8S_WORKLOADS:
        return {"found": False, "error": f"Workload '{service_name}' not found."}
    return {"found": True, "service": key, **K8S_WORKLOADS[key]}


def get_database_health(db_name: str) -> dict:
    """Inspect Cloud SQL CPU utilization and connection pool saturation."""
    key = db_name.strip().lower()
    if key not in DATABASES:
        return {"found": False, "error": f"Database '{db_name}' not found."}
    return {"found": True, "database": key, **DATABASES[key]}


def get_team_cloud_spend(project_name: str) -> dict:
    """Check monthly cloud spend, budget, and cost anomalies for a GCP project/environment."""
    key = project_name.strip().lower()
    if key not in FINOPS_SPEND:
        return {"found": False, "error": f"No FinOps billing record for '{project_name}'."}
    return {"found": True, "project": key, **FINOPS_SPEND[key]}
