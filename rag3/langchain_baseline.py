"""A LangChain baseline retriever, for comparison with rag3.retrievers. Not used by the app.

    retriever = build()                       # over the frozen corpus and its stored vectors
    retriever.retrieve(query, k) -> list[Hit] # Hit = (chunk_id, score); score is None (rank only)

LangChain's own pieces, with LangChain's defaults:
  * langchain_community BM25Retriever: whitespace tokenizer (str.split, case kept),
    rank_bm25 BM25Okapi with its default parameters
  * langchain_core InMemoryVectorStore: cosine similarity, exact, over the same
    all-MiniLM-L6-v2 ONNX embeddings as rag3, through OnnxMiniLMEmbeddings
  * langchain_classic EnsembleRetriever: equal weights, weighted RRF with c = 60,
    duplicates merged by page text (no two chunks share a text, so every ID survives)

The one setting given is depth: each component returns 30 results, the depth at which every
first-stage retriever is evaluated (LangChain's default of 4 cannot be scored at 30). Nothing
was tuned on the benchmark. Same chunks, same IDs, same embedded text as rag3.

No LLM and no network: no model is called, and LangSmith tracing is switched off around
every call, whatever the environment says.
"""
import warnings

from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langsmith import tracing_context

with warnings.catch_warnings():         # langchain-community announces its sunset on import
    warnings.simplefilter("ignore", DeprecationWarning)
    from langchain_classic.retrievers import EnsembleRetriever
    from langchain_community.retrievers import BM25Retriever

from rag3.retrievers import Hit

DEPTH = 30


class OnnxMiniLMEmbeddings(Embeddings):
    """rag3's ONNX MiniLM embedder as a LangChain Embeddings.

    `known` maps a text to a vector already computed by that same embedder (the stored
    index); those are reused instead of encoding the corpus again. Queries are always encoded."""

    def __init__(self, embedder, known=None):
        self.embedder, self.known = embedder, known or {}

    def embed_documents(self, texts):
        texts = list(texts)
        missing = [t for t in texts if t not in self.known]
        fresh = dict(zip(missing, self.embedder.encode(missing))) if missing else {}
        return [[float(x) for x in (self.known[t] if t in self.known else fresh[t])] for t in texts]

    def embed_query(self, text):
        return [float(x) for x in self.embedder.encode([text])[0]]


class _Ranked:
    """A LangChain retriever behind the rag3 interface: retrieve(query, k) -> [Hit]."""

    def __init__(self, name, lc_retriever):
        self.name, self.lc = name, lc_retriever

    def retrieve(self, query, k=DEPTH):
        with tracing_context(enabled=False):
            docs = self.lc.invoke(query)
        return [Hit(d.metadata["id"], None) for d in docs[:k]]


class LangChainBaseline(_Ranked):
    """EnsembleRetriever over LangChain's BM25Retriever and an InMemoryVectorStore retriever.
    The two components are kept as .bm25 and .dense for diagnosis."""

    def __init__(self, ids, texts, embeddings, depth=DEPTH):
        docs = [Document(page_content=t, metadata={"id": i}, id=i) for i, t in zip(ids, texts)]
        bm25 = BM25Retriever.from_documents(docs, k=depth)
        store = InMemoryVectorStore(embeddings)
        store.add_documents(docs, ids=list(ids))
        dense = store.as_retriever(search_kwargs={"k": depth})
        super().__init__("langchain_ensemble", EnsembleRetriever(retrievers=[bm25, dense]))
        self.bm25, self.dense = _Ranked("langchain_bm25", bm25), _Ranked("langchain_dense", dense)


def build(embedder=None):
    """The baseline over the frozen corpus, with the stored MiniLM vectors for the chunks."""
    from rag3 import corpus
    from rag3.index import load_index
    from rag3.onnx_models import Embedder
    chunks = corpus.load_chunks()
    vectors, _ = load_index()
    texts = [c["embed_text"] for c in chunks]
    embeddings = OnnxMiniLMEmbeddings(embedder or Embedder(), dict(zip(texts, vectors)))
    return LangChainBaseline([c["id"] for c in chunks], texts, embeddings)
