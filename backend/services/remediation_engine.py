from services.aws_handler import aws_action
from services.azure_handler import azure_action
from services.gcp_handler import gcp_action


def execute_remediation(action_data: dict) -> dict:
    cloud = action_data.get("cloud", "").lower()

    if cloud == "aws":
        return aws_action(action_data)
    if cloud == "azure":
        return azure_action(action_data)
    if cloud == "gcp":
        return gcp_action(action_data)

    return {"status": "failed", "reason": f"unknown cloud: {cloud}"}
