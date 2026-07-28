# Asynchronous retry decorator with exponential backoff
"""Retry utilities featuring exponential backoff for transient provider errors."""

from collections.abc import Callable
from typing import Any, TypeVar
from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)

from cli_assistant.core.exceptions import NetworkTimeoutError, ProviderError
from cli_assistant.logger import logger

F = TypeVar("F", bound=Callable[..., Any])


def with_async_retry(
    max_attempts: int = 3,
    min_seconds: float = 1.0,
    max_seconds: float = 10.0,
) -> Callable[[F], F]:
    """Decorate an async provider call with exponential backoff and jitter."""
    return retry(
        reraise=True,
        stop=stop_after_attempt(max_attempts),
        wait=wait_exponential(multiplier=1, min=min_seconds, max=max_seconds),
        retry=retry_if_exception_type((ProviderError, NetworkTimeoutError, TimeoutError)),
        before_sleep=lambda retry_state: logger.warning(
            f"Retrying LLM API call after failure (Attempt {retry_state.attempt_number}/{max_attempts})..."
        ),
    )
