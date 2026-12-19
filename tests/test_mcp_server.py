"""The MCP server against a fake FloatChat API on loopback. No real API, no database, no Gemini.

The client tests need only the standard library. The tool and stdio tests need the mcp
package (mcp_server/requirements.txt) and are skipped without it."""
import asyncio
import contextlib
import io
import json
import logging
import os
import socket
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

from mcp_server import client

try:
    import mcp
except ImportError:
    mcp = None

ROOT = Path(__file__).resolve().parents[1]
TOKEN = "fake-mcp-token-" + "not-real-1234"     # put together at run time: no file holds it whole
QUESTION = "How many profiles did float 1900121 record?"

ANSWERED = {
    "llm": "mock", "route": "data", "status": "answered", "answer": "Float 1900121 recorded 348 profiles [d1].",
    "sentences": [{"text": "Float 1900121 recorded 348 profiles.", "citations": ["d1"]}],
    "problems": [], "parts": {},
    "evidence": [{"id": "d1", "kind": "data", "part": "data", "score": 1.0, "text": "348 profiles"},
                 {"id": "c9", "kind": "doc", "part": "text", "score": 0.2, "text": "not cited"}],
    "data": {"status": "ok", "value": 348, "unit": "profiles", "n_profiles": 348, "message": None},
    "command": None, "declines": [], "cached": False,
}
DECLINED = dict(ANSWERED, status="declined", answer="FloatChat cannot answer this from its data.",
                sentences=[], data=None, route="data",
                declines=[{"part": "data", "reason": "unsupported_variable"}])


class FakeApi:
    """Answers /answer and /health with whatever reply() gives, and records each request."""

    def __init__(self):
        self.requests = []
        self.answer = (200, ANSWERED)
        self.health = (200, {"status": "ok", "llm": "mock"})
        fake = self

        class Handler(BaseHTTPRequestHandler):
            def reply(self, status, body):
                raw = json.dumps(body).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)

            def do_POST(self):
                length = int(self.headers.get("Content-Length") or 0)
                fake.requests.append(("POST", self.path, dict(self.headers), json.loads(self.rfile.read(length))))
                self.reply(*fake.answer)

            def do_GET(self):
                fake.requests.append(("GET", self.path, dict(self.headers), None))
                self.reply(*fake.health)

            def log_message(self, *args):
                pass

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.httpd.server_address[1]}"
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *exc):
        self.httpd.shutdown()
        self.httpd.server_close()


def closed_port_url():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    return f"http://127.0.0.1:{port}"


@contextlib.contextmanager
def settings(url, token=TOKEN):
    """The API address and token for the duration; token=None leaves the token unset."""
    with mock.patch.dict(os.environ, {client.URL_VARIABLE: url}):
        if token is None:
            os.environ.pop(client.TOKEN_VARIABLE, None)
        else:
            os.environ[client.TOKEN_VARIABLE] = token
        yield


@contextlib.contextmanager
def captured():
    """Everything written to stdout, stderr and any logger, as one string at the end."""
    out = io.StringIO()
    handler = logging.StreamHandler(out)
    root = logging.getLogger()
    level = root.level
    root.addHandler(handler)
    root.setLevel(logging.DEBUG)
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            yield out
    finally:
        root.removeHandler(handler)
        root.setLevel(level)


