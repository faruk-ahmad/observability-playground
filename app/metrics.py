"""
Prometheus metrics definitions for the observability playground.

This module defines all metrics that will be collected from the application.
These metrics are automatically exposed via the /metrics endpoint.

Metrics Types:
- Counter: Continuously increasing values (e.g., total requests)
- Gauge: Values that can go up or down (e.g., active connections)
- Histogram: Tracks distribution of values (e.g., request duration)
- Summary: Similar to histogram, useful for percentiles
"""

from prometheus_client import Counter, Histogram, Gauge


# ============================================================================
# HTTP Request Metrics
# ============================================================================

HTTP_REQUEST_TOTAL = Counter(
    name='http_requests_total',
    documentation='Total number of HTTP requests received',
    labelnames=['method', 'endpoint', 'status_code'],
)
"""
Counter metric tracking all HTTP requests.
Labels:
    - method: HTTP method (GET, POST, etc.)
    - endpoint: The API endpoint path
    - status_code: HTTP response status code
"""

HTTP_REQUEST_DURATION_SECONDS = Histogram(
    name='http_request_duration_seconds',
    documentation='HTTP request latency in seconds',
    labelnames=['method', 'endpoint', 'status_code'],
    buckets=(0.01, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0),
)
"""
Histogram metric measuring request duration.
Buckets represent latency boundaries for distribution tracking.
Labels: method, endpoint, status_code
"""

HTTP_REQUEST_BODY_BYTES = Counter(
    name='http_request_body_bytes_total',
    documentation='Total size of HTTP request bodies in bytes',
    labelnames=['method', 'endpoint'],
)
"""Counter tracking total bytes of request bodies."""

HTTP_RESPONSE_BODY_BYTES = Counter(
    name='http_response_body_bytes_total',
    documentation='Total size of HTTP response bodies in bytes',
    labelnames=['method', 'endpoint', 'status_code'],
)
"""Counter tracking total bytes of response bodies."""


# ============================================================================
# Application Exception Metrics
# ============================================================================

EXCEPTIONS_TOTAL = Counter(
    name='application_exceptions_total',
    documentation='Total number of unhandled exceptions',
    labelnames=['exception_type', 'endpoint'],
)
"""
Counter tracking application exceptions.
Labels:
    - exception_type: The type of exception raised
    - endpoint: The endpoint where exception occurred
"""


# ============================================================================
# Business Logic Metrics
# ============================================================================

PROCESSED_NUMBERS_TOTAL = Counter(
    name='processed_numbers_total',
    documentation='Total number of numbers processed',
    labelnames=['operation'],
)
"""Counter tracking how many numbers have been processed."""

PROCESSED_NUMBERS_SUMMARY = Histogram(
    name='processed_numbers_summary',
    documentation='Distribution of processed numbers',
    labelnames=['operation'],
    buckets=(0.1, 0.5, 1.0, 5.0, 10.0, 50.0, 100.0, 500.0, 1000.0),
)
"""Histogram tracking the distribution of number values."""

ACTIVE_PROCESSING_TASKS = Gauge(
    name='active_processing_tasks',
    documentation='Number of currently active processing tasks',
)
"""Gauge tracking active long-running tasks."""


# ============================================================================
# Custom Application Metrics
# ============================================================================

FIBONACCI_CALCULATIONS = Counter(
    name='fibonacci_calculations_total',
    documentation='Total fibonacci calculations performed',
    labelnames=['input'],
)
"""Counter for fibonacci calculation invocations."""

FIBONACCI_COMPUTATION_TIME = Histogram(
    name='fibonacci_computation_seconds',
    documentation='Time taken to compute fibonacci numbers',
    labelnames=['input'],
    buckets=(0.001, 0.01, 0.1, 1.0, 5.0),
)
"""Histogram measuring fibonacci computation time."""


# ============================================================================
# Health Check Metrics
# ============================================================================

HEALTH_CHECK_PASSED = Counter(
    name='health_check_passed_total',
    documentation='Successful health checks',
)
"""Counter for successful health checks."""

HEALTH_CHECK_FAILED = Counter(
    name='health_check_failed_total',
    documentation='Failed health checks',
)
"""Counter for failed health checks."""
