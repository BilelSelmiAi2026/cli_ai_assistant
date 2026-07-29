# LiteLLM implementation (OpenAI, Anthropic, Gemini)
"""Unified LLM Provider backed by LiteLLM supporting OpenAI, Claude, Gemini, and more."""

import os
from collections.abc import AsyncGenerator
from typing import Any
import litellm
from litellm import acompletion

from cli_assistant.services.llm_provider import CompletionResponse, LLMProvider

# Disable verbose debug telemetry from LiteLLM in production
litellm.suppress_debug_info = True


class LiteLLMProvider(LLMProvider):
    """Concrete LLM Provider leveraging LiteLLM for multi-vendor routing."""

    def __init__(self, model: str = "gpt-4o-mini") -> None:
        """Initialize with a target model string.
        
        Examples of valid model strings:
          - "gpt-4o"
          - "claude-3-5-sonnet-20240620"
          - "gemini/gemini-1.5-pro"
        """
        self.model = model

    def _inject_api_key(self, kwargs: dict[str, Any]) -> dict[str, Any]:
        if "api_key" not in kwargs or not kwargs.get("api_key"):
            env_api_key = os.getenv("OPENAI_API_KEY")
            if env_api_key:
                kwargs["api_key"] = env_api_key
        return kwargs

    async def complete(
        self,
        messages: list[dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int | None = None,
        **kwargs: Any,
    ) -> CompletionResponse:
        """Perform non-streaming chat completion."""
        response = await acompletion(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            stream=False,
            **self._inject_api_key(kwargs),
        )

        usage = getattr(response, "usage", None)
        prompt_tokens = getattr(usage, "prompt_tokens", 0) if usage else 0
        completion_tokens = getattr(usage, "completion_tokens", 0) if usage else 0
        total_tokens = getattr(usage, "total_tokens", 0) if usage else 0

        content = response.choices[0].message.content or ""

        return CompletionResponse(
            content=content,
            model=self.model,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
        )

    async def complete_stream(
        self,
        messages: list[dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int | None = None,
        **kwargs: Any,
    ) -> AsyncGenerator[str, None]:
        """Stream chunks from the LLM provider asynchronously."""
        response = await acompletion(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            stream=True,
            **self._inject_api_key(kwargs),
        )

        async for chunk in response:
            delta = chunk.choices[0].delta
            if delta and hasattr(delta, "content") and delta.content:
                yield delta.content
