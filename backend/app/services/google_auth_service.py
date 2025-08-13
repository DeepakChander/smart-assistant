"""
Service for handling Google OAuth token refresh operations.
"""

from __future__ import annotations

from typing import Any, Dict

import requests


class GoogleAuthService:
    """Handles interactions with Google's OAuth token endpoint."""

    TOKEN_ENDPOINT = "https://oauth2.googleapis.com/token"

    def __init__(self, client_id: str | None = None, client_secret: str | None = None) -> None:
        # Defer to env settings when not explicitly provided
        try:
            from app.core.config import settings

            self.client_id = client_id or settings.GOOGLE_CLIENT_ID
            self.client_secret = client_secret or settings.GOOGLE_CLIENT_SECRET
        except Exception:
            self.client_id = client_id or ""
            self.client_secret = client_secret or ""

    def refresh_access_token(self, refresh_token: str) -> Dict[str, Any]:
        """Exchange a refresh token for a new access token.

        Parameters
        - refresh_token: The Google OAuth2 refresh token

        Returns
        - A dict containing at least 'access_token' and 'expires_in' fields
        """

        data = {
            "client_id": self.client_id,
            "client_secret": self.client_secret,
            "refresh_token": refresh_token,
            "grant_type": "refresh_token",
        }

        headers = {"Content-Type": "application/x-www-form-urlencoded"}

        response = requests.post(self.TOKEN_ENDPOINT, data=data, headers=headers, timeout=15)
        response.raise_for_status()
        payload = response.json()

        return {
            "access_token": payload.get("access_token", ""),
            "expires_in": payload.get("expires_in", 0),
            "token_type": payload.get("token_type", "Bearer"),
            "scope": payload.get("scope", ""),
        }


