"""The secret scan, on a throwaway repository. The fake key is put together at run time,
so no file in this repository contains anything that matches."""
import contextlib
import io
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts import scan_secrets as scan

FAKE = "AI" + "za" + "x" * 35


class SecretScanTest(unittest.TestCase):
    def test_finds_keys_in_files_and_history_without_printing_them(self):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as repo:
            def git(*args):
                subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                                "-c", "commit.gpgsign=false", *args], cwd=repo, check=True, capture_output=True)

            git("init", "-q")
            Path(repo, "a.py").write_text("safe = 1\n")
            git("add", "a.py")
            git("commit", "-qm", "one")
            self.assertEqual((scan.scan_files(repo), scan.scan_history(repo)), ([], []))

            Path(repo, "a.py").write_text(f"safe = 1\nkey = '{FAKE}'\n")
            git("commit", "-qam", "two")
            self.assertEqual(scan.scan_files(repo), ["a.py:2"])

            Path(repo, "a.py").write_text("safe = 1\n")        # removed again: history still has it
            git("commit", "-qam", "three")
            self.assertEqual(scan.scan_files(repo), [])
            history = scan.scan_history(repo)
            self.assertEqual([h.split()[1] for h in history], ["a.py"])
            self.assertNotIn(FAKE, " ".join(history))

    def test_tracked_files_of_this_repository_are_clean(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(scan.main(["--files-only"]), 0)
