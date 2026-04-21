from fastapi import FastAPI, Response
from database import Base, engine
from routes.alerts import router as alerts_router
from routes.incidents import router as incidents_router
from routes.remediation import router as remediation_router
from utils.metrics import metrics_response

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Autonomous Multi-Cloud Self-Healing Platform")
app.include_router(alerts_router, prefix="/alerts", tags=["Alerts"])
app.include_router(incidents_router, prefix="/incidents", tags=["Incidents"])
app.include_router(remediation_router, prefix="/remediation", tags=["Remediation"])


@app.get("/")
def root():
    return {"message": "Self-Healing Platform Backend Running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/metrics")
def metrics():
    content, content_type = metrics_response()
    return Response(content=content, media_type=content_type)
