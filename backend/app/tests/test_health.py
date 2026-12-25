from fastapi.testclient import TestClient

from app.core.config import settings
from app.main import app

client = TestClient(app)


def test_health_ok():
    r = client.get("/api/v1/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_model_unavailable_when_no_artifact(monkeypatch):
    monkeypatch.setattr(settings, "MODEL_PATH", "does_not_exist.keras")
    r = client.get("/api/v1/health/model")
    assert r.status_code == 200
    assert r.json()["status"] == "model_unavailable"