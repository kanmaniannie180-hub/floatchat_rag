"""LangSmith tracing, with a fake client in place of LangSmith: nothing is sent anywhere."""
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

import numpy as np

import tracing
from answering.generate import generate
from answering.mock_llm import MockLlm
from answering.pipeline import Pipeline
from answering.retrieval import build
from planner import answer as plan_and_run
from planner.interface import plan_question
from planner.llm import LlmPlanner
from tests.answering_fakes import TEXTS, ok_outcome
from tests.planner_fixtures import fake_context

CTX = fake_context()
ROOT = Path(__file__).resolve().parents[1]
MIXED = "What does QC flag 4 mean, and how many profiles does float 1900121 have?"
ON = {"FLOATCHAT_TRACING": "langsmith", "LANGSMITH_API_KEY": "lsv2_fake_langsmith_key_0001"}
SECRETS = {"LANGSMITH_API_KEY": "lsv2_fake_langsmith_key_0001",
           "GEMINI_API_KEY": "AIzaFakeGeminiKeyForTests0002",
           "FLOATCHAT_API_TOKEN": "fake-api-token-0003",
           "POSTGRES_PASSWORD": "pg-owner-pass-0004",
           "FLOATCHAT_RO_DATABASE_URL": "postgresql://floatchat_ro:ro-pass-0005@127.0.0.1:5433/floatchat"}
SECRET_VALUES = [v for k, v in SECRETS.items() if k != "FLOATCHAT_RO_DATABASE_URL"] + ["ro-pass-0005"]
TRACE_VARS = ("FLOATCHAT_TRACING", "LANGSMITH_API_KEY", "LANGSMITH_PROJECT")


class FakeClient:
    """Records what RunTree would send to LangSmith. `fail` names a method that raises."""
    def __init__(self, fail=None):
        self.calls, self.fail = [], fail

    def _call(self, method, kwargs):
        if method == self.fail:
            raise ConnectionError("LangSmith is unreachable")
        self.calls.append((method, kwargs))

    def create_run(self, **kwargs):
        self._call("create_run", kwargs)

    def update_run(self, **kwargs):
        self._call("update_run", kwargs)

    def runs(self):
        """{run id: (name, parent id, start kwargs, end kwargs)}"""
        out = {}
        for method, kw in self.calls:
            if method == "create_run":
                out[str(kw["id"])] = [kw["name"], str(kw.get("parent_run_id") or ""), kw, None]
            else:
                out[str(kw["run_id"])][3] = kw
        return out

    def by_name(self):
        return {name: (parent, start, end) for name, parent, start, end in self.runs().values()}

    def payload(self):
        return json.dumps([kw for _, kw in self.calls], default=str)


class FakeEmbedder:
    def encode(self, texts):
        return np.array([[1.0, 0.0, 0.0] for _ in texts])


class FakeCrossEncoder:
    def score(self, query, texts):
        return [float(len(t)) / 10 for t in texts]


def fake_retrievers():
    ids, texts = list(TEXTS), list(TEXTS.values())
    vectors = np.array([[1.0, 0.0, 0.0], [0.5, 0.5, 0.0], [0.0, 1.0, 0.0]])
    manual = build(ids, texts, vectors, FakeEmbedder(), FakeCrossEncoder())
    profiles = build(ids[2:], texts[2:], vectors[2:], FakeEmbedder(), FakeCrossEncoder())
    return manual, profiles


def ask(question=MIXED, llm=None):
    """The whole path with the real planner and retrieval stages; SQL and models faked."""
    manual, profiles = fake_retrievers()
    pipeline = Pipeline(lambda text: plan_and_run(None, text, CTX), manual, profiles, TEXTS)
    with mock.patch("planner.execute.execute", side_effect=lambda conn, plan: ok_outcome(text=plan.question)), \
            tracing.trace_question(question) as root:
        bundle = pipeline.gather(question)
        answer = generate(bundle, llm or MockLlm())
        root.record(outputs={"answer": answer.message}, route=bundle.route, status=answer.status)
    return bundle, answer


def summary(bundle, answer):
    return (bundle.route, [c.chunk_id for c in bundle.chunks], answer.status, answer.message, answer.problems)


class TracingCase(unittest.TestCase):
    def setUp(self):
        tracing.reset()
        saved = {k: os.environ.pop(k) for k in TRACE_VARS if k in os.environ}
        self.addCleanup(os.environ.update, saved)
        self.addCleanup(tracing.reset)
        for k in TRACE_VARS:
            self.addCleanup(os.environ.pop, k, None)

    def tracing_on(self, client, **extra):
        os.environ.update(ON, **extra)
        patcher = mock.patch("tracing._new_client", return_value=client)
        self.factory = patcher.start()
        self.addCleanup(patcher.stop)


