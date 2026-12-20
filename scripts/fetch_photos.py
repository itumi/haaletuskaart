"""Download MP photos once and store small copies in site/img/, so the site never hotlinks the
rate-limited API (1 req/s would block most photos on the results page).

Run after fetch_votes.py. Skips photos that already exist.
"""
import io
import json
from pathlib import Path

from PIL import Image

from fetch_votes import Limiter

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "site" / "img"
SIZE = 160  # px, square; shown at 44-64 px


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    api = Limiter()
    members = [(d, m) for d in sorted(RAW.iterdir()) if (d / "members.json").exists()
               for m in json.loads((d / "members.json").read_text(encoding="utf-8"))]
    done = failed = 0
    for term_dir, m in members:
        dest = OUT / f"{m['uuid']}.jpg"
        if dest.exists():
            continue
        detail = term_dir / "members" / f"{m['uuid']}.json"
        if not detail.exists():
            continue
        det = json.loads(detail.read_text(encoding="utf-8"))
        url = ((det.get("photo") or {}).get("_links") or {}).get("download", {}).get("href")
        if not url:
            continue
        try:
            data = api.get_bytes(url)
            img = Image.open(io.BytesIO(data)).convert("RGB")
            w, h = img.size
            side = min(w, h)
            # portraits: keep the top of the frame where the face is
            img = img.crop(((w - side) // 2, 0, (w + side) // 2, side)).resize((SIZE, SIZE), Image.LANCZOS)
            img.save(dest, "JPEG", quality=82, optimize=True)
            done += 1
        except Exception as e:  # noqa: BLE001
            failed += 1
            print("failed", m["fullName"], e, flush=True)
    print(f"photos: {done} downloaded, {failed} failed, 429s: {api.throttled}", flush=True)


if __name__ == "__main__":
    main()
