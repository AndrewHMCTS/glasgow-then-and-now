"""The chat agent's tool loop: Claude via the Messages API, tools run here, map actions go to the
browser as events."""

import asyncio
import logging
from collections.abc import AsyncIterator, Callable
from typing import Any

import anthropic
from anthropic import AsyncAnthropic

from app.agent.prompt import SYSTEM_PROMPT
from app.agent.store import MAX_USER_TURNS, Conversation
from app.agent.tools import ToolContext, run_tool, tool_params
from app.schemas import MapState

log = logging.getLogger(__name__)

Event = dict[str, Any]  # {"event": name, "data": {...}}
# One model turn: yields text deltas (str) while streaming, then the final message.
StreamFn = Callable[[list[dict[str, Any]], bool], AsyncIterator[Any]]

REFUSAL_TEXT = "Sorry, I can't help with that one. Try asking about a street, building or year."
TRUNCATED_TEXT = "That answer got too long for me to finish. Try a narrower question."
MAX_JSON_RETRIES = 2


def anthropic_stream(client: AsyncAnthropic, model: str) -> StreamFn:
    system = [{"type": "text", "text": SYSTEM_PROMPT, "cache_control": {"type": "ephemeral"}}]
    tools = tool_params()

    async def stream(messages: list[dict[str, Any]], allow_tools: bool) -> AsyncIterator[Any]:
        async with client.messages.stream(
            model=model,
            max_tokens=16000,
            system=system,  # type: ignore[arg-type]
            tools=tools,  # type: ignore[arg-type]
            tool_choice={"type": "auto"} if allow_tools else {"type": "none"},
            output_config={"effort": "medium"},
            messages=messages,  # type: ignore[arg-type]
        ) as s:
            async for event in s:
                if event.type == "text":
                    yield event.text
            yield await s.get_final_message()

    return stream


def describe_map(state: MapState | None) -> str:
    if state is None:
        return "<map_state>unknown</map_state>"
    parts = [
        f"year {state.year} ±{state.window}",
        f"centre {state.lat:.5f},{state.lon:.5f} zoom {state.zoom:.0f}",
        f"view {state.mode}" + (f" ({state.historic_layer})" if state.historic_layer else ""),
    ]
    if state.selected:
        label = f" '{state.selected.label}'" if state.selected.label else ""
        parts.append(f"selected point{label} at {state.selected.lat:.5f},{state.selected.lon:.5f}")
    return "<map_state>" + "; ".join(parts) + "</map_state>"


def _blocks(message: Any, kind: str) -> list[Any]:
    return [b for b in message.content if b.type == kind]


async def run_turn(
    conv: Conversation,
    text: str,
    map_state: MapState | None,
    stream: StreamFn,
    ctx: ToolContext,
    max_tool_rounds: int = 6,
) -> AsyncIterator[Event]:
    """Run one user turn. On any failure the conversation is rolled back to before the turn."""
    yield {"event": "meta", "data": {"conversation_id": conv.id}}
    if conv.user_turns >= MAX_USER_TURNS:
        yield {
            "event": "error",
            "data": {"message": "This conversation is full. Start a new one to keep going."},
        }
        return

    snapshot = len(conv.messages)
    conv.messages.append(
        {
            "role": "user",
            "content": [
                {"type": "text", "text": describe_map(map_state)},
                {"type": "text", "text": text},
            ],
        }
    )
    ok = False
    try:
        rounds = 0
        json_retries = 0
        while True:
            allow_tools = rounds < max_tool_rounds
            final = None
            try:
                async for item in stream(conv.messages, allow_tools):
                    if isinstance(item, str):
                        yield {"event": "text", "data": {"delta": item}}
                    else:
                        final = item
            except ValueError:
                # Tool input JSON the SDK couldn't parse at all; re-issue the turn (bounded).
                json_retries += 1
                if json_retries > MAX_JSON_RETRIES:
                    raise
                continue
            json_retries = 0
            if final is None:
                raise RuntimeError("stream ended without a final message")

            if final.stop_reason == "refusal":
                yield {"event": "text", "data": {"delta": REFUSAL_TEXT}}
                return
            if final.stop_reason == "pause_turn":
                conv.messages.append({"role": "assistant", "content": final.content})
                continue
            tool_uses = _blocks(final, "tool_use")
            if final.stop_reason == "max_tokens":
                yield {"event": "text", "data": {"delta": "\n\n" + TRUNCATED_TEXT}}
                if tool_uses:
                    return  # a truncated tool input must not run
            conv.messages.append({"role": "assistant", "content": final.content})
            if not tool_uses:
                ok = True
                return

            rounds += 1
            outcomes = await asyncio.gather(
                *(asyncio.to_thread(run_tool, ctx, b.name, b.input) for b in tool_uses)
            )
            results = []
            for block, outcome in zip(tool_uses, outcomes, strict=True):
                if outcome.action and not outcome.is_error:
                    yield {"event": "action", "data": outcome.action}
                result: dict[str, Any] = {
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": outcome.content,
                }
                if outcome.is_error:
                    result["is_error"] = True
                results.append(result)
            if rounds >= max_tool_rounds:
                results.append(
                    {"type": "text", "text": "Tool limit reached. Answer now from what you have."}
                )
            conv.messages.append({"role": "user", "content": results})
    except anthropic.RateLimitError:
        yield _error("Claude is busy right now. Try again in a minute.")
    except anthropic.APIStatusError as exc:
        log.warning("chat: Claude API error %s", exc.status_code)
        yield _error("Claude couldn't answer just now. Try again.")
    except anthropic.APIConnectionError:
        yield _error("Couldn't reach Claude. Check the network and try again.")
    except Exception:
        log.exception("chat: turn failed")
        yield _error("Something went wrong answering that.")
    finally:
        if ok:
            conv.user_turns += 1
        else:
            del conv.messages[snapshot:]
        # "done" is sent by the route after this generator finishes.


def _error(message: str) -> Event:
    return {"event": "error", "data": {"message": message}}
