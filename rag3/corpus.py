"""Build the text corpus: Argo manuals (docs/reference/*.pdf) + profile summaries.

    python -m rag3.corpus build      # writes data/text_corpus/chunks.jsonl (ignored)
                                     # and data/text_corpus/manifest.json (committed)
    python -m rag3.corpus check      # rebuild and compare with the committed manifest

The manifest lists every chunk id with the SHA-256 of its embedding text and a
corpus hash over all of them. Text from the manuals is not committed (the QC
manual states no licence); the hashes are.
"""
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

from rag3 import chunking, models, profiles

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "docs" / "reference"
OUT = ROOT / "data" / "text_corpus"
CHUNKS = OUT / "chunks.jsonl"
MANIFEST = OUT / "manifest.json"
FIGURES = ROOT / "rag3" / "figures.json"  # transcribed image-only pages

MANUALS = [
    {"source": "um", "file": "argo-users-manual-v3.44.0.pdf",
     "label": "Argo user's manual v3.44.0"},
    {"source": "qc", "file": "argo-qc-manual-ctd-traj-v3.10.pdf",
     "label": "Argo QC manual v3.10"},
]

MONTH = re.compile(r"(January|February|March|April|May|June|July|August|September|"
                   r"October|November|December)\b")
# Header of the numbered reference tables. After it, a line starting with a plain
# number ("4 Bad data") is a table row, not a chapter heading, until the next
# dotted section number.
TABLE_HEADER = "n Meaning"
HEADING = re.compile(r"^(\d+(?:\.\d+)+|\d+)\.?\s+([A-Z].{2,110})$")


def pdftotext_version():
    r = subprocess.run(["pdftotext", "-v"], capture_output=True, text=True)
    return (r.stderr or r.stdout).splitlines()[0].strip()


def read_pages(pdf):
    out = subprocess.run(["pdftotext", "-enc", "UTF-8", str(pdf), "-"],
                         capture_output=True, check=True).stdout.decode("utf8")
    pages = out.split("\f")
    if pages and not pages[-1].strip():
        pages.pop()
    return pages


def is_heading(line):
    m = HEADING.match(line)
    if not m:
        return None
    number, title = m.groups()
    if MONTH.match(title):  # a date such as "10 December 2026"
        return None
    if title.rstrip()[-1] in ".,;:" or "  " in title:
        return None
    if "." not in number and not (title.isupper() or len(title.split()) <= 8):
        return None  # a numbered sentence, not a heading
    return number, title.strip()


def is_toc_page(lines):
    body = [l for l in lines if l.strip()]
    if "\n".join(lines).count("........") >= 3:
        return True
    if len(body) < 8:
        return False
    numeric = sum(1 for l in body if l.strip().isdigit())
    leaders = sum(1 for l in body if ".........." in l)
    return (numeric + leaders) / len(body) >= 0.3


def repeated_lines(pages):
    seen = Counter()
    for p in pages:
        for line in {l.strip() for l in p.splitlines() if l.strip()}:
            if len(line) < 90:
                seen[line] += 1
    limit = max(5, int(0.25 * len(pages)))
    return {line for line, n in seen.items() if n >= limit and not line.isdigit()
            and not HEADING.match(line)}


