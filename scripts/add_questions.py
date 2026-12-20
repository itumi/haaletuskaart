"""Append reviewed statements to data/questions.json from a JSON batch file.

Each batch item has the same shape as a question in questions.json (id, topic, axis, pole, et, en,
info, means, context, variants, ballots). Items whose id already exists are replaced.

Usage: python scripts/add_questions.py data/review/batch_otsus.json
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = {"id", "topic", "axis", "pole", "et", "en", "info", "means", "context", "variants", "ballots"}


def main(path):
    qpath = ROOT / "data" / "questions.json"
    q = json.loads(qpath.read_text(encoding="utf-8"))
    batch = json.loads(Path(path).read_text(encoding="utf-8"))
    ids = {x["id"]: i for i, x in enumerate(q["questions"])}
    for item in batch:
        missing = REQUIRED - set(item)
        assert not missing, (item.get("id"), missing)
        assert item["topic"] in q["topics"], item["topic"]
        assert item["axis"] is None or item["axis"] in {a["id"] for a in q["axes"]}, item["axis"]
        assert item["variants"] and all({"et", "en", "flip"} <= set(v) for v in item["variants"]), item["id"]
        if item["id"] in ids:
            q["questions"][ids[item["id"]]] = item
        else:
            q["questions"].append(item)
    qpath.write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(batch)} statements added/updated; {len(q['questions'])} in total")


if __name__ == "__main__":
    main(sys.argv[1])
