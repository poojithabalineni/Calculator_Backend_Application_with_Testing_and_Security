"""API integration tests using FastAPI's TestClient."""

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client() -> TestClient:
    """Create a TestClient fixture."""
    return TestClient(app)


def test_root(client: TestClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "Calculator Backend API"


def test_health(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize(
    ("path", "operation"),
    [
        ("add", "addition"),
        ("subtract", "subtraction"),
        ("multiply", "multiplication"),
        ("divide", "division"),
        ("modulus", "modulus"),
        ("power", "power"),
    ],
)
def test_calculator_endpoints(
    client: TestClient, path: str, operation: str
) -> None:
    response = client.post(f"/calculate/{path}", json={"a": 10, "b": 2})
    assert response.status_code == 200
    body = response.json()
    assert body["operation"] == operation
    assert body["a"] == 10
    assert body["b"] == 2
    assert "result" in body


@pytest.mark.parametrize("path", ["divide", "modulus"])
def test_zero_divisor(client: TestClient, path: str) -> None:
    response = client.post(f"/calculate/{path}", json={"a": 10, "b": 0})
    assert response.status_code == 400
    assert "detail" in response.json()


def test_invalid_input_type(client: TestClient) -> None:
    response = client.post("/calculate/add", json={"a": "10", "b": 20})
    assert response.status_code == 422