def manual_chunks(spec):
    pages = read_pages(REF / spec["file"])
    boiler = repeated_lines(pages)
    sections = []  # (section label, key, [(paragraph, page)])
    cur = {"label": "Front matter", "key": "0", "units": []}

    def close():
        if cur["units"]:
            sections.append(dict(cur))

    skipping = False  # from the first table-of-contents page to the first heading
    body_started = False  # contents pages are only recognised before the first heading
    in_table = False  # inside a numbered reference table
    for page_no, text in enumerate(pages, start=1):
        lines = text.splitlines()
        if not body_started and is_toc_page(lines):
            skipping = True
            continue
        para = []
        first_line = True  # of the non-empty lines on this page

        def flush():
            if para:
                cur["units"].append((" ".join(para), page_no))
                para.clear()

        for raw in lines:
            line = raw.strip()
            if not line:
                flush()
                continue
            page_number = first_line and line.isdigit()
            first_line = False
            if page_number or line in boiler:
                continue
            h = is_heading(line)
            if h and in_table and "." not in h[0]:
                h = None
            elif h:
                in_table = False
            if line == TABLE_HEADER:
                in_table = True
            if h and skipping:
                skipping = False
            if h:
                body_started = True
            if skipping:
                continue
            if h:
                flush()
                close()
                cur.update(label=f"{h[0]} {h[1]}", key=h[0], units=[])
                continue
            para.append(line)
        flush()
    close()

    for fig in json.loads(FIGURES.read_text(encoding="utf8"))["figures"]:
        if fig["source"] == spec["source"]:
            sections.append({"label": fig["section"], "key": f"fig{fig['page']}",
                             "units": [(fig["text"], fig["page"])]})

    chunks = []
    for sec in sections:
        head = chunking.count_tokens(chunking.header(spec["label"], sec["label"]))
        for index, (body, p0, p1) in enumerate(chunking.pack_section(sec["units"], head)):
            chunks.append(chunking.build_chunk(spec["source"], spec["label"], sec["label"],
                                               sec["key"], index, body, p0, p1))
    return chunks, len(pages)


def profile_chunks():
    out = []
    for pid, text in profiles.profile_summaries():
        label = "Argo profile summary"
        embed = f"{label} > {pid}\n{text}"
        n = chunking.count_tokens(embed)
        if n > chunking.HARD_MAX_TOKENS:
            raise ValueError(f"profile {pid} summary is {n} tokens")
        out.append({"id": f"profile:{pid}", "source": "profile", "page": 0, "page_end": 0,
                    "section": pid, "text": text, "embed_text": embed, "n_tokens": n})
    return out


def build():
    chunks, sources = [], {}
    for spec in MANUALS:
        pdf = REF / spec["file"]
        got, n_pages = manual_chunks(spec)
        chunks += got
        sources[spec["source"]] = {
            "file": spec["file"], "label": spec["label"], "pages": n_pages,
            "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(), "chunks": len(got)}
    prof = profile_chunks()
    chunks += prof
    sources["profile"] = {"label": "profile summaries from views/data/raw",
                          "chunks": len(prof), "data_version": profiles.data_version()}
    ids = [c["id"] for c in chunks]
    assert len(ids) == len(set(ids)), "duplicate chunk ids"
    rows = [f"{c['id']}\t{hashlib.sha256(c['embed_text'].encode('utf8')).hexdigest()}"
            for c in chunks]
    manifest = {
        "chunking": {"version": chunking.CHUNKING_VERSION, "target_tokens": chunking.TARGET_TOKENS,
                     "overlap_tokens": chunking.OVERLAP_TOKENS,
                     "hard_max_tokens": chunking.HARD_MAX_TOKENS,
                     "tokenizer_sha256": models.model_versions()["all-MiniLM-L6-v2"]
                     ["files"]["tokenizer.json"]["sha256"],
                     "pdftotext": pdftotext_version()},
        "sources": sources,
        "n_chunks": len(chunks),
        "corpus_hash": hashlib.sha256("\n".join(rows).encode()).hexdigest(),
        "chunks": rows,
    }
    return chunks, manifest


def write(chunks, manifest):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(CHUNKS, "w", encoding="utf8", newline="\n") as f:
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    MANIFEST.write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n", encoding="utf8")


def load_chunks():
    with open(CHUNKS, encoding="utf8") as f:
        return [json.loads(line) for line in f]


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "build":
        c, m = build()
        write(c, m)
        print(m["n_chunks"], "chunks; corpus hash", m["corpus_hash"])
    elif cmd == "check":
        _, m = build()
        old = json.loads(MANIFEST.read_text(encoding="utf8"))
        same = m["corpus_hash"] == old["corpus_hash"]
        print("corpus hash", "matches" if same else "DIFFERS", old["corpus_hash"], m["corpus_hash"])
        sys.exit(0 if same else 1)
    else:
        sys.exit(__doc__)
