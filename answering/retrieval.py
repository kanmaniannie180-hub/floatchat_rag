"""The evaluated reranking retriever, over the whole corpus and over profile summaries only."""
from rag3 import corpus, retrievers
from rag3.index import load_index
from rag3.onnx_models import CrossEncoder, Embedder


def load():
    """(retriever, profile_retriever, text_by_id)."""
    chunks = corpus.load_chunks()
    vectors, _ = load_index()
    embedder, ce = Embedder(), CrossEncoder()

    def build(rows):
        ids = [chunks[i]["id"] for i in rows]
        texts = [chunks[i]["embed_text"] for i in rows]
        hybrid = retrievers.HybridRetriever(retrievers.BM25Retriever(ids, texts),
                                            retrievers.DenseRetriever(ids, vectors[list(rows)], embedder))
        return retrievers.HybridRerankRetriever(hybrid, ce, dict(zip(ids, texts)))

    profiles = [i for i, c in enumerate(chunks) if c["source"] == "profile"]
    return (build(range(len(chunks))), build(profiles),
            {c["id"]: c["embed_text"] for c in chunks})
