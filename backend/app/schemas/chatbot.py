"""
Pydantic schemas for chatbot requests and responses.
"""

from pydantic import BaseModel


class ChatRequest(BaseModel):
    """Request body schema for chatbot commands."""

    command: str


