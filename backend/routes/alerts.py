from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas import AlertPayload
from services.decision_engine import process_alert
from utils.metrics import ALERTS_RECEIVED

router = APIRouter()


@router.post("/ingest")
def ingest_alert(payload: AlertPayload, db: Session = Depends(get_db)):
    ALERTS_RECEIVED.inc()
    result = process_alert(payload.model_dump(), db)
    return {"received": payload.model_dump(), "decision": result}
