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
| `data/parties_2027.json` | Whether each registered party runs in 2027 (yes / no / unclear), with a source. Parties marked `no` are not ranked. |
| `data/candidates_announced.json`, `scripts/fetch_candidates.py` | Candidates announced before the official lists: Reform's from its own site, the others entered by hand with dated sources. Writes `data/candidates.json`. **After 26 January 2027 replace with the official lists from valimised.ee.** Not candidate lists for this election: `isamaa.ee/ringkonnad` (2019) and `parempoolsed.ee/vabadust/kandidaadid` (2024 European Parliament). |
| `scripts/fetch_funding.py` | Party income by category and the largest donors since 2023 from the party funding watchdog (erjk.ee). Adds up every quarterly report and stops if it differs from ERJK's yearly totals. Donors' birth dates are never stored. |
| `scripts/fetch_photos.py` | Downloads MP photos once into `site/img/` (160 px), so the site never hotlinks the rate-limited API. |
| `scripts/build.py` | Resolves question ballots, checks the rebuilt totals against the official ones, requires an official summary for every bill (or an explicit `titleOnly`), writes `site/data.json`. Only uses terms whose download is complete. |
| `scripts/find_ballots.py [--term 14] word` | Search ballots by title and see each faction's for/against/abstain/not-voting. |
| `scripts/review_ballots.py TERM MARK:TYPE:DATE ...` | Prints candidate ballots with their official summary, initiator, status and party split, for review before adding them. |
| `scripts/check_counts.py` | Compares every vote count in the texts with the official votes, and the numbers in the Estonian and English texts with each other. |
| `scripts/check_balance.py` | Re-runs the wording-balance and accuracy simulations on `site/data.json` (see below). |
| `scripts/check_candidates.py` | Checks how people with few votes on record are scored (see below). |
| `scripts/candidates.py otsus` / `seadus after:YYYY-MM-DD` | Lists contested votes (at least 10 MPs on each side) on bills no statement uses yet, with the official summary and party split, 100 bills at a time. Used for the full review of 2015–2026 (see below). |
| `scripts/check_status.py` | Lists bills used as evidence that were passed but are not law (refused by the President, still waiting, voted down). Their explanations must say so. |
| `scripts/law_text.py "<act>" YYYY-MM-DD` | Downloads the text of an act in force on a given day from Riigi Teataja. Use it for every claim about what the law says now. |
| `scripts/add_questions.py file.json` | Adds reviewed statements from a batch file to `data/questions.json` (checks the required fields). |
| `site/` | Static site (no build step, no backend). All scoring runs in the browser. |

## Update the data

```bash
python scripts/fetch_votes.py 15
python scripts/fetch_drafts.py
python scripts/fetch_photos.py
python scripts/fetch_parties.py
python scripts/fetch_candidates.py
python scripts/fetch_funding.py
python scripts/build.py
python scripts/check_balance.py
python scripts/check_candidates.py
```

`fetch_votes.py` adds votes cast since each MP's last downloaded one and always refreshes member details. Wait for it to finish before running `fetch_parties.py`, which reads those details. Older terms don't change.

When adding a question: find ballots with `find_ballots.py`, print them with `review_ballots.py`, read the official summary (and the explanatory memorandum if the summary is ambiguous), and write the statement, `info`, `means` and `context` only from what the sources say. `info` must read correctly for both wordings. Add one variant wording. A flipped variant must be the exact opposite with no third option left over ("should stay" / "should be abolished" is fine; "should be stricter" / "is strict enough" is not, because someone who wants it looser would be misread). Then run `build.py` and `check_balance.py`.

API limits (riigikogu.ee/avaandmed): 1 request/second per IP and 12 per minute per path; voting records cover at most one year per request (a longer period returns HTTP 418). `fetch_votes.py` respects all three. Don't run two fetchers at once.

## How the votes were chosen

All 5,225 public votes of 2015–2026 were downloaded. Most are procedural or nearly unanimous. The 900 contested final votes and motions to reject (752 bills) were all read by their official summaries (`data/review/cand_*.txt`), and each bill was either attached to an existing statement as extra evidence, turned into a new statement, or skipped (procedural, appointments, budgets, bundles of unrelated changes, or no clear political meaning). Batches of near-identical obstruction bills (e.g. dozens of opposition tax-cut bills in January 2024) are represented by one vote each, so a single campaign cannot outweigh years of other votes. The added statements are in `data/review/batch_*.json`.

In December 2026 the votes of 1 October – 17 December were reviewed the same way (`cand_*_2026-12.txt`, `update_2026-12.py`): 10 votes went to existing statements and 10 new statements were added. Two explanations were corrected because the bills they described had become law. Check this after every refresh: `fetch_drafts.py` re-downloads bills that were still in progress.

