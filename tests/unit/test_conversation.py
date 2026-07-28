# History management logic tests
"""Unit tests verifying conversation state management."""

from cli_assistant.models.conversation import Conversation
from cli_assistant.models.message import MessageRole


def test_conversation_initialization() -> None:
    conv = Conversation()
    assert conv.system_prompt.role == MessageRole.SYSTEM
    assert len(conv.history) == 0


def test_add_message() -> None:
    conv = Conversation()
    conv.add_message(MessageRole.USER, "What is Python?")
    conv.add_message(MessageRole.ASSISTANT, "Python is a programming language.")

    assert conv.total_turns == 2
    full_msgs = conv.get_full_messages()

    # System prompt + 2 messages
    assert len(full_msgs) == 3
    assert full_msgs[1]["role"] == "user"
    assert full_msgs[1]["content"] == "What is Python?"


def test_clear_conversation() -> None:
    conv = Conversation()
    conv.add_message(MessageRole.USER, "Test")
    assert conv.total_turns == 1

    conv.clear()
    assert conv.total_turns == 0
    # System prompt must remain present after clear
    assert len(conv.get_full_messages()) == 1
