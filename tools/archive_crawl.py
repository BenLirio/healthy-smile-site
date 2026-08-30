#!/usr/bin/env python3
"""Archive the rendered public HTML of onahealthysmile.com (25 known pages)."""
import pathlib
import time
import urllib.request

BASE = "https://www.onahealthysmile.com"
PAGES = [
    "/",
    "/new-patient/",
    "/family/",
    "/family/cleanings-prophylaxis-exam/",
    "/family/childrens-dentistry/",
    "/family/dental-sealants/",
    "/family/dental-x-rays/",
    "/family/extractions/",
    "/family/home-care/",
    "/family/implants/",
    "/family/nightguard/",
    "/family/potential-dangers/",
    "/family/root-canal-therapy/",
    "/family/sleep-apnea-snore-gaurd/",
    "/family/sports-mouth-guards/",
    "/cosmetic/",
    "/cosmetic/bonding/",
    "/cosmetic/bridges/",
    "/cosmetic/crowns/",
    "/cosmetic/dentures/",
    "/cosmetic/invisalign/",
    "/cosmetic/snap-on-smile/",
    "/cosmetic/veneers/",
    "/cosmetic/whitening/",
    "/hospital/",
]

ROOT = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

failed = []
for page in PAGES:
    out = ROOT / page.lstrip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        data = fetch(BASE + page)
        out.write_bytes(data)
        print(f"OK  {page}  ({len(data)} bytes)")
    except Exception as e:
        failed.append(page)
        print(f"FAIL {page}: {e}")
    time.sleep(1)

if failed:
    print("\nFAILED:", failed)
    raise SystemExit(1)
print("\nAll pages archived.")
