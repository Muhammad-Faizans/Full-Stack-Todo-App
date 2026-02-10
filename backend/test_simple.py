"""
Simple test to verify the backend is working properly
"""
from fastapi.testclient import TestClient
from main import app

def test_health_endpoint():
    client = TestClient(app)
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

if __name__ == "__main__":
    test_health_endpoint()
    print("Health check test passed!")