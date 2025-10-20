from app.app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_get_item():
    r = client.get("/items/42")
    assert r.status_code == 200
    assert r.json()["id"] == 42
    assert r.json()["name"] == "Item 42"
