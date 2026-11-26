"""POST /api/chat: one user message in, a stream of server-sent events out."""

import json
from collections.abc import AsyncIterator
from functools import lru_cache
from typing import Annotated, Any

from anthropic import AsyncAnthropic
from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, StreamingResponse
from sqlalchemy.orm import Session, sessionmaker

from app.agent.loop import StreamFn, anthropic_stream, run_turn
from app.agent.store import ConversationStore, RateLimiter
from app.agent.tools import ToolContext
from app.config import get_settings
from app.db import get_engine
from app.schemas import ChatRequest, ChatStatus

router = APIRouter()
store = ConversationStore()
limiter = RateLimiter()


@lru_cache
def _client(api_key: str) -> AsyncAnthropic:
    return AsyncAnthropic(api_key=api_key)


def get_stream() -> StreamFn | None:
    """The model stream, or None when no API key is configured. Tests override this."""
    settings = get_settings()
    if not settings.anthropic_api_key:
        return None
    return anthropic_stream(_client(settings.anthropic_api_key), settings.chat_model)


def get_context() -> ToolContext:
    factory = sessionmaker(bind=get_engine())

    def session() -> Session:
        return factory()

    return ToolContext(session_factory=session)


def sse(event: str, data: Any) -> str:
    return f"event: {event}\ndata: {json.dumps(data)}\n\n"


@router.get("/api/chat/status", response_model=ChatStatus)
def status() -> ChatStatus:
    settings = get_settings()
    configured = bool(settings.anthropic_api_key)
    return ChatStatus(configured=configured, model=settings.chat_model if configured else None)


@router.post("/api/chat", response_model=None)
async def chat(
    body: ChatRequest,
    request: Request,
    stream: Annotated[StreamFn | None, Depends(get_stream)],
    ctx: Annotated[ToolContext, Depends(get_context)],
) -> StreamingResponse | JSONResponse:
    if stream is None:
        return JSONResponse({"configured": False})
    client_key = request.client.host if request.client else "unknown"
    if not limiter.allow(client_key):
        return JSONResponse(
            {"detail": "Too many questions in a short time. Try again in a few minutes."},
            status_code=429,
        )
    conv = store.get_or_create(body.conversation_id)
    max_rounds = get_settings().chat_max_tool_rounds

    async def events() -> AsyncIterator[str]:
        async with conv.lock:
            async for ev in run_turn(conv, body.message, body.map_state, stream, ctx, max_rounds):
                yield sse(ev["event"], ev["data"])
        yield sse("done", {})

    return StreamingResponse(
        events(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )
