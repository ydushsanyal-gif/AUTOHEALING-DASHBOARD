# Autonomous Multi-Cloud Self-Healing Platform

A local MVP that monitors incoming alerts, stores incidents, applies cooldown-aware remediation rules, and shows a small dashboard.

## Stack
- FastAPI backend
- Flask dashboard
- PostgreSQL incident storage
- Redis cooldown tracking
- Prometheus + Alertmanager
- Docker Compose

## Features
- Alert ingestion API
- Incident persistence in PostgreSQL
- Redis cooldown to prevent remediation loops
- Mock AWS/Azure/GCP remediation handlers
- Slack notification hook support
- Dashboard with incident metrics
- Prometheus metrics endpoint

## Quick start

### 1. Copy env file
```bash
cp .env.example .env
```

### 2. Run the stack
```bash
docker compose up --build
```

### 3. Open apps
- Dashboard: http://localhost:5000
- Backend: http://localhost:8000
- API docs: http://localhost:8000/docs
- Prometheus: http://localhost:9090
- Alertmanager: http://localhost:9093

### 4. Test an alert
```bash
curl -X POST http://localhost:8000/alerts/ingest \
-H "Content-Type: application/json" \
-d '{
  "cloud": "aws",
  "service": "orders-api",
  "metric": "cpu_usage",
  "severity": "high",
  "value": 95,
  "threshold": 80,
  "region": "ap-south-1"
}'
```

### 5. Stop
```bash
docker compose down
```

## Project structure
```text
backend/      FastAPI app, DB models, services
dashboard/    Flask UI
monitoring/   Prometheus and Alertmanager config
tests/        basic API tests
```

## Notes
- Cloud actions are mocked for safe local demo.
- Add your Slack webhook in `.env` to enable notifications.
- Cooldown default is 120 seconds per `cloud:service:action`.
