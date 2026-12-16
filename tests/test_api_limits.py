"""Request log, rate limit and cache of the HTTP API. Mock model, fake clock."""
import json
import logging
import os
import unittest
from contextlib import contextmanager
from unittest import mock

from fastapi.testclient import TestClient

from api import app as api
from api.limits import AnswerCache, Config, cache_key
from tests.answering_fakes import declined_outcome, pipeline

QUESTION = "How many profiles did float 1900121 record?"
TOKEN = "fake-test-token-not-real"
AUTH = {"Authorization": f"Bearer {TOKEN}"}


class Clock:
    now = 1000.0

    def __call__(self):
        return self.now


class Factory:
    """A fake pipeline that counts how often it is used."""

    def __init__(self, run_data=None, error=None):
        self.calls, self.run_data, self.error = 0, run_data, error

    @contextmanager
    def __call__(self):
        self.calls += 1
        if self.error:
            raise self.error
        yield pipeline(self.run_data)


def client(factory=None, clock=None, mode="mock", **config):
    return TestClient(app_for(factory, clock, mode, **config), headers=AUTH)


def app_for(factory=None, clock=None, mode="mock", data=lambda: "data", **config):
    return api.create_app(mode, factory or Factory(), lambda: None, Config(**config), clock or Clock(),
                          data_fingerprint=data, token=TOKEN)


def ask(app, question=QUESTION):
    return app.post("/answer", json={"question": question})


@contextmanager
def every_log_line():
    """Every record of every logger, formatted with any traceback."""
    lines = []

    class Keep(logging.Handler):
        def emit(self, record):
            lines.append(self.format(record))

    root, keep = logging.getLogger(), Keep()
    level = root.level
    root.addHandler(keep)
    root.setLevel(logging.DEBUG)
    api.log.setLevel(logging.DEBUG)
    try:
        yield lines
    finally:
        root.removeHandler(keep)
        root.setLevel(level)


def request_lines(lines):
    return [json.loads(line) for line in lines if line.startswith('{"request_id"')]


class LogTest(unittest.TestCase):
    def test_one_line_per_request_with_id_and_fields(self):
        with every_log_line() as lines:
            app = client()
            responses = [ask(app), app.get("/health"), app.post("/answer", json={"question": " "}),
                         app.get("/zebra?q=zebra")]
        rows = request_lines(lines)
        self.assertEqual([r["request_id"] for r in rows], [r.headers["X-Request-ID"] for r in responses])
        self.assertEqual(len({r["request_id"] for r in rows}), 4)
        self.assertEqual([(r["endpoint"], r["status"], r["error"]) for r in rows],
                         [("/answer", 200, None), ("/health", 200, None),
                          ("/answer", 422, "invalid_request"), ("other", 404, "not_found")])
        self.assertTrue(all(r["latency_ms"] >= 0 for r in rows))
        self.assertEqual(rows[0]["question_length"], len(QUESTION))
        self.assertRegex(rows[0]["question_hash"], "^[0-9a-f]{16}$")

    def test_no_log_line_contains_the_question_or_the_answer(self):
        question = "How many zebrafish profiles did float 1900121 record?"
        with every_log_line() as lines:
            app = client(rate_limit=4)
            answer = ask(app, question).json()
            ask(app, question)                                              # from the cache
            app.post("/answer", json={"question": question, "extra": 1})
            app.post("/answer", content=b"zebrafish{")
            self.assertEqual(ask(app, question).status_code, 429)
            app.get("/health", params={"q": question})
            for error in (KeyError(question), api.ApiError(503, "database_unavailable", "no database")):
                ask(client(Factory(error=error)), question)
        self.assertGreaterEqual(len(request_lines(lines)), 8)
        mine = [l for l in lines if "httpx" not in l and "testserver" not in l]   # the test client's own lines
        everything = "\n".join(mine)
        for text in ("zebrafish", answer["answer"], "MOCK answer"):
            self.assertNotIn(text, everything)

    def test_uvicorn_access_log_is_switched_off_at_startup(self):
        access, handlers, level = logging.getLogger("uvicorn.access"), list(api.log.handlers), api.log.level
        try:
            with client():
                self.assertTrue(access.disabled)
                self.assertTrue(api.log.handlers)
                self.assertEqual(api.log.level, logging.INFO)
        finally:
            access.disabled = False
            api.log.handlers, api.log.level = handlers, level


