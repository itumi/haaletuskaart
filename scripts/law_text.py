"""Download the text of an act as it stands on a given day from Riigi Teataja (the State Gazette).

Usage: python scripts/law_text.py "<exact act title>" <YYYY-MM-DD> [out.txt]     (needs pdftotext)

Use it to check every claim about current rules in data/questions.json. A bill's summary describes the first
draft, and a law passed in a final vote may start years later or never, so neither is proof of what applies now.
Several versions of an act can share a start date: the one published last is the valid one.
"""
import json
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

SITE = "https://www.riigiteataja.ee"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=90).read()


def published(act_id):
    """act ids are 1DDMMYYYYNNN: publication date, then the number within that day"""
    s = str(act_id)
    return (s[5:9], s[3:5], s[1:3], s[9:]) if len(s) == 12 else ("", "", "", s)


def find(title, day):
    found, page = [], 1
    while True:
        query = {"leht": page, "limiit": 200, "pealkiri": title, "kehtiv": day, "tekst": "terviktekst", "dokument": "seadus"}
        data = json.loads(get(f"{SITE}/api/oigusakt_otsing/1/otsi?{urllib.parse.urlencode(query)}"))
        found += [a for a in data["aktid"] if a["pealkiri"].lower() == title.lower()
                  and a["kehtivus"]["algus"] <= day <= (a["kehtivus"]["lopp"] or "9999")]
        if page * 200 >= data["metaandmed"]["kokku"]:
            return max(found, key=lambda a: published(a["globaalID"]), default=None)
        page += 1


def main():
    title, day = sys.argv[1:3]
    act = find(title, day)
    if not act:
        sys.exit(f"No version of '{title}' in force on {day}")
    print(act["globaalID"], act["kehtivus"], act["pealkiri"])
    with tempfile.TemporaryDirectory() as tmp:
        pdf = Path(tmp) / "act.pdf"
        pdf.write_bytes(get(f"{SITE}/public-api/api/v1/akt/{act['globaalID']}/pdf"))
        out = sys.argv[3] if len(sys.argv) > 3 else f"{act['globaalID']}.txt"
        subprocess.run(["pdftotext", "-enc", "UTF-8", "-layout", str(pdf), out], check=True)


if __name__ == "__main__":
    main()
