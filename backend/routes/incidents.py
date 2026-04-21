from fastapi import APIRouter, Depends
from sqlalchemy import desc, func
from sqlalchemy.orm import Session
from database import get_db
from models.incident import Incident

router = APIRouter()


@router.get("/")
def list_incidents(db: Session = Depends(get_db)):
    incidents = db.query(Incident).order_by(desc(Incident.created_at)).all()
    return {
        "incidents": [
            {
                "id": i.id,
                "cloud": i.cloud,
                "service": i.service,
                "metric": i.metric,
                "severity": i.severity,
                "value": i.value,
                "threshold": i.threshold,
                "region": i.region,
                "status": i.status,
                "remediation_action": i.remediation_action,
                "remediation_status": i.remediation_status,
                "remediation_message": i.remediation_message,
                "created_at": i.created_at.isoformat(),
            }
            for i in incidents
        ]
    }


@router.get("/summary")
def incident_summary(db: Session = Depends(get_db)):
    total = db.query(func.count(Incident.id)).scalar() or 0
    by_cloud_rows = db.query(Incident.cloud, func.count(Incident.id)).group_by(Incident.cloud).all()
    success = db.query(func.count(Incident.id)).filter(Incident.remediation_status == "success").scalar() or 0
    skipped = db.query(func.count(Incident.id)).filter(Incident.remediation_status == "skipped").scalar() or 0
    return {
        "total_incidents": total,
        "successful_remediations": success,
        "skipped_remediations": skipped,
        "by_cloud": {cloud: count for cloud, count in by_cloud_rows},
    }
