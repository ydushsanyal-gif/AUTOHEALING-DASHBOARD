import os
import requests


def send_notification(title: str, message: str) -> None:
    webhook = os.getenv("SLACK_WEBHOOK_URL", "").strip()
    if not webhook:
        return

    try:
        requests.post(webhook, json={"text": f"*{title}*\n{message}"}, timeout=5)
    except requests.RequestException:
        pass
