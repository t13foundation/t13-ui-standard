"""Bundle the bilingual source for offline use. Run after a document or skill edit."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs/assets"


def catalog():
    data = {}
    for lang in ("pl", "en"):
        chapters = {
            path.stem: path.read_text(encoding="utf-8").strip()
            for path in sorted((ROOT / "docs" / lang).glob("*.md"))
        }
        skills = {}
        for file in sorted((ROOT / "skills").glob("*/SKILL.md")):
            text = file.read_text(encoding="utf-8")
            section = text.split("## " + lang.upper() + "\n", 1)[1].split("\n## ")[0]
            skills[file.parent.name.removeprefix("t13-ui-")] = section.strip()
        data[lang] = dict(docs=chapters, skills=skills)
    data["measure"] = (ROOT / "tools/measure.js").read_text(encoding="utf-8")
    data["license"] = (ROOT / "LICENSE").read_text(encoding="utf-8")
    return "const catalog = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"


if __name__ == "__main__":
    (ASSETS / "catalog.js").write_text(catalog(), encoding="utf-8")
