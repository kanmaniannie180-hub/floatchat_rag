"""
Record v1's current behaviour on eval/questions.jsonl: parser output, and the
retrieved IDs, latency and errors from calling retrieval directly. No answers
are generated, no API key is used and no Gemini call is made.

  python eval/record_baseline.py

The Chroma database is copied to a temporary folder first, so the tracked
files in rag/chroma_db are not modified.
"""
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

    start = time.perf_counter()
    gemini_rag.retrieve("warm up")  # load the embedding model before timing
    warmup = round(time.perf_counter() - start, 3)

    commit = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True
    ).stdout.strip()
    run = {
        "recorded_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "commit": commit,
        "chromadb": version("chromadb"),
        "warmup_seconds": warmup,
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
            start = time.perf_counter()
            try:
                results = gemini_rag.retrieve(q["question"])
                retrieved = results["ids"][0]
                record["retrieval"] = {
                    "retrieved_ids": retrieved,
                    "distances": results["distances"][0],
                    "error": None if retrieved else "no results (ask_floatchat raises IndexError)",
                }
            except Exception as error:
                record["retrieval"] = {"error": f"{type(error).__name__}: {error}"}
            record["retrieval"]["seconds"] = round(time.perf_counter() - start, 3)

        records.append(record)
        print(q["id"], record.get("retrieval", {}).get("error") or "ok")

    out = EVAL / "results" / "baseline_v1.jsonl"
    out.parent.mkdir(exist_ok=True)
    out.write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records),
        encoding="utf-8",
    )
    print("wrote", out)


if __name__ == "__main__":
    main()
