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
def root() -> dict[str, str]:
    """Return basic API information."""
    return {
        "name": "Calculator Backend API",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health", tags=["General"])
def health() -> dict[str, str]:
    """Report application health."""
    return {"status": "ok"}


@app.post("/calculate/add", response_model=CalculationResponse, tags=["Calculator"])
def add_numbers(request: CalculationRequest) -> CalculationResponse:
    """Add two numbers."""
    return CalculationResponse(
        operation="addition",
        a=request.a,
        b=request.b,
        result=calculator.add(request.a, request.b),
    )


@app.post(
    "/calculate/subtract",
    response_model=CalculationResponse,
    tags=["Calculator"],
)
def subtract_numbers(request: CalculationRequest) -> CalculationResponse:
    """Subtract the second number from the first."""
    return CalculationResponse(
        operation="subtraction",
        a=request.a,
        b=request.b,
        result=calculator.subtract(request.a, request.b),
    )


@app.post(
    "/calculate/multiply",
    response_model=CalculationResponse,
    tags=["Calculator"],
)
def multiply_numbers(request: CalculationRequest) -> CalculationResponse:
    """Multiply two numbers."""
    return CalculationResponse(
        operation="multiplication",
        a=request.a,
        b=request.b,
        result=calculator.multiply(request.a, request.b),
    )


@app.post(
    "/calculate/divide",
    response_model=CalculationResponse,
    tags=["Calculator"],
)
def divide_numbers(request: CalculationRequest) -> CalculationResponse:
    """Divide the first number by the second."""
    try:
        result = calculator.divide(request.a, request.b)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc
    return CalculationResponse(
        operation="division",
        a=request.a,
        b=request.b,
        result=result,
    )


@app.post(
    "/calculate/modulus",
    response_model=CalculationResponse,
    tags=["Calculator"],
)
def modulus_numbers(request: CalculationRequest) -> CalculationResponse:
    """Return the remainder of dividing the first number by the second."""
    try:
        result = calculator.modulus(request.a, request.b)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc
    return CalculationResponse(
        operation="modulus",
        a=request.a,
        b=request.b,
        result=result,
    )


@app.post(
    "/calculate/power",
    response_model=CalculationResponse,
    tags=["Calculator"],
)
def power_numbers(request: CalculationRequest) -> CalculationResponse:
    """Raise the first number to the power of the second."""
    return CalculationResponse(
        operation="power",
        a=request.a,
        b=request.b,
        result=calculator.power(request.a, request.b),
    )
