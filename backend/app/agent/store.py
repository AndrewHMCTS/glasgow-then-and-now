"""In-memory conversation store and rate limiter. Nothing here is written to disk or the DB."""

import asyncio
import secrets
import time
from collections import OrderedDict, deque
from dataclasses import dataclass, field
from typing import Any

TTL_S = 3600
MAX_CONVERSATIONS = 200
MAX_USER_TURNS = 20


@dataclass
class Conversation:
    id: str
    messages: list[dict[str, Any]] = field(default_factory=list)
    user_turns: int = 0
    updated: float = field(default_factory=time.monotonic)
    lock: asyncio.Lock = field(default_factory=asyncio.Lock)


class ConversationStore:
    def __init__(self, ttl_s: float = TTL_S, max_items: int = MAX_CONVERSATIONS) -> None:
        self._items: OrderedDict[str, Conversation] = OrderedDict()
        self._ttl = ttl_s
        self._max = max_items

    def _evict(self, now: float) -> None:
        for key in [k for k, c in self._items.items() if now - c.updated > self._ttl]:
            del self._items[key]
        while len(self._items) > self._max:
            self._items.popitem(last=False)

    def get_or_create(self, conversation_id: str | None) -> Conversation:
        now = time.monotonic()
        self._evict(now)
        conv = self._items.get(conversation_id) if conversation_id else None
        if conv is None:
            conv = Conversation(id=secrets.token_urlsafe(12))
            self._items[conv.id] = conv
        conv.updated = now
        self._items.move_to_end(conv.id)
        return conv


class RateLimiter:
    """Sliding window per client key. Keys live only in memory and are never logged."""

    def __init__(self, limit: int = 20, window_s: float = 600) -> None:
        self._limit = limit
        self._window = window_s
        self._hits: dict[str, deque[float]] = {}

    def allow(self, key: str) -> bool:
        now = time.monotonic()
        hits = self._hits.setdefault(key, deque())
        while hits and now - hits[0] > self._window:
            hits.popleft()
        if len(hits) >= self._limit:
            return False
        hits.append(now)
        if len(self._hits) > 10_000:  # keep memory bounded
            for k in [k for k, v in self._hits.items() if not v or now - v[-1] > self._window]:
                del self._hits[k]
        return True
