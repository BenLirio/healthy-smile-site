#!/usr/bin/env python3
"""Extract title, meta description, and readable main content from archived pages."""
import html
import pathlib
import re
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent / "archive"
OUT = pathlib.Path(__file__).resolve().parent.parent / "content"

BLOCK = {"h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "blockquote"}

class Extractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth = 0          # inside #main-content
        self.stack = []
        self.out = []
        self.cur = None         # (tag, [text])
        self.href = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.depth == 0:
            if a.get("id") == "main-content":
                self.depth = 1
            return
        self.depth += 1 if tag not in ("br", "img", "hr", "input", "meta", "link") else 0
        if tag == "img":
            src = a.get("src", "")
            alt = a.get("alt", "")
            self.out.append(f"[IMG src={src} alt={alt!r}]")
        if tag in BLOCK and self.cur is None:
            self.cur = (tag, [])
        if tag == "a" and self.cur is not None:
            self.href = a.get("href", "")
            self.cur[1].append("[")
        if tag == "a" and self.cur is None:
            self.href = a.get("href", "")

    def handle_endtag(self, tag):
        if self.depth == 0:
            return
        if tag == "a" and self.cur is not None and self.href is not None:
            self.cur[1].append(f"]({self.href})")
            self.href = None
        if tag in BLOCK and self.cur and self.cur[0] == tag:
            text = re.sub(r"\s+", " ", "".join(self.cur[1])).strip()
            if text:
                prefix = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### ",
                          "h5": "##### ", "h6": "###### ", "li": "- ",
                          "blockquote": "> "}.get(tag, "")
                self.out.append(prefix + text)
            self.cur = None
        if tag not in ("br", "img", "hr", "input", "meta", "link"):
            self.depth -= 1
            if self.depth <= 0:
                self.depth = 0

    def handle_data(self, data):
        if self.depth > 0 and self.cur is not None:
            self.cur[1].append(data)

OUT.mkdir(exist_ok=True)
for page in sorted(ROOT.rglob("index.html")):
    if "wp-content" in str(page):
        continue
    raw = page.read_text(errors="replace")
    title = re.search(r"<title>(.*?)</title>", raw, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', raw)
    ex = Extractor()
    ex.feed(raw)
    rel = page.parent.relative_to(ROOT)
    name = "home" if str(rel) == "." else str(rel).replace("/", "__")
    lines = [
        f"URL: /{'' if str(rel)=='.' else str(rel)+'/'}",
        f"TITLE: {html.unescape(title.group(1).strip()) if title else '(none)'}",
        f"META-DESC: {html.unescape(desc.group(1)) if desc else '(none)'}",
        "",
        *[html.unescape(l) for l in ex.out],
    ]
    (OUT / f"{name}.md").write_text("\n".join(lines) + "\n")
    print(f"{name}: {len(ex.out)} blocks")
