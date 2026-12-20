"""Fetch the official record of candidate ballots and print them for review: summary, initiator,
status and how each party voted. Use before adding a ballot to data/questions.json.

Usage: python scripts/review_ballots.py TERM MARK:TYPE:DATE [MARK:TYPE:DATE ...] > review.txt
       e.g. python scripts/review_ballots.py 14 722:FIN:2022-12-12 288:REJ:2020-12-14
Drafts are cached in data/raw/drafts/ (shared with fetch_drafts.py).
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build import RAW, faction_at, faction_periods, load  # noqa: E402
from fetch_votes import API, Limiter  # noqa: E402

DESC = {"FIN": "Lõpphääletus", "REJ": "Tagasi lükkamine"}
SYM = {"POOLT": "+", "VASTU": "-", "ERAPOOLETU": "0", "EI_HAALETANUD": "."}
PARTIES = ["REF", "E200", "SDE", "ISA", "KESK", "EKRE", "VABA", "IND"]


def main(term, specs):
    raw = RAW / str(term)
    index = load(raw / "index.json")
    by_key = {(v["relatedDraft"]["mark"], v["description"], v["startDateTime"][:10]): v
              for v in index if v.get("relatedDraft")}
    wanted = {}
    for spec in specs:
        mark, typ, day = spec.split(":")
        v = by_key.get((int(mark), DESC[typ], day))
        if v is None:
            print(f"!! {spec}: no such ballot in term {term}")
            continue
        wanted[v["uuid"]] = (spec, v)

    split = defaultdict(lambda: defaultdict(Counter))
    for m in load(raw / "members.json"):
        periods = faction_periods(load(raw / "members" / f"{m['uuid']}.json"), term)
        for v in load(raw / "member_votes" / f"{m['uuid']}.json"):
            if v["uuid"] in wanted and v["decision"]["code"] in SYM:
                split[v["uuid"]][faction_at(periods, v["startDateTime"][:10])][SYM[v["decision"]["code"]]] += 1

    api = Limiter()
    drafts = RAW / "drafts"
    drafts.mkdir(exist_ok=True)
    for uuid, (spec, v) in wanted.items():
        duuid = v["relatedDraft"]["uuid"]
        path = drafts / f"{duuid}.json"
        if not path.exists():
            path.write_text(json.dumps(api.get(f"{API}/volumes/drafts/{duuid}"), ensure_ascii=False), encoding="utf-8")
        d = load(path)
        status = d.get("activeDraftStatus")
        status = status.get("code") if isinstance(status, dict) else status
        ini = ", ".join(i.get("name", "?") for i in d.get("initiators") or [])
        s = split[uuid]
        print(f"=== {spec}  {v.get('inFavor')}-{v.get('against')}  status: {status}")
        print(f"    TITLE: {' '.join((d.get('title') or '').split())}")
        print(f"    BY: {ini[:150]}")
        print("    VOTES: " + "  ".join(f"{f}:{s[f]['+']}/{s[f]['-']}/{s[f]['0']}/{s[f]['.']}" for f in PARTIES if f in s))
        print(f"    INTRO: {' '.join((d.get('introduction') or '(none)').split())}")
        print()


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2:])
