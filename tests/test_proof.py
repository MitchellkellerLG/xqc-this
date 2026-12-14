import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/proof.py"


class ProofTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.file = self.root / "work.txt"
        self.file.write_bytes(b"red blue")
        self.match = {"file": "work.txt", "sha256": hashlib.sha256(b"red blue").hexdigest()}
        self.read = {"argv": [sys.executable, "-c", "print(open('work.txt').read())"],
                     "expect": "red blue"}

    def verify(self, claims, checks, success=False, allow=True):
        (self.root / "claims").write_text(claims)
        (self.root / "checks").write_text(json.dumps(checks) if isinstance(checks, dict) else checks)
        cmd = [sys.executable, str(SCRIPT), "claims", "checks"]
        run = subprocess.run(cmd + (["--run"] if allow else []), cwd=self.root,
                             text=True, capture_output=True)
        self.assertEqual(run.returncode, 0 if success else 1, run.stderr)
        receipt = self.root / run.stdout.splitlines()[-1]
        data = json.loads(receipt.read_text())
        self.assertIs(data["pass"], success)
        return data["results"]

    def test_replay_reads_current_file(self):
        checks = {"words": self.read, "copy": self.match}
        rows = self.verify("words\ncopy", checks, True)
        self.assertEqual(rows[0]["output"], "red blue\n")
        self.file.write_bytes(b"blue red")
        rows = self.verify("words\ncopy", checks)
        self.assertEqual(rows[0]["output"], "blue red\n")
        self.assertFalse(any(row["pass"] for row in rows))
        self.assertEqual(len(list(self.root.glob("proof-*/receipt.json"))), 2)

    def test_empty_or_missing_receipt(self):
        for spec in [None, {}, {"argv": [], "expect": "a"}, dict(self.read, expect=" ")]:
            self.verify("a", {"a": spec})
        rows = self.verify("a\nb", {"a": self.match})
        self.assertEqual(rows[1]["error"], "missing check")
        self.verify("a", {"a": self.match, "b": self.match})
        self.verify("", {})
        self.verify("a\na", {"a": self.match})
        self.verify("a", '{"a": {}, "a": {}}')
        self.verify("a", "broken json")

    def test_empty_or_missing_file(self):
        self.file.write_bytes(b" ")
        self.verify("copy", {"copy": dict(self.match, sha256=hashlib.sha256(b" ").hexdigest())})
        self.verify("missing", {"missing": dict(self.match, file="missing")})

    def test_untrusted_and_failed_commands(self):
        self.verify("words", {"words": self.read}, allow=False)
        for argv in [["echo", "red blue"], ["never-a-real-tool-here"],
                     [sys.executable, "-c", "print('red blue')"],
                     [sys.executable, "-c", "pass"],
                     [sys.executable, "-c", "print(open('work.txt').read()); raise SystemExit(2)"]]:
            self.verify("a", {"a": dict(self.read, argv=argv)})

    def test_partial_text_cannot_pass(self):
        self.file.write_bytes(b"NOT red blue")
        row, = self.verify("words", {"words": self.read})
        self.assertEqual(row["exit"], 0)

    def test_saved_failure(self):
        bad = [sys.executable, "-c", "raise SystemExit('real error')"]
        row, = self.verify("a", {"a": dict(self.read, argv=bad)})
        self.assertIn("real error", row["error"])
        self.assertEqual(row["exit"], 1)
