"""Pure business logic for calculator operations."""

Number = int | float


def _validate_operands(first_number: Number, second_number: Number) -> None:
    """Reject operands that are not integers or floating-point values."""
    for operand_name, operand in (
        ("first_number", first_number),
        ("second_number", second_number),
    ):
        if isinstance(operand, bool) or not isinstance(operand, (int, float)):
            raise TypeError(f"{operand_name} must be an integer or float")


def add_numbers(first_number: Number, second_number: Number) -> Number:
    """Return the sum of two numbers."""
    _validate_operands(first_number, second_number)
    return first_number + second_number


def subtract_numbers(first_number: Number, second_number: Number) -> Number:
    """Return the first number minus the second."""
    _validate_operands(first_number, second_number)
    return first_number - second_number


def multiply_numbers(first_number: Number, second_number: Number) -> Number:
    """Return the product of two numbers."""
    _validate_operands(first_number, second_number)
    return first_number * second_number


def divide_numbers(first_number: Number, second_number: Number) -> float:
    """Return the quotient, or raise an error if the divisor is zero."""
    _validate_operands(first_number, second_number)
    if second_number == 0:
        raise ZeroDivisionError("Division by zero is not allowed")
    return first_number / second_number


def calculate_modulus(first_number: Number, second_number: Number) -> Number:
    """Return the remainder, or raise an error if the divisor is zero."""
    _validate_operands(first_number, second_number)
    if second_number == 0:
        raise ZeroDivisionError("Modulus by zero is not allowed")
    return first_number % second_number


def calculate_power(first_number: Number, second_number: Number) -> Number:
    """Raise the first number to the power of the second."""
    _validate_operands(first_number, second_number)
    return first_number**second_number
