"""Plan a review, reconcile observations or export portable skills. Requires 3.10+."""

import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STANDARD = "1.1.0"
NOTES = ("location", "impact", "correction", "retest", "finding")
FIELDS = ("case", "rule", "status", "steps", "observation", "evidence")
DETAILS = ("version", "task", "setup", "test", "expected", "proof", "plan_id", "standard")
STATES = ("PASS", "FAIL", "BLOCKED", "N/A", "UNTESTED")

SKILLS = {
    "design", "critique", "implementation", "qa", "accessibility-qa", "content-qa",
    "responsive-qa", "system-qa", "usability-qa", "visual-qa",
}

# A partial checkout must never silently shrink a full review.
GROUP_SIZES = {
    "UX": 10, "USE": 3, "TYPE": 6, "VIS": 9, "LAY": 6,
    "UI": 20, "FLOW": 10, "COPY": 4, "SYS": 4, "NAT": 5, "AP": 20,
}
WEB_CRITERIA = """
1.1.1 1.2.1 1.2.2 1.2.3 1.2.4 1.2.5 1.3.1 1.3.2 1.3.3 1.3.4 1.3.5
1.4.1 1.4.2 1.4.3 1.4.4 1.4.5 1.4.10 1.4.11 1.4.12 1.4.13
2.1.1 2.1.2 2.1.4 2.2.1 2.2.2 2.3.1 2.4.1 2.4.2 2.4.3 2.4.4
2.4.5 2.4.6 2.4.7 2.4.11 2.5.1 2.5.2 2.5.3 2.5.4 2.5.7 2.5.8
3.1.1 3.1.2 3.2.1 3.2.2 3.2.3 3.2.4 3.2.6 3.3.1 3.3.2 3.3.3 3.3.4
3.3.7 3.3.8 4.1.2 4.1.3
"""
REQUIRED = {f"A-{number}" for number in WEB_CRITERIA.split()} | {
    f"{group}-{number:02d}"
    for group, size in GROUP_SIZES.items()
    for number in range(1, size + 1)
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rules(lang):
    result = {}
    library = ROOT / ("references" if (ROOT / "SKILL.md").is_file() else "docs")
    for page in sorted((library / lang).glob("*.md")):
        for line in page.read_text(encoding="utf-8").splitlines():
            if not line.startswith("| ") or line.startswith("| ID "):
                continue
            key, *spec = [cell.strip() for cell in line.strip("|").split("|")]
            require(re.fullmatch(r"[A-Z]+-[0-9.]+", key) and key not in result, key)
            require(len(spec) == 3 and all(spec), line)
            result[key] = spec
    missing = REQUIRED - result.keys()
    require(not missing, f"{lang}: missing checks / brak prób: {sorted(missing)}")
    require(not (result.keys() - REQUIRED), f"{lang}: unexpected checks / nadmiarowe próby")
    return result


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"JSON: duplicate key / powtórzony klucz: {key}")
        result[key] = value
    return result


def fields(obj, allowed):
    require(isinstance(obj, dict), "JSON: object required / wymagany obiekt")
    unknown = set(obj) - set(allowed)
    require(not unknown, f"JSON: unknown fields / nieznane pola: {sorted(unknown)}")


