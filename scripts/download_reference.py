"""Download the Argo reference PDFs into docs/reference/ (see SOURCES.md)."""
import urllib.request
from pathlib import Path

DOCS = {
    "argo-users-manual-v3.44.0.pdf":
        "https://archimer.ifremer.fr/doc/00187/29825/120885.pdf",
    "argo-qc-manual-ctd-traj-v3.10.pdf":
        "https://archimer.ifremer.fr/doc/00228/33951/32470.pdf",
}


def main() -> None:
    out = Path(__file__).resolve().parent.parent / "docs" / "reference"
    out.mkdir(parents=True, exist_ok=True)
    for name, url in DOCS.items():
        dest = out / name
        if dest.exists():
            print(f"skip {name} (exists)")
            continue
        with urllib.request.urlopen(url, timeout=60) as r:
            data = r.read()
        if not data.startswith(b"%PDF"):
            raise SystemExit(f"{url} did not return a PDF; download it manually")
        dest.write_bytes(data)
        print(f"saved {name} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
