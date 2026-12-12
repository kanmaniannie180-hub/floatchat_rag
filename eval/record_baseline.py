"""
Record the app's current answers to eval/questions.jsonl.

  python eval/record_baseline.py --retrieval-only   # no Gemini calls, no key
  python eval/record_baseline.py                    # needs GEMINI_API_KEY

The Chroma database is copied to a temporary folder first, so the tracked
files in rag/chroma_db are not modified.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "eval"
sys.path.insert(0, str(ROOT))


def main():
    args = argparse.ArgumentParser()
    args.add_argument("--retrieval-only", action="store_true")
    args.add_argument("--delay", type=float, default=5.0, help="seconds between Gemini calls")
    args = args.parse_args()

    if not args.retrieval_only and not os.getenv("GEMINI_API_KEY"):
        sys.exit("GEMINI_API_KEY is not set. Set it, or use --retrieval-only.")

    questions = [
        json.loads(line)
        for line in (EVAL / "questions.jsonl").read_text(encoding="utf-8").splitlines()
    ]

    from core.data_loader import load_data
    from core.query_engine import parse_query

    profiles, _ = load_data()
    float_ids = profiles["float_id"].unique().tolist()
    selected_float = sorted(float_ids)[0]  # the sidebar's default

    workdir = Path(tempfile.mkdtemp(prefix="floatchat_eval_"))
    shutil.copytree(ROOT / "rag" / "chroma_db", workdir / "rag" / "chroma_db")
    os.chdir(workdir)  # rag.gemini_rag opens "rag/chroma_db" relative to here

    from rag import gemini_rag

    last = {}
    real_generate = gemini_rag.generate_answer

    def generate(prompt):
        if args.retrieval_only:
            last["model_version"] = None
            return type("NoResponse", (), {"text": None})()
        response = real_generate(prompt)
        last["model_version"] = response.model_version
        return response

    gemini_rag.generate_answer = generate

    commit = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True
    ).stdout.strip()
    run = {
        "recorded_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "commit": commit,
        "mode": "retrieval-only" if args.retrieval_only else "full",
        "model_requested": None if args.retrieval_only else gemini_rag.GEMINI_MODEL,
        "chromadb": version("chromadb"),
        "google_genai": version("google-genai"),
    }

    records = []
    for q in questions:
        parsed = parse_query(q["question"], float_ids, profiles, selected_float)
        record = {
            "id": q["id"],
            "category": q["category"],
            "question": q["question"],
            "run": run,
            "parser": {
                key: parsed[key]
                for key in ("intent", "float_id", "parameter", "cycle", "compare_cycles", "confidence")
            },
        }

        if q["category"] != "parser":
            last.clear()
            start = time.perf_counter()
            try:
                result = gemini_rag.ask_floatchat(q["question"])
                record["rag"] = {
                    "retrieved_ids": result["sources"],
                    "distances": result["distances"],
                    "answer": result["answer"],
                    "model_version": last.get("model_version"),
                }
            except Exception as error:
                record["rag"] = {"error": f"{type(error).__name__}: {error}"}
            record["rag"]["seconds"] = round(time.perf_counter() - start, 3)
            if not args.retrieval_only:
                time.sleep(args.delay)

        records.append(record)
        status = record.get("rag", {}).get("error", "ok")
        print(q["id"], status)

    name = "baseline_v1_retrieval.jsonl" if args.retrieval_only else "baseline_v1.jsonl"
    out = EVAL / "results" / name
    out.parent.mkdir(exist_ok=True)
    out.write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records),
        encoding="utf-8",
    )
    print("wrote", out)


if __name__ == "__main__":
    main()
