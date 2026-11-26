"""Chat agent tests with a fake model stream. No network, no Anthropic API."""

import asyncio
import contextlib
import json
from collections.abc import AsyncIterator
from types import SimpleNamespace
from typing import Any

import pytest
from fastapi.testclient import TestClient

from app.agent import loop
from app.agent.loop import describe_map, run_turn
from app.agent.store import MAX_USER_TURNS, Conversation, ConversationStore, RateLimiter
from app.agent.tools import ToolContext, run_tool, tool_params
from app.main import app
from app.routes import chat as chat_route
from app.schemas import GeocodeResult, MapLayer, MapState

LAYER = MapLayer(
    id="nls-glasgow-townplan-1857",
    name="OS Town Plan 1857",
    year_start=1857,
    year_end=1887,
    url="https://x/{z}/{x}/{y}.png",
    attribution="NLS",
    partial=True,
)


def fake_ctx(hits: dict[str, tuple[float, float]] | None = None) -> ToolContext:
    hits = hits if hits is not None else {"saltmarket, glasgow": (55.855, -4.244)}

    def geocoder(_s: Any, q: str) -> list[GeocodeResult]:
        if q.lower() not in hits:
            return []
        lat, lon = hits[q.lower()]
        return [GeocodeResult(display_name=f"{q.split(',')[0]}, Glasgow", lat=lat, lon=lon)]

    return ToolContext(
        session_factory=lambda: contextlib.nullcontext(None),  # type: ignore[arg-type,return-value]
        geocoder=geocoder,
        layers=lambda: [LAYER],
    )


def text(t: str) -> SimpleNamespace:
    return SimpleNamespace(type="text", text=t)


def tool_use(id_: str, name: str, inp: dict[str, Any]) -> SimpleNamespace:
    return SimpleNamespace(type="tool_use", id=id_, name=name, input=inp)


def msg(stop: str, *blocks: SimpleNamespace) -> SimpleNamespace:
    return SimpleNamespace(stop_reason=stop, content=list(blocks))


class FakeStream:
    """Replays scripted model turns and records what it was sent."""

    def __init__(self, *turns: SimpleNamespace | Exception) -> None:
        self.turns = list(turns)
        self.calls: list[tuple[list[dict[str, Any]], bool]] = []

    async def __call__(
        self, messages: list[dict[str, Any]], allow_tools: bool
    ) -> AsyncIterator[Any]:
        self.calls.append(([dict(m) for m in messages], allow_tools))
        turn = self.turns.pop(0)
        if isinstance(turn, Exception):
            raise turn
        for block in turn.content:
            if block.type == "text":
                yield block.text
        yield turn


def collect(
    conv: Conversation, stream: FakeStream, ctx: ToolContext | None = None, **kw: Any
) -> list[dict[str, Any]]:
    async def go() -> list[dict[str, Any]]:
        return [
            e
            async for e in run_turn(
                conv, "Show me Saltmarket in the 1870s", None, stream, ctx or fake_ctx(), **kw
            )
        ]

    return asyncio.run(go())


def test_tool_round_trip_emits_actions_and_sends_results_in_one_message() -> None:
    stream = FakeStream(
        msg(
            "tool_use",
            text("Moving there."),
            tool_use("t1", "geocode", {"place": "Saltmarket"}),
            tool_use("t2", "set_time", {"year": 1870, "window": 10}),
            tool_use("t3", "fly_to", {"lat": 55.855, "lon": -4.244, "label": "Saltmarket"}),
        ),
        msg("end_turn", text(" Here it is.")),
    )
    conv = Conversation(id="c1")
    events = collect(conv, stream)

    names = [e["event"] for e in events]
    assert names[0] == "meta"
    assert [e["data"]["name"] for e in events if e["event"] == "action"] == ["set_time", "fly_to"]
    assert (
        "".join(e["data"]["delta"] for e in events if e["event"] == "text")
        == "Moving there. Here it is."
    )
    # History: user, assistant (3 tool uses), user (3 results together), assistant.
    roles = [m["role"] for m in conv.messages]
    assert roles == ["user", "assistant", "user", "assistant"]
    results = conv.messages[2]["content"]
    assert [r["tool_use_id"] for r in results] == ["t1", "t2", "t3"]
    assert json.loads(results[0]["content"])[0]["lat"] == 55.855
    assert conv.user_turns == 1


def test_map_state_is_sent_with_the_user_turn() -> None:
    state = MapState(
        year=1870,
        window=10,
        lat=55.857,
        lon=-4.245,
        zoom=16,
        mode="old",
        historic_layer="OS Town Plan 1857",
    )
    assert describe_map(state) == (
        "<map_state>year 1870 ±10; centre 55.85700,-4.24500 zoom 16; "
        "view old (OS Town Plan 1857)</map_state>"
    )
    stream = FakeStream(msg("end_turn", text("Hi")))
    conv = Conversation(id="c")

    async def go() -> None:
        async for _ in run_turn(conv, "hello", state, stream, fake_ctx()):
            pass

    asyncio.run(go())
    first = stream.calls[0][0][0]["content"]
    assert first[0]["text"].startswith("<map_state>year 1870")
    assert first[1]["text"] == "hello"


def test_invalid_tool_input_returns_error_result_and_no_action() -> None:
    stream = FakeStream(
        msg("tool_use", tool_use("t1", "set_time", {"year": 1500})),
        msg("end_turn", text("Sorry.")),
    )
    conv = Conversation(id="c")
    events = collect(conv, stream)
    assert not [e for e in events if e["event"] == "action"]
    result = conv.messages[2]["content"][0]
    assert result["is_error"] is True