class OffTest(TracingCase):
    def test_off_by_default_makes_no_calls(self):
        for env in ({}, {"FLOATCHAT_TRACING": "langsmith"}, {"LANGSMITH_API_KEY": "lsv2_x"},
                    {"FLOATCHAT_TRACING": "other", "LANGSMITH_API_KEY": "lsv2_x"}):
            with self.subTest(env=env), mock.patch.dict(os.environ, env), \
                    mock.patch("tracing._new_client") as factory:
                self.assertFalse(tracing.enabled())
                self.assertIsNone(tracing.client())
                bundle, answer = ask()
                self.assertEqual(answer.status, "answered")
                factory.assert_not_called()

    def test_off_never_imports_the_sdk(self):
        code = ("import sys, tracing\n"
                "with tracing.trace_question('q') as r, tracing.span('routing') as s:\n"
                "    s.record(route='data')\n"
                "tracing.flush()\n"
                "print('langsmith' in sys.modules)")
        env = {k: v for k, v in os.environ.items() if k not in TRACE_VARS}
        env["LANGSMITH_API_KEY"] = "lsv2_x"           # a key alone does not turn it on
        out = subprocess.run([sys.executable, "-I", "-c", f"import sys; sys.path.insert(0, {str(ROOT)!r})\n" + code],
                             capture_output=True, text=True, env=env, timeout=60)
        self.assertEqual((out.returncode, out.stdout.strip()), (0, "False"), out.stderr)

    def test_a_span_outside_a_traced_question_does_nothing(self):
        with tracing.span("routing") as s:
            s.record(route="data")
        self.assertIs(s, tracing.NULL)


class OnTest(TracingCase):
    def test_one_run_per_question_with_the_expected_spans(self):
        client = FakeClient()
        self.tracing_on(client)
        bundle, answer = ask()
        self.assertEqual((bundle.route, answer.status), ("mixed", "answered"))
        runs = client.runs()
        names = {run_id: name for run_id, (name, *_rest) in runs.items()}
        parents = sorted((name, names.get(parent, "")) for name, parent, _, _ in runs.values())
        self.assertEqual(parents, sorted([
            ("floatchat.answer", ""),
            ("routing", "floatchat.answer"),
            ("planning", "floatchat.answer"), ("rule_planner", "planning"),
            ("sql_execution", "floatchat.answer"),
            ("retrieval", "floatchat.answer"), ("fusion", "retrieval"),
            ("bm25", "fusion"), ("dense", "fusion"), ("rerank", "retrieval"),
            ("answer_generation", "floatchat.answer"),
            ("llm_call", "answer_generation"), ("grounding_checks", "answer_generation"),
            ("llm_call", "answer_generation"), ("grounding_checks", "answer_generation")]))
        roots = [r for r in runs.values() if r[0] == "floatchat.answer"]
        self.assertEqual(len(roots), 1)
        self.assertEqual({r[2]["trace_id"] for r in runs.values()}, {roots[0][2]["id"]})
        self.assertTrue(all(end is not None for *_x, end in runs.values()), "every run is ended")
        self.factory.assert_called_once()

    def test_metadata(self):
        client = FakeClient()
        self.tracing_on(client)
        bundle, answer = ask()
        spans = client.by_name()

        def meta(name):
            return spans[name][2]["extra"]["metadata"]
        self.assertEqual(spans["floatchat.answer"][1]["session_name"], "floatchat")
        self.assertEqual(spans["floatchat.answer"][1]["inputs"], {"question": MIXED})
        self.assertEqual(meta("floatchat.answer")["route"], "mixed")
        self.assertEqual(meta("floatchat.answer")["status"], "answered")
        self.assertEqual(meta("routing")["route"], "mixed")
        retrieval = meta("retrieval")
        self.assertEqual(retrieval["chunk_ids"], [c.chunk_id for c in bundle.chunks])
        self.assertEqual(len(retrieval["scores"]), len(retrieval["chunk_ids"]))
        self.assertEqual(retrieval["part"], "concept")
        for stage in ("bm25", "dense", "fusion"):
            self.assertIn("chunk_ids", meta(stage), stage)
        self.assertEqual(meta("rerank")["candidates"], len(meta("rerank")["scores"]))
        self.assertEqual(meta("rule_planner")["plan_route"], "data")
        self.assertEqual((meta("sql_execution")["status"], meta("sql_execution")["operation"]), ("ok", "count"))
        self.assertTrue(meta("grounding_checks")["passed"])
        self.assertEqual(meta("grounding_checks")["problems"], [])
        self.assertEqual(meta("answer_generation")["status"], "answered")
        self.assertEqual(spans["floatchat.answer"][2]["outputs"], {"answer": answer.message})
        for name, (_, _, end) in spans.items():
            self.assertGreaterEqual(end["extra"]["metadata"]["elapsed_ms"], 0, name)
            self.assertIsNotNone(end["end_time"], name)

    def test_project_name_from_the_environment(self):
        client = FakeClient()
        self.tracing_on(client, LANGSMITH_PROJECT="argo-tests")
        ask()
        self.assertEqual({kw["session_name"] for m, kw in client.calls if m == "create_run"}, {"argo-tests"})

    def test_llm_planner_and_guard_spans(self):
        class Reply:
            def is_configured(self):
                return True

            def generate(self, prompt):
                return json.dumps({"data": {"operation": "count", "count_of": "floats"}})
        client = FakeClient()
        planner = LlmPlanner(Reply())
        with tracing.trace_question("Tally up the floats for me", client):
            plan_question("Tally up the floats for me", CTX, planner)
        spans = client.by_name()
        self.assertEqual(spans["guard"][0], spans["llm_planner"][1]["id"].__str__())
        guard = spans["guard"][2]["extra"]["metadata"]
        self.assertEqual(guard["passed"], planner.status == "used")
        self.assertEqual(spans["llm_planner"][2]["extra"]["metadata"]["status"], planner.status)

    def test_tracing_does_not_change_the_answer(self):
        untraced = summary(*ask())
        self.tracing_on(FakeClient())
        self.assertEqual(summary(*ask()), untraced)


