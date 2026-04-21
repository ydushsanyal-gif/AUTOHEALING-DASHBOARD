from fastapi import APIRouter
from schemas import RemediationRequest
from services.remediation_engine import execute_remediation

router = APIRouter()


@router.post("/execute")
def execute(data: RemediationRequest):
    result = execute_remediation(data.model_dump())
    return {"result": result}
