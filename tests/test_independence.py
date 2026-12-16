"""eval/reference.py and the ingestion code must not share code: neither may
import the other, and their project-local import closures must not overlap."""
import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = ROOT / "eval" / "reference.py"
INGEST = ROOT / "db" / "ingest.py"


def local_module(name):
    """The project file a module name refers to, or None (stdlib / third party)."""
    parts = name.split(".")
    for end in range(len(parts), 0, -1):
        base = ROOT.joinpath(*parts[:end])
        for candidate in (base.with_suffix(".py"), base / "__init__.py"):
            if candidate.is_file():
                return candidate
    return None


def imports(path):
    found = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module or ""] + [f"{node.module}.{a.name}" for a in node.names if node.module]
            if node.level:  # relative import: resolve against the file's folder
                names = [str((path.parent / (node.module or "")).relative_to(ROOT)).replace("\\", ".")]
        else:
            continue
        found.update(names)
    return found


def closure(path):
    seen, todo = set(), [path]
    while todo:
        current = todo.pop()
        if current in seen:
            continue
        seen.add(current)
        for name in imports(current):
            target = local_module(name)
            if target and target != current:
                todo.append(target)
    return seen


class IndependenceTest(unittest.TestCase):
    def test_neither_imports_the_other(self):
        self.assertNotIn(REFERENCE, closure(INGEST))
        self.assertFalse({p for p in closure(REFERENCE) if "db" in p.relative_to(ROOT).parts[:1]})
        self.assertFalse({n for n in imports(REFERENCE) if n.split(".")[0] == "db"})
        self.assertFalse({n for n in imports(INGEST) if "reference" in n.split(".") or n.split(".")[0] == "eval"})

    def test_no_shared_project_code(self):
        shared = (closure(INGEST) & closure(REFERENCE))
        self.assertEqual(shared, set(), f"shared project files: {shared}")
        # __init__.py files of packages count as code; only the module itself may overlap nothing.

    def test_the_check_can_fail(self):
        # Guard against the test passing because it resolves nothing.
        self.assertIn(ROOT / "db" / "connection.py", closure(INGEST))


if __name__ == "__main__":
    unittest.main()