class ClientTest(unittest.TestCase):
    def test_success_returns_answer_citations_and_data(self):
        with FakeApi() as api, settings(api.url):
            result = client.ask(QUESTION)
        self.assertTrue(result["ok"])
        self.assertEqual((result["status"], result["answer"]), ("answered", ANSWERED["answer"]))
        self.assertEqual(result["citations"], [{"id": "d1", "kind": "data", "text": "348 profiles"}])
        self.assertEqual(result["data"]["value"], 348)
        self.assertEqual(result["sentences"], ANSWERED["sentences"])
        method, path, headers, body = api.requests[0]
        self.assertEqual((method, path, body), ("POST", "/answer", {"question": QUESTION}))
        self.assertEqual(headers["Authorization"], f"Bearer {TOKEN}")

    def test_declined_answer_is_returned_not_an_error(self):
        with FakeApi() as api, settings(api.url):
            api.answer = (200, DECLINED)
            result = client.ask(QUESTION)
        self.assertTrue(result["ok"])
        self.assertEqual(result["status"], "declined")
        self.assertEqual((result["citations"], result["data"]), ([], None))
        self.assertEqual(result["declines"], DECLINED["declines"])

    def test_missing_token_sends_nothing(self):
        with FakeApi() as api, settings(api.url, token=None):
            result = client.ask(QUESTION)
        self.assertEqual(result["ok"], False)
        self.assertEqual(result["error"]["code"], "no_token")
        self.assertIn(client.TOKEN_VARIABLE, result["error"]["message"])
        self.assertEqual(api.requests, [])

    def test_api_down_is_a_clear_error(self):
        with settings(closed_port_url()), captured():
            answer, health = client.ask(QUESTION), client.health()
        for result in (answer, health):
            self.assertEqual(result["ok"], False)
            self.assertEqual(result["error"]["code"], "api_unavailable")
            self.assertIn("not reachable", result["error"]["message"])

    def test_api_errors_are_passed_on(self):
        with FakeApi() as api, settings(api.url):
            api.answer = (401, {"error": {"code": "unauthorized", "message": "Send the API token."}})
            unauthorized = client.ask(QUESTION)
            api.answer = (503, {"error": {"code": "database_unavailable", "message": "No database."}})
            no_database = client.ask(QUESTION)
            api.answer = (200, ["not", "ours"])
            not_ours = client.ask(QUESTION)
        self.assertEqual(unauthorized["error"]["code"], "unauthorized")
        self.assertEqual(no_database["error"], {"code": "database_unavailable", "message": "No database."})
        self.assertEqual(not_ours["error"]["code"], "api_unavailable")

    def test_blank_question_and_bad_url_send_nothing(self):
        with FakeApi() as api, settings(api.url):
            self.assertEqual(client.ask("   ")["error"]["code"], "invalid_question")
        with settings("ftp://127.0.0.1:1"):
            self.assertEqual(client.ask(QUESTION)["error"]["code"], "bad_api_url")
        self.assertEqual(api.requests, [])

    def test_health_sends_no_token(self):
        with FakeApi() as api, settings(api.url):
            result = client.health()
            api.health = (503, {"status": "unavailable", "llm": "mock"})
            down = client.health()
        self.assertEqual(result, {"ok": True, "api_url": api.url, "status": "ok", "llm": "mock"})
        self.assertEqual((down["ok"], down["status"]), (True, "unavailable"))
        self.assertEqual(api.requests[0][:2], ("GET", "/health"))
        self.assertNotIn("Authorization", api.requests[0][2])

    def test_token_never_appears_in_output_or_logs(self):
        echo = {"error": {"code": "unauthorized", "message": f"bad token {TOKEN}"}}
        results = []
        with captured() as out:
            with FakeApi() as api, settings(api.url):
                results.append(client.ask(QUESTION))
                api.answer = (200, dict(ANSWERED, answer=f"The token is {TOKEN}."))
                results.append(client.ask(QUESTION))
                api.answer = (401, echo)
                results.append(client.ask(QUESTION))
                results.append(client.health())
            with settings(closed_port_url()):
                results.append(client.ask(QUESTION))
        text = json.dumps(results) + out.getvalue()
        self.assertNotIn(TOKEN, text)
        self.assertIn(client.REDACTED, results[1]["answer"])
        self.assertIn(client.REDACTED, results[2]["error"]["message"])


def run(coroutine):
    return asyncio.run(coroutine)


