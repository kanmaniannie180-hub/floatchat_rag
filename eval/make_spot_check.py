"""Render eval/spot_check.md: a short human check of 10 questions.

    python -m eval.make_spot_check
"""
import textwrap

from eval import labels_draft as D
from eval.make_labels_review import HERE, load_questions, resolve, where
from rag3 import corpus

QUESTIONS = ["c01", "c04", "c11", "c25", "c27", "c42", "m03", "m04", "m20", "m21"]
OUT = HERE / "spot_check.md"


def render():
    questions = load_questions()
    chunks = {c["id"]: c for c in corpus.load_chunks()}
    out = ["# Spot check: 10 questions", "",
           f"Status of every label: `{D.STATUS}`, human_reviewed: false. About 10 minutes.", "",
           "Each chunk shows only its opening two lines (line breaks collapsed). The full text is in "
           "`labels_review.md`. **[cross-check]** marks a chunk added by the cross-check. For mixed (m) "
           "questions, only the concept part is labelled.", ""]
    for qid in QUESTIONS:
        out += [f"## {qid}: {questions[qid]['question']}", ""]
        for part, labels in D.LABELS[qid]:
            if len(D.LABELS[qid]) > 1:
                out += [f"**Part: {part}**", ""]
            for prefix, role, why in labels:
                cid = resolve(prefix, list(chunks))
                c = chunks[cid]
                mark = " **[cross-check]**" if D.added_by_crosscheck(qid, prefix) else ""
                first = textwrap.wrap(" ".join(c["text"].split()), 100)[:2]
                out += [f"- `{prefix}` ({where(c)}){mark}", f"  Why: {why}"]
                out += ["  > " + line + "  " for line in first]
        out += ["", "- [ ] labels look right   - [ ] problem: ______", ""]
    OUT.write_text("\n".join(out) + "\n", encoding="utf8", newline="\n")


if __name__ == "__main__":
    render()
    print("->", OUT)
