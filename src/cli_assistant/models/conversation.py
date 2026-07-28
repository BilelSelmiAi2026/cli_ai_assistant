# State model tracking full turn history
"""Domain models for tracking conversational state across turns."""

from pydantic import BaseModel, Field
from cli_assistant.models.message import ChatMessage, MessageRole


class Conversation(BaseModel):
    """State container managing multi-turn message history and context window bounds."""

    system_prompt: ChatMessage = Field(
        default_factory=lambda: ChatMessage(
            role=MessageRole.SYSTEM,
            content="You are a helpful, precise CLI AI assistant.",
        )
    )
    history: list[ChatMessage] = Field(default_factory=list)

    def add_message(self, role: MessageRole, content: str) -> ChatMessage:
        """Append a new user or assistant turn to the history."""
        msg = ChatMessage(role=role, content=content)
        self.history.append(msg)
        return msg

    def clear(self) -> None:
        """Reset conversation context while retaining system prompt configuration."""
        self.history.clear()

    def get_full_messages(self) -> list[dict[str, str]]:
        """Return full structured turn list for LLM consumption."""
        messages = [self.system_prompt.to_llm_dict()]
        messages.extend([msg.to_llm_dict() for msg in self.history])
        return messages

    @property
    def total_turns(self) -> int:
        """Return the total count of back-and-forth user/assistant turns."""
        return len(self.history)
