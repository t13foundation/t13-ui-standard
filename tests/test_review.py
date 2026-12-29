import csv
import json
import re
import tempfile
import unittest
from pathlib import Path

from tools.review import NOTES, ROOT, export, plan, prepare, reconcile, rules


class ReviewTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.sheet = self.root / "trial.csv"
        self.scope = json.loads((ROOT / "tests/scope.json").read_text())
        self.rows = plan(self.scope, "en")
        prepare(self.rows, self.sheet)
        with self.sheet.open(newline="") as f:
            self.data = list(csv.reader(f))
        for i, row in enumerate(self.data[1:]):
            proof = self.root / f"proof-{i}.txt"
            proof.write_text(f"{row[0]} {row[1]} field identified after submission")
            row[2:6] = ["PASS", "Submit", "Field identified", proof.name]

    def check(self):
        with self.sheet.open("w", newline="") as f:
            csv.writer(f).writerows(self.data)
        return reconcile(self.rows, self.sheet)

    def test_legacy_output_encoding_preserves_verdict(self):
        import os
        import subprocess
        import sys

        self.check()
        result = subprocess.run(
            [sys.executable, ROOT / "tools/review.py", "check", ROOT / "tests/scope.json", self.sheet],
            env=dict(os.environ, PYTHONIOENCODING="cp1252:strict"), capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(b"Structure only", result.stdout)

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
        self.assertEqual(len(en), 152)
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
        self.assertEqual(len(list(target.iterdir())), 10)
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
                if link.startswith("#"):
                    headings = re.findall(r"^#+ (.+)$", page.read_text(), re.M)
                    self.assertIn(link[1:], [h.lower().replace(" ", "-") for h in headings])
                    continue
                dest = (page.parent / link.split("#")[0]).resolve()
                self.assertTrue(dest.is_relative_to(ROOT) and dest.is_file(), (page, link))

    def test_cli_decision(self):
        import subprocess
        import sys

        def result(status):
            for row in self.data[1:]:
                row[2] = status
                if status == "N/A":
                    row[4] = "Reason: input absent"
            self.check()
            proc = subprocess.run(
                [sys.executable, ROOT / "tools/review.py", "check",
                 ROOT / "tests/scope.json", self.sheet],
                capture_output=True, text=True, check=False,
            )
            self.assertIn(status, proc.stdout)
            return proc.returncode

        self.assertEqual(result("PASS"), 0)
        for status in ("BLOCKED", "FAIL", "UNTESTED", "N/A"):
            self.assertEqual(result(status), 1)

    def test_scope_cannot_silently_drop_conditions(self):
        for extra in ("data", "fault", "expected"):
            case = self.scope["cases"][0] | {extra: False}
            with self.assertRaisesRegex(ValueError, extra):
                plan(self.scope | {"cases": [case]}, "en")
        with self.assertRaisesRegex(ValueError, "settings"):
            plan(self.scope | {"settings": "mobile"}, "en")

    def test_duplicate_keys_at_any_depth(self):
        from tools.review import unique_fields

        for raw in ('{"checks": [1, 2], "checks": [1]}', '{"cases":[{"id":"a","id":"b"}]}'):
            with self.assertRaisesRegex(ValueError, "duplicate key"):
                json.loads(raw, object_pairs_hook=unique_fields)

    def test_scope_cannot_be_its_own_proof(self):
        scope_path = self.root / "scope.json"
        scope_path.write_text(json.dumps(self.scope))
        self.data[1][5] = scope_path.name
        with self.sheet.open("w", newline="") as out:
            csv.writer(out).writerows(self.data)
        with self.assertRaisesRegex(ValueError, "evidence.*scope"):
            reconcile(self.rows, self.sheet, scope_path)

    def test_diagnostics_name_the_field_and_case(self):
        for index in (3, 4, 5, 6, 8, 10):
            old = self.data[1][index]
            self.data[1][index] = ""
            with self.assertRaisesRegex(ValueError, f"form-01.*{self.data[0][index]}"):
                self.check()
            self.data[1][index] = old

    def test_all_document_pairs(self):
        en, pl = (ROOT / "docs" / lang for lang in ("en", "pl"))
        self.assertEqual({p.name for p in en.glob("*.md")}, {p.name for p in pl.glob("*.md")})
        for page in en.glob("*.md"):
            first, second = page.read_text(), (pl / page.name).read_text()
            for pattern in (r"^#+ ", r"\d+", r"https?://[^)]+"):
                self.assertEqual(re.findall(pattern, first, re.M), re.findall(pattern, second, re.M), page)

    def test_incomplete_catalogue_cannot_shrink_a_review(self):
        import shutil
        from unittest.mock import patch

        shutil.copytree(ROOT / "docs", self.root / "docs")
        (self.root / "docs/en/accessibility.md").unlink()
        full = {"version": "1", "cases": self.scope["cases"], "scope": "full"}
        with patch("tools.review.ROOT", self.root):
            with self.assertRaisesRegex(ValueError, "A-1.1.1"):
                plan(full, "en")
            with self.assertRaisesRegex(ValueError, "A-1.1.1"):
                export(self.root / "out")
            self.assertFalse((self.root / "out").exists())

    def test_inspection_excludes_only_participant_checks(self):
        scope = {"version": "1", "cases": self.scope["cases"]}
        for lang in ("en", "pl"):
            full = plan(scope | {"scope": "full"}, lang)
            inspection = plan(scope | {"scope": "inspection"}, lang)
            self.assertEqual(len(inspection), 2 * 149)
            self.assertEqual(set(inspection), {pair for pair in full if not pair[1].startswith("USE-")})

    def test_scope_and_sheet_cannot_lose_matching_case(self):
        self.scope["cases"].pop()
        self.rows = plan(self.scope, "en")
        del self.data[3:]
        with self.assertRaisesRegex(ValueError, "plan_id"):
            self.check()

    def test_exclusion_requires_reason_and_a_pass_per_case(self):
        self.data[1][2] = "N/A"
        with self.assertRaisesRegex(ValueError, "Reason"):
            self.check()
        self.data[1][4] = "Powód: brak pola"
        self.assertEqual(self.check()["cases_without_pass"], 0)
        self.data[2][2] = "N/A"
        self.data[2][4] = "Reason: no input"
        self.assertEqual(self.check()["cases_without_pass"], 1)

    def test_participant_checks_cannot_be_excluded(self):
        self.rows = plan(self.scope | {"checks": ["USE-01"]}, "en")
        pair = next(iter(self.rows))
        self.data[1:] = [[*pair, "N/A", "Inspect", "Reason: no users", "proof-0.txt", *self.rows[pair], *([""] * len(NOTES))]]
        with self.assertRaisesRegex(ValueError, "participants"):
            self.check()
        self.data[1][2] = "BLOCKED"
        self.assertEqual(self.check()["BLOCKED"], 1)

    def test_repeated_evidence_requires_review(self):
        import io
        from contextlib import redirect_stderr

        self.data[1][5] = self.data[2][5]
        with redirect_stderr(io.StringIO()) as warnings:
            self.check()
        self.assertIn("2 rows share evidence", warnings.getvalue())

    def test_index_matches_source_and_skill_pairs(self):
        from tools.build_index import ASSETS, catalog

        self.assertEqual((ASSETS / "catalog.js").read_text(encoding="utf-8"), catalog())
        for file in ROOT.glob("skills/*/SKILL.md"):
            en, pl = file.read_text().split("## EN\n")[1].split("## PL\n")
            for pattern in (r"\d+", r"(?:en|pl)/([a-z]+\.md)", r"[A-Z]+-[\d.]+\b"):
                self.assertEqual(re.findall(pattern, en), re.findall(pattern, pl), file)

    def test_every_export_contains_the_full_reference_library(self):
        target = self.root / "portable"
        export(target)
        for folder in target.iterdir():
            for page in (ROOT / "docs").glob("*/*.md"):
                copied = folder / "references" / page.relative_to(ROOT / "docs")
                self.assertEqual(copied.read_bytes(), page.read_bytes())

    def test_anti_patterns_and_critique_are_portable(self):
        target = self.root / "skills"
        export(target)
        self.assertTrue((target / "t13-ui-critique/SKILL.md").is_file())
        for lang in ("en", "pl"):
            expected = {f"AP-{i:02}" for i in range(1, 21)}
            chapter = ROOT / f"docs/{lang}/antipatterns.md"
            self.assertEqual(set(re.findall(r"^\| (AP-\d+)", chapter.read_text(), re.M)), expected)
            for skill in target.iterdir():
                body = (skill / "SKILL.md").read_text()
                self.assertIn(f"references/{lang}/antipatterns.md", body)
                for key in re.findall(r"\bAP-\d+", body):
                    self.assertIn(key, expected)
            selected = plan(self.scope | {"checks": sorted(expected)}, lang)
            self.assertEqual(len(selected), 40)
            self.assertTrue(all(row[3:6] == rules(lang)[key] for (_, key), row in selected.items()))

    def test_partial_anti_pattern_export_leaves_no_folder(self):
        import shutil
        from unittest.mock import patch

        shutil.copytree(ROOT / "docs", self.root / "docs")
        (self.root / "docs/pl/antipatterns.md").unlink()
        with patch("tools.review.ROOT", self.root):
            with self.assertRaisesRegex(ValueError, "AP-01"):
                export(self.root / "bad")
            self.assertFalse((self.root / "bad").exists())

    def test_scoped_allocation_keeps_all_checks_and_rejects_lost_coverage(self):
        cases = self.scope["cases"]
        selected = self.scope["checks"]
        for broad in ("inspection", "full"):
            keys = [k for k in rules("pl") if broad == "full" or not k.startswith("USE-")]
            cases[0]["checks"] = keys[:-1]
            cases[1]["checks"] = keys[-1:]
            spec = {"scope": broad, "version": "build-3", "cases": cases}
            self.assertEqual(len(plan(spec, "pl")), len(keys))
            cases[1]["checks"] = selected
            with self.assertRaisesRegex(ValueError, "Unassigned"):
                plan(spec, "pl")
        for bad in ([], ["USE-01"], selected * 2):
            cases[0]["checks"] = bad
            with self.assertRaises(ValueError):
                plan(self.scope, "en")

    def test_local_checks_cannot_disappear_or_replace_a_standard_rule(self):
        local = {"test": "Activate", "expected": "Follows the brand", "proof": "Image pair"}
        self.scope["local"] = {"LOCAL-BRAND": local}
        with self.assertRaisesRegex(ValueError, "local"):
            plan(self.scope, "en")
        self.scope["checks"].append("LOCAL-BRAND")
        rows = plan(self.scope, "en")
        self.assertEqual(rows["form-01", "LOCAL-BRAND"][3:6], list(local.values()))
        self.assertEqual(rows["form-01", "LOCAL-BRAND"][-1], "1.1.0")
        self.scope["local"]["UX-01"] = local
        with self.assertRaisesRegex(ValueError, "local ID"):
            plan(self.scope, "en")

    def test_multiple_files_notes_and_local_delimiter(self):
        self.data[1][5] += "\nsecond.txt"
        self.data[1][-5:] = ["00:08", "Extra effort", "Move", "Repeat", "F1"]
        with self.assertRaisesRegex(ValueError, "evidence"):
            self.check()
        (self.root / "second.txt").write_text("After")
        for delimiter in (",", ";"):
            for quoting in (csv.QUOTE_MINIMAL, csv.QUOTE_ALL):
                with self.sheet.open("w", encoding="utf-8-sig", newline="") as out:
                    csv.writer(out, delimiter=delimiter, quoting=quoting).writerows(self.data)
                self.assertEqual(reconcile(self.rows, self.sheet)["PASS"], 4)

    def test_wrong_language_explains_how_to_check_the_plan(self):
        with self.assertRaisesRegex(ValueError, "--lang"):
            reconcile(plan(self.scope, "pl"), self.sheet)

    def test_exported_qa_can_plan_without_a_checkout(self):
        import subprocess
        import sys

        export(self.root / "standalone")
        folder = self.root / "standalone/t13-ui-qa"
        target = self.root / "standalone.csv"
        subprocess.run([sys.executable, folder / "scripts/review.py", "plan",
                        ROOT / "tests/scope.json", target], cwd=folder, check=True, capture_output=True)
        self.assertEqual(reconcile(self.rows, target)["UNTESTED"], 4)

    def test_documented_task_includes_the_saved_outcome(self):
        for lang in ("en", "pl"):
            guide = (ROOT / "docs" / lang / "guide.md").read_text()
            sample, local = [json.loads(block) for block in re.findall(r"```json\n(.*?)\n```", guide, re.S)]
            rows = plan(sample, lang)
            self.assertEqual({key for _, key in rows}, {"UX-01", "A-3.3.1", "A-3.3.3"})
            sample["local"] = local
            sample["checks"].extend(local)
            self.assertEqual(len(plan(sample, lang)), 4)
