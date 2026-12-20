"""Fetch the official record (summary, initiators, status, readings) of every bill used in data/questions.json.

Output: data/raw/drafts/<draft uuid>.json. Skips bills already downloaded whose procedure has ended. Run after fetch_votes.py.
"""
import json
import time
from pathlib import Path

from fetch_votes import API, Limiter

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
FINAL = {"TAGASI_LYKATUD", "AVALDATUD_RIIGITEATAJAS", "TAGASI_VOETUD", "VALJA_KUKKUNUD"}
DESC = {"FIN": "Lõpphääletus", "REJ": "Tagasi lükkamine"}


def needed_drafts():
    index = [v for d in RAW.iterdir() if (d / "index.json").exists() for v in json.loads((d / "index.json").read_text(encoding="utf-8"))]
    questions = json.loads((ROOT / "data" / "questions.json").read_text(encoding="utf-8"))["questions"]
    wanted = {(b["mark"], DESC[b["type"]], b["date"]) for q in questions for b in q["ballots"]}
    return {v["relatedDraft"]["uuid"] for v in index
            if v.get("relatedDraft") and (v["relatedDraft"]["mark"], v["description"], v["startDateTime"][:10]) in wanted}


def outdated(path):
    """not downloaded yet, or the bill was still in progress and the copy is over a day old"""
    if not path.exists():
        return True
    status = json.loads(path.read_text(encoding="utf-8")).get("activeDraftStatus")
    status = status.get("code") if isinstance(status, dict) else status
    return status not in FINAL and time.time() - path.stat().st_mtime > 86400


def main():
    out = RAW / "drafts"
    out.mkdir(parents=True, exist_ok=True)
    api = Limiter()
    todo = [u for u in sorted(needed_drafts()) if outdated(out / f"{u}.json")]
    for u in todo:
        (out / f"{u}.json").write_text(json.dumps(api.get(f"{API}/volumes/drafts/{u}"), ensure_ascii=False), encoding="utf-8")
    print(f"{len(todo)} drafts fetched, 429s: {api.throttled}")


if __name__ == "__main__":
    main()
