"""Build site/data.json from raw Riigikogu data + data/questions.json.

For every question ballot: the official bill record (summary, initiators, procedure status),
the official totals, and each MP's decision with their faction at the time of the vote.
Scoring happens in the browser (site/app.js); see the methodology page for the rules.

Fails if: a ballot does not resolve to exactly one vote, the per-MP votes do not add up to the
official totals, or a ballot's bill has no official summary (unless marked titleOnly).
"""
import json
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

FACTIONS = {
    "Eesti Reformierakonna fraktsioon": "REF",
    "Eesti Konservatiivse Rahvaerakonna fraktsioon": "EKRE",
    "Eesti Keskerakonna fraktsioon": "KESK",
    "Eesti 200 fraktsioon": "E200",
    "Sotsiaaldemokraatliku Erakonna fraktsioon": "SDE",
    "Isamaa fraktsioon": "ISA",
    "Fraktsiooni mittekuuluvad Riigikogu liikmed": "IND",
    # earlier terms: IRL was renamed Isamaa in 2018; Vabaerakond no longer exists (kept, but not scored as a party)
    "Isamaa ja Res Publica Liidu fraktsioon": "ISA",
    "Eesti Vabaerakonna fraktsioon": "VABA",
}
PARTY_INFO = {
    "REF": {"name": "Eesti Reformierakond", "short": "Reform", "color": "#FFDD00"},
    "EKRE": {"name": "Eesti Konservatiivne Rahvaerakond", "short": "EKRE", "color": "#0A3C82"},
    "KESK": {"name": "Eesti Keskerakond", "short": "Kesk", "color": "#007B5F"},
    "E200": {"name": "Eesti 200", "short": "E200", "color": "#2C3E8F"},
    "SDE": {"name": "Sotsiaaldemokraatlik Erakond", "short": "SDE", "color": "#E10600"},
    "ISA": {"name": "Isamaa", "short": "Isamaa", "color": "#00AEEF"},
    # no Riigikogu faction, but MPs who are members now (see fetch_parties.py)
    "ERK": {"name": "Erakond ERK", "short": "ERK", "color": "#7A5C3E"},
}
# registered parties none of whose members has voted in the Riigikogu in the downloaded terms
NO_VOTES = {"PAREM": ("Erakond Parempoolsed", "Parempoolsed"), "ROH": ("Erakond Eestimaa Rohelised", "Rohelised"),
            "ERVA": ("Eesti Rahvusliberaalid - Vabaerakond", "Vabaerakond"), "VASAK": ("Eesti Vasakliit", "Vasakliit"),
            "KOOS": ("KOOS Erakond", "KOOS"), "RUE": ("Rahva Ühtsuse Erakond", "RÜE")}
DISTRICTS = ["Tallinna Haabersti, Põhja-Tallinn ja Kristiine", "Tallinna Kesklinn, Lasnamäe ja Pirita",
             "Tallinna Mustamäe ja Nõmme", "Harju- ja Raplamaa", "Hiiu-, Lääne- ja Saaremaa", "Lääne-Virumaa", "Ida-Virumaa",
             "Järva- ja Viljandimaa", "Jõgeva- ja Tartumaa", "Tartu linn", "Võru-, Valga- ja Põlvamaa", "Pärnumaa"]
DESC = {"FIN": "Lõpphääletus", "REJ": "Tagasi lükkamine"}


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def faction_at(periods, day):
    for code, start, end in periods:
        if start <= day and (end is None or day < end):
            return code
    # someone who left their faction on the vote day itself, with no new faction yet, still voted as a member
    for code, start, end in periods:
        if start <= day == end:
            return code
    return None


def faction_periods(detail, term):
    periods = []
    for ms in detail.get("memberships", []):
        if ms.get("membershipNumber") != term:
            continue
        for f in ms.get("factions", []):
            code = FACTIONS.get(f["name"])
            mm = f.get("membership") or {}
            if code:
                periods.append((code, mm.get("startDate"), mm.get("endDate")))
    return sorted(periods, key=lambda p: p[1] or "")


def term_complete(d):
    """A term is used only once every MP's voting record is downloaded."""
    if not (d / "members.json").exists():
        return False
    return all((d / "member_votes" / f"{m['uuid']}.json").exists() for m in load(d / "members.json"))


def clean(s):
    return " ".join((s or "").split())


