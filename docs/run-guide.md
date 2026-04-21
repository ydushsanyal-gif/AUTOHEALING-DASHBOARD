# Run guide

## Start
```bash
cp .env.example .env
docker compose up --build
```

## Test alert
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

## Cooldown test
Run the same curl again within 120 seconds. The second alert should be stored with remediation skipped due to cooldown.
