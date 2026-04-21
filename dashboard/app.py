from flask import Flask, render_template
import requests

app = Flask(__name__)
BACKEND = "http://backend:8000"


def safe_get(path: str, default):
    try:
        return requests.get(f"{BACKEND}{path}", timeout=5).json()
    except Exception:
        return default


@app.route("/")
def home():
    health = safe_get("/health", {"status": "backend unreachable"})
    incidents = safe_get("/incidents", {"incidents": []})
    summary = safe_get(
        "/incidents/summary",
        {"total_incidents": 0, "successful_remediations": 0, "skipped_remediations": 0, "by_cloud": {}},
    )
    return render_template(
        "index.html",
        health=health,
        incidents=incidents.get("incidents", [])[:10],
        summary=summary,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
