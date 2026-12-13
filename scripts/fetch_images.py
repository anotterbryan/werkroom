#!/usr/bin/env python3
"""
fetch_images.py — make queen images bulletproof by SELF-HOSTING them.

Why: the `image` column currently points at Fandom's CDN
(static.wikia.nocookie.net). Hot-linked third-party images are blocked by mobile
ad/tracker blockers, rejected by referrer checks, and vary by network — so they
load "sometimes." Serving them from our OWN repo (same origin as the site on
GitHub Pages) makes them load everywhere, always.

What it does (idempotent — safe to re-run; only fetches what's missing):
  1. Reads data/contestants.csv, finds the `image` column.
  2. For every remote (http) image, downloads it, resizes to <=320px, saves as
     site/images/queens/<contestant_id>.webp.
  3. Rewrites the `image` cell to the relative path  images/queens/<id>.webp
     (already-local paths are skipped).
  4. Leave blanks ("-"/"") untouched.

RUN THIS ON YOUR MAC (it has unrestricted network + this is your repo):
    cd "~/Library/Mobile Documents/com~apple~CloudDocs/Art/Werkroom/files/rpdr-tracking"
    pip3 install requests pillow            # one time
    python3 scripts/fetch_images.py
    python3 scripts/validate.py             # expect 37/37
    python3 scripts/build_site_data.py      # regenerate site_data.js
    git add data/contestants.csv site/images site/site_data.js
    git commit -m "Self-host queen images (same-origin, mobile-proof)"
    git push origin main

Re-run any time after new seasons are ingested to pull the new images.
"""
import csv, io, os, sys, time
from pathlib import Path

try:
    import requests
    from PIL import Image
except ImportError:
    sys.exit("Install deps first:  pip3 install requests pillow")

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "data" / "contestants.csv"
IMGDIR = ROOT / "site" / "images" / "queens"
MAXEDGE = 320            # px — cast mugs don't need to be bigger
REL_PREFIX = "images/queens"   # relative to site/index.html
TIMEOUT = 20
HEADERS = {"User-Agent": "Mozilla/5.0 (Werkroom image self-host)"}

def main():
    IMGDIR.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(CSV, newline="", encoding="utf-8")))
    cols = rows[0].keys() if rows else []
    if "image" not in cols:
        sys.exit("no `image` column in contestants.csv")
    fetched = skipped = failed = local = 0
    for r in rows:
        url = (r.get("image") or "").strip()
        cid = r["contestant_id"]
        if not url or url in ("-",):
            continue
        if not url.startswith("http"):
            local += 1                      # already self-hosted
            continue
        dest = IMGDIR / f"{cid}.webp"
        relpath = f"{REL_PREFIX}/{cid}.webp"
        if dest.exists():
            r["image"] = relpath            # ensure CSV points local
            skipped += 1
            continue
        try:
            resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
            resp.raise_for_status()
            im = Image.open(io.BytesIO(resp.content)).convert("RGBA")
            im.thumbnail((MAXEDGE, MAXEDGE), Image.LANCZOS)
            bg = Image.new("RGBA", im.size, (255, 255, 255, 0))
            bg.alpha_composite(im)
            bg.convert("RGB").save(dest, "WEBP", quality=82, method=6)
            r["image"] = relpath
            fetched += 1
            print(f"  ✓ {cid}  ({im.size[0]}x{im.size[1]})")
            time.sleep(0.15)                # be polite to the CDN
        except Exception as e:
            failed += 1
            print(f"  ✗ {cid}  {e}  [{url[:70]}]")
    # write CSV back (only image column changed)
    with open(CSV, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(cols))
        w.writeheader(); w.writerows(rows)
    print(f"\nfetched {fetched} · already-local {skipped+local} · failed {failed}")
    print(f"images in {IMGDIR.relative_to(ROOT)} ; CSV image column now relative.")
    if failed:
        print("Re-run to retry failures (idempotent). Persistent failures keep "
              "their original Fandom URL and still fall back to initials.")

if __name__ == "__main__":
    main()
