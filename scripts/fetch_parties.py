"""Map every MP (all downloaded terms) to the party they belong to today, using the official party
membership lists in the Estonian Business Register (ariregister.rik.ee/est/political_party).

The lists are public by law (name, birth date, join date). Only MPs are matched, by full name AND
birth date; the full lists are read in memory and never stored.

Output: data/raw/party_membership.json  {mp_uuid: {"party": code, "joined": "dd.mm.yyyy", "suspended": "..."}}
"""
import csv
import io
import json
import time
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
URL = "https://ariregister.rik.ee/est/political_party/members/{code}?download=CSV"

# registry code -> party code used on the site (registered parties as of 2026)
PARTIES = {
    "80043147": "REF", "80551335": "E200", "80052459": "SDE", "80243584": "ISA", "80053370": "KESK",
    "80040344": "EKRE", "80643657": "ERK", "80608655": "PAREM", "80223139": "ROH", "80589722": "ERVA",
    "80060022": "VASAK", "80626222": "KOOS", "80374223": "RUE",
}


def norm(s):
    s = unicodedata.normalize("NFC", s or "").strip().lower()
    return " ".join(s.replace("-", " ").split())


def fetch_csv(code):
    req = urllib.request.Request(URL.format(code=code), headers={"User-Agent": "Mozilla/5.0 (valijakaart data build)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        text = r.read().decode("utf-8-sig")
    return list(csv.DictReader(io.StringIO(text), delimiter=";"))


def mps():
    out = {}
    for term_dir in sorted(RAW.iterdir()):
        if not (term_dir / "members.json").exists():
            continue
        for m in json.loads((term_dir / "members.json").read_text(encoding="utf-8")):
            det_path = term_dir / "members" / f"{m['uuid']}.json"
            if not det_path.exists():
                continue
            det = json.loads(det_path.read_text(encoding="utf-8"))
            dob = det.get("dateOfBirth")  # yyyy-mm-dd
            if dob:
                y, mo, d = dob[:10].split("-")
                out[m["uuid"]] = (norm(m.get("firstName")), norm(m.get("lastName")), f"{d}.{mo}.{y}", m["fullName"])
    return out


def main():
    people = mps()
    index = {(fn, ln, dob): uuid for uuid, (fn, ln, dob, _) in people.items()}
    result, multi = {}, []
    for reg, code in PARTIES.items():
        rows = fetch_csv(reg)
        hits = 0
        for r in rows:
            key = (norm(r.get("Eesnimi")), norm(r.get("Perekonnanimi")), (r.get("Sünniaeg") or "").strip())
            uuid = index.get(key)
            if uuid:
                if uuid in result:
                    multi.append((people[uuid][3], result[uuid]["party"], code))
                result[uuid] = {"party": code, "joined": r.get("Liikmeks astumise aeg", "").strip(),
                                "suspended": (r.get("Erakondliku kuuluvuse peatamine") or "").strip()}
                hits += 1
        print(f"{code:6s} {len(rows):6d} members, {hits:3d} MPs", flush=True)
        time.sleep(1.5)
    if multi:
        print("!! MPs listed in more than one party (law allows only one):", multi)
    (RAW / "party_membership.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(result)} of {len(people)} MPs matched to a current party")


if __name__ == "__main__":
    main()
