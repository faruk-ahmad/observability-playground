"""
Middleware for observability metrics collection.

This module provides middleware that automatically captures metrics for
all HTTP requests and responses, enabling comprehensive observability
without requiring instrumentation of individual endpoints.
"""

import time
from typing import Callable
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

from app.metrics import (
    HTTP_REQUEST_TOTAL,
    HTTP_REQUEST_DURATION_SECONDS,
    HTTP_REQUEST_BODY_BYTES,
    HTTP_RESPONSE_BODY_BYTES,
)


class MetricsMiddleware(BaseHTTPMiddleware):
    """
    Middleware that collects metrics for every HTTP request.
    
    This middleware:
    1. Records request arrival
    2. Measures request processing duration
    3. Tracks request and response body sizes
    4. Records HTTP status codes
    
    All metrics are labeled with HTTP method, endpoint, and status code
    for comprehensive observability.
    """
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """
        Process incoming request and collect metrics.
        
        Args:
            request: The incoming HTTP request
            call_next: The next middleware or route handler
            
        Returns:
            The HTTP response with metrics recorded
        """
        # Record request start time for duration calculation
        start_time = time.time()
        
        # Get request path and method
        method = request.method
        endpoint = request.url.path
        
        # Read and record request body size
        request_body = await request.body()
        request_body_size = len(request_body)
        
        # Record request body bytes
        HTTP_REQUEST_BODY_BYTES.labels(method=method, endpoint=endpoint).inc(request_body_size)
        
        # Call the next middleware/handler
        response = await call_next(request)
        
        # Calculate request duration in seconds
        duration = time.time() - start_time
        
        # Record metrics
        HTTP_REQUEST_TOTAL.labels(
            method=method,
            endpoint=endpoint,
            status_code=response.status_code
        ).inc()
        
        HTTP_REQUEST_DURATION_SECONDS.labels(
            method=method,
            endpoint=endpoint,
            status_code=response.status_code
        ).observe(duration)
        
        # Record response body size
        response_body_size = len(response.body) if hasattr(response, 'body') else 0
        HTTP_RESPONSE_BODY_BYTES.labels(
            method=method,
            endpoint=endpoint,
            status_code=response.status_code
        ).inc(response_body_size)
        
        return response
