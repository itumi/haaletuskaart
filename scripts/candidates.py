"""List contested Riigikogu votes on bills that no statement uses yet, with the official record of each
bill and how each faction voted, for review in batches.

A vote is "contested" when at least MIN_SIDE MPs voted on each side. Only final votes (Lõpphääletus)
and motions to reject (Tagasi lükkamine) are considered; budgets are skipped (they are pure
coalition-vs-opposition votes).

Usage: python scripts/candidates.py otsus > data/review/cand_otsus.txt     (Riigikogu decisions and statements)
       python scripts/candidates.py seadus 1-100 > data/review/cand_seadus_1.txt   (laws, items 1-100)
       python scripts/candidates.py seadus after:2022-04-14 > ...   (next 100 bills first voted after that day)
Bill records are cached in data/raw/drafts/ (shared with fetch_drafts.py).
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build import RAW, faction_at, faction_periods, load  # noqa: E402
from fetch_votes import API, Limiter  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TYPES = {"Lõpphääletus": "FIN", "Tagasi lükkamine": "REJ"}
SYM = {"POOLT": "+", "VASTU": "-", "ERAPOOLETU": "0", "EI_HAALETANUD": "."}
ORDER = ["REF", "E200", "SDE", "ISA", "KESK", "EKRE", "VABA", "IND"]
MIN_SIDE = 10


def kind(title):
    if "eelarve" in title.lower():
        return "eelarve"
    if title.startswith(("Riigikogu otsus", "Riigikogu avaldus", "Riigikogu pöördumine")):
        return "otsus"
    return "seadus"


def used_drafts():
    data = load(ROOT / "site" / "data.json")
    return {b["draftUrl"].rstrip("/").split("/")[-1] for b in data["ballots"].values() if b.get("draftUrl")}


def main(want, rng=None):
    used = used_drafts()
    cands = []  # (term, vote)
    for term in (13, 14, 15):
        for v in load(RAW / str(term) / "index.json"):
            d = v.get("relatedDraft")
            if (v["type"]["code"] != "AVALIK" or v.get("description") not in TYPES or not d
                    or min(v.get("inFavor", 0), v.get("against", 0)) < MIN_SIDE or d["uuid"] in used
                    or kind(d.get("title", "")) != want):
                continue
            cands.append((term, v))
    cands.sort(key=lambda x: x[1]["startDateTime"])
    # group the votes of one bill together
    bills = defaultdict(list)
    for term, v in cands:
        bills[v["relatedDraft"]["uuid"]].append((term, v))
    items = list(bills.items())
    if rng and rng.startswith("after:"):
        # continue a review after the last bill already read (by the date of its first vote);
        # positions shift whenever reviewed bills get used, dates do not
        day = rng.split(":", 1)[1]
        items = [it for it in items if it[1][0][1]["startDateTime"][:10] > day][:100]
        rng = None
    elif rng:
        a, b = map(int, rng.split("-"))
        items = items[a - 1:b]
    print(f"# {want}: {len(bills)} unused bills with contested votes; showing {len(items)}", file=sys.stderr)

    wanted = {v["uuid"]: term for _, vs in items for term, v in vs}
    split = defaultdict(lambda: defaultdict(Counter))
    for term in (13, 14, 15):
        raw = RAW / str(term)
        if not any(t == term for t in wanted.values()):
            continue
        for m in load(raw / "members.json"):
            periods = faction_periods(load(raw / "members" / f"{m['uuid']}.json"), term)
            for v in load(raw / "member_votes" / f"{m['uuid']}.json"):
                if v["uuid"] in wanted and v["decision"]["code"] in SYM:
                    split[v["uuid"]][faction_at(periods, v["startDateTime"][:10])][SYM[v["decision"]["code"]]] += 1

    api = Limiter()
    drafts = RAW / "drafts"
    drafts.mkdir(exist_ok=True)
    for n, (duuid, vs) in enumerate(items, 1 + (int(rng.split("-")[0]) - 1 if rng else 0)):
        path = drafts / f"{duuid}.json"
        if not path.exists():
            path.write_text(json.dumps(api.get(f"{API}/volumes/drafts/{duuid}"), ensure_ascii=False), encoding="utf-8")
        d = load(path)
        status = d.get("activeDraftStatus")
        status = status.get("code") if isinstance(status, dict) else status
        ini = ", ".join(i.get("name", "?") for i in d.get("initiators") or [])
        print(f"### {n}. {' '.join((d.get('title') or vs[0][1]['relatedDraft']['title']).split())}")
        print(f"    status: {status} | by: {ini[:160]}")
        for term, v in vs:
            s = split[v["uuid"]]
            print(f"    {term} {v['relatedDraft']['mark']}:{TYPES[v['description']]}:{v['startDateTime'][:10]}  "
                  f"{v.get('inFavor')}-{v.get('against')}  "
                  + "  ".join(f"{f}:{s[f]['+']}/{s[f]['-']}/{s[f]['0']}/{s[f]['.']}" for f in ORDER if f in s))
        print(f"    INTRO: {' '.join((d.get('introduction') or '(none)').split())}")
        print()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
