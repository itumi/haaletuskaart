"""Candidates for the 7 March 2027 election, before the official lists are out.

Reads Reform's district lists from its own site and adds data/candidates_announced.json (other parties,
each entry with a dated source). Writes data/candidates.json.

After 26 January 2027 replace both with the official lists from valimised.ee, for every party at once.
"""
import html
import json
import re
import time
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFORM = "https://reform.ee/riigikogu-valimised-2027"
SLUGS = ["haabersti-pohja-tallinn-ja-kristiine", "kesklinn-lasnamae-ja-pirita", "mustamae-ja-nomme", "harju-ja-raplamaa",
         "hiiu-laane-ja-saaremaa", "laane-virumaa", "ida-virumaa", "jarva-ja-viljandimaa", "jogeva-ja-tartumaa",
         "tartu-linn", "voru-valga-ja-polvamaa", "parnumaa"]


def main():
    ann = json.loads((ROOT / "data" / "candidates_announced.json").read_text(encoding="utf-8"))
    out, seen = [], set()
    for n, slug in enumerate(SLUGS, 1):
        url = f"{REFORM}/{slug}/kandidaadid/"
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (valijakaart data build)"}), timeout=60) as r:
            page = r.read().decode("utf-8")
        names = [html.unescape(x).strip() for x in re.findall(r'/kandidaat/[^"]+" aria-label="([^"]+)"', page)]
        names = list(dict.fromkeys(names))
        if not names:
            raise SystemExit(f"no candidates found on {url}; has the page changed?")
        # the page lists the number one first, then everyone else alphabetically
        for i, name in enumerate(names):
            out.append({"party": "REF", "d": n, "name": name, "lead": i == 0 and n not in ann["reform_no_lead"], "src": "reform"})
        print(n, slug, len(names), names[0])
        time.sleep(1.5)
    for party, d, name, lead, src in ann["candidates"]:
        out.append({"party": party, "d": d, "name": name, "lead": lead, "src": src})
    for c in out:
        if c["name"].lower() in seen:
            raise SystemExit(f"{c['name']} appears twice; a person can stand in one place only")
        seen.add(c["name"].lower())
    sources = {"reform": [f"reform.ee, {date.today():%d.%m.%Y}", f"{REFORM}/"], **ann["sources"]}
    data = {"asOf": date.today().isoformat(), "official": False, "sources": sources, "candidates": out}
    (ROOT / "data" / "candidates.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(out), "candidates")


if __name__ == "__main__":
    main()
