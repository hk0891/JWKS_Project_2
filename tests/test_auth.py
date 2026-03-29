from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_auth_valid():
    res = client.post("/auth", json={"username": "userABC", "password": "password123"})
    assert res.status_code == 200
    assert "token" in res.json()

def test_auth_expired():
    res = client.post("/auth?expired=true", json={"username": "userABC", "password": "password123"})
    assert res.status_code == 200
    assert "token" in res.json()
