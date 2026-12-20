# Hääletuskaart

Quiz for the 2027 Riigikogu election that matches your answers against how parties and MPs **actually voted** in the Riigikogu, not against their promises. Uses the XV (2023–2026), XIV (2019–2023) and XIII (2015–2019) parliaments; older votes count less.

## Layout

| Path | What |
|---|---|
| `data/questions.json` | The statements. Each one maps to Riigikogu ballots and says whether "agree" means voting for or against. `info` is the neutral explanation shown during the quiz (no party names, and worded so it fits both directions); `context` says who proposed what and is shown with the results. `variants` are other wordings with the same meaning (`flip: true` = the opposite direction). `means` says what agreeing / disagreeing with the main wording means in practice (swapped automatically for flipped wordings). |
| `data/raw/<term>/` | Downloaded votes per parliament (13, 14, 15). `data/raw/drafts/` holds official bill records. |
| `data/review/` | Audit trail: the candidate ballots that were reviewed against their official summaries, including rejected ones. |
| `scripts/fetch_votes.py 15 14 13` | Downloads ballots, MPs (with faction history) and every MP's voting record per term. ~10 minutes per term. |
| `scripts/fetch_drafts.py` | Downloads the official record (summary, initiators, procedure status) of every bill used in the questions. |
| `scripts/fetch_parties.py` | Matches every MP to the party they belong to today, using the party member lists in the Business Register (ariregister.rik.ee), by name and date of birth. Only MP matches are stored (`data/raw/party_membership.json`). Re-run before publishing, and after the 2027 lists close. |
| `scripts/fetch_photos.py` | Downloads MP photos once into `site/img/` (160 px), so the site never hotlinks the rate-limited API. |
| `scripts/build.py` | Resolves question ballots, checks the rebuilt totals against the official ones, requires an official summary for every bill (or an explicit `titleOnly`), writes `site/data.json`. Only uses terms whose download is complete. |
| `scripts/find_ballots.py [--term 14] word` | Search ballots by title and see each faction's for/against/abstain/not-voting. |
| `scripts/review_ballots.py TERM MARK:TYPE:DATE ...` | Prints candidate ballots with their official summary, initiator, status and party split, for review before adding them. |
| `scripts/check_balance.py` | Re-runs the wording-balance and accuracy simulations on `site/data.json` (see below). |
| `scripts/candidates.py otsus` / `seadus after:YYYY-MM-DD` | Lists contested votes (at least 10 MPs on each side) on bills no statement uses yet, with the official summary and party split, 100 bills at a time. Used for the full review of 2015–2026 (see below). |
| `scripts/add_questions.py file.json` | Adds reviewed statements from a batch file to `data/questions.json` (checks the required fields). |
| `site/` | Static site (no build step, no backend). All scoring runs in the browser. |

## Update the data

```bash
python scripts/fetch_votes.py 15
python scripts/fetch_drafts.py
python scripts/fetch_photos.py
python scripts/fetch_parties.py
python scripts/build.py
python scripts/check_balance.py
```

`fetch_votes.py` skips MPs it already has. To refresh a term's voting records, delete `data/raw/<term>/member_votes/` first. Older terms don't change.

When adding a question: find ballots with `find_ballots.py`, print them with `review_ballots.py`, read the official summary (and the explanatory memorandum if the summary is ambiguous), and write the statement, `info`, `means` and `context` only from what the sources say. `info` must read correctly for both wordings. Add one variant wording. A flipped variant must be the exact opposite with no third option left over ("should stay" / "should be abolished" is fine; "should be stricter" / "is strict enough" is not, because someone who wants it looser would be misread). Then run `build.py` and `check_balance.py`.

API limit (riigikogu.ee/avaandmed): **1 request/second per IP**, enforced on arrival time. The fetchers send at 1.05s and back off slightly on a 429. Don't run two of them at once.

## How the votes were chosen

All 5,225 public votes of 2015–2026 were downloaded. Most are procedural or nearly unanimous. The 900 contested final votes and motions to reject (752 bills) were all read by their official summaries (`data/review/cand_*.txt`), and each bill was either attached to an existing statement as extra evidence, turned into a new statement, or skipped (procedural, appointments, budgets, bundles of unrelated changes, or no clear political meaning). Batches of near-identical obstruction bills (e.g. dozens of opposition tax-cut bills in January 2024) are represented by one vote each, so a single campaign cannot outweigh years of other votes. The added statements are in `data/review/batch_*.json`.

## Scoring and checks

- Match = Σ(answer × party position) / Σ|answer|, mapped to 0–100%. "Neutral" answers carry no weight.
- A vote counts for the party the MP belongs to **today** (Business Register), so party switchers' old votes go to their new party. MPs in no party today count for the faction they were in at the time.
- A party with fewer than 8 members who ever voted in the Riigikogu (now: ERK, 4 MPs) gets no result of its own; its members count for the faction they sat in when they voted. In simulation, a handful of individual votes is more extreme than a faction average and pulled Isamaa supporters towards such a party about 20% of the time.
- Motions to reject count half; XIV votes count 0.75 and XIII 0.5.
- Priorities: the area picked as most important counts ×2, the second ×1.5.
- Each test shows one of two wordings per statement at random; flipped wordings have the answer reversed before scoring.
- **Wording balance** (`check_balance.py`): someone who agrees with every statement should score about the same with every party. With 116 statements, a yes-sayer scores 49–52% with every main party on average over random tests. Most statements have an exact-opposite second wording, which cancels the tilt.
- **Accuracy** (`check_balance.py`): the main check uses real MPs. Every MP who sat in one faction the whole time and is still in that party answers the test with their own votes (left out of the party's position). In 30-statement tests their own party comes first 87% of the time: Kesk and EKRE 100, E200, SDE 90, Isamaa 89, Reform 75 (most misses go to E200, its 2023–2025 coalition partner that voted almost identically). Party positions count only by direction (for / against / split at ±0.33, the labels the results page shows), and a statement where none of a party's current members voted counts as "no position" (50%). The previous formula also counted how uniformly a party voted and skipped statements a party had no record on; it got 74% (Reform 55, SDE 61), because it favoured uniform parties and E200, which was judged only on its coalition years.
- **Tie-breakers**: if the top two parties are less than 4 points apart, the quiz asks up to 5 extra statements where the two voted differently in the same vote (`TIEBREAK_MAX`). Only for pairs that voted in opposite directions on at least 10 statements (`TIEBREAK_MIN_PAIR`); Reform and E200 did so on 4, and every looser rule we tried moved real Reform MPs to E200 (era differences, or one E200 MP's votes from another party). Paired over 8 seeds: 15-statement tests 83 → 84%, 30-statement 86.5 → 87%; no party loses on average.
- **All registered parties** are listed on the results page; the 7 without a result (too few MPs, or none who voted in 2015–2026) say why. The party register had exactly 13 registered parties on 2026-10-04.
- Both the formula and the weights were chosen by simulating respondents on the real data (strong partisans, moderates, mixed views). See the methodology page on the site.

## Run locally

```bash
python -m http.server 8765 --directory site
```

When changing `site/style.css`, `site/app.js` or `site/data.json`, bump the `?v=` numbers in `site/index.html` (and the `data.json?v=` in `app.js`) so browsers don't use a cached copy.

The quiz-time explanation ("Mida see tähendab?") must stay neutral: no party names, and bill links are labelled from the ballot `note` with any bracketed part removed (some notes name the proposing party).

## Data licence

Riigikogu open data, CC BY-SA 3.0. Attribution is shown in the site footer.
