def gcp_action(data: dict) -> dict:
    return {
        "cloud": "gcp",
        "status": "success",
        "message": f"Mock GCP action executed: {data['action']} on {data['service']} in {data.get('region', 'unknown')}",
    }
