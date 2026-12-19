"""The LangChain baseline (rag3/langchain_baseline.py) against our four retrievers.

    python -m eval.run_langchain_baseline          # run all, save, score (about 1 minute)
    python -m eval.run_langchain_baseline --rescore  # score the saved rankings again

Same held-out questions, same frozen labels (results/labels_snapshot.json) and the same
paired cluster bootstrap as stage 5 (eval/run_retrieval.py); nothing is tuned. Our four
retrievers are run again in the same session, so the latencies compare; their rankings are
checked against the saved stage 5 rankings. Offline: no LLM, no network.

Written to eval/results/:
  langchain_baseline_rankings.jsonl  held-out rankings of every retriever in this run
  langchain_baseline.json            config, corpus hash, versions, metrics, latency
  langchain_baseline_report.md       the same as tables
"""
import json
import sys
import time
from importlib.metadata import version

import numpy as np

from eval import run_retrieval as rr

RANKINGS = rr.RESULTS / "langchain_baseline_rankings.jsonl"
RESULTS = rr.RESULTS / "langchain_baseline.json"
REPORT = rr.RESULTS / "langchain_baseline_report.md"
SPLIT = "held-out"
LC = "langchain_ensemble"
PARTS = ["langchain_bm25", "langchain_dense"]          # its two components, for diagnosis
FIRST_STAGE = rr.NAMES[:3] + [LC] + PARTS
ALL = rr.NAMES + [LC] + PARTS
LIBRARIES = ("langchain-core", "langchain-community", "langchain-classic", "rank-bm25", "langsmith",
             "numpy", "onnxruntime", "tokenizers")


def items():
    """The held-out concept and mixed questions that have labels, in label order (as stage 5)."""
    qs, labels = rr.questions(), labels_as_run()
    return [qs[q] for q in labels if qs[q]["split"] == SPLIT]


def labels_as_run():
    return json.loads(rr.SNAPSHOT.read_text(encoding="utf8"))["labels"]


def run():
    from rag3.langchain_baseline import build
    from rag3.retrievers import build_all
    ours = build_all()
    lc = build(ours["dense"].embedder)
    retrievers = dict(ours, **{LC: lc, "langchain_bm25": lc.bm25, "langchain_dense": lc.dense})
    for r in retrievers.values():
        r.retrieve("warm up", 5)                       # not a benchmark question
    rows, latency = [], {n: [] for n in ALL}
    for q in items():
        for name in ALL:
            k = rr.RERANK_DEPTH if name == "hybrid_rerank" else rr.DEPTH
            start = time.perf_counter()
            hits = retrievers[name].retrieve(q["question"], k)
            latency[name].append(time.perf_counter() - start)
            rows.append({"id": q["id"], "retriever": name, "ids": [h.chunk_id for h in hits]})
    return rows, latency


def reproduced(rows):
    """Do our four retrievers give the saved stage 5 rankings on these questions?"""
    saved = {(r["id"], r["retriever"]): r["ids"] for r in rr.jsonl(rr.RANKINGS)
             if r["set"] == "manual" and r["split"] == SPLIT}
    return all(saved[r["id"], r["retriever"]] == r["ids"] for r in rows if r["retriever"] in rr.NAMES)


def config():
    from rag3 import langchain_baseline
    base = rr.config(labels_as_run())
    return {"corpus_hash": base["corpus_hash"], "n_chunks": base["n_chunks"],
            "labels_sha256": base["labels_sha256"], "questions_sha256": base["questions_sha256"],
            "labels": "results/labels_snapshot.json (as run; no corrections exist)",
            "split": SPLIT, "status": rr.PROVISIONAL, "bootstrap": base["bootstrap"],
            "ours": base["retrieval"], "models": base["models"], "machine": base["machine"],
            "langchain": {"components": ["langchain_community BM25Retriever (default tokenizer str.split, "
                                         "rank_bm25 BM25Okapi defaults)",
                                         "langchain_core InMemoryVectorStore (cosine) over "
                                         "all-MiniLM-L6-v2 ONNX, stored index vectors",
                                         "langchain_classic EnsembleRetriever (default weights 0.5/0.5, "
                                         "c=60, id_key None)"],
                          "depth_per_component": langchain_baseline.DEPTH, "tuned": False},
            "versions": dict({p: version(p) for p in LIBRARIES}, python=base["versions"]["python"])}


