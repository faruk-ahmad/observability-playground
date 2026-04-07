"""
Demo endpoints showcasing observability metrics collection.

These endpoints demonstrate various aspects of monitoring:
- Basic request handling with automatic metrics
- Working with query parameters
- Error handling and exception tracking
- Long-running operations
"""

from fastapi import APIRouter, HTTPException, Query, Path, status
import time
import random
import asyncio

from app.metrics import (
    PROCESSED_NUMBERS_TOTAL,
    PROCESSED_NUMBERS_SUMMARY,
    FIBONACCI_CALCULATIONS,
    FIBONACCI_COMPUTATION_TIME,
    ACTIVE_PROCESSING_TASKS,
)


router = APIRouter(
    prefix="/api",
    tags=["Demo Endpoints"],
)


@router.get(
    "/hello",
    summary="Simple Hello Endpoint",
    description="A simple endpoint that returns a greeting message.",
)
async def hello() -> dict:
    """
    Simple hello endpoint.
    
    This is the most basic endpoint, useful for testing connectivity.
    Demonstrates automatic request metrics collection via middleware.
    
    Returns:
        A JSON object with a greeting message
    """
    return {
        "message": "Hello from the Observability Playground!",
        "status": "success",
    }


@router.get(
    "/process-number",
    summary="Process a Number",
    description="Accepts a number and returns its properties. Track number processing metrics.",
)
async def process_number(
    number: float = Query(..., description="The number to process", gt=0),
) -> dict:
    """
    Process and analyze a number.
    
    This endpoint demonstrates:
    - Query parameter validation
    - Custom business logic metrics
    - Metric observation (Histogram)
    
    Args:
        number: A positive number to process
        
    Returns:
        A JSON object with number properties and analysis
        
    Raises:
        HTTPException: If number is invalid
    """
    # Record that a number was processed
    PROCESSED_NUMBERS_TOTAL.labels(operation="process").inc()
    
    # Record the distribution of processed numbers
    PROCESSED_NUMBERS_SUMMARY.labels(operation="process").observe(number)
    
    # Calculate some properties
    is_integer = number == int(number)
    is_even = int(number) % 2 == 0 if is_integer else None
    
    return {
        "number": number,
        "is_integer": is_integer,
        "is_even": is_even,
        "square": number ** 2,
        "square_root": number ** 0.5,
    }


@router.get(
    "/fibonacci/{n}",
    summary="Calculate Fibonacci Number",
    description="Calculates the nth Fibonacci number. Demonstrates computation time tracking.",
)
async def calculate_fibonacci(
    n: int = Path(..., description="The position in Fibonacci sequence", ge=0, le=35),
) -> dict:
    """
    Calculate the nth Fibonacci number.
    
    This endpoint demonstrates:
    - Computation time tracking with Histogram
    - Handling of computationally intensive operations
    - Custom operation metrics
    
    Args:
        n: Position in Fibonacci sequence (0-35)
        
    Returns:
        A JSON object with the Fibonacci number and computation metrics
    """
    # Record invocation
    FIBONACCI_CALCULATIONS.labels(input=n).inc()
    
    # Start timer
    start_time = time.time()
    
    # Mark as active task
    ACTIVE_PROCESSING_TASKS.inc()
    
    try:
        # Calculate Fibonacci (simple recursive approach for demo)
        def fib(num: int) -> int:
            """Calculate fibonacci recursively."""
            if num <= 1:
                return num
            return fib(num - 1) + fib(num - 2)
        
        result = fib(n)
        
        # Record computation time
        duration = time.time() - start_time
        FIBONACCI_COMPUTATION_TIME.labels(input=n).observe(duration)
        
        return {
            "position": n,
            "fibonacci_value": result,
            "computation_time_seconds": round(duration, 6),
        }
    finally:
        # Ensure active task counter is decremented
        ACTIVE_PROCESSING_TASKS.dec()


@router.post(
    "/simulate-delay",
    summary="Simulate Delayed Processing",
    description="Simulates a long-running operation. Useful for understanding latency metrics.",
)
async def simulate_delay(
    delay_seconds: float = Query(1.0, description="Delay in seconds", ge=0.1, le=10.0),
) -> dict:
    """
    Simulate a delayed operation.
    
    This endpoint demonstrates:
    - Long-running operations
    - Latency measurement
    - Request timing metrics
    
    Args:
        delay_seconds: How long to delay (0.1 to 10.0 seconds)
        
    Returns:
        A JSON object with operation details and timing
    """
    # Mark as active task
    ACTIVE_PROCESSING_TASKS.inc()
    
    try:
        # Simulate processing
        await asyncio.sleep(delay_seconds)
        
        PROCESSED_NUMBERS_TOTAL.labels(operation="delay_simulation").inc()
        
        return {
            "message": "Operation completed",
            "requested_delay": delay_seconds,
            "status": "success",
        }
    finally:
        # Ensure active task counter is decremented
        ACTIVE_PROCESSING_TASKS.dec()


@router.get(
    "/crash",
    summary="Trigger an Exception",
    description="Intentionally raises an exception for error tracking demonstration.",
)
async def crash(
    error_type: str = Query("key_error", description="Type of error to raise"),
) -> dict:
    """
    Intentionally trigger an exception.
    
    This endpoint demonstrates:
    - Exception handling and tracking
    - Error metrics collection
    - Understanding failure modes
    
    Args:
        error_type: Type of exception to raise
        
    Returns:
        Never returns (always raises an exception)
        
    Raises:
        HTTPException: With details about the triggered error
    """
    if error_type == "key_error":
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Intentional KeyError for testing error metrics",
        )
    elif error_type == "value_error":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Intentional ValueError for testing error metrics",
        )
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unknown error type: {error_type}",
        )


@router.get(
    "/random-status",
    summary="Random HTTP Status",
    description="Returns a random HTTP status for testing error scenarios and recovery.",
)
async def random_status() -> dict:
    """
    Return a random HTTP status.
    
    60% success, 30% server errors, 10% client errors.
    Useful for testing error handling in monitoring systems.
    
    Returns:
        A JSON object with status information
        
    Raises:
        HTTPException: With random status code for testing
    """
    rand = random.random()
    
    if rand < 0.6:
        # 60% success
        return {"status": "success", "code": 200}
    elif rand < 0.9:
        # 30% server error
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Simulated service error",
        )
    else:
        # 10% client error
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Simulated client error",
        )
