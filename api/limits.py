"""Configuration, the per-client rate limit and the answer cache. All in memory, one process.

Every setting is read from the process environment when the app is created (not from .env).
"""
import copy
import hashlib
import json
import math
import os
import threading
import unicodedata
from collections import OrderedDict, deque
from dataclasses import dataclass

CACHEABLE = ("answered", "partial")


@dataclass(frozen=True)
class Config:
    rate_limit: int = 10          # POST /answer requests per client ...
    rate_window: int = 60         # ... in this many seconds
    cache_ttl: int = 3600         # seconds; 0 switches the cache off
    cache_size: int = 256         # entries; the least recently used one is dropped

    @classmethod
    def from_env(cls, env=None):
        env = os.environ if env is None else env
        values = {}
        for name, variable, lowest in (("rate_limit", "FLOATCHAT_RATE_LIMIT", 1),
                                       ("rate_window", "FLOATCHAT_RATE_WINDOW", 1),
                                       ("cache_ttl", "FLOATCHAT_CACHE_TTL", 0),
                                       ("cache_size", "FLOATCHAT_CACHE_SIZE", 1)):
            text = env.get(variable, "").strip()
            if not text:
                continue
            if not text.isdecimal() or int(text) < lowest:
                raise ValueError(f"{variable} must be a whole number, at least {lowest}")
            values[name] = int(text)
        return cls(**values)


class RateLimiter:
    """Sliding window: at most `limit` accepted requests in any `window` seconds.
    A refused request does not count against the client."""

    def __init__(self, limit, window, clock):
        self.limit, self.window, self.clock = limit, window, clock
        self.seen = {}                  # client -> times of accepted requests
        self.lock = threading.Lock()

    def retry_after(self, client):
        """None if the request is accepted, else whole seconds to wait."""
        with self.lock:
            now = self.clock()
            for name in [n for n, times in self.seen.items() if times[-1] <= now - self.window]:
                del self.seen[name]     # idle clients take no memory
            times = self.seen.setdefault(client, deque())
            while times and times[0] <= now - self.window:
                times.popleft()
            if len(times) < self.limit:
                times.append(now)
                return None
            return max(1, math.ceil(times[0] + self.window - now))


def normalise(question):
    """Differences in case, spacing and Unicode form do not make a new question."""
    return " ".join(unicodedata.normalize("NFC", question).split()).casefold()


def cache_key(question, corpus_hash, mode, version, data):
    text = json.dumps([normalise(question), corpus_hash, mode, version, data])
    return hashlib.sha256(text.encode("utf8")).hexdigest()


def cacheable(response):
    """answered or partial only, and no part that failed or was rejected (those may
    succeed next time)."""
    return (response["status"] in CACHEABLE
            and not any(p["status"] in ("error", "rejected") for p in response["parts"].values()))


class AnswerCache:
    def __init__(self, ttl, size, clock):
        self.ttl, self.size, self.clock = ttl, size, clock
        self.entries = OrderedDict()    # key -> (expires, response)
        self.lock = threading.Lock()

    def get(self, key):
        with self.lock:
            entry = self.entries.get(key)
            if entry is None:
                return None
            if self.clock() >= entry[0]:
                del self.entries[key]
                return None
            self.entries.move_to_end(key)
            return copy.deepcopy(entry[1])

    def put(self, key, response):
        if not self.ttl or not cacheable(response):
            return
        with self.lock:
            self.entries[key] = (self.clock() + self.ttl, copy.deepcopy(response))
            self.entries.move_to_end(key)
            while len(self.entries) > self.size:
                self.entries.popitem(last=False)
