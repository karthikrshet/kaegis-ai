from fastapi.testclient import TestClient

from apps.api.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["platform"] == "Aegis AI Platform"
    assert data["status"] == "OPERATIONAL"


def test_healthz_endpoint():
    response = client.get("/healthz")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "HEALTHY"


def test_llm_gateway_completion():
    payload = {
        "provider": "openai",
        "model": "gpt-4o",
        "messages": [{"role": "user", "content": "Hello Aegis"}],
    }
    response = client.post("/api/v1/llm/chat/completions", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "content" in data
    assert data["provider"] == "openai"


def test_job_worker_telemetry():
    response = client.get("/api/v1/jobs/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert data["worker_health"] == "HEALTHY"
    assert "active_workers_count" in data


def test_infrastructure_ops_telemetry():
    response = client.get("/api/v1/infrastructure/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert "cpu_utilization_pct" in data
    assert data["nodes_count"] > 0


def test_event_bus_publishing():
    payload = {
        "topic": "rag_indexing",
        "event_type": "document_chunked",
        "payload": {"document_id": "doc_101", "chunks": 45},
    }
    response = client.post("/api/v1/events/publish", params=payload, json={})
    assert response.status_code == 200
    data = response.json()
    assert data["topic"] == "rag_indexing"
    assert "event_id" in data


def test_threat_firewall_secrets_blocking():
    payload = {
        "input_text": "Here is my secret key sk-12345678901234567890123456789012 for testing",
        "client_ip": "192.168.1.5",
    }
    response = client.post("/api/v1/security-center/firewall/evaluate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["is_blocked"] is True
    assert "SECRET_KEY_LEAK_PREVENTED" in data["threats_detected"]


def test_compliance_scorecard():
    response = client.get("/api/v1/compliance/scorecard")
    assert response.status_code == 200
    data = response.json()
    assert data["overall_compliance_score"] > 90
    assert data["frameworks"]["SOC2_TYPE_II"]["status"] == "COMPLIANT"
