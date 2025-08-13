"""
Service for interacting with the Arcade AI engine.
"""

from typing import Any, Dict, Optional

import requests

from app.core.config import settings


class LlmService:
    """Client for sending user commands to the Arcade AI engine."""

    def __init__(self, base_url: Optional[str] = None, timeout_seconds: float = 15.0) -> None:
        self.base_url: str = (base_url or "https://api.arcade.ai").rstrip("/")
        self.timeout_seconds: float = timeout_seconds

    def process_command(self, command: str, google_access_token: str) -> Dict[str, Any]:
        """Send a user's command to Arcade along with a Google access token.

        Parameters
        - command: Natural language command from the user
        - google_access_token: OAuth2 access token for Google APIs (scoped as needed)

        Returns
        - A JSON-serializable dict of Arcade's response payload.
        """

        endpoint: str = f"{self.base_url}/v1/commands:execute"

        # Arcade likely expects the Google token as Bearer auth, and the API key in a vendor header.
        headers = {
            "Authorization": f"Bearer {google_access_token}",
            "X-API-Key": settings.ARCADE_API_KEY,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

        body = {
            "command": command,
        }

        try:
            response = requests.post(
                endpoint,
                json=body,
                headers=headers,
                timeout=self.timeout_seconds,
            )
            if response.ok:
                return response.json()
            # Return structured error instead of raising 500 from the API layer
            return {
                "success": False,
                "status_code": response.status_code,
                "error": response.text,
            }
        except requests.RequestException as exc:
            # Network/timeout or other request issues
            return {
                "success": False,
                "error": str(exc),
            }


# Backwards-compatibility export expected elsewhere in the package
LLMService = LlmService


