"""Unit tests verifying Assistant orchestrator logic."""

from collections.abc import AsyncGenerator
from typing import Any
import pytest

from cli_assistant.core.assistant import Assistant
from cli_assistant.services.llm_provider import CompletionResponse, LLMProvider


class MockProvider(LLMProvider):
    """Mock implementation of LLMProvider for fast unit testing."""

    async def complete(
        self,
        messages: list[dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int | None = None,
        **kwargs: Any,
    ) -> CompletionResponse:
        return CompletionResponse(
            content="Mocked response content",
            model="mock-model",
            prompt_tokens=10,
            completion_tokens=5,
            total_tokens=15,
        )

    async def complete_stream(
        self,
        messages: list[dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int | None = None,
        **kwargs: Any,
    ) -> AsyncGenerator[str, None]:
        yield "Mocked "
        yield "streaming "
        yield "response"


@pytest.mark.asyncio
async def test_assistant_ask() -> None:
    mock_provider = MockProvider()
    assistant = Assistant(provider=mock_provider)

    response = await assistant.ask("Hello mock!")
    assert response.content == "Mocked response content"
    assert assistant.conversation.total_turns == 2  # 1 User + 1 Assistant


@pytest.mark.asyncio
async def test_assistant_ask_stream() -> None:
    mock_provider = MockProvider()
    assistant = Assistant(provider=mock_provider)

    chunks = []
    async for chunk in assistant.ask_stream("Hello streaming!"):
        chunks.append(chunk)

    full_output = "".join(chunks)
    assert full_output == "Mocked streaming response"
    assert assistant.conversation.total_turns == 2
