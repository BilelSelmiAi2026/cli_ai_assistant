# Settings loader reading env vars + sensible defaults
"""Runtime configuration settings derived from environment variables or .env files."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application-wide environment variable mappings and default configurations."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Provider Choice
    default_provider: str = Field(
        default="litellm",
        description="Default provider engine to use ('litellm' or 'ollama')",
    )
    default_model: str = Field(
        default="gpt-4o-mini",
        description="Default LLM model identifier string",
    )

    # Core Parameters
    temperature: float = Field(
        default=0.7,
        ge=0.0,
        le=2.0,
        description="Generation temperature parameter",
    )
    max_tokens: int = Field(
        default=2048,
        gt=0,
        description="Maximum tokens to generate per individual completion turn",
    )
    request_timeout_seconds: float = Field(
        default=30.0,
        gt=0.0,
        description="HTTP request timeout bound in seconds",
    )

    # Optional Local Provider Settings
    ollama_api_base: str = Field(
        default="http://localhost:11434",
        description="Base URL for local Ollama server instance",
    )

    # API Keys (Loaded automatically if present in env)
    openai_api_key: str | None = Field(default=None)
    anthropic_api_key: str | None = Field(default=None)
    gemini_api_key: str | None = Field(default=None)


# Global settings singleton instance
settings = Settings()


