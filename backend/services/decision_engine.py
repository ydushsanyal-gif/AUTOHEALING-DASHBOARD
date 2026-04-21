import os
import time
from redis import Redis
from sqlalchemy.orm import Session
from models.incident import Incident
from services.notifier import send_notification
from services.remediation_engine import execute_remediation
from utils.metrics import ALERT_PROCESSING_TIME, REMEDIATIONS_TRIGGERED

REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
COOLDOWN_SECONDS = int(os.getenv("COOLDOWN_SECONDS", "120"))
redis_client = Redis.from_url(REDIS_URL, decode_responses=True)

DEFAULT_RULES = {
    "cpu_usage": "restart_service",
    "memory_usage": "scale_out",
    "http_5xx_rate": "rollback_release",
    "region_unreachable": "failover_dns",
}


def _select_action(metric: str) -> str:
    return DEFAULT_RULES.get(metric, "restart_service")


@ALERT_PROCESSING_TIME.time()
def process_alert(alert: dict, db: Session) -> dict:
    action = _select_action(alert["metric"])
    cooldown_key = f"cooldown:{alert['cloud']}:{alert['service']}:{action}"
    cooled_down = redis_client.exists(cooldown_key) == 1

    incident = Incident(
        cloud=alert["cloud"],
        service=alert["service"],
        metric=alert["metric"],
        severity=alert["severity"],
        value=alert["value"],
        threshold=alert["threshold"],
        region=alert.get("region", "unknown"),
        remediation_action=action,
        was_cooled_down=cooled_down,
    )

    if alert["value"] <= alert["threshold"]:
        incident.status = "ignored"
        incident.remediation_status = "not_required"
        incident.remediation_message = "Threshold not breached"
        db.add(incident)
        db.commit()
        db.refresh(incident)
        return {
            "status": "ignored",
            "incident_id": incident.id,
            "reason": "threshold not breached",
        }

    if cooled_down:
        incident.status = "cooldown"
        incident.remediation_status = "skipped"
        incident.remediation_message = f"Cooldown active for {action}"
        db.add(incident)
        db.commit()
        db.refresh(incident)
        send_notification(
            "Remediation skipped",
            f"{alert['cloud']} {alert['service']} skipped because cooldown is active.",
        )
        REMEDIATIONS_TRIGGERED.labels(alert["cloud"], action, "skipped").inc()
        return {
            "status": "cooldown",
            "incident_id": incident.id,
            "action": action,
            "message": incident.remediation_message,
        }

    result = execute_remediation(
        {
            "cloud": alert["cloud"],
            "service": alert["service"],
            "action": action,
            "region": alert.get("region", "unknown"),
            "timestamp": int(time.time()),
        }
    )
    redis_client.setex(cooldown_key, COOLDOWN_SECONDS, 1)

    incident.status = "remediation_triggered"
    incident.remediation_status = result.get("status", "unknown")
    incident.remediation_message = result.get("message", result.get("reason", ""))

    db.add(incident)
    db.commit()
    db.refresh(incident)

    send_notification(
        "Remediation triggered",
        f"Incident {incident.id}: {action} for {alert['cloud']} {alert['service']} -> {incident.remediation_status}",
    )
    REMEDIATIONS_TRIGGERED.labels(alert["cloud"], action, incident.remediation_status).inc()

    return {
        "status": "triggered",
        "incident_id": incident.id,
        "action": action,
        "remediation_result": result,
    }
