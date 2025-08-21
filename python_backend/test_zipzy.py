from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_zipzy_health():
    response = client.get("/zipzy/health")
    assert response.status_code == 200
    data = response.json()
    assert data["service"] == "zipzy"
    assert data["status"] == "ok"


def test_zipzy_categories():
    response = client.get("/zipzy/categories/")
    assert response.status_code == 200
    data = response.json()
    assert "categories" in data
    assert "food" in data["categories"]