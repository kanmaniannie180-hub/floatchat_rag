"""Render eval/labels_review.md from eval/labels_draft.py and the frozen corpus.

    python -m eval.make_labels_review

Needs data/text_corpus/chunks.jsonl (python -m rag3.corpus build). No retriever is run.
"""
import json
from pathlib import Path

from eval import labels_draft as D
from rag3 import corpus

HERE = Path(__file__).resolve().parent
OUT = HERE / "labels_review.md"
BATCH_SIZE = 10
SOURCE = {"um": "User's manual", "qc": "QC manual"}


def resolve(prefix, ids):
    hits = [i for i in ids if i.startswith(prefix + ":") or i == prefix]
    if len(hits) != 1:
        raise KeyError(f"{prefix!r} matches {len(hits)} chunks")
    return hits[0]


def load_questions():
    rows = [json.loads(l) for l in open(HERE / "questions_v2.jsonl", encoding="utf8")]
    held = {l.split("\t")[0] for l in open(HERE / "heldout_ids.txt", encoding="utf8") if not l.startswith("#")}
    return {r["id"]: dict(r, split="held-out" if r["id"] in held else "development") for r in rows}


def batches(questions):
    concept = [q for q in questions if q.startswith("c")]
    mixed = [q for q in questions if q.startswith("m")]
    out = []
    for group in (concept, mixed):
        for i in range(0, len(group), BATCH_SIZE):
            out.append(group[i:i + BATCH_SIZE])
    return out


def where(c):
    page = f"p.{c['page']}" if c["source"] != "profile" else ""
    return f"{SOURCE[c['source']]}, {page}, section “{c['section']}”"


def quote(text):
    return "\n".join("  > " + line for line in text.splitlines() if line.strip())


