"""Bearer-token check for the protected endpoints.

The token is FLOATCHAT_API_TOKEN in the process environment (not .env). It is this API's
own secret and has nothing to do with the Gemini key. Nothing here logs or returns the
token or the header that was sent.
"""
import hmac
import os

VARIABLE = "FLOATCHAT_API_TOKEN"
PROTECTED = {("POST", "/answer"), ("GET", "/version")}
NOT_CONFIGURED = (503, "auth_not_configured",
                  "The server has no API token, so this endpoint is closed. Set FLOATCHAT_API_TOKEN.")
UNAUTHORIZED = (401, "unauthorized", "Send the API token as: Authorization: Bearer <token>.")


def token_from_env():
    return os.environ.get(VARIABLE, "").strip()


def refusal(token, header):
    """None if the request may go on, else (status, code, message). No token configured
    closes the endpoint; it never opens it."""
    if not token:
        return NOT_CONFIGURED
    scheme, _, sent = (header or "").partition(" ")
    # header text is the raw bytes read as latin-1; compare bytes, in constant time
    matches = hmac.compare_digest(sent.strip().encode("latin-1", "replace"), token.encode("utf8"))
    return None if matches and scheme.lower() == "bearer" else UNAUTHORIZED
