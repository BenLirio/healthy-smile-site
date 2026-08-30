#!/usr/bin/env python3
"""Download full-resolution original images referenced by the archived pages.

Strips WordPress -WxH scaled-variant suffixes and prefers the unsuffixed
original, falling back to the -scaled variant if the original 404s.
"""
import pathlib
import re
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

urls = set()
pat = re.compile(r'[^"\'() ]+wp-content/uploads/[^"\'() ]+\.(?:jpe?g|png|gif|webp|svg)')
for html in ROOT.rglob("*.html"):
    for m in pat.findall(html.read_text(errors="replace")):
        if m.startswith("//"):
            m = "https:" + m
        urls.add(m)

# collapse to originals: strip -WxH and -scaled suffixes
originals = {}
for u in urls:
    base = re.sub(r"-\d+x\d+(\.[a-z]+)$", r"\1", u)
    base = re.sub(r"-scaled(\.[a-z]+)$", r"\1", base)
    originals.setdefault(base, set()).add(u)

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

for base, variants in sorted(originals.items()):
    rel = base.split("wp-content/uploads/")[1]
    out = ROOT / "wp-content" / "uploads" / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    data = None
    tried = [base] + sorted(v for v in variants if "-scaled." in v)
    for candidate in tried:
        try:
            data = fetch(candidate)
            print(f"OK  {candidate}  ({len(data)//1024} KB)")
            break
        except Exception as e:
            print(f"..  {candidate}: {e}")
    if data is None:
        print(f"FAIL {base}")
        continue
    out.write_bytes(data)
    time.sleep(0.5)
