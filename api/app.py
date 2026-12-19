"""FastAPI backend.

    python -m uvicorn api.app:app --port 8100 --no-proxy-headers     # MOCK language model

  POST /answer    {"question": "..."} -> the answer, its evidence and the data result
  GET  /health    "ok" or "unavailable" (database), and the LLM status: "mock", "live" or
                  "not configured"; open, with no version details
  GET  /version   corpus hash, model name, commit

The language model is a MOCK unless FLOATCHAT_LLM=live is set in the process
environment (a line in .env does not switch it on). Live also needs GEMINI_API_KEY
(environment or .env); every live request is billed.

POST /answer and GET /version need "Authorization: Bearer <FLOATCHAT_API_TOKEN>"
(api/auth.py). Without a configured token they answer 503. After too many failed checks a
client gets 429 auth_rate_limited, right token or not, until the failures age out. Clients
are told apart by address, so run uvicorn with --no-proxy-headers. This is one shared token
over plain HTTP: do not expose the API beyond the local machine.

/docs and /openapi.json are off unless FLOATCHAT_DOCS=on (they are then open to anyone).

Errors are {"error": {"code": ..., "message": ...}}.

Log: one JSON line per request (id, endpoint, status, latency, error code; for an
accepted question also its length, a hash and whether the cache answered). The id is
also in the X-Request-ID header. Question, answer and exception texts are not logged;
uvicorn's access log is switched off because it records query strings.

POST /answer is limited per client address and answered/partial results are cached in
memory; settings and defaults are in api/limits.py. The cache key covers the question,
corpus hash, LLM mode, commit and a fingerprint of the database (api/fingerprint.py), so
a cached answer is not returned after the data changes.
"""
import hashlib
import json
import logging
import os
import subprocess
import threading
import time
import uuid
from contextlib import asynccontextmanager, contextmanager
from functools import lru_cache
from pathlib import Path

import pg8000.dbapi
from fastapi import Depends, FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator
from starlette.exceptions import HTTPException

import tracing
from answering.generate import generate
from api.limits import AnswerCache, Config, RateLimiter, cache_key
from answering.mock_llm import MockLlm
from answering.pipeline import Pipeline
from api import auth
from api.fingerprint import fingerprint
from config import GEMINI_MODEL
from db.connection import connect, load_env

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data" / "text_corpus" / "manifest.json"
MODE_VARIABLE = "FLOATCHAT_LLM"
DOCS_VARIABLE = "FLOATCHAT_DOCS"
MAX_QUESTION = 1000
NO_DATABASE = "The database is not available. Start it with: docker compose up -d --wait"
ENDPOINTS = ("/answer", "/health", "/version")     # other paths are not written to the log
log = logging.getLogger("floatchat.api")


class ApiError(Exception):
    def __init__(self, status, code, message):
        super().__init__(code)
        self.status, self.code, self.message = status, code, message


def error_body(code, message):
    return {"error": {"code": code, "message": message}}


def require_token(request: Request):
    """Second lock on the protected routes: they run only if the middleware let the token in,
    however the path was written."""
    if not getattr(request.state, "authenticated", False):
        raise ApiError(*auth.UNAUTHORIZED)


class Question(BaseModel):
    question: str = Field(max_length=MAX_QUESTION)

    @field_validator("question")
    @classmethod
    def not_blank(cls, value):
        if not value.strip():
            raise ValueError("blank")
        return value.strip()


# ------------------------------------------------------------------ database and models
def open_database():
    try:
        return connect()
    except Exception as error:          # unset URL, refused, wrong password
        log.warning("database connection failed: %s", type(error).__name__)
        raise ApiError(503, "database_unavailable", NO_DATABASE) from None


def check_database():
    conn = open_database()
    try:
        conn.cursor().execute("SELECT 1 FROM profiles LIMIT 1")
    except Exception as error:
        log.warning("database check failed: %s", type(error).__name__)
        raise ApiError(503, "database_unavailable", "The database is up but cannot be queried.") from None
    finally:
        conn.close()


def database_fingerprint():
    conn = open_database()
    try:
        return fingerprint(conn)
    except Exception as error:
        log.warning("database fingerprint failed: %s", type(error).__name__)
        raise ApiError(503, "database_unavailable", "The database is up but cannot be queried.") from None
    finally:
        conn.close()


@lru_cache(maxsize=1)
def retrieval(corpus):
    """The index and the ONNX models, loaded on the first question and again if the
    corpus hash changes."""
    from answering.retrieval import load
    return load()


