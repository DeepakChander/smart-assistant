"""
Application configuration using Pydantic settings.

This module defines a Settings class that loads configuration from environment
variables and optional .env files. It includes placeholders for Google OAuth
credentials and the Arcade API key. Values default to os.getenv fallbacks to
avoid hard failures when environment variables are not set yet.
"""

from __future__ import annotations

import os
from typing import Any

from pydantic import Field

# Support both Pydantic v2 (pydantic-settings) and v1 (pydantic.BaseSettings)
try:  # Pydantic v2 style
    from pydantic_settings import BaseSettings, SettingsConfigDict  # type: ignore

    _IS_PYDANTIC_V2 = True
except Exception:  # Pydantic v1 fallback
    from pydantic import BaseSettings  # type: ignore

    SettingsConfigDict = None  # type: ignore
    _IS_PYDANTIC_V2 = False


class Settings(BaseSettings):
    """Application settings loaded from environment variables.

    Note: Defaults use os.getenv as a fallback so the app can start even if
    env vars are not yet configured. These should be overridden in production
    via real environment variables or a .env file.
    """

    GOOGLE_CLIENT_ID: str = Field(default=os.getenv("GOOGLE_CLIENT_ID", ""))
    GOOGLE_CLIENT_SECRET: str = Field(default=os.getenv("GOOGLE_CLIENT_SECRET", ""))
    ARCADE_API_KEY: str = Field(default=os.getenv("ARCADE_API_KEY", ""))

    # Common optional toggles
    DEBUG: bool = Field(default=bool(os.getenv("DEBUG", "").lower() in {"1", "true", "yes"}))

    # Configure .env loading behavior for both Pydantic versions
    if _IS_PYDANTIC_V2:
        model_config = SettingsConfigDict(  # type: ignore[misc]
            env_file=".env",
            env_file_encoding="utf-8",
            extra="ignore",
        )
    else:  # Pydantic v1
        class Config:  # type: ignore[deadCode]
            env_file = ".env"
            env_file_encoding = "utf-8"
            case_sensitive = False


# Singleton settings instance to be imported by the application
settings = Settings()


