# Base message schema (Role, Content, Timestamps)
"""Domain models representing individual chat messages."""

from datetime import datetime, timezone
from enum import StrEnum
from typing import Literal
from pydantic import BaseModel, Field


class MessageRole(StrEnum):
    """Allowed message sender roles in LLM conversations."""

    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"


class ChatMessage(BaseModel):
    """Immutable data record representing a single conversation message turn."""

    role: MessageRole
    content: str = Field(..., min_length=1, description="Message text content")
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="UTC timestamp of message creation",
    )

    def to_llm_dict(self) -> dict[str, str]:
        """Format model instance to provider-compatible dictionary representation."""
        return {
            "role": self.role.value,
            "content": self.content,
        }
