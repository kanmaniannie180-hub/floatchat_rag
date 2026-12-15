"""ONNX Runtime wrappers: sentence embedder and cross-encoder. CPU only, no torch."""
import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

from rag3 import models

EMBED_MAX_LEN = 256  # all-MiniLM-L6-v2 limit, including [CLS] and [SEP]
RERANK_MAX_LEN = 512
THREADS = 4
BATCH = 32


def _session(name):
    opts = ort.SessionOptions()
    opts.intra_op_num_threads = THREADS
    opts.inter_op_num_threads = 1
    opts.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
    return ort.InferenceSession(str(models.local_path(name, "onnx/model.onnx")), opts,
                                providers=["CPUExecutionProvider"])


def _tokenizer(name, max_len):
    tok = Tokenizer.from_file(str(models.local_path(name, "tokenizer.json")))
    tok.enable_truncation(max_length=max_len)
    tok.no_padding()
    return tok


def _batch_inputs(encodings, names):
    width = max(len(e.ids) for e in encodings)
    ids = np.zeros((len(encodings), width), dtype=np.int64)
    mask = np.zeros_like(ids)
    types = np.zeros_like(ids)
    for i, e in enumerate(encodings):
        n = len(e.ids)
        ids[i, :n], mask[i, :n], types[i, :n] = e.ids, e.attention_mask, e.type_ids
    feeds = {"input_ids": ids, "attention_mask": mask, "token_type_ids": types}
    return {k: v for k, v in feeds.items() if k in names}, mask


class Embedder:
    """all-MiniLM-L6-v2: masked mean pooling, L2-normalised float32 vectors."""
    name = "all-MiniLM-L6-v2"

    def __init__(self):
        self.session = _session(self.name)
        self.tok = _tokenizer(self.name, EMBED_MAX_LEN)
        self.names = {i.name for i in self.session.get_inputs()}

    def encode(self, texts):
        texts = list(texts)
        order = sorted(range(len(texts)), key=lambda i: (len(texts[i]), i))  # stable batches
        out = np.zeros((len(texts), 384), dtype=np.float32)
        for start in range(0, len(order), BATCH):
            idx = order[start:start + BATCH]
            feeds, mask = _batch_inputs(self.tok.encode_batch([texts[i] for i in idx]), self.names)
            hidden = self.session.run(None, feeds)[0]
            m = mask[:, :, None].astype(np.float32)
            pooled = (hidden * m).sum(axis=1) / np.clip(m.sum(axis=1), 1e-9, None)
            pooled /= np.clip(np.linalg.norm(pooled, axis=1, keepdims=True), 1e-12, None)
            out[idx] = pooled
        return out


class CrossEncoder:
    """ms-marco-MiniLM-L6-v2: one relevance logit per (query, passage) pair."""
    name = "ms-marco-MiniLM-L6-v2"

    def __init__(self):
        self.session = _session(self.name)
        self.tok = _tokenizer(self.name, RERANK_MAX_LEN)
        self.names = {i.name for i in self.session.get_inputs()}

    def score(self, query, passages):
        scores = []
        for start in range(0, len(passages), BATCH):
            pairs = [(query, p) for p in passages[start:start + BATCH]]
            feeds, _ = _batch_inputs(self.tok.encode_batch(pairs), self.names)
            scores.extend(float(x) for x in self.session.run(None, feeds)[0].reshape(-1))
        return scores
