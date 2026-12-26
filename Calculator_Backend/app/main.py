"""FastAPI application and REST endpoints."""

from fastapi import FastAPI, HTTPException, status

from app import calculator
from app.schemas import CalculationRequest, CalculationResponse

app = FastAPI(
    title="Calculator Backend API",
    description="A standalone calculator backend built with FastAPI.",
    version="1.0.0",
)


@app.get("/", tags=["General"])
def get_api_metadata() -> dict[str, str]:
    """Return the API name and useful endpoint paths."""
    return {
        "name": "Calculator Backend API",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health", tags=["General"])
def get_health_status() -> dict[str, str]:
    """Return the current application health status."""
    return {"status": "ok"}


@app.post("/calculate/add", response_model=CalculationResponse, tags=["Calculator"])
def add_numbers(request: CalculationRequest) -> CalculationResponse:
    """Return the sum of the request values."""
    return CalculationResponse(
        operation="addition",
        first_number=request.first_number,
        second_number=request.second_number,
        result=calculator.add_numbers(
            request.first_number,
            request.second_number,
        ),
    )


@app.post(
    "/calculate/subtract",
    response_model=CalculationResponse,
    tags=["Calculator"],
)
def subtract_numbers(request: CalculationRequest) -> CalculationResponse:
    """Return the first request value minus the second."""
    return CalculationResponse(
        operation="subtraction",
        first_number=request.first_number,
        second_number=request.second_number,
        result=calculator.subtract_numbers(
            request.first_number,
            request.second_number,
        ),
    )


@app.post(
    "/calculate/multiply",
    response_model=CalculationResponse,
    tags=["Calculator"],
)
def multiply_numbers(request: CalculationRequest) -> CalculationResponse:
    """Return the product of the request values."""
    return CalculationResponse(
        operation="multiplication",
        first_number=request.first_number,
        second_number=request.second_number,
        result=calculator.multiply_numbers(
            request.first_number,
            request.second_number,
        ),
    )


@app.post(
    "/calculate/divide",
    response_model=CalculationResponse,
    tags=["Calculator"],
)
def divide_numbers(request: CalculationRequest) -> CalculationResponse:
    """Return the quotient, or HTTP 400 if the divisor is zero."""
    try:
        result = calculator.divide_numbers(
            request.first_number,
            request.second_number,
        )
    except ZeroDivisionError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error
    return CalculationResponse(
        operation="division",
        first_number=request.first_number,
        second_number=request.second_number,
        result=result,
    )


@app.post(
    "/calculate/modulus",
    response_model=CalculationResponse,
    tags=["Calculator"],
)
def calculate_modulus(request: CalculationRequest) -> CalculationResponse:
    """Return the remainder, or HTTP 400 if the divisor is zero."""
    try:
        result = calculator.calculate_modulus(
            request.first_number,
            request.second_number,
        )
    except ZeroDivisionError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error
    return CalculationResponse(
        operation="modulus",
        first_number=request.first_number,
        second_number=request.second_number,
        result=result,
    )


@app.post(
    "/calculate/power",
    response_model=CalculationResponse,
    tags=["Calculator"],
)
def calculate_power(request: CalculationRequest) -> CalculationResponse:
    """Raise the first request value to the power of the second."""
    return CalculationResponse(
        operation="power",
        first_number=request.first_number,
        second_number=request.second_number,
        result=calculator.calculate_power(
            request.first_number,
            request.second_number,
        ),
    )
