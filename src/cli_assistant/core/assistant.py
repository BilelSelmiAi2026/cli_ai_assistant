from collections.abc import AsyncGenerator
from typing import Any

from cli_assistant.models.conversation import Conversation
from cli_assistant.models.message import MessageRole
from cli_assistant.services.llm_provider import CompletionResponse, LLMProvider


class Assistant:
    def __init__(self, provider: LLMProvider) -> None:
        self.provider = provider
        self.conversation = Conversation()

    async def ask(self, message: str, **kwargs: Any) -> CompletionResponse:
        self.conversation.add_message(MessageRole.USER, message)
        response = await self.provider.complete(
            messages=self.conversation.get_full_messages(),
            **kwargs,
        )
        self.conversation.add_message(MessageRole.ASSISTANT, response.content)
        return response

    async def ask_stream(self, message: str, **kwargs: Any) -> AsyncGenerator[str, None]:
        self.conversation.add_message(MessageRole.USER, message)
        full_content: list[str] = []
        async for chunk in self.provider.complete_stream(
            messages=self.conversation.get_full_messages(),
            **kwargs,
        ):
            full_content.append(chunk)
            yield chunk
        self.conversation.add_message(MessageRole.ASSISTANT, "".join(full_content))
