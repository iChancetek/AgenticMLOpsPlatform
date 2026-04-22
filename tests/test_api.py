from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert "pubsub" in response.json()["subsystems"]

def test_list_datasets():
    response = client.get("/datasets/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_auth_me():
    response = client.get("/auth/me")
    assert response.status_code == 200
    assert response.json()["role"] == "admin"
