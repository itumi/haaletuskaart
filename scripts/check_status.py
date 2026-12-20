"""List every bill used as evidence that was passed in a final vote but is not law, or was once refused by the President.

Reads data/raw/drafts/ (run fetch_drafts.py first). A final vote in favour does not mean the law took effect:
check that the explanations in data/questions.json say so for each bill listed here.
"""
import json
from collections import Counter

from fetch_drafts import DESC, RAW, ROOT

REFUSED = {"VALJA_KUULUTAMATA_JAETUD", "UUESTI_ARUTAMINE", "TEISTKORDNE_MENETLEMINE"}


def main():
    votes = {}
    for d in RAW.iterdir():
        if d.name.isdigit():
            for v in json.loads((d / "index.json").read_text(encoding="utf-8")):
                if v.get("relatedDraft"):
                    votes[v["relatedDraft"]["mark"], v["description"], v["startDateTime"][:10]] = v["relatedDraft"]["uuid"]
    questions = json.loads((ROOT / "data" / "questions.json").read_text(encoding="utf-8"))["questions"]
    seen = Counter()
    for q in questions:
        for b in q["ballots"]:
            draft = json.loads((RAW / "drafts" / f"{votes[b['mark'], DESC[b['type']], b['date']]}.json").read_text(encoding="utf-8"))
            events = {e.get("status") for r in draft["readings"] for e in r["proceedingEvents"]}
            status = draft["activeDraftStatus"]
            seen[b["type"], status] += 1
            refused = sorted(events & REFUSED)
            if b["type"] == "FIN" and draft["draftTypeCode"] == "SE" and (status != "AVALDATUD_RIIGITEATAJAS" or refused):
                print(f"{q['id']}: {b['mark']} {b['date']} {draft['title'][:80]} | now {status} | {', '.join(refused)}")
    print(dict(seen))


if __name__ == "__main__":
    main()
