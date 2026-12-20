"""Pull Riigikogu voting data for one or more terms from api.riigikogu.ee.

Data: Riigikogu open data, CC BY-SA 3.0.
Usage: python scripts/fetch_votes.py 15 14 13      (default: 15)

Instead of downloading ~1500 ballots per term one by one, this fetches each MP's full voting
history (2-3 pages per MP) plus their details (faction history with dates).

Output (data/raw/<term>/):
  index.json                  all ballots of the term (title, type, totals, related draft)
  members.json                all MPs of the term (incl. inactive)
  members/<uuid>.json         MP details (factions with start/end dates, district, photo)
  member_votes/<uuid>.json    MP's decision on every ballot of that term
MPs already downloaded only get the votes since their last one.
"""
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import date, timedelta
from pathlib import Path

API = "https://api.riigikogu.ee/api"
RAW = Path(__file__).resolve().parent.parent / "data" / "raw"
PAGE_SIZE = 2000  # API maximum


class Limiter:
    """Documented limits (riigikogu.ee/avaandmed, checked 2026-12-20): 1 request/s per IP, strictly
    enforced on arrival time, and at most 12 requests a minute per path. "Path" is read strictly
    here: every MP's /plenary-members/<uuid> counts as the same path.

    Sending exactly every 1.0s gets 429s from network jitter, so start a hair above and back off
    a little on each 429 instead of sleeping long.
    """

    PATH_INTERVAL = 5.2  # seconds between requests to the same path (12 a minute = 5 s)

    def __init__(self, interval=1.05):
        self.path_last = {}
        self.interval = interval
        self.last = 0.0
        self.throttled = 0

    def get(self, url, tries=8):
        return json.loads(self.get_bytes(url, tries))

    def get_bytes(self, url, tries=8):
        path = re.sub(r"[0-9a-f]{8}-[0-9a-f-]{27}", "*", url.split("?")[0])
        for _ in range(tries):
            ready = max(self.last + self.interval, self.path_last.get(path, float("-inf")) + self.PATH_INTERVAL)
            time.sleep(max(0.0, ready - time.monotonic()))
            self.last = self.path_last[path] = time.monotonic()
            try:
                with urllib.request.urlopen(url, timeout=120) as r:
                    return r.read()
            except urllib.error.HTTPError as e:
                if e.code == 418:  # the API's way of refusing a bad request; the reason is the page title
                    reason = re.search(r"<title>(.*?)</title>", e.read().decode("utf-8", "replace"))
                    raise RuntimeError(f"request refused ({reason and reason.group(1)}): {url}") from e
                if e.code != 429:
                    raise
                self.throttled += 1
                self.interval = min(self.interval + 0.02, 1.5)
                print(f"429, interval now {self.interval:.2f}s", flush=True)
                time.sleep(1.0)
            except (urllib.error.URLError, TimeoutError) as e:
                print("network error, retrying:", e, flush=True)
                time.sleep(5)
        raise RuntimeError(f"giving up on {url}")


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def term_dates(api, term):
    m = api.get(f"{API}/memberships/{term}")
    start = date.fromisoformat(m["startDate"])
    end = min(date.fromisoformat(m["endDate"]), date.today()) if m.get("endDate") else date.today()
    return start, end


def year_windows(start, end):
    """The API refuses periods over a year."""
    while start <= end:
        stop = min(start + timedelta(days=364), end)
        yield start, stop
        start = stop + timedelta(days=1)


def fetch_term(api, term):
    out = RAW / str(term)
    start, end = term_dates(api, term)
    started = time.monotonic()
    print(f"term {term}: {start} .. {end}", flush=True)

    index = []
    for y in range(start.year, end.year + 1):
        a, b = max(date(y, 1, 1), start), min(date(y, 12, 31), end)
        for s in api.get(f"{API}/votings?startDate={a}&endDate={b}"):
            if s.get("membership") != term:
                continue
            for v in s.get("votings", []):
                v["sittingTitle"] = s["title"]
                index.append(v)
    save(out / "index.json", index)
    print(f"term {term}: {len(index)} ballots", flush=True)

    members = api.get(f"{API}/plenary-members?membership={term}&status=ALL")
    save(out / "members.json", members)
    print(f"term {term}: {len(members)} members", flush=True)

    for n, m in enumerate(members, 1):
        uuid = m["uuid"]
        save(out / "members" / f"{uuid}.json", api.get(f"{API}/plenary-members/{uuid}?includeInactive=true"))
        votes_path = out / "member_votes" / f"{uuid}.json"
        votes = {v["uuid"]: v for v in json.loads(votes_path.read_text(encoding="utf-8"))} if votes_path.exists() else {}
        since = max([start] + [date.fromisoformat(v["startDateTime"][:10]) for v in votes.values()])
        for a, b in year_windows(since, end):
            page = 0
            while True:
                d = api.get(f"{API}/votings/plenary-member/{uuid}?startDate={a}&endDate={b}&size={PAGE_SIZE}&page={page}")
                votes.update({v["uuid"]: v for v in (d.get("_embedded") or {}).get("content", [])})
                page += 1
                if page >= d["page"]["totalPages"]:
                    break
        save(votes_path, list(votes.values()))
        if n % 10 == 0:
            print(f"term {term}: {n}/{len(members)} members, {time.monotonic() - started:.0f}s, 429s: {api.throttled}", flush=True)
    print(f"term {term}: done in {time.monotonic() - started:.0f}s", flush=True)


def main():
    api = Limiter()
    for term in [int(a) for a in sys.argv[1:]] or [15]:
        fetch_term(api, term)
    print(f"all done, 429s: {api.throttled}", flush=True)


if __name__ == "__main__":
    main()
