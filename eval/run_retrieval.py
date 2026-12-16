"""Evaluate the four retrievers.

    python -m eval.run_retrieval              # run the retrievers, save rankings, score
    python -m eval.run_retrieval --rescore    # score the saved rankings again (no retriever)
    python -m eval.run_retrieval --check      # run again and compare with the saved rankings

Offline: needs the built corpus, index and ONNX models. Nothing here is tuned.

Written to eval/results/:
  labels_snapshot.json    the labels as they were before the first run (never rewritten)
  retrieval_rankings.jsonl  per question and retriever, the returned ids and scores
  retrieval_config.json   settings, corpus hash, model hashes, library versions
  retrieval_latency.json  timings (the only output that differs between runs)
  retrieval_metrics.json  metrics, confidence intervals and paired differences
  retrieval_report.md     the same as tables

Labels are never edited after a run. A later correction is one line in
eval/label_corrections.jsonl:
  {"date": "YYYY-MM-DD", "id": "c01", "add": [], "remove": [], "reason": "..."}
and the report then shows every metric before and after.
"""
import hashlib
import json
import platform
import sys
import time
from importlib.metadata import version
from pathlib import Path

import numpy as np

from eval import labels_draft, metrics

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
SNAPSHOT = RESULTS / "labels_snapshot.json"
RANKINGS = RESULTS / "retrieval_rankings.jsonl"
CONFIG = RESULTS / "retrieval_config.json"
LATENCY = RESULTS / "retrieval_latency.json"
METRICS = RESULTS / "retrieval_metrics.json"
REPORT = RESULTS / "retrieval_report.md"
CORRECTIONS = HERE / "label_corrections.jsonl"
BASELINE = RESULTS / "baseline_v1.jsonl"

PROVISIONAL = "provisional: labels are AI-checked, human-reviewed on 10 questions"
NAMES = ["dense", "bm25", "hybrid", "hybrid_rerank"]
DEPTH = 30          # results requested from the three first-stage retrievers
RERANK_DEPTH = 8    # the reranker returns at most 8; its top 5 is the headline
BOOTSTRAP_REPS, SEED = 10000, 20261216
SPLITS = ("development", "held-out")

# column -> (metric function, cut-off)
MAIN = {"P@5": (metrics.precision_at, 5), "R@30": (metrics.recall_at, 30),
        "MRR": (metrics.mrr, 30), "nDCG@10": (metrics.ndcg_at, 10)}


def at(k):
    """The same four measures, all cut at k: the only fair view of the reranker."""
    return {f"P@{k}": (metrics.precision_at, k), f"R@{k}": (metrics.recall_at, k),
            f"MRR@{k}": (metrics.mrr, k), f"nDCG@{k}": (metrics.ndcg_at, k)}


def jsonl(path):
    return [json.loads(l) for l in path.read_text(encoding="utf8").splitlines() if l.strip()]


def dump(path, obj):
    path.write_text(json.dumps(obj, indent=1, ensure_ascii=False, sort_keys=True) + "\n",
                    encoding="utf8", newline="\n")


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()


def questions():
    held = {l.split("\t")[0] for l in (HERE / "heldout_ids.txt").read_text(encoding="utf8").splitlines()
            if l and not l.startswith("#")}
    return {q["id"]: dict(q, split="held-out" if q["id"] in held else "development")
            for q in jsonl(HERE / "questions_v2.jsonl")}


def current_labels(ids):
    """qid -> sorted chunk ids: the union of the labelled parts."""
    by_prefix = {i.rsplit(":", 1)[0]: i for i in ids if not i.startswith("profile:")}
    return {q: sorted({by_prefix[x[0]] for _, ls in parts for x in ls})
            for q, parts in labels_draft.LABELS.items()}


def apply_corrections(labels, rows):
    out = {q: set(v) for q, v in labels.items()}
    for row in rows:
        missing = [k for k in ("date", "id", "reason") if not row.get(k)]
        if missing:
            raise ValueError(f"correction without {missing}: {row}")
        out[row["id"]] = (out[row["id"]] | set(row.get("add", []))) - set(row.get("remove", []))
    return {q: sorted(v) for q, v in out.items()}


# ------------------------------------------------------------------ running

def profile_retrievers(all_retrievers):
    """The same four retrievers over the profile summaries only (v1's search space)."""
    from rag3 import corpus
    from rag3.index import load_index
    from rag3.retrievers import (BM25Retriever, DenseRetriever, HybridRerankRetriever,
                                 HybridRetriever)
    chunks = corpus.load_chunks()
    vectors, _ = load_index()
    keep = [i for i, c in enumerate(chunks) if c["source"] == "profile"]
    ids = [chunks[i]["id"] for i in keep]
    texts = [chunks[i]["embed_text"] for i in keep]
    bm25 = BM25Retriever(ids, texts)
    dense = DenseRetriever(ids, vectors[keep], all_retrievers["dense"].embedder)
    hybrid = HybridRetriever(bm25, dense)
    rerank = HybridRerankRetriever(hybrid, all_retrievers["hybrid_rerank"].ce, dict(zip(ids, texts)))
    return {"dense": dense, "bm25": bm25, "hybrid": hybrid, "hybrid_rerank": rerank}


