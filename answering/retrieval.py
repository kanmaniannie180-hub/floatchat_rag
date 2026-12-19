"""The evaluated reranking retriever, over the whole corpus and over profile summaries only.

Each stage is wrapped so that, when tracing is on, it appears as its own span (fusion
with bm25 and dense inside it, then rerank). The wrappers only forward calls: the
rankings are exactly those of rag3.retrievers.
"""
import tracing
from rag3 import corpus, retrievers
from rag3.index import load_index
from rag3.onnx_models import CrossEncoder, Embedder


class Traced:
    """Forwards to a first-stage retriever and records its hits as a span."""
    def __init__(self, inner, name):
        self.inner, self.span_name = inner, name

    def __getattr__(self, attr):
        return getattr(self.inner, attr)

    def retrieve(self, query, *args, **kwargs):
        with tracing.span(self.span_name, "retriever") as s:
            found = self.inner.retrieve(query, *args, **kwargs)
            s.record(**tracing.hits(found))
        return found


class TracedCrossEncoder:
    """Forwards to the cross-encoder and records the candidates it scored."""
    def __init__(self, inner):
        self.inner = inner

    def __getattr__(self, attr):
        return getattr(self.inner, attr)

    def score(self, query, texts):
        with tracing.span("rerank", candidates=len(texts)) as s:
            scores = self.inner.score(query, texts)
            s.record(scores=[round(float(x), 4) for x in scores])
        return scores


def build(ids, texts, vectors, embedder, ce):
    """BM25 + dense, fused, then reranked: the evaluated retriever, with traced stages."""
    hybrid = retrievers.HybridRetriever(Traced(retrievers.BM25Retriever(ids, texts), "bm25"),
                                        Traced(retrievers.DenseRetriever(ids, vectors, embedder), "dense"))
    return retrievers.HybridRerankRetriever(Traced(hybrid, "fusion"), TracedCrossEncoder(ce),
                                            dict(zip(ids, texts)))


def load():
    """(retriever, profile_retriever, text_by_id)."""
    chunks = corpus.load_chunks()
    vectors, _ = load_index()
    embedder, ce = Embedder(), CrossEncoder()

    def over(rows):
        rows = list(rows)
        return build([chunks[i]["id"] for i in rows], [chunks[i]["embed_text"] for i in rows],
                     vectors[rows], embedder, ce)

    profiles = [i for i, c in enumerate(chunks) if c["source"] == "profile"]
    return (over(range(len(chunks))), over(profiles),
            {c["id"]: c["embed_text"] for c in chunks})
