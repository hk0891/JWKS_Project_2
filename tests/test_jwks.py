from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_jwks():
    res = client.get("/.well-known/jwks.json")
    assert res.status_code == 200
    assert "keys" in res.json()
