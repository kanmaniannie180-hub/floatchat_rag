"""The MCP server's only way to FloatChat: its HTTP API. Standard library only.

Settings, from the process environment: FLOATCHAT_API_URL (default http://127.0.0.1:8100) and
FLOATCHAT_API_TOKEN, the API's bearer token. Without the token no request is made. Redirects
and proxies are refused, so the token goes to that address only.

Every function here returns a dict and never raises: {"ok": True, ...} or
{"ok": False, "error": {"code": ..., "message": ...}}. The token is never put in a result or a
log line, and any copy of it in a reply from the API is replaced with [redacted].
"""
import json
import logging
import os
import urllib.error
import urllib.request

URL_VARIABLE = "FLOATCHAT_API_URL"
TOKEN_VARIABLE = "FLOATCHAT_API_TOKEN"
DEFAULT_URL = "http://127.0.0.1:8100"
ANSWER_TIMEOUT = 180        # the API's first question loads the search models
HEALTH_TIMEOUT = 10
REDACTED = "[redacted]"
log = logging.getLogger("floatchat.mcp")


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def api_url():
    return (os.environ.get(URL_VARIABLE, "").strip() or DEFAULT_URL).rstrip("/")


def failure(code, message):
    return {"ok": False, "error": {"code": code, "message": message}}


def _redact(value, token):
    if not token:
        return value
    if isinstance(value, str):
        return value.replace(token, REDACTED)
    if isinstance(value, list):
        return [_redact(v, token) for v in value]
    if isinstance(value, dict):
        return {_redact(k, token): _redact(v, token) for k, v in value.items()}
    return value


def _request(path, payload, timeout, token):
    """(status, body dict) or a failure dict."""
    url = api_url()
    if not url.startswith(("http://", "https://")):
        return failure("bad_api_url", f"{URL_VARIABLE} must start with http:// or https://.")
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = None if payload is None else json.dumps(payload).encode("utf8")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect())
    try:
        request = urllib.request.Request(url + path, data, headers, method="GET" if data is None else "POST")
        try:
            with opener.open(request, timeout=timeout) as response:
                status, raw = response.status, response.read()
        except urllib.error.HTTPError as error:
            status, raw = error.code, error.read()
    except TimeoutError:
        log.warning("%s timed out", path)
        return failure("api_timeout", f"The FloatChat API at {url} took more than {timeout} s to answer.")
    except Exception as error:              # refused, unknown host, broken connection
        log.warning("%s unreachable: %s", path, type(error).__name__)
        return failure("api_unavailable", f"The FloatChat API at {url} is not reachable. Start it with: "
                       "python -m uvicorn api.app:app --port 8100 --no-proxy-headers")
    try:
        body = json.loads(raw)
        if not isinstance(body, dict):
            raise ValueError
    except ValueError:
        return failure("api_unavailable", f"{url} did not reply like the FloatChat API (status {status}).")
    return status, _redact(body, token)


def _api_failure(status, body):
    error = body.get("error") if isinstance(body.get("error"), dict) else {}
    return failure(error.get("code") or "api_error",
                   error.get("message") or f"The FloatChat API returned status {status}.")


def _citations(body):
    """The evidence chunks that the answer's sentences cite, in order of first citation."""
    evidence = {e.get("id"): e for e in body.get("evidence") or [] if isinstance(e, dict)}
    cited = []
    for sentence in body.get("sentences") or []:
        for chunk_id in sentence.get("citations") or []:
            if chunk_id not in cited:
                cited.append(chunk_id)
    return [{"id": i, "kind": evidence.get(i, {}).get("kind"), "text": evidence.get(i, {}).get("text")}
            for i in cited]


def ask(question):
    """POST /answer. ok is True whenever the API gave an answer, declined ones included:
    read status for answered, partial, declined, rejected and the rest."""
    if not isinstance(question, str) or not question.strip():
        return failure("invalid_question", "Ask a non-empty question.")
    token = os.environ.get(TOKEN_VARIABLE, "").strip()
    if not token:
        return failure("no_token", f"{TOKEN_VARIABLE} is not set, so nothing was sent to the API. Set it "
                       "to the API's token in the MCP client's config for this server.")
    reply = _request("/answer", {"question": question}, ANSWER_TIMEOUT, token)
    if isinstance(reply, dict):
        return reply
    status, body = reply
    if status != 200 or "status" not in body or "answer" not in body:
        return _api_failure(status, body)
    return {
        "ok": True,
        "status": body["status"],
        "answer": body["answer"],
        "sentences": body.get("sentences") or [],
        "citations": _citations(body),
        "data": body.get("data"),
        "problems": body.get("problems") or [],
        "declines": body.get("declines") or [],
        "route": body.get("route"),
        "llm": body.get("llm"),
        "cached": body.get("cached"),
    }


def health():
    """GET /health. Open on the API, so no token is needed or sent. ok is True when the API
    replied, also when it reports its database as unavailable."""
    reply = _request("/health", None, HEALTH_TIMEOUT, None)
    if isinstance(reply, dict):
        return reply
    status, body = reply
    if "status" not in body or "llm" not in body:
        return _api_failure(status, body)
    return {"ok": True, "api_url": api_url(), "status": body["status"], "llm": body["llm"]}
