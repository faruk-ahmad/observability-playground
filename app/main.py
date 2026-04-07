"""
Main FastAPI application entry point.

This module creates and configures the FastAPI application including:
- Route registration
- Middleware setup (metrics collection)
- Exception handlers
- Documentation configuration
"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import logging

from app.config import settings
from app.middleware import MetricsMiddleware
from app.metrics import EXCEPTIONS_TOTAL
from app.routes import health, demo


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    """
    Create and configure the FastAPI application.
    
    Sets up:
    - CORS middleware for cross-origin requests
    - Metrics collection middleware
    - Exception handlers for error tracking
    - Route registration
    - OpenAPI documentation
    
    Returns:
        Configured FastAPI application instance
    """
    app = FastAPI(
        title=settings.app_name,
        description="A complete observability playground with FastAPI, Prometheus, and Grafana",
        version=settings.app_version,
        docs_url="/docs",  # Swagger UI
        redoc_url="/redoc",  # ReDoc
    )
    
    # ========================================================================
    # Middleware Configuration
    # ========================================================================
    
    # Add CORS middleware for cross-origin requests
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Add metrics collection middleware (must be after CORS)
    app.add_middleware(MetricsMiddleware)
    
    # ========================================================================
    # Exception Handlers
    # ========================================================================
    
    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        """
        Global exception handler that tracks exceptions in metrics.
        
        This handler:
        1. Records the exception type and endpoint
        2. Logs the error
        3. Returns an appropriate error response
        
        Args:
            request: The HTTP request that caused the exception
            exc: The exception that was raised
        """
        # Record exception metrics
        EXCEPTIONS_TOTAL.labels(
            exception_type=type(exc).__name__,
            endpoint=request.url.path,
        ).inc()
        
        # Log the exception
        logger.error(
            f"Unhandled exception: {type(exc).__name__} at {request.url.path}",
            exc_info=exc,
        )
        
        # Return error response
        return JSONResponse(
            status_code=500,
            content={
                "error": "Internal server error",
                "type": type(exc).__name__,
                "detail": str(exc),
            },
        )
    
    # ========================================================================
    # Route Registration
    # ========================================================================
    
    # Include health check routes
    app.include_router(health.router)
    
    # Include demo routes
    app.include_router(demo.router)
    
    # ========================================================================
    # Root Endpoint
    # ========================================================================
    
    @app.get(
        "/",
        summary="Root Endpoint",
        tags=["Info"],
    )
    async def root() -> dict:
        """
        Root endpoint providing API information.
        
        Returns:
            API documentation and available endpoints
        """
        return {
            "name": settings.app_name,
            "version": settings.app_version,
            "description": "A complete observability learning project",
            "endpoints": {
                "docs": "/docs (Swagger UI)",
                "redoc": "/redoc (ReDoc)",
                "metrics": "/health/metrics (Prometheus metrics)",
                "health": "/health/live (Liveness probe)",
                "readiness": "/health/ready (Readiness probe)",
            },
            "demo_endpoints": {
                "hello": "/api/hello",
                "process_number": "/api/process-number?number=42",
                "fibonacci": "/api/fibonacci/10",
                "simulate_delay": "/api/simulate-delay?delay_seconds=2",
                "random_status": "/api/random-status",
                "crash": "/api/crash?error_type=key_error",
            },
        }
    
    return app


# Create the FastAPI application instance
app = create_app()


# ============================================================================
# Startup and Shutdown Events
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """Log when the application starts."""
    logger.info(f"Starting {settings.app_name} v{settings.app_version}")


@app.on_event("shutdown")
async def shutdown_event():
    """Log when the application shuts down."""
    logger.info(f"Shutting down {settings.app_name}")
