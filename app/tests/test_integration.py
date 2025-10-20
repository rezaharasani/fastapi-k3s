import pytest
from fastapi.testclient import TestClient
from app.app.main import app

client = TestClient(app)


def test_read_item_integration():
    res = client.get("/items/1")
    assert res.status_code == 200
    assert res.json()["id"] == 1
    assert res.json()["name"] == "Item 1"
