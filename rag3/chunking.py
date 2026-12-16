"""Chunking rule (FROZEN, see eval/README.md; changing any constant means every
relevance label must be re-reviewed).

* Token counts use the all-MiniLM-L6-v2 tokenizer (no special tokens).
* A chunk's embedding text is  "<document label> > <section>\n<body>".
  Header plus body are packed to at most TARGET_TOKENS (200). The embedding model
  limit is 256 including [CLS] and [SEP]; build_chunk fails above HARD_MAX_TOKENS.
* Paragraphs (blank-line separated, wrapped lines joined) are packed greedily in
  order and never cross a section heading. A paragraph over budget is split at
  sentence boundaries, then at words.
* The next chunk of a section starts with the trailing whole paragraphs or
  sentences of the previous chunk that total at most OVERLAP_TOKENS (30); none if
  the last unit is longer than that.
* image-only figure pages are transcribed by hand in rag3/figures.json and appended.
* front matter: pages from the first table-of-contents page up to the first section
  heading (contents, version history) are dropped.
* A page number is dropped only when it is a numeric-only FIRST line of a page;
  other numeric lines are table cells and are kept (revision 2).
* Rows of the numbered reference tables (after an "n Meaning" header) are not
  read as section headings (revision 2).
* chunk id:  <source>:p<start page>:s<section number>:<index in section>:<sha8 of body>
"""
import hashlib
import re
from functools import lru_cache

from tokenizers import Tokenizer

from rag3 import models

CHUNKING_VERSION = "2"
TARGET_TOKENS = 200
OVERLAP_TOKENS = 30
HARD_MAX_TOKENS = 254
MAX_SECTION_LABEL = 100  # characters kept in the header


@lru_cache(maxsize=1)
def _tokenizer():
    tok = Tokenizer.from_file(str(models.local_path("all-MiniLM-L6-v2", "tokenizer.json")))
    tok.no_truncation()
    tok.no_padding()
    return tok


def count_tokens(text):
    return len(_tokenizer().encode(text, add_special_tokens=False).ids)


def header(doc_label, section):
    return f"{doc_label} > {section[:MAX_SECTION_LABEL]}"


def sha8(text):
    return hashlib.sha256(text.encode("utf8")).hexdigest()[:8]


_SENTENCE = re.compile(r"(?<=[.;:!?])\s+")


def split_unit(text, budget):
    """Split one over-budget paragraph into pieces of at most `budget` tokens."""
    if count_tokens(text) <= budget:
        return [text]
    pieces, current = [], ""
    for sentence in _SENTENCE.split(text):
        if count_tokens(sentence) > budget:  # still too long: split at words
            words, line = sentence.split(), ""
            for word in words:
                trial = (line + " " + word).strip()
                if line and count_tokens(trial) > budget:
                    pieces.append(line)
                    line = word
                else:
                    line = trial
            sentence = line
            if current:
                pieces.append(current)
                current = ""
            current = sentence
            continue
        trial = (current + " " + sentence).strip()
        if current and count_tokens(trial) > budget:
            pieces.append(current)
            current = sentence
        else:
            current = trial
    if current:
        pieces.append(current)
    return pieces


def pack_section(units, head_tokens):
    """units: list of (text, page). Returns list of (body, first_page, last_page)."""
    budget = TARGET_TOKENS - head_tokens
    assert budget >= 100, "section label too long"
    expanded = []
    for text, page in units:
        for piece in split_unit(text, budget):
            expanded.append((piece, page, count_tokens(piece)))

    chunks, current, used, new = [], [], 0, 0
    for piece in expanded:
        if current and used + piece[2] > budget and new:
            chunks.append(current)
            tail, total = [], 0
            for u in reversed(current):
                if total + u[2] > OVERLAP_TOKENS:
                    break
                tail.insert(0, u)
                total += u[2]
            if total + piece[2] > budget:
                tail, total = [], 0
            current, used, new = tail, total, 0
        current.append(piece)
        used += piece[2]
        new += 1
    if current and new:
        chunks.append(current)
    return [("\n".join(u[0] for u in c), c[0][1], c[-1][1]) for c in chunks]


def build_chunk(source, doc_label, section, section_key, index, body, page, page_end):
    embed_text = f"{header(doc_label, section)}\n{body}"
    n = count_tokens(embed_text)
    if n > HARD_MAX_TOKENS:
        raise ValueError(f"chunk of {n} tokens in {source} p{page} {section_key}")
    return {
        "id": f"{source}:p{page:03d}:s{section_key}:{index:02d}:{sha8(body)}",
        "source": source,
        "page": page,
        "page_end": page_end,
        "section": section,
        "text": body,
        "embed_text": embed_text,
        "n_tokens": n,
    }
