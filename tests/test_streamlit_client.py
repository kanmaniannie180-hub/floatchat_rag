"""The Streamlit side: the API client against a fake server, the panel through
streamlit's AppTest (no streamlit server), and what the app may not import."""
import ast
import json
import os
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock
from urllib.parse import urlsplit

from streamlit.testing.v1 import AppTest

from components import api_client

ROOT = Path(__file__).resolve().parents[1]
TOKEN = "fake-test-token-not-real"
ANSWER = {"llm": "mock", "route": "mixed", "status": "partial", "answer": "MOCK answer text", "cached": False,
          "sentences": [{"text": "MOCK", "citations": ["um:p1"]}], "problems": [],
          "parts": {"data": {"status": "declined", "answer": "no"}},
          "evidence": [{"id": "um:p1", "kind": "manual", "part": "concept", "score": 1.5, "text": "flag text"}],
          "data": {"status": "ok", "value": 99, "unit": "profiles", "n_profiles": 99, "message": None},
          "command": None, "declines": ["a reason"]}


class FakeApi:
    """A loopback server with fixed replies; `posted` keeps the request bodies."""

    def __init__(self, replies):
        fake = self
        self.replies, self.posted, self.sent = replies, [], []      # sent: (path, Authorization)

        class Handler(BaseHTTPRequestHandler):
            def reply(self):
                fake.sent.append((self.path, self.headers.get("Authorization")))
                status, body, headers = fake.replies[self.path]
                self.send_response(status)
                for name, value in headers.items():
                    self.send_header(name, value)
                self.end_headers()
                self.wfile.write(body if isinstance(body, bytes) else json.dumps(body).encode())

            def do_GET(self):
                self.reply()

            def do_POST(self):
                fake.posted.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                self.reply()

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.env = mock.patch.dict(os.environ, {"FLOATCHAT_API_URL": f"http://127.0.0.1:{self.server.server_port}/",
                                                "FLOATCHAT_API_TOKEN": TOKEN})

    def __enter__(self):
        self.env.start()
        return self

    def __exit__(self, *exc):
        self.env.stop()
        self.server.shutdown()
        self.server.server_close()


def down():
    return mock.patch.dict(os.environ, {"FLOATCHAT_API_URL": "http://127.0.0.1:1", "FLOATCHAT_API_TOKEN": TOKEN})


def healthy(mode="mock", answer=(200, ANSWER, {})):
    return FakeApi({"/health": (200, {"status": "ok", "database": "ok", "llm": mode}, {}), "/answer": answer})


class ClientTest(unittest.TestCase):
    def test_default_address(self):
        with mock.patch.dict(os.environ):
            os.environ.pop("FLOATCHAT_API_URL", None)
            self.assertEqual(api_client.api_url(), "http://127.0.0.1:8100")
            self.assertNotEqual(urlsplit(api_client.api_url()).port, 8000)     # taken by another service

    def test_health_and_answer(self):
        with healthy() as fake:
            self.assertEqual(api_client.health()["llm"], "mock")
            self.assertEqual(api_client.ask("a question"), ANSWER)
        self.assertEqual(fake.posted, [{"question": "a question"}])

    def test_mode_labels(self):
        self.assertTrue(api_client.mode_label("mock").startswith("MOCK"))
        self.assertTrue(api_client.mode_label("live").startswith("LIVE"))
        self.assertIn("no key", api_client.mode_label("not configured"))

    def test_down(self):
        with down():
            for call in (api_client.health, lambda: api_client.ask("q")):
                with self.assertRaises(api_client.ApiError) as caught:
                    call()
                self.assertEqual(caught.exception.code, "api_unavailable")
                self.assertIn("not reachable", caught.exception.message)

    def test_error_replies(self):
        error = {"error": {"code": "database_unavailable", "message": "no database"}}
        with healthy(answer=(503, error, {})):
            with self.assertRaises(api_client.ApiError) as caught:
                api_client.ask("q")
            self.assertEqual((caught.exception.code, caught.exception.message), ("database_unavailable", "no database"))
        limited = {"error": {"code": "rate_limited", "message": "slow down"}}
        with healthy(answer=(429, limited, {"Retry-After": "7"})):
            with self.assertRaisesRegex(api_client.ApiError, "7 s"):
                api_client.ask("q")
        with healthy(answer=(200, b"<html>not ours</html>", {})):
            with self.assertRaisesRegex(api_client.ApiError, "did not reply like"):
                api_client.ask("q")
        with FakeApi({"/health": (503, {"status": "unavailable", "llm": "mock"}, {})}):
            self.assertEqual(api_client.health()["status"], "unavailable")

    def test_the_token_is_sent_with_each_request(self):
        with healthy() as fake:
            api_client.health()
            api_client.ask("q")
        self.assertEqual(fake.sent, [("/health", f"Bearer {TOKEN}"), ("/answer", f"Bearer {TOKEN}")])

    def test_without_a_token_no_request_is_made(self):
        with healthy() as fake, mock.patch.dict(os.environ, {"FLOATCHAT_API_TOKEN": " "}):
            for call in (api_client.health, lambda: api_client.ask("q")):
                with self.assertRaises(api_client.ApiError) as caught:
                    call()
                self.assertEqual(caught.exception.code, "no_token")
        self.assertEqual(fake.sent, [])

    def test_a_redirect_is_not_followed_with_the_token(self):
        with healthy() as elsewhere:
            target = f"{api_client.api_url()}/health"
            with FakeApi({"/health": (302, {}, {"Location": target})}) as fake:
                with self.assertRaises(api_client.ApiError):
                    api_client.health()
        self.assertEqual((len(fake.sent), elsewhere.sent), (1, []))


