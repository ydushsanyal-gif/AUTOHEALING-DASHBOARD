from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

ALERTS_RECEIVED = Counter("selfheal_alerts_received_total", "Total alerts received")
REMEDIATIONS_TRIGGERED = Counter(
    "selfheal_remediations_triggered_total",
    "Total remediations triggered",
    ["cloud", "action", "status"],
)
ALERT_PROCESSING_TIME = Histogram("selfheal_alert_processing_seconds", "Alert processing duration")


def metrics_response():
    return generate_latest(), CONTENT_TYPE_LATEST
