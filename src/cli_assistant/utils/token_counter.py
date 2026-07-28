"""Token calculation utilities using tiktoken."""

import tiktoken

DEFAULT_ENCODING = "cl100k_base"  # Default encoding for GPT-4 / GPT-3.5 models


def count_string_tokens(text: str, model_name: str = "gpt-4o") -> int:
    """Calculate exact number of tokens in a string sequence."""
    try:
        encoding = tiktoken.encoding_for_model(model_name)
    except KeyError:
        # Fall back to default encoding if model is unknown
        encoding = tiktoken.get_encoding(DEFAULT_ENCODING)

    return len(encoding.encode(text))


def count_message_tokens(messages: list[dict[str, str]], model_name: str = "gpt-4o") -> int:
    """Calculate token count for a list of Chat Completion messages.
    
    Includes overhead tokens introduced by message delimiters (<|im_start|>, role, <|im_end|>).
    """
    try:
        encoding = tiktoken.encoding_for_model(model_name)
    except KeyError:
        encoding = tiktoken.get_encoding(DEFAULT_ENCODING)

    # Every message follows <|start|>{role/name}\n{content}<|end|>\n
    tokens_per_message = 3
    tokens_per_name = 1

    num_tokens = 0
    for message in messages:
        num_tokens += tokens_per_message
        for key, value in message.items():
            num_tokens += len(encoding.encode(value))
            if key == "name":
                num_tokens += tokens_per_name

    num_tokens += 3  # Every reply is primed with <|start|>assistant<|message|>
    return num_tokens
