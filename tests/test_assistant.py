from backend.assist import assistant
from backend.main import app
from fastapi.testclient import TestClient


def test_local_guide(monkeypatch):
    monkeypatch.setenv("AI_ENABLED", "false")
    assert "Never pay" in assistant("Coach", "deposit", [])["body"]


def test_boundaries():
    assert (
        TestClient(app)
        .post("/v1/assist", json={"action": "Coach", "fields": {"text": "hello"}})
        .status_code
        == 401
    )