def run():
    """Return (ranking rows, latency seconds keyed by set, split and retriever)."""
    from rag3.retrievers import build_all
    manuals = build_all()
    profiles = profile_retrievers(manuals)
    qs = questions()
    labelled = [q for q in qs.values() if q["category"] in ("concept", "mixed")]
    sets = [("manual", manuals, labelled),
            ("profile", profiles, [dict(q, split="all") for q in jsonl(HERE / "profile_retrieval.jsonl")])]
    rows, latency = [], {}
    for set_name, retrievers, items in sets:
        for r in retrievers.values():
            r.retrieve("warm up", 5)  # not a benchmark question
        for q in items:
            for name in NAMES:
                k = RERANK_DEPTH if name == "hybrid_rerank" else DEPTH
                start = time.perf_counter()
                hits = retrievers[name].retrieve(q["question"], k)
                latency.setdefault(set_name, {}).setdefault(q["split"], {}).setdefault(name, []).append(
                    time.perf_counter() - start)
                rows.append({"set": set_name, "id": q["id"], "split": q["split"], "retriever": name,
                             "ids": [h.chunk_id for h in hits],
                             "scores": [round(h.score, 4) for h in hits]})
    return rows, latency


def config(labels):
    from rag3 import corpus, models, onnx_models, retrievers
    manifest = json.loads(corpus.MANIFEST.read_text(encoding="utf8"))
    qs = (HERE / "questions_v2.jsonl").read_text(encoding="utf8")
    return {
        "status": PROVISIONAL,
        "corpus_hash": manifest["corpus_hash"], "n_chunks": manifest["n_chunks"],
        "labels_sha256": digest(labels), "questions_sha256": hashlib.sha256(qs.encode()).hexdigest(),
        "retrieval": {"depth": DEPTH, "rerank_depth": RERANK_DEPTH, "pool": retrievers.POOL,
                      "rrf_k": retrievers.RRF_K, "bm25_k1": retrievers.BM25_K1,
                      "bm25_b": retrievers.BM25_B, "onnx_threads": onnx_models.THREADS,
                      "batch": onnx_models.BATCH},
        "bootstrap": {"reps": BOOTSTRAP_REPS, "seed": SEED, "unit": "question group", "level": 0.95},
        "models": models.model_versions(),
        "versions": dict({p: version(p) for p in ("numpy", "onnxruntime", "tokenizers")},
                         python=platform.python_version()),
        "machine": {"processor": platform.processor(), "system": platform.platform()},
    }


# ------------------------------------------------------------------ scoring

def score_block(rankings, relevant, groups, columns):
    """rankings: retriever -> list of id lists, in question order."""
    weights = metrics.bootstrap_weights(groups, BOOTSTRAP_REPS, SEED)
    values = {name: {col: np.array([fn(r, rel, k) for r, rel in zip(rows, relevant)])
                     for col, (fn, k) in columns[name].items()}
              for name, rows in rankings.items()}
    table = {name: {col: metrics.mean_ci(v, weights) for col, v in cols.items()}
             for name, cols in values.items()}
    diffs = {}
    names = list(rankings)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            shared = [c for c in values[a] if c in values[b]]
            diffs[f"{b} - {a}"] = {c: metrics.mean_ci(values[b][c] - values[a][c], weights)
                                   for c in shared}
    return {"n": len(relevant), "metrics": table, "differences": diffs,
            "per_question": {n: {c: [round(float(x), 4) for x in v] for c, v in cols.items()}
                             for n, cols in values.items()}}


