"""Search term-XV ballots and show how each faction voted. Use it to pick ballots for new questions.

Usage: python scripts/find_ballots.py [--term 14] automaks julgeolekumaks   (default term 15)
Prints: date, type (FIN = Lõpphääletus, REJ = Tagasi lükkamine), mark, title,
        then per faction  for/against/abstain/not-voting  as  +/-/0/.
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build import FACTIONS, RAW, faction_at, load  # noqa: E402

TYPES = {"Lõpphääletus": "FIN", "Tagasi lükkamine": "REJ"}
SYM = {"POOLT": "+", "VASTU": "-", "ERAPOOLETU": "0", "EI_HAALETANUD": "."}


def main(terms, term=15):
    raw = RAW / str(term)
    index = load(raw / "index.json")
    hits = [v for v in index if v.get("relatedDraft") and v["description"] in TYPES
            and any(t.lower() in v["relatedDraft"]["title"].lower() for t in terms)]
    if not hits:
        print("no matching ballots")
        return
    split = defaultdict(lambda: defaultdict(Counter))
    wanted = {v["uuid"]: v["startDateTime"][:10] for v in hits}
    for m in load(raw / "members.json"):
        det = load(raw / "members" / f"{m['uuid']}.json")
        periods = sorted(
            (FACTIONS[f["name"]], (f.get("membership") or {}).get("startDate"), (f.get("membership") or {}).get("endDate"))
            for ms in det.get("memberships", []) if ms.get("membershipNumber") == term
            for f in ms.get("factions", []) if f["name"] in FACTIONS)
        for v in load(raw / "member_votes" / f"{m['uuid']}.json"):
            if v["uuid"] in wanted and v["decision"]["code"] in SYM:
                split[v["uuid"]][faction_at(periods, wanted[v["uuid"]])][SYM[v["decision"]["code"]]] += 1
    for v in hits:
        d = v["relatedDraft"]
        print(f"{v['startDateTime'][:10]} {TYPES[v['description']]} {d['mark']:>4}  {' '.join(d['title'].split())[:100]}")
        print("      " + "  ".join(f"{f}:{c['+']}/{c['-']}/{c['0']}/{c['.']}" for f, c in sorted(split[v["uuid"]].items(), key=lambda x: str(x[0]))))


if __name__ == "__main__":
    args = sys.argv[1:]
    term = 15
    if args[:1] == ["--term"]:
        term, args = int(args[1]), args[2:]
    main(args or [""], term)
