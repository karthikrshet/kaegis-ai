# Aegis AI Platform - Production Operations & Incident Runbooks

## Service Level Objectives (SLOs) & SLIs

| Service Metric | SLI (Service Level Indicator) | Target SLO | Alert Threshold |
| :--- | :--- | :--- | :--- |
| **API Gateway Availability** | HTTP 2xx/3xx/4xx vs 5xx ratio | **99.95%** uptime | < 99.9% over 5 mins |
| **LLM Gateway P95 Latency** | Request duration latency ms | **< 350 ms** p95 | > 500 ms over 5 mins |
| **RAG Retrieval Precision** | Cosine similarity score | **> 0.85** | < 0.70 |
| **AI Firewall False Positives** | Legitimate requests blocked | **< 0.01%** | > 0.05% |

---

## Incident Response Runbooks

### Incident 1: Primary Database Failover & Slow Query Alert
- **Symptom**: `SlowQueryDetectionMiddleware` logs requests exceeding 500ms threshold or PostgreSQL connection pool saturation.
- **Runbook Procedure**:
  1. Check active database connections: `SELECT count(*) FROM pg_stat_activity;`
  2. Inspect slow queries: `SELECT query, calls, total_exec_time FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 5;`
  3. Scale SQLAlchemy `AsyncEngine` pool or trigger read-replica failover via AWS RDS / Azure PostgreSQL HA.

### Incident 2: Celery Worker Queue Backlog / DLQ Spike
- **Symptom**: Redis `processing_queue_length` exceeds 1000 tasks or Dead-Letter Queue (DLQ) receives unhandled exceptions.
- **Runbook Procedure**:
  1. Inspect DLQ messages: `python -m apps.api.routers.jobs` endpoint `/jobs/telemetry`.
  2. Scale worker pods in K8s: `kubectl scale deployment aegis-worker --replicas=10`.
  3. Replay failed jobs after bug fix: `celery -A apps.worker.main call aegis_tasks.retry_dlq`.
