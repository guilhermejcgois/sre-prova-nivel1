import pytest
from app.app import app as flask_app


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as client:
        yield client


def test_home_endpoint(client):
    """Testa se o endpoint principal retorna os campos esperados."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert "message" in data
    assert "version" in data
    assert "total_requests" in data


def test_health_endpoint(client):
    """Testa se o endpoint de health check retorna status healthy."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"
    assert "timestamp" in data


def test_request_counter(client):
    """Testa se o contador de requisições incrementa a cada chamada."""
    response1 = client.get("/")
    count1 = response1.get_json()["total_requests"]

    response2 = client.get("/")
    count2 = response2.get_json()["total_requests"]

    assert count2 == count1 + 1
