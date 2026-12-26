"""Pure business logic for calculator operations."""

Number = int | float


def add(a: Number, b: Number) -> Number:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return the difference between two numbers."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Return the product of two numbers."""
    return a * b


def divide(a: Number, b: Number) -> Number:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    return a / b


def modulus(a: Number, b: Number) -> Number:
    """Return the remainder of a divided by b."""
    if b == 0:
        raise ValueError("Modulus by zero is not allowed")
    return a % b


def power(a: Number, b: Number) -> Number:
    """Raise a to the power of b."""
    return a**b
