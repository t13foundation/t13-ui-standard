import csv
import json
import re
import tempfile
import unittest
from pathlib import Path

from tools.review import ROOT, export, plan, prepare, reconcile, rules


class ReviewTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.sheet = self.root / "trial.csv"
        self.scope = json.loads((ROOT / "examples/scope.json").read_text())
        self.rows = plan(self.scope, "en")
        prepare(self.rows, self.sheet)
        with self.sheet.open(newline="") as f:
            self.data = list(csv.reader(f))
        (self.root / "proof.txt").write_text("The field was identified after submission.")
        for row in self.data[1:]:
            row[2:6] = ["PASS", "Submit", "Field identified", "proof.txt"]

    def check(self):
        with self.sheet.open("w", newline="") as f:
            csv.writer(f).writerows(self.data)
        return reconcile(self.rows, self.sheet)

    def test_initially_untested(self):
        self.assertEqual(reconcile(self.rows, self.sheet)["UNTESTED"], 4)
        with self.assertRaises(FileExistsError):
            prepare(self.rows, self.sheet)

    def test_complete(self):
        self.assertEqual(self.check()["PASS"], 4)

    def test_lost_row(self):
        self.data.pop()
        self.assertEqual(self.check()["UNTESTED"], 1)

    def test_duplicate_row(self):
        self.data.append(self.data[1])
        with self.assertRaises(ValueError):
            self.check()

    def test_no_proof(self):
        for status in ("PASS", "N/A", "FAIL"):
            for path in ("", "absent", self.sheet.name, "../outside"):
                self.data[1][2] = status
                self.data[1][5] = path
                with self.assertRaises(ValueError):
                    self.check()

    def test_bad_rows(self):
        for index, value in [(0, "fake"), (1, "X"), (2, "OK"), (3, ""), (4, " "), (6, "v2"), (8, "edited")]:
            old = self.data[1][index]
            self.data[1][index] = value
            with self.assertRaises(ValueError):
                self.check()
            self.data[1][index] = old

    def test_full_scope(self):
        self.scope["scope"] = "full"
        with self.assertRaises(ValueError):
            plan(self.scope, "en")
        del self.scope["checks"]
        self.assertEqual(len(plan(self.scope, "pl")), 2 * len(rules("en")))

    def test_invalid_scope(self):
        for change in ({"checks": []}, {"checks": ["UX-01", "UX-01"]}, {"cases": []},
                       {"version": " "}, {"cases": self.scope["cases"] * 2}):
            with self.assertRaises(ValueError):
                plan(self.scope | change, "en")

    def test_coverage(self):
        en, pl = rules("en"), rules("pl")
        self.assertEqual(list(en), list(pl))
        self.assertEqual(len(en), 116)
        self.assertEqual(sum(k.startswith("A-") for k in en), 55)
        self.assertEqual(sum(k.startswith("UX-") for k in en), 10)
        for key in en:
            a, b = (" ".join(r[key]) for r in (en, pl))
            self.assertNotEqual(a, b, key)
            for pattern in [r'https://[^)]+', r'\d+']:
                self.assertEqual(re.findall(pattern, a), re.findall(pattern, b), key)

    def test_export_is_portable(self):
        target = self.root / "copy"
        export(target)
        self.assertEqual(len(list(target.iterdir())), 9)
        for folder in target.iterdir():
            self.assertEqual((folder / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())
            text = (folder / "SKILL.md").read_text()
            self.assertIn(f"name: {folder.name}\n", text)
            self.assertNotIn("../", text)
            for lang in ("en", "pl"):
                self.assertIn(f"references/{lang}/audit.md", text)
            for ref in re.findall(r'\]\(([^)]+)\)', text):
                self.assertTrue((folder / ref).is_file(), ref)
        with self.assertRaises(ValueError):
            export(target)

    def test_all_links(self):
        for page in ROOT.rglob("*.md"):
            for link in re.findall(r'\]\(([^)]+)\)', page.read_text()):
                if link.startswith(("https://", "http://")):
                    continue
                dest = (page.parent / link.split("#")[0]).resolve()
                self.assertTrue(dest.is_relative_to(ROOT) and dest.is_file(), (page, link))

    def test_cli_decision(self):
        import subprocess
        import sys

        def result(status):
            for row in self.data[1:]:
                row[2] = status
            self.check()
            proc = subprocess.run(
                [sys.executable, ROOT / "tools/review.py", "check",
                 ROOT / "examples/scope.json", self.sheet],
                capture_output=True, text=True, check=False,
            )
            self.assertIn(status, proc.stdout)
            return proc.returncode

        self.assertEqual(result("PASS"), 0)
        for status in ("BLOCKED", "FAIL", "UNTESTED", "N/A"):
            self.assertEqual(result(status), 1)
