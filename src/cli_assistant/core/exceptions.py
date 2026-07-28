# Hierarchical custom exception classes
"""Custom exception hierarchy for the CLI AI Assistant application."""


class AssistantError(Exception):
    """Base exception class for all errors raised by the CLI Assistant application."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class ConfigurationError(AssistantError):
    """Raised when environment settings or options are missing or invalid."""

    pass


class ProviderError(AssistantError):
    """Raised when an external or local LLM provider fails processing a request."""

    def __init__(self, message: str, provider_name: str, status_code: int | None = None) -> None:
        super().__init__(message)
        self.provider_name = provider_name
        self.status_code = status_code


class ContextWindowExceededError(ProviderError):
    """Raised when prompt message history exceeds the target model's maximum context limit."""

    pass


class NetworkTimeoutError(ProviderError):
    """Raised when requests to provider endpoints time out."""

    pass