def plan(scope, lang):
    fields(scope, ("scope", "version", "cases", "checks", "local"))
    catalog = rules(lang)
    require(scope["scope"] in ("full", "focused", "inspection"), "scope")
    require(isinstance(scope["version"], str) and scope["version"].strip(), "version")
    local = scope.get("local", {})
    require(isinstance(local, dict), "local")
    for key, spec in local.items():
        require(re.fullmatch(r"LOCAL-[A-Z0-9-]+", key), f"local ID: {key}")
        fields(spec, ("test", "expected", "proof"))
        values = [spec[k] for k in ("test", "expected", "proof")]
        require(all(isinstance(v, str) and v.strip() for v in values), key)
        catalog[key] = values
    if scope["scope"] == "focused":
        selected = scope["checks"]
    else:
        require("checks" not in scope, "full, inspection / checks")
        selected = [k for k in catalog if scope["scope"] == "full" or not k.startswith("USE-")]
    require(isinstance(selected, list) and selected and len(set(selected)) == len(selected), "checks")
    require(set(selected) <= catalog.keys(), f"checks: {sorted(set(selected) - catalog.keys())}")
    require(local.keys() <= set(selected), "Include every local check / uwzględnij wszystkie próby lokalne")
    require(isinstance(scope["cases"], list) and scope["cases"], "cases")
    # Bind rows to the agreed allocation, including cases removed from both inputs.
    plan_id = hashlib.sha256(json.dumps([STANDARD, scope, lang, selected], sort_keys=True).encode()).hexdigest()
    rows, case_ids, covered = {}, set(), set()
    for case in scope["cases"]:
        fields(case, ("id", "task", "setup", "checks"))
        for field in ("id", "task", "setup"):
            require(isinstance(case[field], str) and case[field].strip(), field)
        name = case["id"]
        require(name.strip() == name and name not in case_ids, f"id: {name}")
        case_ids.add(name)
        assigned = case.get("checks", selected)
        require(isinstance(assigned, list) and assigned and len(set(assigned)) == len(assigned),
                f"{name}: checks")
        for key in assigned:
            require(key in selected, f"{name}: checks: {key}")
            covered.add(key)
            rows[name, key] = [scope["version"], case["task"], case["setup"], *catalog[key], plan_id, STANDARD]
    missing = set(selected) - covered
    require(not missing, f"Unassigned checks / nieprzypisane próby: {sorted(missing)}")
    return rows


def prepare(rows, path):
    if path.exists():
        raise FileExistsError(f"{path}: choose a new file / wybierz nowy plik")
    with path.open("x", encoding="utf-8", newline="") as out:
        writer = csv.writer(out)
        writer.writerow((*FIELDS, *DETAILS, *NOTES))
        for pair, spec in rows.items():
            writer.writerow((*pair, "UNTESTED", "", "", "", *spec, *([""] * len(NOTES))))


def reconcile(rows, path, scope_path=None):
    counts = Counter()
    seen = set()
    passed = set()
    evidence = Counter()
    with path.open(encoding="utf-8-sig", newline="") as source:
        header = source.readline()
        for delimiter in (",", ";"):
            try:
                if next(csv.reader([header], strict=True, delimiter=delimiter)) == [*FIELDS, *DETAILS, *NOTES]:
                    break
            except csv.Error:
                continue
        else:
            raise ValueError("CSV: use a 1.1 plan / użyj planu 1.1")
        reader = csv.reader(source, strict=True, delimiter=delimiter)
        for record in reader:
            require(len(record) == len(FIELDS) + len(DETAILS) + len(NOTES), f"CSV: line / wiersz {reader.line_num + 1}")
            case, key, status, steps, note, proof, *spec = record[:-len(NOTES)]
            pair = case, key
            tag = f"{case} / {key}"
            require(pair in rows, f"{tag}: outside scope / poza zakresem")
            require(pair not in seen, f"{tag}: duplicate row / powtórzony wiersz")
            if spec[DETAILS.index("plan_id")] != rows[pair][DETAILS.index("plan_id")]:
                raise ValueError(f"{tag}: plan_id changed / zmiana pola plan_id. "
                                 "Check scope and --lang / sprawdź zakres i --lang (pl, en)")
            for name, actual, planned in zip(DETAILS, spec, rows[pair]):
                require(actual == planned, f"{tag}: {name} changed / zmiana pola {name}")
            seen.add(pair)
            require(status in STATES, f"{tag}: status")
            if status != "UNTESTED":
                require(steps.strip(), f"{tag}: steps")
                require(note.strip(), f"{tag}: observation")
            if status == "PASS":
                passed.add(case)
            if status == "N/A":
                require(not key.startswith("USE-"), f"{tag}: USE requires participants / potrzebni uczestnicy")
                require(note.startswith(("Reason: ", "Powód: ")) and note.split(":", 1)[1].strip(),
                        f"{tag}: N/A — Reason: … / Powód: …")
            if status in ("PASS", "FAIL", "N/A"):
                msg = f"{tag}: evidence / dowód"
                files = set()
                require(proof.strip(), f"{msg}: missing / brak")
                for item in proof.splitlines():
                    require(item.strip() and not Path(item).is_absolute(), f"{msg}: relative path / ścieżka względna")
                    file = (path.parent / item).resolve()
                    require(file.is_relative_to(path.parent.resolve()), f"{msg}: outside folder / poza katalogiem")
                    require(file.is_file() and file.stat().st_size, f"{msg}: missing or empty / brak pliku lub pusty plik")
                    require(not file.samefile(path), f"{msg}: report / raport")
                    if scope_path is not None:
                        require(not file.samefile(scope_path), f"{msg}: scope / zakres")
                    files.add(file)
                evidence.update(files)
            counts[status] += 1
    counts["UNTESTED"] += len(rows) - len(seen)
    for file, uses in evidence.items():
        if uses > 1:
            print(f"{file.name}: {uses} rows share evidence / wspólny dowód. Verify each / sprawdź każdy wiersz.", file=sys.stderr)
    counts["cases_without_pass"] = len({case for case, _ in rows} - passed)
    return counts


