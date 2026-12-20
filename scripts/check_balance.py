"""Sanity checks on site/data.json, replicating the scoring in site/app.js.

1. Wording balance: someone who agrees with every statement (a "yes-sayer") should score about
   the same with every party. Checked for the main wordings, the alternative wordings, and on
   average over random tests (each test picks one wording per statement at random).
2. Accuracy: simulated voters who lean towards one party (answering "pigem", with some neutral
   answers) should get that party first.
3. How much attributing votes to MPs' current party (instead of their faction at the time)
   moves each party's positions.
4. Real MPs: each MP who sat in one faction the whole time and is still in that party "takes" the
   test with their own votes; is their own party first? The MP is left out of their party's
   position. This is the least circular accuracy check (the personas in 2 are built from the
   party positions themselves).

Usage: python scripts/check_balance.py
"""
import json
import random
import statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "site" / "data.json").read_text(encoding="utf-8"))
P = [p for p in ["REF", "E200", "SDE", "ISA", "KESK", "EKRE", "ERK"] if p in D["parties"] and D["running"][p] != "no"]  # only parties the quiz ranks; ERK drops out below
TERM_WEIGHT = {15: 1, 14: 0.75, 13: 0.5}
REJ_WEIGHT = 0.5
# as in app.js: a party with fewer members who voted than FEW_MPS gets no result of its own;
# its members count for the faction they were in at the time
FEW_MPS = 8
SIZE = {}
for m in D["members"]:
    if m.get("party"):
        SIZE[m["party"]] = SIZE.get(m["party"], 0) + 1
SMALL = {p for p, n in SIZE.items() if n < FEW_MPS}
CURRENT = {m["uuid"]: m["party"] for m in D["members"] if m.get("party") in D["parties"] and m["party"] not in SMALL}


def bpos(code, b):
    v = {"POOLT": 1, "VASTU": -1, "ERAPOOLETU": 0}.get(code)
    if v is None and code == "EI_HAALETANUD":
        v = -1 if b.get("nonvoteAgainst") else 0
    if v is None:
        return None
    return v if b["agree"] == "for" else -v


def positions(current_party=True, mps=None, exclude=None):
    pos = {}
    for q in D["questions"]:
        acc = {}
        for b in q["ballots"]:
            ballot = D["ballots"][b["uuid"]]
            per = {}
            for uuid, (code, fac) in ballot["votes"].items():
                p = bpos(code, b)
                party = (CURRENT.get(uuid) if current_party else None) or (fac if fac in D["parties"] and fac not in SMALL else None)
                if p is not None and party and uuid != exclude:
                    per.setdefault(party, []).append(p)
                    if mps is not None:
                        mps.setdefault(party, set()).add(uuid)
            w = (REJ_WEIGHT if b["type"] == "REJ" else 1) * TERM_WEIGHT.get(ballot["term"], 1)
            for f, a in per.items():
                acc.setdefault(f, []).append((st.mean(a), w))
        pos[q["id"]] = {f: sum(x * w for x, w in a) / sum(w for _, w in a) for f, a in acc.items()}
    return pos


SPLIT = 0.33  # as in app.js: a position counts only as for (+1), against (-1) or split (0)
direction = lambda p: 1 if p > SPLIT else -1 if p < -SPLIT else 0


def score(canon, pos, f):
    """canon: {qid: answer in the main statement's direction}. As match(..., {noRecord: true}) in
    app.js: a statement where the party has no record counts as no position (50%)."""
    num = sum(a * direction(pos[q][f]) for q, a in canon.items() if a and f in pos[q])
    den = sum(abs(a) for q, a in canon.items() if a)
    n = sum(1 for q, a in canon.items() if a and f in pos[q])
    return (num / den + 1) / 2 if n else None


def winners(canon, pos, parties):
    """parties sharing the top score (a tie between n parties counts 1/n in the checks)"""
    sc = {g: round(score(canon, pos, g) or .5, 9) for g in parties}
    top = max(sc.values())
    return [g for g in parties if sc[g] == top], sc


mps = {}
pos = positions(True, mps)
P = [f for f in P if mps.get(f)]
MAIN = P
print("MPs per party:", {f: len(mps.get(f, ())) for f in P}, "| folded into factions:", sorted(SMALL))
qs = D["questions"]
TOPIC = {q["id"]: q["topic"] for q in qs}
TOPIC_SIZE = {t: list(TOPIC.values()).count(t) for t in set(TOPIC.values())}
SMALL_TOPIC, WEIGHT_CAP = 5, 1.5
GAPS = {}
for q in qs:
    d = [direction(pos[q["id"]].get(f, 0)) for f in P]
    GAPS[q["id"]] = [abs(a - b) for i, a in enumerate(d) for b in d[i + 1:]]