def score(rows, labels):
    """Metrics for one label set, from saved rankings."""
    qs = questions()
    ranked = {(r["set"], r["id"], r["retriever"]): r["ids"] for r in rows}
    out = {}
    for split in SPLITS:
        ids = [q for q in labels if qs[q]["split"] == split]
        rel = [set(labels[q]) for q in ids]
        groups = [qs[q]["group"] for q in ids]
        lists = {n: [ranked["manual", q, n] for q in ids] for n in NAMES}
        three = {n: lists[n] for n in NAMES[:3]}
        block = {"ids": ids,
                 # many questions have fewer than 5 relevant chunks, so P@5 cannot reach 1
                 "best_possible_P@5": float(np.mean([min(len(r), 5) / 5 for r in rel])),
                 "main": score_block(three, rel, groups, {n: MAIN for n in three}),
                 # the reranker has no R@30: it returns at most 8
                 "rerank": {str(k): score_block(
                     {"hybrid_rerank": [r[:k] for r in lists["hybrid_rerank"]]}, rel, groups,
                     {"hybrid_rerank": {c: v for c, v in MAIN.items() if c != "R@30"}})
                     for k in (5, 8)},
                 "like_for_like": {str(k): score_block(lists, rel, groups, {n: at(k) for n in NAMES})
                                   for k in (5, 8)},
                 "by_category": {}}
        for cat, letter in (("concept", "c"), ("mixed", "m")):
            sub = [i for i, q in enumerate(ids) if q.startswith(letter)]
            block["by_category"][cat] = score_block(
                {n: [lists[n][i] for i in sub] for n in NAMES}, [rel[i] for i in sub],
                [groups[i] for i in sub], {n: at(5) for n in NAMES})
        out[split] = block
    return out


def score_profiles(rows):
    """precision@5 on the 15 profile-retrieval questions, against v1."""
    qs = jsonl(HERE / "profile_retrieval.jsonl")
    reference = {q["id"]: set(q["reference"]) for q in qs}
    ranked = {(r["id"], r["retriever"]): [i.split(":")[1] for i in r["ids"]]
              for r in rows if r["set"] == "profile"}
    base = {r["id"]: r.get("retrieval", {}).get("retrieved_ids", []) for r in jsonl(BASELINE)}
    ids = [q["id"] for q in qs]
    lists = {"v1_baseline": [base[i] for i in ids]}
    lists.update({n: [ranked[i, n] for i in ids] for n in NAMES})
    block = score_block(lists, [reference[i] for i in ids], ids,
                        {n: {"P@5": (metrics.precision_at, 5)} for n in lists})
    n_profiles = 1956
    block.update(ids=ids, questions={q["id"]: q["question"] for q in qs},
                 reference_size={i: len(reference[i]) for i in ids},
                 chance_precision=float(np.mean([len(reference[i]) / n_profiles for i in ids])))
    return block


def latency_summary(latency):
    return {s: {split: {n: {"median_ms": round(float(np.median(v)) * 1000, 1),
                            "p95_ms": round(float(np.percentile(v, 95)) * 1000, 1), "n": len(v)}
                        for n, v in by.items()} for split, by in splits.items()}
            for s, splits in latency.items()}


# ------------------------------------------------------------------ report

def cell(triple, signed=False):
    m, lo, hi = triple
    f = "+.3f" if signed else ".3f"
    return f"{m:{f}} [{lo:{f}}, {hi:{f}}]"


def table(header, rows):
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + \
           ["| " + " | ".join(r) + " |" for r in rows] + [""]


def diff_table(diffs, only=None):
    cols = list(dict.fromkeys(c for d in diffs.values() for c in d))
    rows = []
    for pair, d in diffs.items():
        if only and only not in pair:
            continue
        rows.append([pair] + [(cell(d[c], signed=True) + (" *" if d[c][1] > 0 or d[c][2] < 0 else ""))
                              if c in d else "–" for c in cols])
    return table(["difference"] + cols, rows)


def manual_section(scores, lat):
    out = []
    for split in SPLITS:
        b = scores[split]
        out += [f"## {split.capitalize()} set ({len(b['ids'])} concept and mixed questions)", "",
                f"The best possible P@5 here is {b['best_possible_P@5']:.3f}, because many questions "
                "have fewer than 5 relevant chunks.", ""]
        rows = []
        for n in NAMES[:3]:
            t = lat["manual"][split][n]
            rows.append([n] + [cell(b["main"]["metrics"][n][c]) for c in MAIN]
                        + [f"{t['median_ms']}", f"{t['p95_ms']}"])
        for k, label in (("5", "hybrid_rerank, 5 results (headline)"), ("8", "hybrid_rerank, 8 results")):
            m = b["rerank"][k]["metrics"]["hybrid_rerank"]
            t = lat["manual"][split]["hybrid_rerank"]
            rows.append([label, cell(m["P@5"]), "– (returns ≤8)", cell(m["MRR"]), cell(m["nDCG@10"]),
                         f"{t['median_ms']}", f"{t['p95_ms']}"])
        out += table(["retriever"] + list(MAIN) + ["median ms", "p95 ms"], rows)
        out += ["MRR looks at the top 30, or at the reranker's 5 or 8. The reranker's MRR and nDCG@10 are "
                "therefore on shorter lists: compare it with the others in the tables below.", ""]
        out += ["Paired differences, first-stage retrievers (`*` = interval excludes 0):", ""]
        out += diff_table(b["main"]["differences"])
        for k in ("5", "8"):
            s = b["like_for_like"][k]
            out += [f"### Like for like: every retriever cut at {k}", ""]
            out += table(["retriever"] + list(at(int(k))),
                         [[n] + [cell(s["metrics"][n][c]) for c in at(int(k))] for n in NAMES])
            out += diff_table(s["differences"])
        out += ["### Concept and mixed separately, cut at 5", ""]
        for cat, s in b["by_category"].items():
            out += [f"{cat} ({s['n']} questions)", ""]
            out += table(["retriever"] + list(at(5)),
                         [[n] + [cell(s["metrics"][n][c]) for c in at(5)] for n in NAMES])
    return out


