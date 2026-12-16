"""Pinned ONNX models and tokenizers, fetched once into models/ (gitignored).

    python -m rag3.models fetch tokenizers   # tokenizers only (needed by chunking)
    python -m rag3.models fetch all          # tokenizers and ONNX models
    python -m rag3.models verify

models/MANIFEST.json (committed) records repo, pinned revision, licence, and the
SHA-256 of every file. A fetched file whose hash differs from the manifest is
rejected. Models are never exported from PyTorch.
"""
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "models"
MANIFEST = MODELS / "MANIFEST.json"

SPECS = {
    "all-MiniLM-L6-v2": {
        "role": "dense embeddings",
        "repo": "sentence-transformers/all-MiniLM-L6-v2",
        "revision": "1110a243fdf4706b3f48f1d95db1a4f5529b4d41",
        "license": "apache-2.0",
        "tokenizer": ["tokenizer.json"],
        "onnx": ["onnx/model.onnx"],
    },
    "ms-marco-MiniLM-L6-v2": {
        "role": "cross-encoder reranker",
        "repo": "cross-encoder/ms-marco-MiniLM-L6-v2",
        "revision": "233902d25c440f23af6f7d6e94d2946bac0bee0a",
        "license": "apache-2.0",
        "tokenizer": ["tokenizer.json"],
        "onnx": ["onnx/model.onnx"],
    },
}


def local_path(name, filename):
    return MODELS / name / filename


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _load_manifest():
    if MANIFEST.exists():
        return json.loads(MANIFEST.read_text(encoding="utf8"))
    return {}


def fetch(what="tokenizers"):
    manifest = _load_manifest()
    for name, spec in SPECS.items():
        files = list(spec["tokenizer"]) + (list(spec["onnx"]) if what == "all" else [])
        entry = manifest.setdefault(name, {
            "role": spec["role"], "repo": spec["repo"], "revision": spec["revision"],
            "license": spec["license"],
            "license_url": f"https://huggingface.co/{spec['repo']}",
            "files": {},
        })
        for filename in files:
            dest = local_path(name, filename)
            url = f"https://huggingface.co/{spec['repo']}/resolve/{spec['revision']}/{filename}"
            if not dest.exists():
                dest.parent.mkdir(parents=True, exist_ok=True)
                with urllib.request.urlopen(url, timeout=120) as r:
                    dest.write_bytes(r.read())
                print("fetched", name, filename)
            digest = _sha256(dest)
            known = entry["files"].get(filename)
            if known and known["sha256"] != digest:
                dest.unlink()
                raise SystemExit(f"{name}/{filename}: SHA-256 differs from MANIFEST.json")
            entry["files"][filename] = {"sha256": digest, "bytes": dest.stat().st_size,
                                        "url": url}
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf8")


def verify():
    ok = True
    for name, entry in _load_manifest().items():
        for filename, info in entry["files"].items():
            p = local_path(name, filename)
            good = p.exists() and _sha256(p) == info["sha256"]
            ok &= good
            print("ok     " if good else "MISSING/BAD", name, filename)
    return ok


def model_versions():
    """Manifest content for run records."""
    return _load_manifest()


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "fetch":
        fetch(sys.argv[2] if len(sys.argv) > 2 else "tokenizers")
    elif cmd == "verify":
        sys.exit(0 if verify() else 1)
    else:
        sys.exit(__doc__)
