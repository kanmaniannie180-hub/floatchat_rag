"""The HTTP API with the mock model. No key, no live call."""
import os
import socket
import unittest
from contextlib import contextmanager
from unittest import mock

from fastapi.testclient import TestClient

import tests
from api import app as api
from rag import llm_client
from tests.answering_fakes import pipeline

QUESTION = "How many profiles did float 1900121 record?"
SECRET = "test-key-not-real"
TOKEN = "fake-test-token-not-real"
AUTH = {"Authorization": f"Bearer {TOKEN}"}


@contextmanager
def fake_pipeline():
    yield pipeline()


def data():
    return "data"


def client(mode="mock", factory=fake_pipeline, check=lambda: None):
    return TestClient(api.create_app(mode, factory, check, data_fingerprint=data, token=TOKEN), headers=AUTH)


def no_database():
    """A URL nothing listens on, so the real connection code fails."""
    return mock.patch.dict(os.environ, {"FLOATCHAT_RO_DATABASE_URL": "postgresql://x:y@127.0.0.1:1/none"})


@contextmanager
def no_key():
    with mock.patch.object(api, "load_env"), mock.patch.dict(os.environ):
        os.environ.pop("GEMINI_API_KEY", None)
        yield


class AnswerTest(unittest.TestCase):
    def test_answer_uses_the_mock_by_default(self):
        with mock.patch.dict(os.environ), mock.patch.object(llm_client, "generate") as live:
            os.environ.pop(api.MODE_VARIABLE, None)
            app = api.create_app(None, fake_pipeline, data_fingerprint=data, token=TOKEN)
            response = TestClient(app, headers=AUTH).post("/answer", json={"question": QUESTION})
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertEqual((body["llm"], body["status"], body["route"]), ("mock", "answered", "data"))
        self.assertEqual(body["data"]["value"], 348)
        self.assertTrue(body["sentences"][0]["citations"])
        live.assert_not_called()

    def test_a_key_alone_does_not_switch_to_live(self):
        with mock.patch.dict(os.environ, {"GEMINI_API_KEY": SECRET}), \
             mock.patch.object(llm_client, "generate") as live:
            os.environ.pop(api.MODE_VARIABLE, None)
            app = TestClient(api.create_app(None, fake_pipeline, lambda: None, data_fingerprint=data,
                                            token=TOKEN), headers=AUTH)
            self.assertEqual(app.post("/answer", json={"question": QUESTION}).json()["llm"], "mock")
            self.assertEqual(app.get("/health").json()["llm"], "mock")
        live.assert_not_called()

    def test_bad_requests_are_json_and_do_not_echo_the_input(self):
        app = client()
        for kwargs in ({"json": {"question": "  "}}, {"json": {"q": "zebra"}}, {"content": b"zebra{"},
                       {"json": {"question": "zebra" * 300}}):
            response = app.post("/answer", **kwargs)
            self.assertEqual((response.status_code, response.json()["error"]["code"]), (422, "invalid_request"))
            self.assertNotIn("zebra", response.text)
        self.assertEqual(app.get("/nothing").json()["error"]["code"], "not_found")
        self.assertEqual(app.get("/answer").json()["error"]["code"], "method_not_allowed")

    def test_an_unexpected_error_gives_no_traceback_or_detail(self):
        @contextmanager
        def broken():
            raise KeyError(SECRET)
            yield

        with self.assertLogs("floatchat.api") as logs:
            response = client(factory=broken).post("/answer", json={"question": QUESTION})
        self.assertEqual((response.status_code, response.json()["error"]["code"]), (500, "internal_error"))
        self.assertNotIn(SECRET, response.text + "".join(logs.output))
        self.assertNotIn("Traceback", response.text + "".join(logs.output))


class HealthAndVersionTest(unittest.TestCase):
    def test_health(self):
        response = client().get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok", "llm": "mock"})

    def test_version(self):
        body = client().get("/version").json()
        self.assertEqual(body["corpus_hash"], "5ba81d4c1c933f78447f53f967574d98c41e33347fc73dc68ac22a4638beadc3")
        self.assertEqual(body["model"], api.GEMINI_MODEL)
        self.assertRegex(body["commit"], r"^[0-9a-f]{40}$")


class MissingDatabaseTest(unittest.TestCase):
    def test_answer_and_health_return_503_with_a_message(self):
        app = TestClient(api.create_app("mock", token=TOKEN), headers=AUTH)     # the real database code
        with no_database(), self.assertLogs("floatchat.api"):
            answer = app.post("/answer", json={"question": QUESTION})
            health = app.get("/health")
        self.assertEqual(answer.status_code, 503)
        self.assertEqual(answer.json()["error"]["code"], "database_unavailable")
        self.assertIn("docker compose", answer.json()["error"]["message"])
        self.assertNotIn("Traceback", answer.text)
        self.assertEqual((health.status_code, health.json()), (503, {"status": "unavailable", "llm": "mock"}))


class LiveSettingTest(unittest.TestCase):
    def test_live_without_a_key_is_not_configured(self):
        with no_key(), mock.patch.object(llm_client, "_client") as gemini:
            app = client("live")
            response = app.post("/answer", json={"question": QUESTION})
            self.assertEqual(app.get("/health").json()["llm"], "not configured")
            self.assertEqual(app.get("/version").json()["llm"], "not configured")
        self.assertEqual((response.status_code, response.json()["error"]["code"]), (503, "llm_not_configured"))
        gemini.assert_not_called()

    def test_live_with_a_key_is_reported_without_the_key(self):
        with mock.patch.object(api, "load_env"), mock.patch.dict(os.environ, {"GEMINI_API_KEY": SECRET}), \
             mock.patch.object(llm_client, "generate") as live:
            app = client("live")
            responses = [app.get("/health"), app.get("/version")]
        self.assertEqual([r.json()["llm"] for r in responses], ["live", "live"])
        self.assertFalse(any(SECRET in r.text for r in responses))
        live.assert_not_called()


class NoOutboundNetworkTest(unittest.TestCase):
    def test_no_endpoint_makes_an_outbound_call(self):
        seen = []

        def watch(real):
            def call(sock, address):
                if not (isinstance(address, tuple) and address[0] in tests.LOOPBACK):
                    seen.append(address)
                    raise AssertionError(f"outbound connection to {address}")
                return real(sock, address)          # loopback: the event loop's own socket pair
            return call

        def lookup(host, *args, **kwargs):
            seen.append(host)
            raise AssertionError(f"name lookup of {host}")

        before = len(tests.ATTEMPTS)
        with mock.patch.object(socket.socket, "connect", watch(socket.socket.connect)), \
             mock.patch.object(socket.socket, "connect_ex", watch(socket.socket.connect_ex)), \
             mock.patch.object(socket, "getaddrinfo", lookup):
            app = client()
            self.assertEqual(app.post("/answer", json={"question": QUESTION}).status_code, 200)
            self.assertEqual(app.get("/health").status_code, 200)
            self.assertEqual(app.get("/version").status_code, 200)
        self.assertEqual(seen, [])
        self.assertEqual(len(tests.ATTEMPTS), before)       # nor a Gemini import
