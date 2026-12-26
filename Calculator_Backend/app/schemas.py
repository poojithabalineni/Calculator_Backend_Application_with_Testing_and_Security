"""Pydantic request and response schemas."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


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
    """Validated operands with descriptive Python names and stable JSON aliases."""

    model_config = ConfigDict(strict=True, populate_by_name=True)

    first_number: Number = Field(validation_alias="a", serialization_alias="a")
    second_number: Number = Field(validation_alias="b", serialization_alias="b")


class CalculationResponse(BaseModel):
    """Calculation result with the established JSON field names."""

    model_config = ConfigDict(populate_by_name=True)

    operation: Operation
    first_number: Number = Field(validation_alias="a", serialization_alias="a")
    second_number: Number = Field(validation_alias="b", serialization_alias="b")
    result: Number
