def aws_action(data: dict) -> dict:
    return {
        "cloud": "aws",
        "status": "success",
        "message": f"Mock AWS action executed: {data['action']} on {data['service']} in {data.get('region', 'unknown')}",
    }
