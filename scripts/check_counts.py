"""Compare every vote count in the texts ("55 poolt- ja 24 vastuhäälega") with the official votes behind the
statement, and check that the Estonian and English texts contain the same numbers. Run after build.py.

Usage: python scripts/check_counts.py
"""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "site" / "data.json").read_text(encoding="utf-8"))
COUNT = re.compile(r"(\d+)\s*poolt(?:-\s*ja|,| ja)?\s*(\d+)\s*vastu")


def numbers(text):
    text = re.sub(r"24-hour|round-the-clock", "", text)
    return Counter(re.findall(r"\d+", re.sub(r"(?<=\d)[\s,.](?=\d{3}\b)", "", text)))


checked = problems = 0
for q in D["questions"]:
    votes = set()
    for b in q["ballots"]:
        c = Counter(v[0] for v in D["ballots"][b["uuid"]]["votes"].values())
        votes.add((c["POOLT"], c["VASTU"]))
    for field in ("info", "context"):
        et, en = ((q.get(field) or {}).get(lang, "") for lang in ("et", "en"))
        for m in COUNT.finditer(et):
            checked += 1
            if (int(m[1]), int(m[2])) not in votes:
                problems += 1
                print(f"{q['id']} {field}: '{m[0]}' is not a vote listed for this statement")
        if numbers(et) != numbers(en):
            problems += 1
            print(f"{q['id']} {field}: numbers differ, only ET {dict(numbers(et) - numbers(en))}, only EN {dict(numbers(en) - numbers(et))}")
print(f"{checked} vote counts checked, {problems} problems")
