"""Pydantic request and response schemas."""

from typing import Literal

from pydantic import BaseModel, ConfigDict


Number = int | float
Operation = Literal[
    "addition",
    "subtraction",
    "multiplication",
    "division",
    "modulus",
    "power",
]


class CalculationRequest(BaseModel):
    """Input fields for a two-number calculation."""

    model_config = ConfigDict(strict=True)

    a: Number
    b: Number


class CalculationResponse(BaseModel):
    """Successful calculation response."""

    operation: Operation
    a: Number
    b: Number
    result: Number
