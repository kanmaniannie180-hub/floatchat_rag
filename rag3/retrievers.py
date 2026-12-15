"""Four retrievers behind one interface.

    retriever.retrieve(query, k) -> list[Hit]      (best first; Hit = (chunk_id, score))

Dense:        exact cosine search over all vectors (no approximate index).
BM25:         Okapi BM25 (k1 = 1.5, b = 0.75, fixed, not tuned).
Hybrid:       BM25 + dense, top 30 of each, Reciprocal Rank Fusion with k = 60.
HybridRerank: hybrid top 30 re-scored by the ONNX cross-encoder; returns the best
              `k` (at most 8). Its top 5 is a prefix of its top 8, so one call
              yields both reported cut-offs.

Ties are broken by corpus order, so results repeat exactly.
"""
import math
import re
from collections import Counter, namedtuple

import numpy as np

Hit = namedtuple("Hit", "chunk_id score")

POOL = 30      # candidates taken from each first-stage retriever
RRF_K = 60
BM25_K1, BM25_B = 1.5, 0.75

STOPWORDS = frozenset("""a an and are as at be by for from has have how in is it its of on or
that the this to was were what when which who why with""".split())
_TOKEN = re.compile(r"[a-z0-9]+")


def tokenize(text):
    return [t for t in _TOKEN.findall(text.lower()) if t not in STOPWORDS]


def rank_order(scores):
    """Indices by descending score, ties by index (stable)."""
    scores = np.asarray(scores)
    return np.lexsort((np.arange(len(scores)), -scores))


class BM25Retriever:
    name = "bm25"

    def __init__(self, ids, texts):
        self.ids = list(ids)
        docs = [tokenize(t) for t in texts]
        self.n = len(docs)
        self.lengths = np.array([len(d) for d in docs], dtype=np.float64)
        self.avg = float(self.lengths.mean()) if self.n else 0.0
        self.postings = {}
        for i, doc in enumerate(docs):
            for term, tf in Counter(doc).items():
                self.postings.setdefault(term, []).append((i, tf))
        self.idf = {t: math.log(1 + (self.n - len(p) + 0.5) / (len(p) + 0.5))
                    for t, p in self.postings.items()}

    def scores(self, query):
        s = np.zeros(self.n)
        for term in set(tokenize(query)):
            for i, tf in self.postings.get(term, ()):
                norm = tf + BM25_K1 * (1 - BM25_B + BM25_B * self.lengths[i] / self.avg)
                s[i] += self.idf[term] * tf * (BM25_K1 + 1) / norm
        return s

    def retrieve(self, query, k=POOL):
        s = self.scores(query)
        order = [i for i in rank_order(s)[:k] if s[i] > 0]
        return [Hit(self.ids[i], float(s[i])) for i in order]


class DenseRetriever:
    name = "dense"

    def __init__(self, ids, vectors, embedder):
        self.ids, self.vectors, self.embedder = list(ids), vectors, embedder

    def retrieve(self, query, k=POOL):
        q = self.embedder.encode([query])[0]
        s = self.vectors @ q                      # exact: every vector is scored
        return [Hit(self.ids[i], float(s[i])) for i in rank_order(s)[:k]]


def rrf(rankings, k=RRF_K, order=None):
    """Reciprocal Rank Fusion over lists of chunk ids (rank starts at 1).
    Ties are broken by `order` (chunk id -> corpus position), else by first seen."""
    score = {}
    for ranking in rankings:
        for rank, cid in enumerate(ranking, start=1):
            score[cid] = score.get(cid, 0.0) + 1.0 / (k + rank)
    pos = order or {cid: i for i, cid in enumerate(score)}
    return sorted(score.items(), key=lambda kv: (-kv[1], pos[kv[0]]))


class HybridRetriever:
    name = "hybrid"

    def __init__(self, bm25, dense):
        self.bm25, self.dense = bm25, dense
        self.order = {cid: i for i, cid in enumerate(dense.ids)}

    def retrieve(self, query, k=POOL):
        lists = [[h.chunk_id for h in r.retrieve(query, POOL)] for r in (self.bm25, self.dense)]
        return [Hit(cid, s) for cid, s in rrf(lists, RRF_K, self.order)[:k]]


class HybridRerankRetriever:
    name = "hybrid_rerank"
    MAX_KEEP = 8

    def __init__(self, hybrid, cross_encoder, text_by_id):
        self.hybrid, self.ce, self.text = hybrid, cross_encoder, text_by_id

    def retrieve(self, query, k=5):
        k = min(k, self.MAX_KEEP)
        cand = self.hybrid.retrieve(query, POOL)
        scores = self.ce.score(query, [self.text[h.chunk_id] for h in cand])
        ranked = sorted(range(len(cand)), key=lambda i: (-scores[i], i))[:k]
        return [Hit(cand[i].chunk_id, scores[i]) for i in ranked]


def build_all():
    """The four retrievers over the frozen corpus and its stored vectors."""
    from rag3 import corpus
    from rag3.index import load_index
    from rag3.onnx_models import CrossEncoder, Embedder
    chunks = corpus.load_chunks()
    vectors, _ = load_index()
    ids = [c["id"] for c in chunks]
    texts = [c["embed_text"] for c in chunks]
    bm25 = BM25Retriever(ids, texts)
    dense = DenseRetriever(ids, vectors, Embedder())
    hybrid = HybridRetriever(bm25, dense)
    rerank = HybridRerankRetriever(hybrid, CrossEncoder(), dict(zip(ids, texts)))
    return {"dense": dense, "bm25": bm25, "hybrid": hybrid, "hybrid_rerank": rerank}