def score(rows):
    labels = labels_as_run()
    qs = items()
    ranked = {(r["id"], r["retriever"]): r["ids"] for r in rows}
    rel = [set(labels[q["id"]]) for q in qs]
    groups = [q["group"] for q in qs]
    lists = {n: [ranked[q["id"], n] for q in qs] for n in ALL}
    no_r30 = {c: v for c, v in rr.MAIN.items() if c != "R@30"}
    return {"ids": [q["id"] for q in qs],
            "best_possible_P@5": float(np.mean([min(len(r), 5) / 5 for r in rel])),
            "main": rr.score_block({n: lists[n] for n in FIRST_STAGE}, rel, groups,
                                   {n: rr.MAIN for n in FIRST_STAGE}),
            "rerank_5": rr.score_block({"hybrid_rerank": [r[:5] for r in lists["hybrid_rerank"]]}, rel,
                                       groups, {"hybrid_rerank": no_r30}),
            "like_for_like_5": rr.score_block({n: [r[:5] for r in lists[n]] for n in ALL}, rel, groups,
                                              {n: rr.at(5) for n in ALL})}


def latency_summary(latency):
    return {n: {"median_ms": round(float(np.median(v)) * 1000, 1),
                "p95_ms": round(float(np.percentile(v, 95)) * 1000, 1), "n": len(v)}
            for n, v in latency.items()}


def real(triple):
    return triple[1] > 0 or triple[2] < 0


def report(out):
    s, lat = out["scores"], out["latency"]
    m, r5 = s["main"]["metrics"], s["rerank_5"]["metrics"]["hybrid_rerank"]
    lines = ["# LangChain baseline vs our retrievers", "", f"**{rr.PROVISIONAL}**", "",
             f"Held-out set, {len(s['ids'])} concept and mixed questions, frozen labels as run. Means with "
             "95% paired cluster bootstrap intervals (10,000 resamples of question groups, seed as stage 5). "
             f"Best possible P@5: {s['best_possible_P@5']:.3f}. Our rankings reproduce the saved stage 5 "
             f"rankings: {'yes' if out['reproduced_stage5'] else 'NO'}.", ""]
    rows = [[n] + [rr.cell(m[n][c]) for c in rr.MAIN] + [str(lat[n]["median_ms"]), str(lat[n]["p95_ms"])]
            for n in FIRST_STAGE]
    rows.insert(3, ["hybrid_rerank, 5 results", rr.cell(r5["P@5"]), "– (returns ≤8)", rr.cell(r5["MRR"]),
                    rr.cell(r5["nDCG@10"]), str(lat["hybrid_rerank"]["median_ms"]),
                    str(lat["hybrid_rerank"]["p95_ms"])])
    lines += rr.table(["retriever"] + list(rr.MAIN) + ["median ms", "p95 ms"], rows)
    lines += ["`langchain_bm25` and `langchain_dense` are the ensemble's two components, shown for diagnosis.",
              "", "Paired differences with the LangChain ensemble (`*` = interval excludes 0):", ""]
    lines += rr.diff_table(s["main"]["differences"], only=LC)
    lines += ["Like for like, every retriever cut at 5 (the only fair view of the reranker):", ""]
    lines += rr.table(["retriever"] + list(rr.at(5)),
                      [[n] + [rr.cell(s["like_for_like_5"]["metrics"][n][c]) for c in rr.at(5)] for n in ALL])
    lines += rr.diff_table(s["like_for_like_5"]["differences"], only=LC)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf8", newline="\n")


def score_and_write(rows, latency_seconds=None, cfg=None):
    previous = json.loads(RESULTS.read_text(encoding="utf8")) if RESULTS.exists() else {}
    lat = latency_seconds if latency_seconds is not None else previous["latency_seconds"]
    out = {"note": "latency differs from run to run; everything else repeats exactly",
           "config": cfg or previous["config"], "reproduced_stage5": reproduced(rows),
           "scores": score(rows), "latency": latency_summary(lat),
           "latency_seconds": {n: [round(x, 6) for x in v] for n, v in lat.items()}}
    rr.dump(RESULTS, out)
    report(out)
    return out


def main(argv):
    if argv == ["--rescore"]:
        score_and_write(rr.jsonl(RANKINGS))
    else:
        rows, latency = run()
        RANKINGS.write_text("".join(json.dumps(r, separators=(",", ":")) + "\n" for r in rows),
                            encoding="utf8", newline="\n")
        score_and_write(rows, latency, config())
    print(rr.PROVISIONAL, "->", REPORT)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
