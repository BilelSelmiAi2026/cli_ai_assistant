"""Unit tests for token utility functions."""

from cli_assistant.utils.token_counter import count_message_tokens, count_string_tokens


def test_count_string_tokens() -> None:
    text = "Hello world! Building modern AI systems with Python."
    tokens = count_string_tokens(text, model_name="gpt-4o")
    assert tokens > 0
    assert isinstance(tokens, int)


def test_count_message_tokens() -> None:
    messages = [
        {"role": "system", "content": "You are a helpful CLI assistant."},
        {"role": "user", "content": "How do I list files in Unix?"},
    ]
    tokens = count_message_tokens(messages, model_name="gpt-4o")
    # Base tokens + content tokens should exceed raw string count
    assert tokens > 10
