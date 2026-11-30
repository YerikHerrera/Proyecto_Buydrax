"""Endpoints básicos de sistema."""

from fastapi.testclient import TestClient


def test_docs_y_openapi():
    from app.main import app
    client = TestClient(app, raise_server_exceptions=False)
    assert client.get("/docs").status_code == 200
    assert client.get("/openapi.json").status_code == 200
    assert client.get("/redoc").status_code == 200


def test_health():
    from app.main import app
    client = TestClient(app, raise_server_exceptions=False)
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_404():
    from app.main import app
    client = TestClient(app, raise_server_exceptions=False)
    assert client.get("/ruta-que-no-existe-12345").status_code == 404
