"""Party income since the start of 2023 from ERJK, the party funding watchdog (erjk.ee/avaandmed, CC BY-SA 3.0).

Output: data/funding.json  {party: {"income": {category: euros}, "donors": n, "top": [{"name", "amount"}], ...}}

Only totals and the largest donors (TOP, at least MIN_TOP euros in the period) are kept. Donors' names
are public by law; their birth dates are used in memory to tell namesakes apart and never stored.
Every quarterly report is added up and compared with ERJK's own yearly totals; a mismatch stops the script.
"""
import json
import time
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://erjk.ee/api"
SINCE = 2023
TOP, MIN_TOP = 5, 5000
PARTIES = {"REF": 158, "E200": 803, "SDE": 160, "ISA": 159, "KESK": 163, "EKRE": 164, "ERK": 8272,
           "PAREM": 6577, "ROH": 161, "ERVA": 4412, "VASAK": 157, "KOOS": 7421, "RUE": 574}
CATS = {"Riigitoetus": "state", "Rahaline annetus": "donations", "Mitterahaline annetus": "inkind",
        "Liikmemaks": "fees", "Pangalaen": "loans", "Tulu erakonna varalt": "assets", "Isiklikud vahendid": "own"}


def get(path):
    time.sleep(1.2)
    req = urllib.request.Request(f"{API}/{path}", headers={"User-Agent": "valijakaart data build"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def title(name):
    return " ".join("-".join(x.capitalize() for x in p.split("-")) for p in name.split())


def main():
    yearly = get("quarterly-reports/queries/receipts?party_id=all&category_id=all&period=show_all")
    out, quarters = {}, set()
    for code, pid in PARTIES.items():
        official = defaultdict(float)
        for r in yearly:
            if r["party_id"] == str(pid) and int(r["period"]) >= SINCE:
                official[CATS[r["category_name"]]] += float(r["amount"])
        reports = [r for r in get(f"quarterly-reports/quarters/{pid}") if int(r["report_date"][:4]) >= SINCE]
        income, donors = defaultdict(float), defaultdict(float)
        for rep in reports:
            quarters.add(rep["report_date"])
            rows = get(f"quarterly-reports/{rep['report_id']}?report_type=receipts")
            for x in rows if isinstance(rows, list) else []:
                cat = CATS[x["receipt_category"]]
                income[cat] += float(x["amount"])
                if cat in ("donations", "inkind"):
                    donors[(x["name"], x.get("birthdate"))] += float(x["amount"])
        for cat in set(official) | set(income):
            # ERJK's yearly figures can differ by a few euros of later corrections; the yearly ones are shown
            if abs(official[cat] - income[cat]) > max(1, 0.001 * official[cat]):
                raise SystemExit(f"{code} {cat}: reports add up to {income[cat]:.2f}, ERJK says {official[cat]:.2f}")
        top = sorted(((n, a) for (n, _), a in donors.items() if a >= MIN_TOP), key=lambda x: -x[1])[:TOP]
        out[code] = {"income": {k: round(v) for k, v in sorted(official.items(), key=lambda x: -x[1]) if round(v)},
                     "donors": sum(a > 0 for a in donors.values()),
                     "top": [{"name": title(n), "amount": round(a)} for n, a in top]}
        print(code, len(reports), "reports", out[code]["income"], out[code]["donors"], "donors", flush=True)
    data = {"from": min(quarters), "to": max(quarters), "parties": out}
    (ROOT / "data" / "funding.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
