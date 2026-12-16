"""Fail on anything that looks like a Google API key.

    python scripts/scan_secrets.py              # tracked files and all history git can see
    python scripts/scan_secrets.py --files-only

Prints where a match is (file and line, or commit and file), never the match itself.
Only the exact strings listed in ALLOWED (by SHA-256) are let through.
"""
import hashlib
import re
import subprocess
import sys

KEY = re.compile(rb"AIza[0-9A-Za-z_\-]{35,}")        # the whole run, so an entry matches exactly

# SHA-256 of the whole string, so that no key value is written here. Add nothing but a revoked key.
ALLOWED = {
    # The one key in commit 0c66c96 (rag/gemini_rag.py and rag/run_tests.py).
    # Revoked and deleted, as stated by the project owner; recorded 2026-12-16.
    "fa5f81c3a6f66cd59f09b3634a18ffe4ad43b324876cf2d8fae94a858cbe1704",
}


def looks_like_key(text):
    return any(hashlib.sha256(match).hexdigest() not in ALLOWED for match in KEY.findall(text))


def git(*args, cwd=None):
    return subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=cwd, capture_output=True,
                          check=True).stdout


def scan_files(cwd=None):
    """["path:line"] over the tracked files as they are on disk (binary files included)."""
    hits = []
    root = git("rev-parse", "--show-toplevel", cwd=cwd).decode().strip()
    for name in git("ls-files", "-z", cwd=root).split(b"\0"):
        path = name.decode("utf8", "surrogateescape")
        try:
            with open(f"{root}/{path}", "rb") as handle:
                hits += [f"{path}:{number}" for number, line in enumerate(handle, 1) if looks_like_key(line)]
        except OSError:
            continue
    return hits


def scan_history(cwd=None):
    """["commit path"] for every added line or commit message, on every ref."""
    hits, commit, path = set(), "?", "(commit message)"
    log = git("log", "--all", "-p", "--text", "--no-color", "--no-ext-diff", "--no-textconv", "-m",
              "--format=%x00commit %h%n%B", cwd=cwd)
    for line in log.split(b"\n"):
        if line.startswith(b"\0commit "):
            commit, path = line.split()[1].decode(), "(commit message)"
        elif line.startswith(b"+++ "):
            path = line[4:].decode("utf8", "replace").removeprefix("b/")
        elif not line.startswith(b"-") and looks_like_key(line):
            hits.add(f"{commit} {path}")
    return sorted(hits)


def main(argv):
    found = [("file", hit) for hit in scan_files()]
    if "--files-only" not in argv:
        if git("rev-parse", "--is-shallow-repository").strip() == b"true":
            print("warning: shallow clone, older history is not visible")
        found += [("history", hit) for hit in scan_history()]
    for kind, hit in found:
        print(f"possible Google API key in {kind}: {hit}")
    print(f"{len(found)} match(es)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
