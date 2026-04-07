"""
Health check and metrics endpoints.

These endpoints provide basic health signals and expose Prometheus metrics
for scraping by monitoring systems like Prometheus.
"""

from fastapi import APIRouter, Response, status
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

from app.metrics import HEALTH_CHECK_PASSED, HEALTH_CHECK_FAILED


router = APIRouter(
    prefix="/health",
    tags=["Health Checks"],
)


@router.get(
    "/live",
    summary="Liveness Probe",
    description="Indicates if the application is running. Used by orchestrators like Kubernetes.",
)
async def liveness_probe() -> dict:
    """
    Liveness probe endpoint.
    
    Returns HTTP 200 if the application is running.
    Used by container orchestrators to determine if the container should be restarted.
    
    Returns:
        A JSON object with status "alive"
    """
    HEALTH_CHECK_PASSED.inc()
    return {"status": "alive"}


@router.get(
    "/ready",
    summary="Readiness Probe",
    description="Indicates if the application is ready to receive requests.",
    status_code=status.HTTP_200_OK,
)
async def readiness_probe() -> dict:
    """
    Readiness probe endpoint.
    
    Returns HTTP 200 if the application is ready to serve requests.
    Used by load balancers and orchestrators to route traffic.
    
    Returns:
        A JSON object with status "ready"
    """
    HEALTH_CHECK_PASSED.inc()
    return {"status": "ready"}


@router.get(
    "/metrics",
    summary="Prometheus Metrics",
    description="Exposes metrics in Prometheus text format. Scraped by Prometheus server.",
)
async def metrics() -> Response:
    """
    Prometheus metrics endpoint.
    
    Exposes all collected metrics in Prometheus text format.
    This endpoint is scraped periodically by the Prometheus server
    to collect metrics about the application.
    
    Returns:
        Prometheus-formatted metrics as plain text
    """
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST,
    )
