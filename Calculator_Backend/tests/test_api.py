"""API integration tests using FastAPI's TestClient."""

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def api_test_client() -> TestClient:
    """Create a test client for the calculator API."""
    return TestClient(app)


def test_api_metadata_endpoint(api_test_client: TestClient) -> None:
    """Check the root endpoint's API metadata."""
    response = api_test_client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "Calculator Backend API"


def test_health_endpoint(api_test_client: TestClient) -> None:
    """Check that the health endpoint reports a healthy application."""
    response = api_test_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize(
    ("operation_path", "expected_operation"),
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
    api_test_client: TestClient,
    operation_path: str,
    expected_operation: str,
) -> None:
    """Check each endpoint and its established response fields."""
    response = api_test_client.post(
        f"/calculate/{operation_path}",
        json={"a": 10, "b": 2},
    )
    assert response.status_code == 200
    response_body = response.json()
    assert response_body["operation"] == expected_operation
    assert response_body["a"] == 10
    assert response_body["b"] == 2
    assert "result" in response_body


def test_calculator_endpoint_preserves_integer_result_type(
    api_test_client: TestClient,
) -> None:
    """Check that integer addition remains an integer in the API response."""
    response = api_test_client.post(
        "/calculate/add",
        json={"a": 10, "b": 20},
    )
    assert response.status_code == 200
    assert type(response.json()["result"]) is int


def test_calculator_endpoint_accepts_float_inputs(
    api_test_client: TestClient,
) -> None:
    """Check that floating-point operands produce a floating-point result."""
    response = api_test_client.post(
        "/calculate/add",
        json={"a": 1.5, "b": 2.25},
    )
    assert response.status_code == 200
    assert response.json()["result"] == 3.75
    assert type(response.json()["result"]) is float


@pytest.mark.parametrize("operation_path", ["divide", "modulus"])
def test_zero_divisor_returns_bad_request(
    api_test_client: TestClient,
    operation_path: str,
) -> None:
    """Check that division and modulus reject a zero divisor with HTTP 400."""
    response = api_test_client.post(
        f"/calculate/{operation_path}",
        json={"a": 10, "b": 0},
    )
    assert response.status_code == 400
    assert "detail" in response.json()


@pytest.mark.parametrize("invalid_first_number", ["10", True, None, [], {}])
def test_invalid_operand_type_returns_unprocessable_entity(
    api_test_client: TestClient,
    invalid_first_number: object,
) -> None:
    """Check that invalid JSON operands are rejected by request validation."""
    response = api_test_client.post(
        "/calculate/add",
        json={"a": invalid_first_number, "b": 20},
    )
    assert response.status_code == 422