@contextmanager
def open_pipeline():
    """A pipeline with its own database connection, closed afterwards."""
    from planner import answer
    from planner.context import PlannerContext
    conn = open_database()
    try:
        ctx = PlannerContext.from_db(conn)
        try:
            loaded = retrieval(corpus_hash())
        except Exception as error:
            log.error("retrieval index failed to load: %s", type(error).__name__)
            raise ApiError(503, "index_unavailable",
                           "The search index or its models are not available. See eval/README.md.") from None
        yield Pipeline(lambda text: answer(conn, text, ctx, None), *loaded)
    finally:
        conn.close()


def record_trace(trace, bundle, answer, mode):
    """What the root run of a traced question records. A no-op when tracing is off."""
    trace.record(outputs={"answer": answer.message if answer else None},
                 route=bundle.route, status=answer.status if answer else "command", llm=mode,
                 chunk_ids=[c.chunk_id for c in bundle.chunks], declines=bundle.declines)


# ------------------------------------------------------------------ responses
def to_response(bundle, answer, llm):
    result = bundle.outcome.result if bundle.outcome else None
    command = bundle.outcome.plan.command if bundle.outcome else None
    return {
        "llm": llm,
        "route": bundle.route,
        "status": answer.status if answer else "command",
        "answer": answer.message if answer else "This is an app command, not a question.",
        "sentences": [{"text": t, "citations": c} for t, c in answer.sentences] if answer else [],
        "problems": answer.problems if answer else [],
        "parts": {name: {"status": a.status, "answer": a.message} for name, a in answer.parts.items()}
                 if answer else {},
        "evidence": [{"id": c.chunk_id, "kind": c.kind, "part": c.part, "score": c.score, "text": c.text}
                     for c in bundle.chunks],
        "data": None if result is None else {"status": result.status, "value": result.value,
                                             "unit": result.unit, "n_profiles": result.n_profiles,
                                             "message": result.message},
        "command": command.model_dump(mode="json", exclude_none=True) if command else None,
        "declines": bundle.declines,
    }


def commit():
    built = os.environ.get("FLOATCHAT_COMMIT", "").strip()     # set in the Docker image, which has no .git
    if built:
        return built
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                              check=True, timeout=10).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None


def corpus_hash():
    try:
        return json.loads(MANIFEST.read_text(encoding="utf8"))["corpus_hash"]
    except (OSError, ValueError, KeyError):
        return None


# ------------------------------------------------------------------ app
def start_logging():
    """Send the request lines to stderr, and stop uvicorn's access log."""
    if not log.handlers:
        log.addHandler(logging.StreamHandler())
    log.setLevel(logging.INFO)
    logging.getLogger("uvicorn.access").disabled = True


@asynccontextmanager
async def lifespan(app):
    start_logging()
    yield


