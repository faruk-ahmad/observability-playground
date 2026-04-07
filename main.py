"""
Main entry point for running the observability playground application.

This script starts the FastAPI application with Uvicorn server.
"""

import logging
from app.main import app
from app.config import settings

if __name__ == "__main__":
    import uvicorn
    
    logging.info(
        f"Starting server on http://{settings.host}:{settings.port}"
    )
    
    uvicorn.run(
        app=app,
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level="info",
    )
