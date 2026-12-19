"""Optional LangSmith tracing of the answer pipeline. Off by default.

It turns on only when BOTH are set in the environment:
    FLOATCHAT_TRACING=langsmith
    LANGSMITH_API_KEY=<your key>
LANGSMITH_PROJECT names the project (default "floatchat"). Otherwise every call here is
a no-op: langsmith is not even imported, so nothing is sent anywhere.

    with tracing.trace_question(question) as root:      # one run per question
        with tracing.span("routing") as s:              # a child of whatever span is open
            ...
            s.record(route="data")                      # metadata; outputs={...} for outputs

What is sent: the question, the answer text, chunk IDs, scores, plan and check results
and timings. What is never sent: any value of an environment variable whose name says it
is a key, token, secret or password, nor the password in a database URL. Those are
replaced by "[redacted]" before a payload leaves this module, and again by the client.

Tracing never breaks answering: if LangSmith fails or cannot be reached, a warning is
logged (the exception's type only) and the rest of that question is not traced.
"""
import contextvars
import logging
import os
import re
import time
from contextlib import contextmanager
from urllib.parse import unquote, urlparse

log = logging.getLogger("floatchat.tracing")

SWITCH, ON = "FLOATCHAT_TRACING", "langsmith"
API_KEY = "LANGSMITH_API_KEY"
PROJECT, DEFAULT_PROJECT = "LANGSMITH_PROJECT", "floatchat"
ROOT_NAME = "floatchat.answer"
REDACTED = "[redacted]"

SECRET_NAME = re.compile(r"KEY|TOKEN|SECRET|PASSW|CREDENTIAL", re.IGNORECASE)
URL_NAME = re.compile(r"URL|DSN|URI", re.IGNORECASE)
# values too common to redact without mangling ordinary text
HARMLESS = {"true", "false", "none", "null", "mock", "live", "yes", "no"}
MIN_SECRET = 4


# ------------------------------------------------------------------ secrets
def _secrets():
    """The secret values in the environment right now, longest first."""
    found = set()
    for name, value in os.environ.items():
        if not value:
            continue
        if SECRET_NAME.search(name):
            found.add(value)
        if URL_NAME.search(name) and "://" in value:
            try:
                password = urlparse(value).password
            except ValueError:
                password = None
            if password:
                found.update({password, unquote(password)})
    return sorted((v for v in found if len(v) >= MIN_SECRET and v.lower() not in HARMLESS),
                  key=len, reverse=True)


def scrub(value, secrets=None):
    """A copy of `value` with every secret replaced. Dicts, lists, tuples and strings are
    walked; a dict entry whose key names a secret is replaced whole."""
    secrets = _secrets() if secrets is None else secrets
    if isinstance(value, str):
        for secret in secrets:
            value = value.replace(secret, REDACTED)
        return value
    if isinstance(value, dict):
        return {k: REDACTED if isinstance(k, str) and SECRET_NAME.search(k) else scrub(v, secrets)
                for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [scrub(v, secrets) for v in value]
    if value is None or isinstance(value, (bool, int, float)):
        return value
    return scrub(str(value), secrets)


# ------------------------------------------------------------------ the client
def enabled():
    return os.environ.get(SWITCH, "").strip().lower() == ON and bool(os.environ.get(API_KEY))


def project():
    return os.environ.get(PROJECT) or DEFAULT_PROJECT


def _on_send_error(error):
    log.warning("LangSmith tracing failed: %s", type(error).__name__)


def _new_client():
    """The real LangSmith client. Imported and built only when tracing is on.

    The SDK's own log lines can echo request headers (a masked API key among them), so
    its logger is limited to errors; failures to send reach the log as one short warning
    through tracing_error_callback. There are no HTTP retries, so an unreachable
    LangSmith does not hold up a process that is exiting."""
    import langsmith
    from urllib3.util import Retry
    logging.getLogger("langsmith").setLevel(logging.ERROR)
    return langsmith.Client(api_key=os.environ[API_KEY], hide_inputs=scrub, hide_outputs=scrub,
                            hide_metadata=scrub, omit_traced_runtime_info=True,
                            tracing_error_callback=_on_send_error, timeout_ms=(3000, 10000),
                            retry_config=Retry(total=0))


_client = None


def client():
    """The shared client, or None when tracing is off or the client cannot be built."""
    global _client
    if not enabled():
        return None
    if _client is None:
        try:
            _client = _new_client()
        except Exception as error:
            log.warning("LangSmith tracing is off: the client failed to start (%s)", type(error).__name__)
            return None
    return _client


def reset():
    """Forget the shared client (tests, or after changing the environment)."""
    global _client
    _client = None


def flush():
    """Send what is queued; for short-lived processes such as the CLI."""
    if _client is not None and hasattr(_client, "flush"):
        try:
            _client.flush()
        except Exception as error:
            log.warning("LangSmith flush failed: %s", type(error).__name__)


# ------------------------------------------------------------------ spans
class _NullSpan:
    def record(self, outputs=None, **metadata):
        pass


NULL = _NullSpan()


class Span:
    def __init__(self):
        self.outputs, self.metadata = {}, {}

    def record(self, outputs=None, **metadata):
        if outputs:
            self.outputs.update(outputs)
        self.metadata.update(metadata)


class _Trace:
    """One question's trace. After the first failure nothing more is sent for it."""
    def __init__(self, client):
        self.client, self.failed = client, False

    def attempt(self, what, step):
        if self.failed:
            return None
        try:
            return step()
        except Exception as error:
            self.failed = True
            log.warning("LangSmith tracing failed (%s, %s); the answer is not affected",
                        what, type(error).__name__)
            return None


_current = contextvars.ContextVar("floatchat_trace", default=None)   # (trace, run)


@contextmanager
def _run(trace, make, name):
    def start():
        run = make()
        run.post()
        return run
    run = trace.attempt(f"start {name}", start)
    if run is None:
        yield NULL
        return
    span, began, error = Span(), time.perf_counter(), None
    token = _current.set((trace, run))
    try:
        yield span
    except BaseException as exc:
        error = type(exc).__name__
        raise
    finally:
        _current.reset(token)
        metadata = dict(span.metadata, elapsed_ms=round((time.perf_counter() - began) * 1000, 2))

        def finish():
            run.end(outputs=scrub(span.outputs), metadata=scrub(metadata), error=error)
            run.patch()
        trace.attempt(f"end {name}", finish)


@contextmanager
def trace_question(question, client_=None):
    """The root run for one question. Yields a span whose record() is a no-op when off."""
    ls = client_ if client_ is not None else client()
    if ls is None:
        yield NULL
        return
    trace = _Trace(ls)

    def make():
        from langsmith.run_trees import RunTree
        return RunTree(name=ROOT_NAME, run_type="chain", inputs=scrub({"question": question}),
                       project_name=project(), client=ls)
    with _run(trace, make, ROOT_NAME) as span:
        yield span


@contextmanager
def span(name, run_type="chain", inputs=None, **metadata):
    """A child of the open span. Outside a traced question it does nothing."""
    current = _current.get()
    if current is None or current[0].failed:
        yield NULL
        return
    trace, parent = current

    def make():
        return parent.create_child(name, run_type=run_type, inputs=scrub(inputs or {}),
                                   extra={"metadata": scrub(metadata)})
    with _run(trace, make, name) as child:
        yield child


def hits(found):
    """Chunk IDs and scores of retriever hits, as span metadata."""
    return {"chunk_ids": [h.chunk_id for h in found], "scores": [round(float(h.score), 4) for h in found]}
