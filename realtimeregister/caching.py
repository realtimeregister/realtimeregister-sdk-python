"""Client-side caching for the reference-data operations.

Reference-data operations (countries, TLD metadata, brand locales, validation
categories) have a `*_cached` twin that answers from a cache within the time the api
says its answer stays good. Each client has its cache: an in-memory map unless the
client was built with `cache=` - anything that speaks get/put/clear over strings, such as
a store shared by several processes.

The key starts with the client's base url and **customer handle**, so a store shared by
several clients keeps one environment's and one customer's answers apart from
another's. Note what that is and is not: the customer handle is an identifier, not a
secret, so the key is derivable by anyone who knows it, and every api key of one
customer shares its entries. It separates tenants in a store you control; it is not a
boundary against a party who can already read that store.
"""
from __future__ import annotations

import json
import threading
import time
from datetime import timedelta
from typing import Optional, Protocol


class CacheProvider(Protocol):
    """What a cache has to speak: strings in, strings out, each entry kept for its ttl."""

    def get(self, key: str) -> Optional[str]: ...

    def put(self, key: str, value: str, ttl: timedelta) -> None: ...

    def clear(self) -> None: ...


class InMemoryCache:
    """The default cache: a map with expiry-on-read, one per client.

    Unbounded on purpose: the cached operations have few distinct arguments; anything
    fancier belongs in a provider of your own.
    """

    def __init__(self) -> None:
        self._entries: dict[str, tuple[float, str]] = {}
        self._lock = threading.Lock()

    def get(self, key: str) -> Optional[str]:
        with self._lock:
            entry = self._entries.get(key)
            if entry is None:
                return None
            expires_at, value = entry
            if time.monotonic() >= expires_at:
                del self._entries[key]
                return None
            return value

    def put(self, key: str, value: str, ttl: timedelta) -> None:
        with self._lock:
            self._entries[key] = (time.monotonic() + ttl.total_seconds(), value)

    def clear(self) -> None:
        with self._lock:
            self._entries.clear()


def cache_key(server: str, customer: Optional[str], operation: str, *arguments: object) -> str:
    """`server | customer | operation | <the arguments as one json array>`.

    The server first: a provider can be shared by clients of two environments with one
    customer handle. The operation is the method's own name, so two operations called
    with the same arguments never share an entry. The arguments are one json array, so
    a `|` or a comma inside one cannot run it into the next: absent arguments are null,
    maps sort their keys, a filter condition spells as `key=value`. Keys are stable
    within a language, not guaranteed identical across languages.
    """
    # default=str: a listing's filter conditions spell as `key=value`
    # (filters.Filter.__str__), in the order given
    spelled = json.dumps(list(arguments), sort_keys=True, separators=(",", ":"), default=str)
    return "|".join([server, customer or "", operation, spelled])