@unittest.skipIf(mcp is None, "the mcp package is not installed (pip install -r mcp_server/requirements.txt)")
class ToolTest(unittest.TestCase):
    def setUp(self):
        from mcp_server import server
        self.server = server.server

    async def call(self, name, arguments):
        async with mcp.Client(self.server) as session:
            return await session.call_tool(name, arguments)

    def test_tools_are_listed_and_read_only(self):
        async def tools():
            async with mcp.Client(self.server) as session:
                return (await session.list_tools()).tools
        tools = {t.name: t for t in run(tools())}
        self.assertEqual(set(tools), {"ask_floatchat", "floatchat_health"})
        self.assertEqual(list(tools["ask_floatchat"].input_schema["properties"]), ["question"])
        self.assertEqual(tools["floatchat_health"].input_schema.get("properties", {}), {})
        for tool in tools.values():
            self.assertTrue(tool.annotations.read_only_hint)
            self.assertFalse(tool.annotations.destructive_hint)

    def test_success_and_declined_as_structured_json(self):
        with FakeApi() as api, settings(api.url):
            answered = run(self.call("ask_floatchat", {"question": QUESTION}))
            api.answer = (200, DECLINED)
            declined = run(self.call("ask_floatchat", {"question": QUESTION}))
            health = run(self.call("floatchat_health", {}))
        self.assertFalse(answered.is_error)
        self.assertEqual(answered.structured_content["status"], "answered")
        self.assertEqual(answered.structured_content["data"]["value"], 348)
        self.assertEqual(json.loads(answered.content[0].text), answered.structured_content)
        self.assertFalse(declined.is_error)
        self.assertEqual(declined.structured_content["status"], "declined")
        self.assertEqual(health.structured_content["status"], "ok")

    def test_missing_token_and_api_down_are_tool_errors(self):
        with FakeApi() as api, settings(api.url, token=None):
            no_token = run(self.call("ask_floatchat", {"question": QUESTION}))
        with settings(closed_port_url()), captured():
            down = run(self.call("ask_floatchat", {"question": QUESTION}))
            health = run(self.call("floatchat_health", {}))
        self.assertEqual(api.requests, [])
        self.assertTrue(no_token.is_error)
        self.assertEqual(no_token.structured_content["error"]["code"], "no_token")
        for result in (down, health):
            self.assertTrue(result.is_error)
            self.assertEqual(result.structured_content["error"]["code"], "api_unavailable")

    def test_token_never_appears_in_tool_results_or_logs(self):
        with captured() as out, FakeApi() as api, settings(api.url):
            api.answer = (200, dict(ANSWERED, answer=f"The token is {TOKEN}."))
            results = [run(self.call("ask_floatchat", {"question": QUESTION})),
                       run(self.call("floatchat_health", {}))]
        text = "".join(r.model_dump_json() for r in results) + out.getvalue()
        self.assertNotIn(TOKEN, text)

    def test_stdio_transport(self):
        """The real entry point in a subprocess, talking MCP over its stdin and stdout."""
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client

        async def session(url, errlog):
            env = dict(os.environ, **{client.URL_VARIABLE: url, client.TOKEN_VARIABLE: TOKEN})
            params = StdioServerParameters(command=sys.executable, args=["-m", "mcp_server.server"],
                                           env=env, cwd=str(ROOT))
            async with stdio_client(params, errlog=errlog) as (read, write), ClientSession(read, write) as s:
                await s.initialize()
                return [t.name for t in (await s.list_tools()).tools], \
                       await s.call_tool("ask_floatchat", {"question": QUESTION})

        with FakeApi() as api, tempfile.TemporaryFile("w+", encoding="utf8") as errlog:
            names, result = run(session(api.url, errlog))
            errlog.seek(0)
            stderr = errlog.read()
        self.assertEqual(sorted(names), ["ask_floatchat", "floatchat_health"])
        self.assertEqual(result.structured_content["status"], "answered")
        self.assertEqual(api.requests[0][2]["Authorization"], f"Bearer {TOKEN}")
        self.assertNotIn(TOKEN, stderr + result.model_dump_json())


if __name__ == "__main__":
    unittest.main()
