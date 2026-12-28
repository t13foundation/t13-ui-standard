"""Plan a review, reconcile observations or export portable skills. Requires 3.10+."""

import argparse
import csv
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("case", "rule", "status", "steps", "observation", "evidence")
STATES = ("PASS", "FAIL", "BLOCKED", "N/A", "UNTESTED")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rules(lang):
    result = {}
    for page in sorted((ROOT / "docs" / lang).glob("*.md")):
        for line in page.read_text(encoding="utf-8").splitlines():
            if not line.startswith("| ") or line.startswith("| ID "):
                continue
            key, *spec = [cell.strip() for cell in line.strip("|").split("|")]
            require(re.fullmatch(r"[A-Z]+-[0-9.]+", key) and key not in result, key)
            require(len(spec) == 3 and all(spec), line)
            result[key] = spec
    require(result, lang)
    return result


def plan(scope, lang):
    catalog = rules(lang)
    require(scope["scope"] in ("full", "focused"), "scope")
    require(isinstance(scope["version"], str) and scope["version"].strip(), "version")
    selected = list(catalog) if scope["scope"] == "full" else scope["checks"]
    if scope["scope"] == "full":
        require("checks" not in scope, "full / checks")
    require(isinstance(selected, list) and selected and len(set(selected)) == len(selected), "checks")
    require(isinstance(scope["cases"], list) and scope["cases"], "cases")
    rows = {}
    for case in scope["cases"]:
        for field in ("id", "task", "setup"):
            require(isinstance(case[field], str) and case[field].strip(), field)
        for key in selected:
            pair = case["id"], key
            require(key in catalog and pair not in rows, pair)
            rows[pair] = [scope["version"], case["task"], case["setup"], *catalog[key]]
    return rows


def prepare(rows, path):
    with path.open("x", encoding="utf-8", newline="") as out:
        writer = csv.writer(out)
        writer.writerow((*FIELDS, "version", "task", "setup", "test", "expected", "proof"))
        for pair, spec in rows.items():
            writer.writerow((*pair, "UNTESTED", "", "", "", *spec))


def reconcile(rows, path):
    counts = Counter()
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source)
        require(next(reader, []) == [*FIELDS, "version", "task", "setup", "test", "expected", "proof"], "CSV")
        for case, key, status, steps, note, proof, *spec in reader:
            pair = case, key
            require(pair in rows and pair not in seen and rows[pair] == spec, pair)
            seen.add(pair)
            require(status in STATES, pair)
            if status != "UNTESTED":
                require(steps.strip() and note.strip(), pair)
            if status in ("PASS", "FAIL", "N/A"):
                file = (path.parent / proof).resolve()
                require(proof.strip() and file.is_relative_to(path.parent.resolve()), pair)
                require(file != path.resolve() and file.is_file() and file.stat().st_size, pair)
            counts[status] += 1
    counts["UNTESTED"] += len(rows) - len(seen)
    return counts


def export(dest):
    require(not dest.exists(), dest)
    dest.mkdir(parents=True)
    for skill in sorted((ROOT / "skills").glob("t13-ui-*")):
        target = dest / skill.name
        target.mkdir()
        text = (skill / "SKILL.md").read_text(encoding="utf-8")
        for ref in set(re.findall(r"\.\./\.\./docs/([a-z]+/[a-z]+\.md)", text)):
            out = target / "references" / ref
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / "docs" / ref, out)
        (target / "SKILL.md").write_text(text.replace("../../docs/", "references/").replace("../../tools/", "scripts/"), encoding="utf-8")
        if "../../tools/measure.js" in text:
            (target / "scripts").mkdir()
            shutil.copyfile(ROOT / "tools/measure.js", target / "scripts/measure.js")
        shutil.copyfile(ROOT / "LICENSE", target / "LICENSE")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["export", "plan", "check"])
    parser.add_argument("path", type=Path)
    parser.add_argument("sheet", type=Path, nargs="?")
    parser.add_argument("--lang", choices=["en", "pl"], default="en")
    args = parser.parse_args()
    if args.action == "export":
        export(args.path)
        return 0
    require(args.sheet, "CSV")
    scope = json.loads(args.path.read_text(encoding="utf-8"))
    rows = plan(scope, args.lang)
    if args.action == "plan":
        prepare(rows, args.sheet)
        print(len(rows))
        return 0
    counts = reconcile(rows, args.sheet)
    print(scope["scope"], len(rows), {k: counts[k] for k in STATES})
    return int(not counts["PASS"] or counts["PASS"] + counts["N/A"] != len(rows))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, OSError, csv.Error) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
