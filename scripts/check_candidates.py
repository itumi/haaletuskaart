"""Checks the comparison of people (MPs and candidates) in site/app.js, on site/data.json.

1. Missing votes: hide part of the votes of MPs with a nearly full record and see which score stays
   closest to the one from their full record: own votes only, own votes filled in with their party's
   position (what the site does), or the party's position alone.
2. Attention: in simulated tests, how the places in "MPs who voted most like you" split between MPs
   with few and many votes on record. An even split is 25% per quartile.

Usage: python scripts/check_candidates.py
"""
import json
import math
import random
import statistics as st
from collections import Counter
from pathlib import Path

D = json.loads((Path(__file__).resolve().parent.parent / "site" / "data.json").read_text(encoding="utf-8"))
TERM_WEIGHT, REJ_WEIGHT, FEW_MPS, MIN_OVERLAP, PLACES = {15: 1, 14: .75, 13: .5}, .5, 8, .25, 10  # as in app.js
Q = {q["id"]: q for q in D["questions"]}
M = {m["uuid"]: m for m in D["members"]}
SIZE = Counter(m["party"] for m in M.values() if m.get("party"))
PARTY = {u: m["party"] for u, m in M.items() if m.get("party") in D["parties"] and SIZE[m["party"]] >= FEW_MPS}
LISTED = {c["uuid"]: c["party"] for c in D["candidates"]["candidates"] if c["uuid"]}
FILL = {u: LISTED.get(u) or M[u].get("party") for u in M}  # whose position fills in a missing vote
direction = lambda p: 1 if p > .33 else -1 if p < -.33 else 0


def ballot_pos(code, b):
    v = {"POOLT": 1, "VASTU": -1, "ERAPOOLETU": 0}.get(code)
    if code == "EI_HAALETANUD":
        v = -1 if b.get("nonvoteAgainst") else 0
    return None if v is None else v if b["agree"] == "for" else -v


def weighted(acc):
    return {k: direction(sum(p * w for p, w in a) / sum(w for _, w in a)) for k, a in acc.items()}


def party_pos(q, leave_out=None):
    acc = {}
    for b in q["ballots"]:
        ballot, per = D["ballots"][b["uuid"]], {}
        w = (REJ_WEIGHT if b["type"] == "REJ" else 1) * TERM_WEIGHT[ballot["term"]]
        for u, (code, fac) in ballot["votes"].items():
            p, party = ballot_pos(code, b), PARTY.get(u) or (fac if fac in D["parties"] and SIZE[fac] >= FEW_MPS else None)
            if p is not None and party and u != leave_out:
                per.setdefault(party, []).append(p)
        for f, a in per.items():
            acc.setdefault(f, []).append((st.mean(a), w))
    return weighted(acc)


def person_pos(q):
    acc = {}
    for b in q["ballots"]:
        ballot = D["ballots"][b["uuid"]]
        w = (REJ_WEIGHT if b["type"] == "REJ" else 1) * TERM_WEIGHT[ballot["term"]]
        for u, (code, _) in ballot["votes"].items():
            if (p := ballot_pos(code, b)) is not None:
                acc.setdefault(u, []).append((p, w))
    return weighted(acc)


OWN = {i: person_pos(q) for i, q in Q.items()}
PARTIES = {i: party_pos(q) for i, q in Q.items()}


def score(answers, pos):
    """answers {qid: answer}; pos(qid) -> -1, 0 or 1. 0-100."""
    den = sum(abs(a) for a in answers.values())
    return (sum(a * pos(i) for i, a in answers.items()) / den + 1) * 50 if den else None


def respondent(rng, ids, base):
    """an MP's own votes, with a quarter of the answers changed at random"""
    return {i: OWN[i].get(base) if OWN[i].get(base) and rng.random() > .25 else rng.choice([-1, -.5, .5, 1]) for i in ids}


rng = random.Random(3)
records = Counter(u for i in Q for u in OWN[i])
full = [u for u in PARTY if records[u] >= .8 * len(Q) and M[u]["active"]]
loo = {u: {i: party_pos(q, u) for i, q in Q.items()} for u in full}
print(f"1. Average error in points against the full-record score ({len(full)} MPs with >= 80% of statements)")
for keep in (0, .1, .25, .5, .75):
    err = {"own only": [], "filled in": [], "party only": []}
    for _ in range(250):
        ans = respondent(rng, rng.sample(list(Q), 30), rng.choice(full))
        for u in full:
            ids = {i: a for i, a in ans.items() if u in OWN[i]}
            party = lambda i: loo[u][i].get(PARTY[u], 0)
            truth = score(ids, lambda i: OWN[i][u])
            known = {i for i in ids if rng.random() < keep}
            own = score({i: ans[i] for i in known}, lambda i: OWN[i][u])
            if own is not None:
                err["own only"].append(abs(own - truth))
            err["filled in"].append(abs(score(ans, lambda i: OWN[i][u] if i in known else party(i)) - truth))
            err["party only"].append(abs(score(ans, party) - truth))
    print(f"   {keep * 100:3.0f}% of votes known: " + "  ".join(f"{k} {st.mean(v):4.1f}" for k, v in err.items() if v))

print(f"\n2. Share of the {PLACES} places by votes on record, quartiles from least to most (even = 25 each)")
print("   simulated voters: supporters of a random party who answer a third of the statements at random")


def supporter(ids, party):
    return {i: PARTIES[i].get(party) if PARTIES[i].get(party) and rng.random() > 1 / 3 else rng.choice([-1, -.5, .5, 1]) for i in ids}


def rank(ans, pool, fill):
    """fill: the site's method; otherwise the earlier one (own votes only, on at least 60% of the answers)"""
    rows = []
    for u in pool:
        own = {i: a for i, a in ans.items() if u in OWN[i]}
        if len(own) >= max(3, math.ceil(len(ans) * (MIN_OVERLAP if fill else .6))):
            rows.append((score(ans if fill else own, lambda i: OWN[i][u] if u in OWN[i] else PARTIES[i].get(FILL[u], 0)), len(own), u))
    return sorted(rows, reverse=True)


running = [p for p in SIZE if D["running"].get(p) != "no" and SIZE[p] >= FEW_MPS]
for name, pool in (("current MPs", [u for u in M if M[u]["active"]]), ("all MPs", list(M))):
    order = sorted(pool, key=lambda u: records[u])
    quartile = {u: min(3, i * 4 // len(order)) for i, u in enumerate(order)}
    for size in (15, 30, len(Q)):
        voters = [supporter(rng.sample(list(Q), size), rng.choice(running)) for _ in range(300)]
        for method, fill in (("own votes only", False), ("filled in", True)):
            places, eligible = Counter(), set()
            for ans in voters:
                rows = rank(ans, pool, fill)
                eligible |= {u for *_, u in rows}
                places.update(quartile[u] for *_, u in rows[:PLACES])
            total = sum(places.values())
            print(f"   {name}, {size:3d} statements, {method:14s}: " + " ".join(f"{places[k] / total * 100:3.0f}" for k in range(4))
                  + f"   never listed for lack of votes: {len(pool) - len(eligible)} of {len(pool)}")