def create_app(llm_mode=None, pipeline_factory=open_pipeline, database_check=check_database,
               config=None, clock=time.monotonic, data_fingerprint=database_fingerprint, token=None,
               docs=None):
    """llm_mode: "mock" or "live"; by default FLOATCHAT_LLM, else "mock".
    clock drives the rate limit and cache expiry."""
    mode = (llm_mode or os.environ.get(MODE_VARIABLE) or "mock").strip().lower()
    if mode not in ("mock", "live"):
        raise ValueError(f"{MODE_VARIABLE} must be 'mock' or 'live'")
    lock = threading.Lock()         # the tokenizers and models are shared between requests
    started_at = commit()           # the code that is running, not a later checkout
    config = config or Config.from_env()
    token = auth.token_from_env() if token is None else token
    limiter = RateLimiter(config.rate_limit, config.rate_window, clock)
    failures = RateLimiter(config.auth_fail_limit, config.auth_fail_window, clock)
    docs = os.environ.get(DOCS_VARIABLE, "").strip().lower() == "on" if docs is None else docs
    cache = AnswerCache(config.cache_ttl, config.cache_size, clock)

    def client():
        """The LLM client, or None when live was asked for and there is no key."""
        if mode == "mock":
            return MockLlm()
        from rag import llm_client
        load_env()
        return llm_client if llm_client.is_configured() else None

    def llm_status():
        return "not configured" if client() is None else mode

    app = FastAPI(title="FloatChat API", lifespan=lifespan, redoc_url=None,
                  docs_url="/docs" if docs else None, openapi_url="/openapi.json" if docs else None)

    @app.middleware("http")
    async def log_and_limit(request: Request, call_next):
        started = time.perf_counter()
        request_id = uuid.uuid4().hex
        path = request.scope["path"].removeprefix(request.scope.get("root_path", ""))
        client_address = request.client.host if request.client else "unknown"
        refused = wait = locked = None
        if (request.method, path) in auth.PROTECTED:
            # a locked-out client is refused before its token is looked at
            locked = failures.blocked(client_address) if token else None
            if locked is not None:
                request.state.auth_failures = failures.count(client_address)
            else:
                refused = auth.refusal(token, request.headers.get("authorization"))
                if refused == auth.UNAUTHORIZED:
                    request.state.auth_failures = failures.add(client_address)
            request.state.authenticated = refused is None and locked is None
        # only requests that passed authentication count toward the request limit
        if refused is None and locked is None and request.method == "POST" and path == "/answer":
            wait = limiter.retry_after(client_address)
        if locked is not None:
            request.state.error = "auth_rate_limited"
            response = JSONResponse(
                error_body("auth_rate_limited", f"Too many failed attempts. Try again in {locked} s."),
                status_code=429, headers={"Retry-After": str(locked)})
        elif refused is not None:
            status, code, message = refused
            request.state.error = code
            response = JSONResponse(error_body(code, message), status_code=status,
                                    headers={"WWW-Authenticate": "Bearer"} if status == 401 else None)
        elif wait is not None:
            request.state.error = "rate_limited"
            response = JSONResponse(error_body("rate_limited", f"Too many requests. Try again in {wait} s."),
                                    status_code=429, headers={"Retry-After": str(wait)})
        else:
            try:
                response = await call_next(request)
            except Exception as error:          # nothing may reach the server's traceback log
                log.error("request %s failed: %s", request_id, type(error).__name__)
                request.state.error = "internal_error"
                response = JSONResponse(error_body("internal_error", "The request failed."), status_code=500)
        response.headers["X-Request-ID"] = request_id
        line = {"request_id": request_id, "endpoint": path if path in ENDPOINTS else "other",
                "status": response.status_code,
                "latency_ms": round(1000 * (time.perf_counter() - started), 1),
                "error": getattr(request.state, "error", None)}
        if hasattr(request.state, "auth_failures"):
            line["auth_failures"] = request.state.auth_failures
        line.update(getattr(request.state, "question", {}))
        log.info(json.dumps(line))
        return response

    @app.exception_handler(ApiError)
    def api_error(request: Request, error: ApiError):
        request.state.error = error.code
        return JSONResponse(error_body(error.code, error.message), status_code=error.status)

    @app.exception_handler(RequestValidationError)
    def invalid(request: Request, error: RequestValidationError):
        # the default body repeats the input back; this one does not
        request.state.error = "invalid_request"
        return JSONResponse(error_body(
            "invalid_request", f'Send JSON {{"question": "..."}} with 1 to {MAX_QUESTION} characters.'),
            status_code=422)

    @app.exception_handler(HTTPException)
    def http_error(request: Request, error: HTTPException):
        code = {404: "not_found", 405: "method_not_allowed"}.get(error.status_code, "http_error")
        request.state.error = code
        return JSONResponse(error_body(code, str(error.detail)), status_code=error.status_code)

    @app.post("/answer", dependencies=[Depends(require_token)])
    def post_answer(body: Question, request: Request):
        digest = hashlib.sha256(body.question.encode("utf8", "replace")).hexdigest()
        request.state.question = {"question_length": len(body.question), "question_hash": digest[:16],
                                  "cached": False}
        llm = client()
        if llm is None:
            raise ApiError(503, "llm_not_configured",
                           "Live answers were asked for but GEMINI_API_KEY is not set.")
        try:
            corpus = corpus_hash()
            key = (cache_key(body.question, corpus, mode, started_at, data_fingerprint())
                   if corpus and config.cache_ttl else None)
            stored = cache.get(key) if key else None
            if stored is not None:
                request.state.question["cached"] = True
                return dict(stored, cached=True)
            with lock, pipeline_factory() as pipeline, tracing.trace_question(body.question) as trace:
                bundle = pipeline.gather(body.question)
                answer = None if bundle.route == "command" else generate(bundle, llm)
                record_trace(trace, bundle, answer, mode)
                response = jsonable_encoder(to_response(bundle, answer, mode))
            if key:
                cache.put(key, response)
            return dict(response, cached=False)
        except ApiError:
            raise
        except pg8000.dbapi.Error as error:
            log.warning("database error: %s", type(error).__name__)
            raise ApiError(503, "database_unavailable", NO_DATABASE) from None
        except Exception as error:          # never a traceback, in the reply or the log
            log.error("request failed: %s", type(error).__name__)
            raise ApiError(500, "internal_error", "The request failed.") from None

    @app.get("/health")
    def health(request: Request):
        body = {"status": "ok", "llm": llm_status()}          # open to anyone: nothing more
        try:
            database_check()
        except ApiError as error:
            request.state.error = error.code
            return JSONResponse(dict(body, status="unavailable"), status_code=error.status)
        return body

    @app.get("/version", dependencies=[Depends(require_token)])
    def version():
        return {"corpus_hash": corpus_hash(), "model": GEMINI_MODEL, "commit": started_at, "llm": llm_status()}

    return app


app = create_app()