class RateLimitTest(unittest.TestCase):
    def test_429_with_retry_after_and_recovery(self):
        clock = Clock()
        app = client(clock=clock, rate_limit=2, rate_window=60)
        self.assertEqual(ask(app).status_code, 200)
        clock.now += 20
        self.assertEqual(ask(app).status_code, 200)
        clock.now += 10
        refused = ask(app)
        self.assertEqual((refused.status_code, refused.json()["error"]["code"]), (429, "rate_limited"))
        self.assertEqual(refused.headers["Retry-After"], "30")
        self.assertEqual(app.get("/health").status_code, 200)       # only POST /answer is limited
        clock.now += 29.5
        self.assertEqual(ask(app).headers["Retry-After"], "1")
        clock.now += 0.5
        self.assertEqual(ask(app).status_code, 200)                 # refusals did not count
        self.assertEqual(ask(app).status_code, 429)

    def test_each_client_has_its_own_limit(self):
        app = app_for(rate_limit=1)
        one, two = (TestClient(app, client=(host, 1), headers=AUTH) for host in ("10.0.0.1", "10.0.0.2"))
        self.assertEqual([ask(c).status_code for c in (one, two, one, two)], [200, 200, 429, 429])

    def test_defaults_and_environment(self):
        self.assertEqual(Config.from_env({}), Config(10, 60, 3600, 256))
        self.assertEqual(Config.from_env({"FLOATCHAT_RATE_LIMIT": "3", "FLOATCHAT_CACHE_TTL": "0"}),
                         Config(3, 60, 0, 256))
        for bad in ({"FLOATCHAT_RATE_LIMIT": "0"}, {"FLOATCHAT_RATE_WINDOW": "-1"},
                    {"FLOATCHAT_CACHE_TTL": "soon"}):
            with self.assertRaises(ValueError):
                Config.from_env(bad)
        with mock.patch.dict(os.environ, {"FLOATCHAT_RATE_LIMIT": "1"}):
            app = TestClient(api.create_app("mock", Factory(), lambda: None, data_fingerprint=lambda: "d",
                                            token=TOKEN), headers=AUTH)
            self.assertEqual([ask(app).status_code, ask(app).status_code], [200, 429])


class CacheTest(unittest.TestCase):
    def test_answer_is_reused_for_the_same_normalised_question_until_it_expires(self):
        factory, clock = Factory(), Clock()
        app = client(factory, clock, cache_ttl=100)
        first = ask(app).json()
        second = ask(app, "  how MANY profiles did float 1900121   record? ").json()
        self.assertEqual((factory.calls, first["cached"], second["cached"]), (1, False, True))
        self.assertEqual(dict(first, cached=True), second)
        clock.now += 99
        self.assertTrue(ask(app).json()["cached"])
        clock.now += 1
        self.assertFalse(ask(app).json()["cached"])
        self.assertEqual(factory.calls, 2)

    def test_not_returned_after_the_corpus_hash_changes(self):
        factory = Factory()
        app = client(factory)
        with mock.patch.object(api, "corpus_hash", return_value="old"):
            ask(app)
            self.assertTrue(ask(app).json()["cached"])
        with mock.patch.object(api, "corpus_hash", return_value="new"):
            self.assertFalse(ask(app).json()["cached"])
        self.assertEqual(factory.calls, 2)
        with mock.patch.object(api, "corpus_hash", return_value=None):     # unreadable: no caching
            ask(app)
            self.assertFalse(ask(app).json()["cached"])

    def test_not_returned_after_the_database_changes(self):
        factory, state = Factory(), ["before"]
        app = TestClient(app_for(factory, data=lambda: state[0]), headers=AUTH)
        ask(app)
        self.assertTrue(ask(app).json()["cached"])
        state[0] = "after"
        self.assertFalse(ask(app).json()["cached"])
        self.assertEqual(factory.calls, 2)

    def test_the_key_covers_mode_and_code_version(self):
        keys = {cache_key("q", "c", "mock", "v1", "a"), cache_key("q", "c", "live", "v1", "a"),
                cache_key("q", "c", "mock", "v2", "a"), cache_key("q", "d", "mock", "v1", "a"),
                cache_key("r", "c", "mock", "v1", "a"), cache_key("q", "c", "mock", "v1", "b")}
        self.assertEqual(len(keys), 6)

    def test_declines_and_errors_are_never_cached(self):
        declines = Factory(run_data=lambda text: declined_outcome(text=text))
        app = client(declines)
        self.assertEqual(ask(app).json()["status"], "declined")
        ask(app)
        self.assertEqual(declines.calls, 2)

        broken = Factory(error=KeyError("x"))
        app = client(broken)
        with self.assertLogs("floatchat.api"):
            self.assertEqual([ask(app).status_code, ask(app).status_code], [500, 500])
        self.assertEqual(broken.calls, 2)

        model_down = Factory()
        app = client(model_down)
        with mock.patch.object(api.MockLlm, "generate", side_effect=RuntimeError):
            self.assertEqual(ask(app).json()["status"], "error")
        self.assertEqual(ask(app).json()["status"], "answered")             # asked again, not stored
        self.assertEqual(model_down.calls, 2)

    def test_only_complete_answered_or_partial_results_are_stored(self):
        cache = AnswerCache(100, 2, Clock())
        for name, status, parts in (("a", "answered", []), ("p", "partial", ["answered", "declined"]),
                                    ("e", "partial", ["answered", "error"]),
                                    ("r", "partial", ["answered", "rejected"]),
                                    ("d", "declined", []), ("c", "command", []), ("x", "rejected", [])):
            cache.put(name, {"status": status, "parts": {str(i): {"status": s} for i, s in enumerate(parts)}})
        self.assertEqual(list(cache.entries), ["a", "p"])
        cache.get("a")
        cache.put("n", {"status": "answered", "parts": {}})
        self.assertEqual(list(cache.entries), ["a", "n"])                   # size limit, oldest use first
