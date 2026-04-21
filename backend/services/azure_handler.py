def azure_action(data: dict) -> dict:
    return {
        "cloud": "azure",
        "status": "success",
        "message": f"Mock Azure action executed: {data['action']} on {data['service']} in {data.get('region', 'unknown')}",
    }
