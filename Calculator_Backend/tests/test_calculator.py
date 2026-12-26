"""Unit tests for the calculator business logic."""

import pytest

from app.calculator import (
    add_numbers,
    calculate_modulus,
    calculate_power,
    divide_numbers,
    multiply_numbers,
    subtract_numbers,
)


@pytest.mark.parametrize(
    ("first_number", "second_number", "expected_result"),
    [(10, 20, 30), (0, 0, 0), (-10, -20, -30), (1.5, 2.25, 3.75)],
)
def test_add_numbers(
    first_number: int | float,
    second_number: int | float,
    expected_result: int | float,
) -> None:
    """Check addition with integer and floating-point values."""
    assert add_numbers(first_number, second_number) == expected_result


def test_add_numbers_preserves_integer_result_type() -> None:
    """Check that adding integers returns an integer."""
    assert type(add_numbers(10, 20)) is int


def test_add_numbers_rejects_boolean_operands() -> None:
    """Check that booleans are rejected as numeric operands."""
    with pytest.raises(TypeError, match="first_number must be an integer or float"):
        add_numbers(True, 2)


@pytest.mark.parametrize(
    ("first_number", "second_number", "expected_result"),
    [(20, 10, 10), (0, 0, 0), (-10, -20, 10), (5.5, 2.25, 3.25)],
)
def test_subtract_numbers(
    first_number: int | float,
    second_number: int | float,
    expected_result: int | float,
) -> None:
    """Check subtraction with integer and floating-point values."""
    assert subtract_numbers(first_number, second_number) == expected_result


@pytest.mark.parametrize(
    ("first_number", "second_number", "expected_result"),
    [(10, 20, 200), (0, 20, 0), (-10, 3, -30), (1.5, 2.0, 3.0)],
)
def test_multiply_numbers(
    first_number: int | float,
    second_number: int | float,
    expected_result: int | float,
) -> None:
    """Check multiplication with integer and floating-point values."""
    assert multiply_numbers(first_number, second_number) == expected_result


@pytest.mark.parametrize(
    ("first_number", "second_number", "expected_result"),
    [(20, 5, 4.0), (0, 5, 0.0), (-10, 2, -5.0), (5.5, 2.0, 2.75)],
)
def test_divide_numbers(
    first_number: int | float,
    second_number: int | float,
    expected_result: float,
) -> None:
    """Check division results are floats for integer and floating-point inputs."""
    assert divide_numbers(first_number, second_number) == expected_result
    assert type(divide_numbers(first_number, second_number)) is float


def test_divide_numbers_by_zero() -> None:
    """Check that division by zero raises a descriptive exception."""
    with pytest.raises(ZeroDivisionError, match="Division by zero"):
        divide_numbers(10, 0)


@pytest.mark.parametrize(
    ("first_number", "second_number", "expected_result"),
    [(10, 3, 1), (0, 5, 0), (-10, 3, 2), (5.5, 2.0, 1.5)],
)
def test_calculate_modulus(
    first_number: int | float,
    second_number: int | float,
    expected_result: int | float,
) -> None:
    """Check modulus with integer and floating-point values."""
    assert calculate_modulus(first_number, second_number) == expected_result


def test_calculate_modulus_by_zero() -> None:
    """Check that modulus by zero raises a descriptive exception."""
    with pytest.raises(ZeroDivisionError, match="Modulus by zero"):
        calculate_modulus(10, 0)


@pytest.mark.parametrize(
    ("first_number", "second_number", "expected_result"),
    [(2, 3, 8), (5, 0, 1), (-2, 3, -8), (9, 0.5, 3.0)],
)
def test_calculate_power(
    first_number: int | float,
    second_number: int | float,
    expected_result: int | float,
) -> None:
    """Check exponentiation with integer and floating-point values."""
    assert calculate_power(first_number, second_number) == expected_result
