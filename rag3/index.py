"""Dense index: one L2-normalised vector per chunk, in corpus order.

    python -m rag3.index build

Written to data/text_corpus/embeddings.npy (ignored) with a meta file that pins the
corpus hash and the model file hash; load_index refuses a stale index.
"""
import json
import sys
from pathlib import Path

import numpy as np
import onnxruntime as ort

from rag3 import corpus, models

EMB = corpus.OUT / "embeddings.npy"
META = corpus.OUT / "embeddings_meta.json"


def build_index():
    chunks = corpus.load_chunks()
    manifest = json.loads(corpus.MANIFEST.read_text(encoding="utf8"))
    from rag3.onnx_models import Embedder
    vectors = Embedder().encode([c["embed_text"] for c in chunks])
    np.save(EMB, vectors)
    META.write_text(json.dumps({
        "corpus_hash": manifest["corpus_hash"], "n": len(chunks), "dim": int(vectors.shape[1]),
        "model": "all-MiniLM-L6-v2",
        "model_sha256": models.model_versions()["all-MiniLM-L6-v2"]["files"]
        ["onnx/model.onnx"]["sha256"],
        "onnxruntime": ort.__version__}, indent=1) + "\n", encoding="utf8")
    return vectors


def load_index():
    manifest = json.loads(corpus.MANIFEST.read_text(encoding="utf8"))
    meta = json.loads(META.read_text(encoding="utf8"))
    if meta["corpus_hash"] != manifest["corpus_hash"]:
        raise RuntimeError("embeddings are stale: run python -m rag3.index build")
    return np.load(EMB), meta


if __name__ == "__main__":
    if sys.argv[1:] == ["build"]:
        v = build_index()
        print("embedded", v.shape)
    else:
        sys.exit(__doc__)
