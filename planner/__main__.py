"""Try the planner:  python -m planner "What is the highest salinity in the dataset?"

Prints the plan and the result as JSON. Read-only, no network, no API key.
"""
import json
import sys

from db.connection import connect
from planner import answer


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    conn = connect()
    try:
        for question in argv:
            outcome = answer(conn, question)
            print(json.dumps(outcome.model_dump(mode="json", exclude_none=True),
                             indent=2, ensure_ascii=False))
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