## Scoring and checks

- Match = Σ(answer × party position) / Σ|answer|, mapped to 0–100%. "Neutral" answers carry no weight.
- A vote counts for the party the MP belongs to **today** (Business Register), so party switchers' old votes go to their new party. MPs in no party today count for the faction they were in at the time.
- A party with fewer than 8 members who ever voted in the Riigikogu (now: ERK, 4 MPs) gets no result of its own; its members count for the faction they sat in when they voted. In simulation, a handful of individual votes is more extreme than a faction average and pulled Isamaa supporters towards such a party about 20% of the time.
- Motions to reject count half; XIV votes count 0.75 and XIII 0.5.
- Priorities: the area picked as most important counts ×2, the second ×1.5.
- Short tests (`pickQuestions`) give each topic turns in proportion to its size and prefer statements that separate the party pairs the test tells apart least so far, with a cap on any one statement's weight. Topics with fewer than 5 statements count as one. With equal turns, the only media statement (abolishing ERR) was in every test and joint tax returns in 84% of 30-statement tests; now no statement is in more than about half.
- Each test shows one of two wordings per statement at random; flipped wordings have the answer reversed before scoring.
- **Wording balance** (`check_balance.py`): someone who agrees with every statement should score about the same with every party. With 126 statements, a yes-sayer scores 50–51% with every main party on average over random tests. Every statement except `consent_law` has an exact-opposite second wording, which cancels the tilt. A wording must not argue for its own side ("… so that energy is cheaper"); and neither may `info`, which people read before answering. One side's reasons belong in `context`, with the name of whoever gave them.
- **Accessibility**: the whole quiz works by keyboard (Tab and Enter, or 1–5, I and Backspace). After each answer focus moves to the new statement so screen readers read it. All text has at least 4.5:1 contrast (3:1 for large text) in light and dark mode; check new colours against that.
- **Outside review** (`site/ulevaade.html`, not linked from the quiz): a page for readers of different political views. It lists every statement in both wordings in a random order; readers mark slanted, unclear or wrong ones and copy their notes as text. Nothing is sent anywhere.
- **Facts**: explanations are checked against the law in force (`law_text.py`) and the real status of each bill (`check_status.py`), not only against the bill's summary, which describes the first draft. The December 2026 check (`data/review/factcheck_2026-12.py`) corrected about 35 statements: four described laws the President had refused, or rules that had since changed, and several gave the wrong start date. Repeat it after every vote refresh and right before the election.
- **Accuracy** (`check_balance.py`): the main check uses real MPs. Every MP who sat in one faction the whole time and is still in that party answers the test with their own votes (left out of the party's position). In 30-statement tests their own party comes first 97% of the time: Reform, Kesk and EKRE 100, SDE 96, Isamaa 85 (15 statements: 96%, Isamaa 79). The Isamaa misses come mostly from a few MPs with short terms and few votes. The check picks statements the same way as the site. It was 87% while Eesti 200 was still ranked, because it voted almost identically to Reform. Party positions count only by direction (for / against / split at ±0.33), and a statement where none of a party's current members voted counts as "no position" (50%).
- **People with few votes** (`check_candidates.py`): a person's own vote counts; where there is none, the position of the party they stand for. With a quarter of the votes known, a score from own votes alone is off by 12 points on average, filled in by 4.5, the party's score alone by 5.3. It also stops the MP list from hiding people: in 30-statement tests over all MPs, 135 of 277 could never be listed before, 36 now.
- **Tie-breakers**: if the top two parties are less than 4 points apart, the quiz asks up to 5 extra statements where the two voted differently in the same vote (`TIEBREAK_MAX`). Only for pairs that voted in opposite directions on at least 10 statements (`TIEBREAK_MIN_PAIR`); fewer differences mostly reflect different eras and misled the result. 15-statement tests 95 → 96%.
- **All registered parties** are listed on the results page; the ones without a place in the ranking (not running, too few MPs, or none who voted in 2015–2026) say why. The party register had exactly 13 registered parties on 2026-10-04.
- **Money never affects a score.** Party funding is shown as background only, collapsed by default.
- Both the formula and the weights were chosen by simulating respondents on the real data (strong partisans, moderates, mixed views). See the methodology page on the site.

## Run locally

```bash
python -m http.server 8765 --directory site
```

Pushing to `main` publishes `site/` to GitHub Pages; the workflow sets the `?v=` numbers so browsers don't use a cached copy.

The quiz-time explanation ("Mida see tähendab?") must stay neutral: no party names, and bill links are labelled from the ballot `note` with any bracketed part removed (some notes name the proposing party).

## Data licence

Riigikogu open data, CC BY-SA 3.0. Attribution is shown in the site footer.
