"""Unit tests for the calculator business logic."""

import pytest

from app.calculator import add, divide, modulus, multiply, power, subtract


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(10, 20, 30), (0, 0, 0), (-10, -20, -30), (1.5, 2.25, 3.75)],
)
def test_add(a: int | float, b: int | float, expected: int | float) -> None:
    assert add(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(20, 10, 10), (0, 0, 0), (-10, -20, 10), (5.5, 2.25, 3.25)],
)
def test_subtract(a: int | float, b: int | float, expected: int | float) -> None:
    assert subtract(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(10, 20, 200), (0, 20, 0), (-10, 3, -30), (1.5, 2.0, 3.0)],
)
def test_multiply(a: int | float, b: int | float, expected: int | float) -> None:
    assert multiply(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(20, 5, 4), (0, 5, 0), (-10, 2, -5), (5.5, 2.0, 2.75)],
)
def test_divide(a: int | float, b: int | float, expected: int | float) -> None:
    assert divide(a, b) == expected


def test_divide_by_zero() -> None:
    with pytest.raises(ValueError, match="Division by zero"):
        divide(10, 0)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(10, 3, 1), (0, 5, 0), (-10, 3, 2), (5.5, 2.0, 1.5)],
)
def test_modulus(a: int | float, b: int | float, expected: int | float) -> None:
    assert modulus(a, b) == expected


def test_modulus_by_zero() -> None:
    with pytest.raises(ValueError, match="Modulus by zero"):
        modulus(10, 0)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(2, 3, 8), (5, 0, 1), (-2, 3, -8), (9, 0.5, 3.0)],
)
def test_power(a: int | float, b: int | float, expected: int | float) -> None:
    assert power(a, b) == expected
