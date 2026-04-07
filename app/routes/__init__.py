"""
Route modules for the observability playground application.

Imports all route routers for inclusion in the main FastAPI app.
"""

from . import health, demo

__all__ = ["health", "demo"]

