"""
Configuration module for the observability playground application.

Manages all configuration settings for the application including
logging, service details, and observability settings.
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    
    Attributes:
        app_name: The name of the application
        app_version: The version of the application
        debug: Whether debug mode is enabled
        host: The host to run the application on
        port: The port to run the application on
    """
    
    app_name: str = "Observability Playground"
    app_version: str = "1.0.0"
    debug: bool = False
    host: str = "0.0.0.0"
    port: int = 5000
    
    class Config:
        """Pydantic config for settings."""
        env_file = ".env"


# Load settings
settings = Settings()