def pick(keys, n, rng):
    """n statement ids out of keys, chosen as in pickQuestions() in app.js"""
    by = {}
    for k in keys:
        by.setdefault(TOPIC[k] if TOPIC_SIZE[TOPIC[k]] >= SMALL_TOPIC else "small", []).append(k)
    size = {t: len(v) for t, v in by.items()}
    taken = {t: rng.random() for t in by}
    out, apart = [], [0] * len(GAPS[qs[0]["id"]])
    while len(out) < n and any(by.values()):
        t = min((t for t in by if by[t]), key=lambda t: taken[t] / size[t])
        least = min(apart)
        w = [(0.1 + sum(g / (1 + a - least) for g, a in zip(GAPS[k], apart))) ** 2 for k in by[t]]
        cap = WEIGHT_CAP * st.mean(w)
        k = rng.choices(by[t], [min(x, cap) for x in w])[0]
        by[t].remove(k)
        taken[t] += 1
        out.append(k)
        apart = [a + g for a, g in zip(apart, GAPS[k])]
    return out


ALL = [q["id"] for q in qs]
flip = {q["id"]: [False] + [v["flip"] for v in q.get("variants", [])] for q in qs}

print("\n1. Yes-sayer (strongly agrees with every wording shown), % per party")
fmt = lambda d: "  ".join(f"{f} {d[f]:.0f}" for f in P)
main = {f: (score({q["id"]: 1 for q in qs}, pos, f) or .5) * 100 for f in P}
alt = {f: (score({q["id"]: (-1 if flip[q["id"]][-1] else 1) for q in qs}, pos, f) or .5) * 100 for f in P}
print("   main wordings:        ", fmt(main), f"  (spread {max(main.values()) - min(main.values()):.1f})")
print("   alternative wordings: ", fmt(alt), f"  (spread {max(alt.values()) - min(alt.values()):.1f})")
rng = random.Random(7)
sums = {f: [] for f in P}
for _ in range(2000):
    canon = {q: (-1 if rng.choice(flip[q]) else 1) for q in pick(ALL, 30, rng)}
    for f in P:
        s = score(canon, pos, f)
        if s is not None:
            sums[f].append(s * 100)
avg = {f: st.mean(v) for f, v in sums.items()}
print("   random 30-statement tests, mean:", fmt(avg), f"  (spread {max(avg.values()) - min(avg.values()):.1f})")

print("\n2. Moderate supporters ('pigem' in their party's direction, 20% neutral), 30 random statements, main ranking")
print("   realistic: neutral where the party itself was split (|position| <= 0.33)")
print("   forced:    always takes the party's side, even where it was split (a harsher test)")
PERSONAS = {
    "realistic": lambda p, r: 0 if p is None or abs(p) <= .33 or r.random() < .2 else .5 * (1 if p > 0 else -1),
    "forced": lambda p, r: 0 if p is None or r.random() < .2 else .5 * (1 if p > 0 else -1),
}
for f in MAIN:
    out = []
    for name, persona in PERSONAS.items():
        rng = random.Random(1)
        first, gaps = 0, []
        for _ in range(300):
            canon = {q: persona(pos[q].get(f), rng) for q in pick(ALL, 30, rng)}
            win, sc = winners(canon, pos, MAIN)
            first += (f in win) / len(win)
            gaps.append((max(sc.values()) - min(sc.values())) * 100)
        out.append(f"{name} {first / 3:3.0f}% (spread {st.mean(gaps):.0f})")
    print(f"   {f:5s} own party first: " + "   ".join(out))

print("\n3. Current party vs faction at the time: mean |change| in party position per statement (scale −1…1)")
old = positions(False)
for f in P:
    ch = [abs(pos[q][f] - old[q][f]) for q in pos if f in pos[q] and f in old[q]]
    new_only = sum(1 for q in pos if f in pos[q] and f not in old[q])
    big = sorted(((abs(pos[q][f] - old[q][f]), q) for q in pos if f in pos[q] and f in old[q]), reverse=True)[:2]
    print(f"   {f:5s} mean {st.mean(ch) if ch else 0:.3f}  statements only via current members: {new_only:2d}  largest: "
          + ", ".join(f"{q} {d:.2f}" for d, q in big))

print("\n4. Real MPs answering with their own votes (left out of their party's position): own party first %")
FACS = {}
for b in D["ballots"].values():
    for uuid, (code, fac) in b["votes"].items():
        FACS.setdefault(uuid, set()).add(fac)
test = [u for u, f in CURRENT.items() if f in MAIN and FACS.get(u, set()) == {f}]
mpq = {}
for q in qs:
    for b in q["ballots"]:
        ballot = D["ballots"][b["uuid"]]
        w = (REJ_WEIGHT if b["type"] == "REJ" else 1) * TERM_WEIGHT.get(ballot["term"], 1)
        for u in test:
            v = ballot["votes"].get(u)
            p = bpos(v[0], b) if v else None
            if p is not None:
                mpq.setdefault(u, {}).setdefault(q["id"], []).append((p, w))
