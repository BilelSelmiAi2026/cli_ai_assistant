from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from cli_assistant.config import settings
from cli_assistant.core.assistant import Assistant
from cli_assistant.services.litellm_provider import LiteLLMProvider


default_provider = LiteLLMProvider(model=settings.default_model)
assistant = Assistant(provider=default_provider)

app = FastAPI(title="CLI AI Assistant Web UI")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

frontend_dist = Path(__file__).resolve().parents[2] / "frontend" / "dist"
if frontend_dist.exists():
    app.mount("/", StaticFiles(directory=str(frontend_dist), html=True), name="frontend")


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    model: str | None = None
    temperature: float | None = None
    max_tokens: int | None = None


class ChatResponse(BaseModel):
    message: str
    model: str
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


@app.post("/api/chat", response_model=ChatResponse)
async def post_chat(request: ChatRequest) -> ChatResponse:
    if request.model:
        assistant.provider = LiteLLMProvider(model=request.model)

    try:
        response = await assistant.ask(
            request.message,
            temperature=request.temperature or settings.temperature,
            max_tokens=request.max_tokens or settings.max_tokens,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

    return ChatResponse(
        message=response.content,
        model=response.model,
        prompt_tokens=response.prompt_tokens,
        completion_tokens=response.completion_tokens,
        total_tokens=response.total_tokens,
    )


@app.post("/api/reset")
async def reset_conversation() -> dict[str, str]:
    assistant.conversation.clear()
    return {"status": "ok", "detail": "Conversation state has been reset."}


def run_web(host: str = "127.0.0.1", port: int = 8000) -> None:
    import uvicorn

    uvicorn.run(
        "cli_assistant.web:app",
        host=host,
        port=port,
        log_level="info",
    )


if __name__ == "__main__":
    run_web()