class SecretTest(TracingCase):
    def test_no_secret_in_any_payload(self):
        class Leaky:                       # a model that repeats every secret back
            def is_configured(self):
                return True

            def generate(self, prompt):
                cite = prompt.split("<evidence>\n", 1)[1][1:].split("]", 1)[0]
                return json.dumps({"insufficient": False, "sentences": [
                    {"text": "Keys: " + " ".join(SECRET_VALUES), "cites": [cite]}]})
        client = FakeClient()
        self.tracing_on(client, **SECRETS)
        question = f"What does QC flag 4 mean with key {SECRETS['GEMINI_API_KEY']} and ro-pass-0005?"
        ask(question, Leaky())
        payload = client.payload()
        self.assertTrue(client.calls)
        for secret in SECRET_VALUES:
            self.assertNotIn(secret, payload)
        self.assertIn(tracing.REDACTED, payload)      # the secrets were there, and were replaced

    def test_scrub(self):
        with mock.patch.dict(os.environ, SECRETS):
            cleaned = tracing.scrub({"q": f"x {SECRETS['GEMINI_API_KEY']} y", "api_key": "anything",
                                     "nested": [("ro-pass-0005",), 1, None, True]})
        self.assertEqual(cleaned, {"q": "x [redacted] y", "api_key": "[redacted]",
                                   "nested": [["[redacted]"], 1, None, True]})

    def test_the_real_client_is_told_to_hide_secrets(self):
        import langsmith
        with mock.patch.dict(os.environ, dict(ON, **SECRETS)), mock.patch.object(langsmith, "Client") as made:
            tracing._new_client()
        kwargs = made.call_args.kwargs
        self.assertEqual(kwargs["api_key"], SECRETS["LANGSMITH_API_KEY"])
        for hook in ("hide_inputs", "hide_outputs", "hide_metadata"):
            self.assertIs(kwargs[hook], tracing.scrub)
        self.assertTrue(kwargs["omit_traced_runtime_info"])


class FailureTest(TracingCase):
    def test_langsmith_failures_do_not_break_answering(self):
        expected = summary(*ask())
        for fail in ("create_run", "update_run"):
            with self.subTest(fail=fail):
                tracing.reset()
                self.tracing_on(FakeClient(fail=fail))
                with self.assertLogs("floatchat.tracing", "WARNING") as logs:
                    got = summary(*ask())
                self.assertEqual(got, expected)
                self.assertEqual(len(logs.output), 1, "one warning, then the question is not traced")
                self.assertIn("ConnectionError", logs.output[0])
                self.assertNotIn(ON["LANGSMITH_API_KEY"], "".join(logs.output))

    def test_a_client_that_cannot_start(self):
        os.environ.update(ON)
        with mock.patch("tracing._new_client", side_effect=RuntimeError("bad")), \
                self.assertLogs("floatchat.tracing", "WARNING"):
            self.assertIsNone(tracing.client())
            self.assertEqual(ask()[1].status, "answered")

    def test_errors_in_the_pipeline_still_raise_and_are_recorded(self):
        client = FakeClient()
        with self.assertRaises(ZeroDivisionError):
            with tracing.trace_question("q", client), tracing.span("routing"):
                1 / 0
        ends = [kw for m, kw in client.calls if m == "update_run"]
        self.assertEqual([e["error"] for e in ends], ["ZeroDivisionError", "ZeroDivisionError"])


if __name__ == "__main__":
    unittest.main()
