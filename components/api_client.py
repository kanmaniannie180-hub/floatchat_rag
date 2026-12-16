"""The Streamlit app's only way to the data and the model: the HTTP API.

Standard library only. It holds no model key and reads no .env. Settings, from the
environment: FLOATCHAT_API_URL (default http://127.0.0.1:8100) and FLOATCHAT_API_TOKEN, the
API's bearer token. The token is sent with each request and never shown; without it no
request is made. Redirects are refused, so the token goes to that address only.
"""
import json
import os
import urllib.error
import urllib.request

DEFAULT_URL = "http://127.0.0.1:8100"
ANSWER_TIMEOUT = 180        # the first question loads the search models
HEALTH_TIMEOUT = 5
TOKEN_VARIABLE = "FLOATCHAT_API_TOKEN"
NO_TOKEN = (f"{TOKEN_VARIABLE} is not set, so nothing was sent to the API. Set it to the API's token "
            "and restart this app.")
MODE_LABELS = {
    "mock": "MOCK: no model is called. Answer text is a placeholder.",
    "live": "LIVE: answers are written by Gemini. Each question is billed.",
    "not configured": "Not configured: live was asked for, but the API has no key.",
}


class ApiError(Exception):
    """Something to show the user. code is the API's error code, or api_unavailable."""

    def __init__(self, code, message):
        super().__init__(message)
        self.code, self.message = code, message


def api_url():
    return (os.environ.get("FLOATCHAT_API_URL", "").strip() or DEFAULT_URL).rstrip("/")


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def mode_label(mode):
    return MODE_LABELS.get(mode, f"Unknown LLM mode: {mode}")


def _request(path, payload, timeout):
    """(status, parsed JSON, headers). ApiError if the API cannot be reached or is not ours."""
    token = os.environ.get(TOKEN_VARIABLE, "").strip()
    if not token:
        raise ApiError("no_token", NO_TOKEN)
    url = api_url()
    if not url.startswith(("http://", "https://")):
        raise ApiError("api_unavailable", "FLOATCHAT_API_URL must start with http:// or https://.")
    down = ApiError("api_unavailable", f"The API at {url} is not reachable. "
                    "Start it with: python -m uvicorn api.app:app --port 8100 --no-proxy-headers")
    data = None if payload is None else json.dumps(payload).encode("utf8")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect())     # a local API
    try:
        request = urllib.request.Request(url + path, data, {"Content-Type": "application/json",
                                                            "Authorization": f"Bearer {token}"})
        try:
            with opener.open(request, timeout=timeout) as response:
                status, raw, headers = response.status, response.read(), response.headers
        except urllib.error.HTTPError as error:
            status, raw, headers = error.code, error.read(), error.headers
    except TimeoutError:
        raise ApiError("api_timeout", "The API took too long to answer. Try again.") from None
    except Exception:                       # refused, unknown host, broken connection
        raise down from None
    try:
        body = json.loads(raw)
        if not isinstance(body, dict):
            raise ValueError
    except ValueError:
        raise ApiError("api_unavailable", f"{url} did not reply like the FloatChat API.") from None
    return status, body, headers


def health():
    """The health body, also when the database is down (it still names the LLM mode)."""
    status, body, _ = _request("/health", None, HEALTH_TIMEOUT)
    if "llm" not in body:
        raise ApiError("api_unavailable", f"{api_url()} did not reply like the FloatChat API.")
    return body


def ask(question):
    status, body, headers = _request("/answer", {"question": question}, ANSWER_TIMEOUT)
    if status == 200 and "status" in body and "answer" in body:
        return body
    error = body.get("error") or {}
    message = error.get("message") or f"The API returned status {status}."
    if status == 429 and error.get("code") == "rate_limited" and headers.get("Retry-After"):
        message = f"Too many questions. Try again in {headers['Retry-After']} s."
    raise ApiError(error.get("code", "api_error"), message)