def report(metrics_obj, lat):
    out = ["# Retrieval results", "", f"**{PROVISIONAL}**", "",
           "Values are means with 95% bootstrap intervals (10,000 resamples of question groups; a "
           "paraphrase pair is one group). There are many comparisons here and no correction for that, "
           "so a single `*` near zero may be chance. Intervals cover which questions were asked, not "
           "labelling errors.", ""]
    after = metrics_obj.get("after_corrections")
    out += manual_section(metrics_obj["labels_as_run"], lat)
    if after:
        out += ["# After post-hoc label corrections", ""]
        out += table(["date", "question", "added", "removed", "reason"],
                     [[c["date"], c["id"], ", ".join(c.get("add", [])) or "–",
                       ", ".join(c.get("remove", [])) or "–", c["reason"]]
                      for c in metrics_obj["corrections"]])
        out += manual_section(after, lat)
    p = metrics_obj["profile"]
    out += ["## Profile retrieval (15 questions, profile summaries only)", "",
            f"**{PROVISIONAL}** (these 15 use computed reference sets, not the chunk labels).", "",
            f"A random top 5 would score {p['chance_precision']:.3f} on average.", ""]
    rows = []
    for n in p["metrics"]:
        t = lat["profile"]["all"].get(n)
        rows.append([n, cell(p["metrics"][n]["P@5"]), f"{t['median_ms']}" if t else "–",
                     f"{t['p95_ms']}" if t else "–"])
    out += table(["retriever", "P@5", "median ms", "p95 ms"], rows)
    out += diff_table(p["differences"])
    out += ["Per question (precision@5):", ""]
    out += table(["id", "question", "relevant profiles"] + list(p["metrics"]),
                 [[q, p["questions"][q], str(p["reference_size"][q])] +
                  [f"{p['per_question'][n]['P@5'][i]:.1f}" for n in p["metrics"]]
                  for i, q in enumerate(p["ids"])])
    REPORT.write_text("\n".join(out) + "\n", encoding="utf8", newline="\n")


def score_and_write():
    rows = jsonl(RANKINGS)
    snapshot = json.loads(SNAPSHOT.read_text(encoding="utf8"))
    corrections = jsonl(CORRECTIONS) if CORRECTIONS.exists() else []
    out = {"status": PROVISIONAL, "labels_as_run": score(rows, snapshot["labels"]),
           "profile": score_profiles(rows)}
    if corrections:
        out["corrections"] = corrections
        out["after_corrections"] = score(rows, apply_corrections(snapshot["labels"], corrections))
    dump(METRICS, out)
    report(out, json.loads(LATENCY.read_text(encoding="utf8"))["summary"])
    return out


def main(argv):
    if argv == ["--rescore"]:
        score_and_write()
        print(PROVISIONAL, "->", REPORT)
        return 0
    from rag3 import corpus
    labels = current_labels([c["id"] for c in corpus.load_chunks()])
    if SNAPSHOT.exists():
        if json.loads(SNAPSHOT.read_text(encoding="utf8"))["labels"] != labels:
            raise SystemExit("eval/labels_draft.py differs from the labels results were first computed "
                             "on. Undo the edit and use eval/label_corrections.jsonl instead.")
    rows, latency = run()
    text = "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in rows)
    if argv == ["--check"]:
        same = text == RANKINGS.read_text(encoding="utf8")
        print("rankings identical to the saved run" if same else "rankings DIFFER from the saved run")
        return 0 if same else 1
    RESULTS.mkdir(exist_ok=True)
    if not SNAPSHOT.exists():
        dump(SNAPSHOT, {"note": "Labels as they were before the first retriever run. Never edit.",
                        "status": labels_draft.STATUS, "human_reviewed": labels_draft.HUMAN_REVIEWED,
                        "labels": labels})
    RANKINGS.write_text(text, encoding="utf8", newline="\n")
    dump(CONFIG, config(labels))
    dump(LATENCY, {"note": "differs from run to run", "summary": latency_summary(latency),
                   "seconds": latency})
    score_and_write()
    print(PROVISIONAL, "->", REPORT)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