answers = {u: {q: direction(sum(p * w for p, w in a) / sum(w for _, w in a)) for q, a in mpq.get(u, {}).items()} for u in test}
test = [u for u in test if sum(1 for a in answers[u].values() if a) >= 25]
print("   MPs tested (one faction all along, >= 25 statements with a clear vote):",
      {f: sum(1 for u in test if CURRENT[u] == f) for f in MAIN})
CLOSE, TIEBREAK_MAX, TIEBREAK_MIN_PAIR = 0.04, 5, 10  # as in app.js
BALLOT_DIR = {}  # per statement: each vote's party directions (D.ballotParty in app.js)
for q in qs:
    rows = []
    for b in q["ballots"]:
        per = {}
        for uuid, (code, fac) in D["ballots"][b["uuid"]]["votes"].items():
            p = bpos(code, b)
            party = CURRENT.get(uuid) or (fac if fac in D["parties"] and fac not in SMALL else None)
            if p is not None and party:
                per.setdefault(party, []).append(p)
        rows.append({f: direction(st.mean(v)) for f, v in per.items()})
    BALLOT_DIR[q["id"]] = rows


def vote_gap(q, a, b):
    """as voteGap() in app.js: largest direction gap on a vote both parties took part in"""
    return max((abs(r[a] - r[b]) for r in BALLOT_DIR[q] if a in r and b in r), default=0)


PAIR_OPPOSITE = {}


def tie_break(canon, loo, rng, ans):
    """As startTieBreak() in app.js: while the top two are less than CLOSE apart, ask a statement not yet
    asked on which they voted differently in the same vote (opposite directions first), but only for
    pairs that voted in opposite directions on at least TIEBREAK_MIN_PAIR statements. The MP's answer
    is their own vote; a statement they did not vote on counts as skipped. Returns the number asked."""
    asked = 0
    while asked < TIEBREAK_MAX:
        _, sc = winners(canon, loo, MAIN)
        (a, sa), (b, sb) = sorted(sc.items(), key=lambda x: -x[1])[:2]
        if sa - sb >= CLOSE:
            break
        key = tuple(sorted((a, b)))
        if key not in PAIR_OPPOSITE:
            PAIR_OPPOSITE[key] = sum(vote_gap(q, a, b) == 2 for q in BALLOT_DIR)
        if PAIR_OPPOSITE[key] < TIEBREAK_MIN_PAIR:
            break
        pool = [(vote_gap(q, a, b), q) for q in BALLOT_DIR if q not in canon]
        pool = [x for x in pool if x[0] > 0]
        if not pool:
            break
        best = max(d for d, _ in pool)
        q = rng.choice(sorted(q for d, q in pool if d == best))
        canon[q] = ans.get(q, 0)
        asked += 1
    return asked


LOO = {u: positions(exclude=u) for u in test}
for label, size, tb in [("all their statements", None, False), ("15-statement tests", 15, False),
                        ("15 + tie-breakers", 15, True), ("30-statement tests", 30, False), ("30 + tie-breakers", 30, True)]:
    rng, rng_tb = random.Random(3), random.Random(103)  # same statement samples with and without tie-breakers
    hit, miss, near, extra = {f: [0.0, 0] for f in MAIN}, {}, [], []
    for u in test:
        f, loo = CURRENT[u], LOO[u]
        keys = sorted(q for q, a in answers[u].items() if a)
        for _ in range(1 if size is None else 20):
            canon = {q: answers[u][q] for q in (keys if size is None else pick(keys, size, rng))}
            if tb:
                extra.append(tie_break(canon, loo, rng_tb, answers[u]))
            win, sc = winners(canon, loo, MAIN)
            top2 = sorted(sc.values(), reverse=True)[:2]
            near.append(top2[0] - top2[1] < CLOSE)
            hit[f][0] += (f in win) / len(win); hit[f][1] += 1
            for g in win:
                if g != f:
                    miss[(f, g)] = miss.get((f, g), 0.0) + 1 / len(win)
    tot = sum(h[0] for h in hit.values()) / sum(h[1] for h in hit.values()) * 100
    top = ", ".join(f"{a}->{b} {n:.0f}" for (a, b), n in sorted(miss.items(), key=lambda x: -x[1])[:2])
    more = f", avg extra {st.mean(extra):.1f}" if tb else ""
    print(f"   {label:21s} total {tot:3.0f}% | " + "  ".join(f"{f} {h[0] / h[1] * 100:3.0f}" for f, h in hit.items())
          + f" | near ties {st.mean(near) * 100:2.0f}%{more} | top misses: {top}")
