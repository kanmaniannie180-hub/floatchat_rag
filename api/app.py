"""FastAPI backend.

    python -m uvicorn api.app:app          # 127.0.0.1:8000, MOCK language model

  POST /answer    {"question": "..."} -> the answer, its evidence and the data result
  GET  /health    the database, and the LLM status: "mock", "live" or "not configured"
  GET  /version   corpus hash, model name, commit

The language model is a MOCK unless FLOATCHAT_LLM=live is set in the process
environment (a line in .env does not switch it on). Live also needs GEMINI_API_KEY
(environment or .env); every live request is billed. There is no authentication: do not
expose this beyond the local machine.

Errors are {"error": {"code": ..., "message": ...}}. Questions and exception texts are
not logged by this module.
"""
import json
import logging
import os
import subprocess
import threading
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path

import pg8000.dbapi
from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator
from starlette.exceptions import HTTPException

from answering.generate import generate
from answering.mock_llm import MockLlm
from answering.pipeline import Pipeline
from config import GEMINI_MODEL
from db.connection import connect, load_env

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data" / "text_corpus" / "manifest.json"
MODE_VARIABLE = "FLOATCHAT_LLM"
MAX_QUESTION = 1000
NO_DATABASE = "The database is not available. Start it with: docker compose up -d --wait"
log = logging.getLogger("floatchat.api")


class ApiError(Exception):
    def __init__(self, status, code, message):
        super().__init__(code)
        self.status, self.code, self.message = status, code, message


def error_body(code, message):
    return {"error": {"code": code, "message": message}}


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


@lru_cache(maxsize=1)
def retrieval():
    """The index and the ONNX models, loaded on the first question."""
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
            loaded = retrieval()
        except Exception as error:
            log.error("retrieval index failed to load: %s", type(error).__name__)
            raise ApiError(503, "index_unavailable",
                           "The search index or its models are not available. See eval/README.md.") from None
        yield Pipeline(lambda text: answer(conn, text, ctx, None), *loaded)
    finally:
        conn.close()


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
def create_app(llm_mode=None, pipeline_factory=open_pipeline, database_check=check_database):
    """llm_mode: "mock" or "live"; by default FLOATCHAT_LLM, else "mock"."""
    mode = (llm_mode or os.environ.get(MODE_VARIABLE) or "mock").strip().lower()
    if mode not in ("mock", "live"):
        raise ValueError(f"{MODE_VARIABLE} must be 'mock' or 'live'")
    lock = threading.Lock()         # the tokenizers and models are shared between requests
    started_at = commit()           # the code that is running, not a later checkout

    def client():
        """The LLM client, or None when live was asked for and there is no key."""
        if mode == "mock":
            return MockLlm()
        from rag import llm_client
        load_env()
        return llm_client if llm_client.is_configured() else None

    def llm_status():
        return "not configured" if client() is None else mode

    app = FastAPI(title="FloatChat API")

    @app.exception_handler(ApiError)
    def api_error(request: Request, error: ApiError):
        return JSONResponse(error_body(error.code, error.message), status_code=error.status)

    @app.exception_handler(RequestValidationError)
    def invalid(request: Request, error: RequestValidationError):
        # the default body repeats the input back; this one does not
        return JSONResponse(error_body(
            "invalid_request", f'Send JSON {{"question": "..."}} with 1 to {MAX_QUESTION} characters.'),
            status_code=422)

    @app.exception_handler(HTTPException)
    def http_error(request: Request, error: HTTPException):
        code = {404: "not_found", 405: "method_not_allowed"}.get(error.status_code, "http_error")
        return JSONResponse(error_body(code, str(error.detail)), status_code=error.status_code)

    @app.post("/answer")
    def post_answer(body: Question):
        llm = client()
        if llm is None:
            raise ApiError(503, "llm_not_configured",
                           "Live answers were asked for but GEMINI_API_KEY is not set.")
        try:
            with lock, pipeline_factory() as pipeline:
                bundle = pipeline.gather(body.question)
                answer = None if bundle.route == "command" else generate(bundle, llm)
                return jsonable_encoder(to_response(bundle, answer, mode))
        except ApiError:
            raise
        except pg8000.dbapi.Error as error:
            log.warning("database error: %s", type(error).__name__)
            raise ApiError(503, "database_unavailable", NO_DATABASE) from None
        except Exception as error:          # never a traceback, in the reply or the log
            log.error("request failed: %s", type(error).__name__)
            raise ApiError(500, "internal_error", "The request failed.") from None

    @app.get("/health")
    def health():
        body = {"status": "ok", "database": "ok", "llm": llm_status()}
        try:
            database_check()
        except ApiError as error:
            body.update(status="unavailable", database="unavailable", **error_body(error.code, error.message))
            return JSONResponse(body, status_code=error.status)
        return body

    @app.get("/version")
    def version():
        return {"corpus_hash": corpus_hash(), "model": GEMINI_MODEL, "commit": started_at, "llm": llm_status()}

    return app


app = create_app()