def test_refusal_rolls_back_the_turn() -> None:
    stream = FakeStream(msg("refusal"))
    conv = Conversation(id="c")
    events = collect(conv, stream)
    assert loop.REFUSAL_TEXT in "".join(e["data"].get("delta", "") for e in events)
    assert conv.messages == []
    assert conv.user_turns == 0


def test_truncated_tool_call_is_not_run() -> None:
    stream = FakeStream(msg("max_tokens", tool_use("t1", "set_time", {"year": 1870})))
    conv = Conversation(id="c")
    events = collect(conv, stream)
    assert not [e for e in events if e["event"] == "action"]
    assert conv.messages == []


def test_tool_round_cap_forces_a_final_answer() -> None:
    again = msg("tool_use", tool_use("t", "map_layers_for_year", {"year": 1870}))
    stream = FakeStream(again, again, msg("end_turn", text("Done.")))
    conv = Conversation(id="c")
    collect(conv, stream, max_tool_rounds=2)
    assert [allow for _m, allow in stream.calls] == [True, True, False]
    assert conv.messages[-2]["content"][-1]["type"] == "text"  # the "limit reached" note


def test_api_error_rolls_back_and_reports() -> None:
    stream = FakeStream(RuntimeError("boom"))
    conv = Conversation(id="c")
    events = collect(conv, stream)
    assert events[-1]["event"] == "error"
    assert conv.messages == []


def test_full_conversation_is_refused() -> None:
    conv = Conversation(id="c", user_turns=MAX_USER_TURNS)
    events = collect(conv, FakeStream())
    assert events[-1]["event"] == "error"


def test_search_reports_unknown_place() -> None:
    out = run_tool(fake_ctx({}), "search_photos", {"place": "Nowhere Lane"})
    assert out.is_error and "Nowhere Lane" in out.content


def test_area_needs_both_coordinates() -> None:
    out = run_tool(fake_ctx(), "search_photos", {"lat": 55.8})
    assert out.is_error


def test_set_view_checks_layer_ids() -> None:
    assert run_tool(fake_ctx(), "set_view", {"mode": "old", "layer_id": "nope"}).is_error
    ok = run_tool(fake_ctx(), "set_view", {"mode": "compare", "layer_id": LAYER.id})
    assert ok.action == {"name": "set_view", "args": {"mode": "compare", "layer_id": LAYER.id}}


def test_unknown_tool() -> None:
    assert run_tool(fake_ctx(), "rm_rf", {}).is_error


def test_tool_definitions_have_no_titles_and_forbid_extras() -> None:
    params = tool_params()
    assert {p["name"] for p in params} >= {"search_photos", "set_time", "fly_to", "open_photo"}
    for p in params:
        assert p["input_schema"]["additionalProperties"] is False
        assert "title" not in p["input_schema"]


def test_store_reuses_and_evicts() -> None:
    store = ConversationStore(ttl_s=3600, max_items=2)
    a = store.get_or_create(None)
    assert store.get_or_create(a.id) is a
    store.get_or_create(None)
    store.get_or_create(None)
    assert store.get_or_create(a.id) is not a  # oldest evicted


def test_rate_limiter() -> None:
    rl = RateLimiter(limit=2, window_s=60)
    assert rl.allow("k") and rl.allow("k")
    assert not rl.allow("k")
    assert rl.allow("other")


@pytest.fixture
def client() -> Any:
    yield TestClient(app)
    app.dependency_overrides.clear()
    chat_route.limiter = RateLimiter()


def parse_sse(body: str) -> list[tuple[str, dict[str, Any]]]:
    out = []
    for chunk in body.strip().split("\n\n"):
        lines = dict(line.split(": ", 1) for line in chunk.splitlines())
        out.append((lines["event"], json.loads(lines["data"])))
    return out


def test_route_streams_sse(client: TestClient) -> None:
    stream = FakeStream(msg("end_turn", text("Hello")))
    app.dependency_overrides[chat_route.get_stream] = lambda: stream
    app.dependency_overrides[chat_route.get_context] = lambda: fake_ctx()
    resp = client.post("/api/chat", json={"message": "hi"})
    assert resp.headers["content-type"].startswith("text/event-stream")
    events = parse_sse(resp.text)
    assert [e for e, _ in events] == ["meta", "text", "done"]
    conv_id = events[0][1]["conversation_id"]

    stream.turns.append(msg("end_turn", text("Again")))
    again = parse_sse(
        client.post("/api/chat", json={"message": "more", "conversation_id": conv_id}).text
    )
    assert again[0][1]["conversation_id"] == conv_id
    assert len(stream.calls[1][0]) == 3  # user, assistant, new user


def test_route_unconfigured(client: TestClient) -> None:
    app.dependency_overrides[chat_route.get_stream] = lambda: None
    assert client.post("/api/chat", json={"message": "hi"}).json() == {"configured": False}


def test_route_rate_limited(client: TestClient) -> None:
    chat_route.limiter = RateLimiter(limit=1, window_s=60)
    stream = FakeStream(msg("end_turn", text("a")), msg("end_turn", text("b")))
    app.dependency_overrides[chat_route.get_stream] = lambda: stream
    app.dependency_overrides[chat_route.get_context] = lambda: fake_ctx()
    assert client.post("/api/chat", json={"message": "1"}).status_code == 200
    assert client.post("/api/chat", json={"message": "2"}).status_code == 429


def test_route_validates_body(client: TestClient) -> None:
    assert client.post("/api/chat", json={"message": ""}).status_code == 422