def main():
    terms = sorted((int(d.name) for d in RAW.iterdir() if d.is_dir() and d.name.isdigit() and term_complete(d)), reverse=True)
    print("terms:", terms)
    index = [dict(v, term=t) for t in terms for v in load(RAW / str(t) / "index.json")]
    qdef = load(ROOT / "data" / "questions.json")
    drafts = {d["uuid"]: d for d in (load(f) for f in (RAW / "drafts").glob("*.json"))}
    membership = load(RAW / "party_membership.json") if (RAW / "party_membership.json").exists() else {}

    by_key = defaultdict(list)
    for v in index:
        if v.get("relatedDraft"):
            by_key[(v["relatedDraft"]["mark"], v["description"], v["startDateTime"][:10])].append(v)

    ballots = {}
    for q in qdef["questions"]:
        for b in q["ballots"]:
            hits = by_key.get((b["mark"], DESC[b["type"]], b["date"]), [])
            if len(hits) != 1:
                raise SystemExit(f"{q['id']}: ballot {b['mark']} {b['type']} {b['date']} matched {len(hits)} votings")
            v = hits[0]
            draft = drafts.get(v["relatedDraft"]["uuid"])
            if draft is None:
                raise SystemExit(f"{q['id']}: no draft record for {b['mark']}, run fetch_drafts.py")
            intro = clean(draft.get("introduction"))
            if not intro and not b.get("titleOnly"):
                raise SystemExit(f"{q['id']}: bill {b['mark']} has no official summary; verify and mark titleOnly")
            status = draft.get("activeDraftStatus")
            b["uuid"] = v["uuid"]
            ballots[v["uuid"]] = {
                "uuid": v["uuid"], "term": v["term"], "date": b["date"], "type": b["type"], "mark": b["mark"],
                "title": clean(draft.get("title") or v["relatedDraft"]["title"]),
                "note": b.get("note"), "intro": intro,
                "initiators": [i.get("name") for i in draft.get("initiators") or [] if i.get("name")],
                "status": status.get("code") if isinstance(status, dict) else status,
                "draftUrl": f"https://www.riigikogu.ee/tegevus/eelnoud/eelnou/{v['relatedDraft']['uuid']}/",
                "totals": {"for": v.get("inFavor"), "against": v.get("against"),
                           "neutral": v.get("neutral"), "notVoting": v.get("abstained")},
                "votes": {},
            }

    members = {}
    for term in terms:
        for m in load(RAW / str(term) / "members.json"):
            det = load(RAW / str(term) / "members" / f"{m['uuid']}.json")
            periods = faction_periods(det, term)
            votes = {v["uuid"]: v["decision"]["code"] for v in load(RAW / str(term) / "member_votes" / f"{m['uuid']}.json")}
            for uuid, b in ballots.items():
                if b["term"] == term and uuid in votes:
                    b["votes"][m["uuid"]] = [votes[uuid], faction_at(periods, b["date"])]
            if m["uuid"] in members:  # newest term first; older terms only add history
                members[m["uuid"]]["factionHistory"] += [{"f": p[0], "from": p[1], "to": p[2]} for p in periods]
                members[m["uuid"]]["terms"].append(term)
                continue
            current = next((p[0] for p in periods if p[2] is None), periods[-1][0] if periods else None)
            district = next((h["electoralDistrict"]["value"] for h in m.get("electoralDistrictHistory", [])
                             if h.get("membership") == term), None)
            members[m["uuid"]] = {
                "uuid": m["uuid"], "name": m["fullName"], "active": m.get("active", False) and term == terms[0],
                "faction": current if term == terms[0] else None,
                "factionHistory": [{"f": p[0], "from": p[1], "to": p[2]} for p in periods],
                "district": district, "terms": [term],
                # party the MP belongs to today (Business Register); None if not a member of any party
                "party": (membership.get(m["uuid"]) or {}).get("party"),
                "partyJoined": (membership.get(m["uuid"]) or {}).get("joined"),
                "photo": f"img/{m['uuid']}.jpg" if (ROOT / "site" / "img" / f"{m['uuid']}.jpg").exists() else None,
                "url": f"https://www.riigikogu.ee/riigikogu/koosseis/riigikogu-liikmed/saadik/{m['uuid']}/",
            }
    members = list(members.values())
    for m in members:
        m["factionHistory"].sort(key=lambda h: h["from"] or "")

    # per-MP histories must add up to the official ballot totals
    for b in ballots.values():
        codes = [c for c, _ in b["votes"].values()]
        got = (codes.count("POOLT"), codes.count("VASTU"))
        want = (b["totals"]["for"], b["totals"]["against"])
        if got != want:
            raise SystemExit(f"totals mismatch on {b['date']} {b['title'][:60]}: rebuilt {got}, official {want}")
        missing = [u for u, (code, fac) in b["votes"].items() if fac is None and code in ("POOLT", "VASTU")]
        if missing:
            print(f"warning: {len(missing)} voters without faction on {b['date']} {b['title'][:50]}")

    # 2027: who runs, announced candidates (linked to their own votes by name), party funding
    status = load(ROOT / "data" / "parties_2027.json")["status"]
    cands = load(ROOT / "data" / "candidates.json")
    by_name = defaultdict(list)
    for m in members:
        by_name[m["name"].lower()].append(m["uuid"])
    for c in cands["candidates"]:
        hits = by_name.get(c["name"].lower(), [])
        if len(hits) > 1:
            raise SystemExit(f"candidate {c['name']} matches {len(hits)} MPs")
        c["uuid"] = hits[0] if hits else None
        if not 1 <= c["d"] <= len(DISTRICTS) or c["src"] not in cands["sources"]:
            raise SystemExit(f"bad district or source: {c}")

    out = {
        "districts": DISTRICTS, "candidates": cands, "funding": load(ROOT / "data" / "funding.json"),
        "running": {p: s[0] for p, s in status.items()},
        "generated": max(v["startDateTime"] for v in index)[:10],
        "source": "Riigikogu avaandmed (api.riigikogu.ee), CC BY-SA 3.0",
        "axes": qdef["axes"], "topics": qdef["topics"], "questions": qdef["questions"],
        "ballots": ballots, "members": members, "parties": PARTY_INFO, "noVoteParties": {c: {"name": n, "short": x} for c, (n, x) in NO_VOTES.items()},
        "membershipDate": date.fromtimestamp((RAW / "party_membership.json").stat().st_mtime).isoformat() if membership else None,
    }
    (ROOT / "site").mkdir(exist_ok=True)
    (ROOT / "site" / "data.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(qdef['questions'])} questions, {len(ballots)} ballots, {len(members)} members, "
          f"{sum(1 for m in members if m['photo'])} photos")


if __name__ == "__main__":
    main()