def panel():
    from components.answer_panel import render_answer_section, render_llm_mode
    render_llm_mode()
    render_answer_section()


def ask_in(app, question="a question"):
    app.run()
    app.text_area[-1].input(question)
    next(b for b in app.button if "Ask FloatChat" in b.label).click()
    return app.run()


def shown(app):
    return " ".join(str(e.value) for kind in (app.code, app.markdown, app.caption, app.warning, app.info, app.error)
                    for e in kind)


class PanelTest(unittest.TestCase):
    def test_shows_status_answer_citations_evidence_data_and_mode(self):
        with healthy():
            app = ask_in(AppTest.from_function(panel, default_timeout=30))
        self.assertFalse(app.exception)
        text = shown(app)
        for wanted in ("partial", "MOCK answer text", "um:p1", "flag text", "99 profiles", "a reason",
                       "LLM mode: **mock**", "MOCK: no model is called"):
            self.assertIn(wanted, text)
        self.assertIn("um:p1", app.expander[0].label)

    def test_api_down_shows_a_message(self):
        with down():
            app = ask_in(AppTest.from_function(panel, default_timeout=30))
        self.assertFalse(app.exception)
        self.assertEqual(sum("not reachable" in e.value for e in app.error), 2)     # sidebar and answer

    def test_the_whole_app_assistant_page(self):
        with healthy("live"):
            app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=120).run()
            next(r for r in app.sidebar.radio if r.label == "Navigate").set_value("Assistant")
            app = ask_in(app)
        self.assertFalse(app.exception)
        self.assertIn("MOCK answer text", shown(app))
        self.assertIn("LLM mode: **live**", shown(app))


class TokenOnScreenTest(unittest.TestCase):
    def test_the_app_says_when_the_token_is_missing_and_calls_nothing(self):
        with healthy() as fake, mock.patch.dict(os.environ, {"FLOATCHAT_API_TOKEN": ""}):
            app = ask_in(AppTest.from_function(panel, default_timeout=30))
        self.assertFalse(app.exception)
        self.assertEqual(sum("FLOATCHAT_API_TOKEN is not set" in e.value for e in app.error), 2)
        self.assertEqual(fake.sent, [])

    def test_the_app_never_shows_the_token(self):
        rejected = (401, {"error": {"code": "unauthorized", "message": "not accepted"}}, {})
        for answer in ((200, ANSWER, {}), rejected):
            with healthy(answer=answer):
                app = ask_in(AppTest.from_function(panel, default_timeout=30))
            everything = shown(app) + " ".join(e.label for e in app.expander)
            self.assertNotIn(TOKEN, everything)
        self.assertIn("not accepted", shown(app))


class IsolationTest(unittest.TestCase):
    def test_the_streamlit_app_has_no_key_database_or_model_access(self):
        files = [ROOT / "app.py"] + [p for d in ("components", "views", "core") for p in (ROOT / d).glob("*.py")]
        banned = {"db", "rag", "rag3", "answering", "planner", "api", "google", "chromadb", "pg8000", "dotenv"}
        for path in files:
            source = path.read_text(encoding="utf8")
            tree = ast.parse(source)
            names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]
            names += [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module]
            self.assertFalse(banned & {n.split(".")[0] for n in names}, path.name)
            for text in ("GEMINI_API_KEY", "load_env", "st.secrets"):
                self.assertNotIn(text, source, path.name)