def render():
    questions = load_questions()
    chunks = {c["id"]: c for c in corpus.load_chunks()}
    ids = list(chunks)
    bs = batches(questions)
    # a chunk used in both parts of a question counts once
    n_labels = sum(len({x[0] for _, ls in q for x in ls}) for q in D.LABELS.values())
    out = [
        "# Relevance labels (stage 4)",
        "",
        f"**Status: `{D.STATUS}`, human_reviewed: false. Nothing here is approved.** Drafted by Claude, re-derived "
        "blind by a Claude subagent and reconciled (see `eval/crosscheck_report.md`).",
        "Labels were written by reading the corpus text. No retriever was run to make them (for c01 and c04, see "
        "`eval/README.md`).",
        "Nothing is written to `eval/labels.jsonl` until you approve a batch.",
        "",
        f"{len(D.LABELS)} questions are labelled, with {n_labels} labels, in {len(bs)} batches of 10 "
        "(concept questions first, then the concept part of the mixed questions). "
        f"{len(D.UNSUPPORTED)} questions are unsupported or weak. "
        "Each batch has 2 deliberate near-miss chunks marked **NEAR-MISS**: they look relevant but are not. "
        "If you think a near-miss is relevant, or a label is too generous, say so.",
        "",
        "**Roles.** `answers`: the chunk contains the answer, or a complete part of it. `part`: it carries a piece "
        "of the answer or necessary context. Both count as relevant. Two-part questions have a section per part.",
        "",
        "**How to review.** Tick each label you accept, strike or comment on any you reject, and add chunk IDs I missed. "
        "Then tell me which batches are approved (with corrections). Approved batches are written to `eval/labels.jsonl` as:",
        "",
        "```json",
        '{"id": "c01", "parts": [{"part": null, "relevant": ["qc:p108:s6.1:00:2c6881cb", "..."]}], "status": "approved", "human_reviewed": true, "batch": 1}',
        "```",
        "",
        "**Corpus revision 2** (labels below refer to it): page numbers are dropped only when they are the first line "
        "of a page, so table cells are kept (this recovers the RTQC test-number table, see c14), and rows of the QC flag "
        "table are no longer read as section headings (see c01, c02, m07).",
        "",
        "**Still imperfect, not changed:** a few numbered list items are read as headings (QC manual \u201c2. Other ways to "
        "identify bad cycle numbers\u201d, \u201c3. Some examples\u201d, \u201c7. Druck pressure sensor snowflakes problem\u201d), "
        "so c18 and c19 show that last section name; and on a few landscape pages the page number is not the first line "
        "and stays in the text.",
        "",
    ]
    for n, qids in enumerate(bs, start=1):
        out += ["", "---", "", f"## Batch {n}: {qids[0]} to {qids[-1]}"
                + (" (concept questions)" if qids[0].startswith("c") else " (concept parts of mixed questions)"), ""]
        shown = {}
        for qid in qids:
            q = questions[qid]
            tag = q["category"] + (f" · {q['style']}" if q.get("style") else "") + f" · {q['split']}"
            out += [f"### {qid} — {tag}", "", f"**Question:** {q['question']}", ""]
            if q["category"] == "mixed":
                out += [f"*Data part (not labelled here, computed from the raw data):* `{json.dumps(q['reference']['data'], ensure_ascii=False)}`", ""]
            out += [f"*Written from:* {q['topic']}", ""]
            if qid in D.UNSUPPORTED:
                u = D.UNSUPPORTED[qid]
                out += [f"**Status: {u['status'].upper()}. Not labelled. See *Unsupported or weak* below.**", ""]
                for prefix, note in u["weak"]:
                    cid = resolve(prefix, ids)
                    out += [f"- weak candidate `{cid}` ({where(chunks[cid])}): {note}"]
                out += [""]
                continue
            for part, labels in D.LABELS[qid]:
                if len(D.LABELS[qid]) > 1:
                    out += [f"**Part: {part}**", ""]
                for prefix, role, why in labels:
                    cid = resolve(prefix, ids)
                    c = chunks[cid]
                    mark = " · added by cross-check" if D.added_by_crosscheck(qid, prefix) else ""
                    out += [f"- [ ] `{cid}` · **{role}** · {where(c)} · `{D.STATUS}` · human_reviewed: false{mark}",
                            f"  Why relevant: {why}"]
                    if cid in shown:
                        out += [f"  (chunk text shown above, under {shown[cid]})"]
                    else:
                        shown[cid] = qid
                        out += [quote(c["text"])]
                out += [""]
            if qid in D.CROSSCHECK_DROP:
                removed = ", ".join(f"`{resolve(p, ids)}`" for p in D.CROSSCHECK_DROP[qid])
                out += [f"*Removed by the cross-check:* {removed}", ""]
            out += [f"Status: {D.STATUS} · human_reviewed: false", ""]
        out += [f"### Batch {n} near-misses (deliberately NOT relevant)", ""]
        for qid, prefix, why_not in D.NEAR_MISSES[n]:
            cid = resolve(prefix, ids)
            c = chunks[cid]
            out += [f"- [ ] **NEAR-MISS for {qid}** `{cid}` · {where(c)}", f"  Why it is not relevant: {why_not}",
                    quote(c["text"]), ""]
        out += [f"### Batch {n} decision", "",
                "- [ ] approved as written",
                "- [ ] approved with the corrections I have noted",
                "- [ ] not approved", ""]
    if D.UNSUPPORTED:
        out += ["", "---", "", "## Unsupported or weak", "",
                "Rewording a held-out question means re-freezing the held-out file, which needs your approval first.", ""]
    for qid, u in D.UNSUPPORTED.items():
        q = questions[qid]
        out += [f"### {qid} ({q['category']}, {q['split']}): {u['status']}", "", f"**Question:** {q['question']}", "",
                f"**Problem.** {u['problem']}", "", "**Suggested fixes.**", ""]
        out += [f"- {f}" for f in u["fixes"]]
        out += ["", "- [ ] decision: ______", ""]
    OUT.write_text("\n".join(out) + "\n", encoding="utf8", newline="\n")
    return bs, n_labels


if __name__ == "__main__":
    bs, n = render()
    print("batches:", [len(b) for b in bs], "labels:", n, "->", OUT)
