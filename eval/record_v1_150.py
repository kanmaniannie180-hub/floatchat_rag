"""Record v1's retrieval and exact prompt for the 150 questions (and the 24 fresh
router questions). No LLM call: llm_client.generate is replaced by a recorder, so
v1's own code builds the prompt and nothing is sent.

    python -m eval.record_v1_150

Stage 2 sends these prompts to get v1's answers. This runs the current rag/gemini_rag.py
(same prompt as v1-baseline), never the v1-baseline checkout, which holds an exposed key.
Chroma is copied to a temporary folder, so tracked files are not modified. v1's
retrieval differs between runs (KI-09): this is one sample.
"""
import contextlib
import io
import json
import os
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "eval" / "results" / "v1_150.jsonl"


def jsonl(path):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf8").splitlines() if l.strip()]


def main():
    from rag import llm_client

    prompts = []

    def recorder(prompt):
        prompts.append(prompt)
        return "not generated"

    llm_client.generate = recorder
    work = Path(tempfile.mkdtemp(prefix="floatchat_v1_"))
    shutil.copytree(ROOT / "rag" / "chroma_db", work / "rag" / "chroma_db")
    os.chdir(work)                      # v1 opens "rag/chroma_db" relative to here
    with contextlib.redirect_stdout(io.StringIO()):
        from rag import gemini_rag

    records = []
    for q in jsonl(ROOT / "eval" / "questions_v2.jsonl") + jsonl(ROOT / "eval" / "router_fresh.jsonl"):
        before = len(prompts)
        with contextlib.redirect_stdout(io.StringIO()):
            result = gemini_rag.ask_floatchat(q["question"])
        records.append({"id": q["id"], "retrieved_ids": result["sources"],
                        "prompt": prompts[-1] if len(prompts) > before else None})
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records),
                   encoding="utf8", newline="\n")
    print("recorded", len(records), "questions;", sum(r["prompt"] is None for r in records),
          "with nothing retrieved")


if __name__ == "__main__":
    main()
