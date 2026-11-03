from app import app


def test_health_returns_ok():
    with app.test_client() as client:
        response = client.get("/health")
    data = response.get_json()
    assert response.status_code == 200
    assert data["status"] == "ok"
    assert data["version"] == "1.0"


def test_missing_route_returns_404():
    with app.test_client() as client:
        response = client.get("/missing")
    assert response.status_code == 404


def test_health_uses_environment_value(monkeypatch):
    monkeypatch.setenv("LAB_MESSAGE", "Hello from a test")
    with app.test_client() as client:
        response = client.get("/health")
    assert response.get_json()["message"] == "Hello from a test"
