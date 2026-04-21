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


def test_health_endpoint(client):
    """Testa se o endpoint de health check retorna status healthy."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"
    assert "timestamp" in data


def test_metrics_campos_presentes(client):
    """Testa se o endpoint /metrics retorna todos os campos esperados."""
    response = client.get("/metrics")
    assert response.status_code == 200
    data = response.get_json()
    campos_esperados = [
        "total_requests",
        "successful_requests",
        "failed_requests",
        "success_rate_percent",
        "uptime_seconds",
        "uptime_minutes",
    ]
    for campo in campos_esperados:
        assert campo in data, f"Campo ausente nas métricas: {campo}"


def test_metrics_contabiliza_requisicoes(client):
    """Testa se /metrics reflete corretamente as requisições realizadas."""
    # Arrange: captura estado inicial das métricas
    inicial = client.get("/metrics").get_json()
    total_inicial = inicial["total_requests"]
    sucesso_inicial = inicial["successful_requests"]

    # Act: realiza duas requisições bem-sucedidas
    client.get("/")
    client.get("/")

    # Assert: métricas devem ter incrementado
    atual = client.get("/metrics").get_json()
    assert atual["total_requests"] == total_inicial + 2
    assert atual["successful_requests"] == sucesso_inicial + 2
    assert atual["failed_requests"] == inicial["failed_requests"]


def test_metrics_success_rate_sem_erros(client):
    """Testa se a taxa de sucesso é 100% quando não há erros."""
    client.get("/")

    data = client.get("/metrics").get_json()
    assert data["success_rate_percent"] == 100.0


def test_metrics_uptime_positivo(client):
    """Testa se o uptime reportado é um valor positivo."""
    data = client.get("/metrics").get_json()
    assert data["uptime_seconds"] >= 0
    assert data["uptime_minutes"] >= 0
