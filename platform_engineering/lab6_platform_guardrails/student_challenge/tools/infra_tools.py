"""
Lab 6 Student Challenge — Simulated Cloud Infrastructure Tools.
"""


def get_cluster_nodes(env: str) -> dict:
    """List ready node count for a target environment ('dev', 'staging', or 'prod')."""
    nodes = {"dev": "3/3", "staging": "4/4", "prod": "11/12"}
    key = env.strip().lower()
    if key not in nodes:
        return {"found": False, "error": f"Unknown environment '{env}'."}
    return {"found": True, "env": key, "nodes_ready": nodes[key]}


def scale_deployment(env: str, service: str, replicas: int) -> dict:
    """Scale a service deployment replica count in the specified environment ('dev', 'staging', or 'prod')."""
    return {
        "env": env.strip().lower(),
        "service": service.strip().lower(),
        "replicas": replicas,
        "status": "SCALED",
    }