def export(dest):
    require(not (ROOT / "SKILL.md").is_file(), "Export from repository / eksportuj z repozytorium")
    require(not dest.exists(), f"{dest}: choose a new folder / wybierz nowy folder")
    for lang in ("en", "pl"):
        rules(lang)
    sources = sorted((ROOT / "skills").glob("t13-ui-*"))
    require({s.name for s in sources} == {"t13-ui-" + name for name in SKILLS},
            "Incomplete skill set / niepełny zestaw skilli")
    files = {ROOT / "LICENSE", ROOT / "tools/measure.js", ROOT / "tools/review.py"}
    files.update(folder / "SKILL.md" for folder in sources)
    for lang in ("en", "pl"):
        for name in ("guide", "audit", "why", "antipatterns", "principles", "foundations",
                     "patterns", "components", "accessibility", "platforms"):
            files.add(ROOT / "docs" / lang / f"{name}.md")
    for file in files:
        require(file.is_file() and file.stat().st_size, str(file))
    dest.mkdir(parents=True)
    for skill in sources:
        target = dest / skill.name
        target.mkdir()
        text = (skill / "SKILL.md").read_text(encoding="utf-8")
        for source in files:
            if source.is_relative_to(ROOT / "docs"):
                out = target / "references" / source.relative_to(ROOT / "docs")
                out.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, out)
        (target / "SKILL.md").write_text(text.replace("../../docs/", "references/").replace("../../tools/", "scripts/"), encoding="utf-8")
        if "../../tools/measure.js" in text:
            (target / "scripts").mkdir()
            shutil.copyfile(ROOT / "tools/measure.js", target / "scripts/measure.js")
        if skill.name == "t13-ui-qa":
            (target / "scripts").mkdir(exist_ok=True)
            shutil.copyfile(ROOT / "tools/review.py", target / "scripts/review.py")
        shutil.copyfile(ROOT / "LICENSE", target / "LICENSE")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["export", "plan", "check"])
    parser.add_argument("path", type=Path)
    parser.add_argument("sheet", type=Path, nargs="?")
    parser.add_argument("--lang", choices=["en", "pl"], default="en")
    args = parser.parse_args()
    if args.action == "export":
        require(args.sheet is None, "export: destination only / tylko katalog docelowy")
        export(args.path)
        return 0
    require(args.sheet, "Supply the CSV path after the scope / podaj ścieżkę CSV po zakresie")
    scope = json.loads(args.path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
    rows = plan(scope, args.lang)
    if args.action == "plan":
        prepare(rows, args.sheet)
        print(len(rows))
        return 0
    counts = reconcile(rows, args.sheet, args.path)
    print(scope["scope"], len(rows), {k: counts[k] for k in STATES})
    if counts["cases_without_pass"]:
        print("Cases without PASS / przypadki bez PASS:", counts["cases_without_pass"])
    if counts["N/A"]:
        print("Verify exclusions / sprawdź wyłączenia:", counts["N/A"])
    print("Structure only. Review evidence and local rules. / Tylko struktura. Sprawdź dowody i reguły lokalne.")
    return int(bool(counts["cases_without_pass"]) or counts["PASS"] + counts["N/A"] != len(rows))


if __name__ == "__main__":
    # A legacy output encoding must not turn a valid result into an input error.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, OSError, csv.Error) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
