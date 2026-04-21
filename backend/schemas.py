from typing import Optional
from pydantic import BaseModel, Field


class AlertPayload(BaseModel):
    cloud: str = Field(..., examples=["aws"])
    service: str = Field(..., examples=["orders-api"])
    metric: str = Field(..., examples=["cpu_usage"])
    severity: str = Field(..., examples=["high"])
    value: float = Field(..., examples=[95])
    threshold: float = Field(..., examples=[80])
    region: Optional[str] = Field(default="unknown", examples=["ap-south-1"])


class RemediationRequest(BaseModel):
    cloud: str
    service: str
    action: str
    region: Optional[str] = "unknown"
