"""Bearer-token authentication of the HTTP API. Fake token, mock model."""
import hmac
import logging
import os
import unittest
from unittest import mock

from fastapi.testclient import TestClient

from api import app as api
from api import auth
from api.limits import Config
from tests.test_api_limits import QUESTION, Clock, Factory, every_log_line, request_lines

TOKEN = "fake-test-token-not-real"
WRONG = "fake-wrong-token-not-real"


def build(token=TOKEN, factory=None, **config):
    return api.create_app("mock", factory or Factory(), lambda: None, Config(**config), Clock(),
                          data_fingerprint=lambda: "data", token=token)


def bearer(value=TOKEN, scheme="Bearer"):
    return {"Authorization": f"{scheme} {value}"}


def both(app, headers=None):
    """The two protected endpoints."""
    return [app.post("/answer", json={"question": QUESTION}, headers=headers),
            app.get("/version", headers=headers)]


class AuthTest(unittest.TestCase):
    def test_valid_token(self):
        app = TestClient(build())
        self.assertEqual([r.status_code for r in both(app, bearer())], [200, 200])
        self.assertEqual(app.get("/version", headers=bearer(scheme="bearer")).status_code, 200)

    def test_wrong_or_missing_token_is_401_and_nothing_runs(self):
        factory = Factory()
        app = TestClient(build(factory=factory))
        for headers in (None, bearer(WRONG), bearer(TOKEN[:-1]), bearer(TOKEN + "x"), bearer(""),
                        bearer(scheme="Basic"), {"Authorization": TOKEN}, {"Authorization": b"Bearer \xff\xfe"}):
            for response in both(app, headers):
                self.assertEqual((response.status_code, response.json()["error"]["code"]), (401, "unauthorized"))
                self.assertEqual(response.headers["WWW-Authenticate"], "Bearer")
                self.assertIn("X-Request-ID", response.headers)
        self.assertEqual(factory.calls, 0)

    def test_no_token_configured_closes_the_endpoints(self):
        factory = Factory()
        with mock.patch.dict(os.environ):
            os.environ.pop(auth.VARIABLE, None)
            for token in (None, ""):                                # None: read from the environment
                app = TestClient(build(token, factory))
                for headers in (None, bearer(), bearer("")):
                    for response in both(app, headers):
                        self.assertEqual((response.status_code, response.json()["error"]["code"]),
                                         (503, "auth_not_configured"))
        self.assertEqual(factory.calls, 0)

    def test_the_token_comes_from_its_own_variable_not_the_gemini_key(self):
        with mock.patch.dict(os.environ, {auth.VARIABLE: TOKEN}):
            self.assertEqual(both(TestClient(build(None)), bearer())[1].status_code, 200)
        with mock.patch.dict(os.environ, {"GEMINI_API_KEY": TOKEN}):
            os.environ.pop(auth.VARIABLE, None)
            self.assertEqual(both(TestClient(build(None)), bearer())[1].status_code, 503)

    def test_the_comparison_is_constant_time(self):
        app = TestClient(build())
        with mock.patch.object(auth.hmac, "compare_digest", wraps=hmac.compare_digest) as compare:
            app.get("/version", headers=bearer(WRONG))
        compare.assert_called_once_with(WRONG.encode(), TOKEN.encode())
        with mock.patch.object(auth.hmac, "compare_digest", return_value=False):   # and it decides
            self.assertEqual(app.get("/version", headers=bearer()).status_code, 401)

    def test_a_route_reached_without_the_check_stays_closed(self):
        app = build()
        with mock.patch.object(auth, "PROTECTED", set()):
            self.assertEqual([r.status_code for r in both(TestClient(app), bearer())], [401, 401])

    def test_health_is_open_and_has_no_version_details(self):
        for token in (TOKEN, ""):
            response = TestClient(build(token)).get("/health")
            self.assertEqual((response.status_code, response.json()), (200, {"status": "ok", "llm": "mock"}))

    def test_only_authenticated_requests_count_toward_the_limit(self):
        app = TestClient(build(rate_limit=2))
        for _ in range(5):
            self.assertEqual(both(app, bearer(WRONG))[0].status_code, 401)
        statuses = [both(app, bearer())[0].status_code for _ in range(3)]
        self.assertEqual(statuses, [200, 200, 429])
        self.assertEqual(both(app, bearer(WRONG))[0].status_code, 401)   # not 429

    def test_token_is_never_logged_or_returned(self):
        with every_log_line() as lines:
            app = TestClient(build(rate_limit=1))
            responses = (both(app, bearer()) + both(app, bearer()) + both(app, bearer(WRONG))
                         + both(app, {"Authorization": TOKEN}) + both(TestClient(build("")), bearer()))
            responses.append(app.get("/health", headers=bearer()))
        rows = request_lines(lines)
        self.assertEqual(len(rows), len(responses))                      # failures are logged too
        self.assertIn((401, "unauthorized"), [(r["status"], r["error"]) for r in rows])
        self.assertTrue(all("question_hash" not in r for r in rows if r["status"] == 401))
        everything = "\n".join(lines) + "".join(r.text + str(dict(r.headers)) for r in responses)
        for secret in (TOKEN, WRONG):
            self.assertNotIn(secret, everything)
        logging.getLogger("floatchat.api").setLevel(logging.NOTSET)
