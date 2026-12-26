#!/usr/bin/env python3
"""
The Labor Code of the Philippines (PD 442, as amended) with its CURRENT article numbers.

    python3 scripts/labor_code.py --article 297      # ART. 297. [282] Termination by Employer (whole article)
    python3 scripts/labor_code.py --old 282          # the same article, found by its pre-2015 number
    python3 scripts/labor_code.py --find "night work|night worker"   # regex search, all seven Books
    python3 scripts/labor_code.py --table            # every article: new [old] heading
    python3 scripts/labor_code.py --table --find "retire|tenure"     # filter the table
    python3 scripts/labor_code.py --out /tmp/labor-code.txt          # whole Code to a file

Why this exists: DOLE renumbered the Code in 2015 (Department Advisory No. 1, s. 2015). Arts.
1-129 kept their numbers; later ones moved (old 282 is now 297, old 291 is now 306). Lawphil's PD
442 still uses the OLD numbers, so `fetch.py pd 442 --article 297` returns an obsolete 1974
transitional article, not today's Art. 297 on just causes. This script reads the renumbered text
published by library.laborlaw.ph, one page per Book, where every heading shows the new number and
the old one in brackets: "ART. 297. [282] Termination by Employer."

Cite both numbers ("Art. 297 [282]"). The source is an unofficial consolidation with occasional
typos (its Art. 106 reads "the farmer's work" where the law says "the former's work"), so use it
for the current numbering and structure, and take exact words for quotation from Lawphil's PD 442
(old numbers: fetch.py pd 442 --find ...) or from the amending law. Pages are cached for 7 days in
the system temp folder (--no-cache refetches). Standard library only.
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser

UA = "Mozilla/5.0 (compatible; ph-law-skill-fetcher/1.1)"
CACHE = os.path.join(tempfile.gettempdir(), "ph-law-cache", "labor-code")
CACHE_TTL = 7 * 24 * 3600
BOOKS = [
    ("Book One: Pre-Employment", "https://library.laborlaw.ph/p-d-442-labor-code-book-1/"),
    ("Book Two: Human Resources Development", "https://library.laborlaw.ph/p-d-442-labor-code-book-2/"),
    ("Book Three: Conditions of Employment", "https://library.laborlaw.ph/p-d-442-labor-code-book-3/"),
    ("Book Four: Health, Safety and Social Welfare Benefits",
     "https://library.laborlaw.ph/book-four-health-safety-and-social-welfare-benefits-p-d-442-labor-code/"),
    ("Book Five: Labor Relations", "https://library.laborlaw.ph/p-d-442-labor-code-book-5/"),
    ("Book Six: Post-Employment", "https://library.laborlaw.ph/p-d-442-labor-code-book-6/"),
    ("Book Seven: Transitory and Final Provisions", "https://library.laborlaw.ph/p-d-442-labor-code-book-7/"),
]
HEAD = re.compile(r"^ART(?:ICLE)?\.?\s*(\d+(?:-[A-Z])?)\.?\s*(?:\[(\d+(?:-[A-Z])?)\])?\s*(.*)", re.I)
STRUCT = re.compile(r"^(?:Book|Title|Chapter)\s+[IVXLC]+\b", re.I)
FALLBACK = ("Fallback: python3 scripts/fetch.py pd 442 --article <OLD number> (Lawphil, pre-2015 numbering), "
            "converting with the New [Old] table in references/labor-law.md section 1.")


class _Text(HTMLParser):
    BLOCK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "table", "ul", "ol"}
    DROP = {"script", "style", "noscript", "head", "nav", "footer", "form", "button", "select"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.drop = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.DROP:
            self.drop += 1
        elif tag in self.BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in self.DROP and self.drop:
            self.drop -= 1
        elif tag in self.BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.drop:
            self.out.append(re.sub(r"\s+", " ", data))  # raw newlines inside a paragraph are just spaces


def page_text(raw):
    """Plain text of a laborlaw.ph post body, without menus, footers or 'related posts' excerpts."""
    m = re.search(r'<div[^>]*class="[^"]*entry-content single-content[^"]*"[^>]*>', raw)
    if m:
        end = raw.find("<footer", m.end())
        raw = raw[m.end():end if end != -1 else len(raw)]
    p = _Text()
    p.feed(raw)
    t = "".join(p.out).replace("\xa0", " ")
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r" *\n *", "\n", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def download(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        raise OSError(f"HTTP {e.code}")
    except (urllib.error.URLError, OSError) as e:
        reason = str(getattr(e, "reason", e))
        if ("SSL" in reason or "TLS" in reason) and shutil.which("curl"):  # old LibreSSL in macOS's Python
            r = subprocess.run(["curl", "-sSL", "--fail", "--max-time", "60", "-A", UA, url], capture_output=True)
            if r.returncode == 0 and r.stdout:
                return r.stdout
        raise OSError(reason)


def book_text(url, use_cache=True):
    path = os.path.join(CACHE, hashlib.sha1(url.encode("utf-8")).hexdigest()[:20] + ".txt")
    if use_cache and os.path.exists(path) and time.time() - os.path.getmtime(path) < CACHE_TTL:
        with open(path, encoding="utf-8") as f:
            return f.read()
    text = page_text(download(url).decode("utf-8", "replace"))
    if len(re.findall(r"^ART\.", text, re.M)) < 3:
        raise OSError("page layout changed: no article headings found")
    try:
        os.makedirs(CACHE, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass
    return text


def load(use_cache=True):
    """Return (list of (book name, text), list of books that failed)."""
    books, failed = [], []
    for name, url in BOOKS:
        try:
            books.append((name, book_text(url, use_cache)))
        except OSError as e:
            failed.append(f"{name} ({e})")
    return books, failed


def paragraphs(books):
    """(book name, paragraph) pairs across the whole Code."""
    for name, text in books:
        for p in text.split("\n"):
            p = p.strip()
            if p:
                yield name, p


def article(books, number=None, old=None):
    """Whole article(s) whose current number is `number` (or whose old number is `old`)."""
    want = (number or old).strip().upper().rstrip(".")
    out, cur, book_of = [], None, None
    for book, p in paragraphs(books):
        m = HEAD.match(p)
        if m or STRUCT.match(p):
            if cur:
                out.append((book_of, "\n".join(cur)))
                cur = None
            if m and ((number and m.group(1).upper() == want) or (old and (m.group(2) or "").upper() == want)):
                cur, book_of = [p], book
        elif cur is not None:
            cur.append(p)
    if cur:
        out.append((book_of, "\n".join(cur)))
    if old and not out:  # Arts. 1-129 (and a few others) kept their numbers: no bracket
        unchanged = [(b, t) for b, t in article(books, number=want) if not HEAD.match(t).group(2)]
        if unchanged:
            return unchanged
    return out


def table(books):
    rows = []
    for book, p in paragraphs(books):
        m = HEAD.match(p)
        if m:
            # heading ends at its first period ("Termination by Employer."), which may carry a
            # footnote number ("Benefits.99 – Upon complaint...")
            title = re.split(r"(?<=[A-Za-z\)])\.\d{0,3}(?:\s|$)|\s[–—]\s", m.group(3), maxsplit=1)[0][:90]
            rows.append(f"{m.group(1):>6} [{m.group(2) or 'same'}]  {title}")
    return rows


def compile_rx(pattern):
    try:
        return re.compile(pattern, re.I)
    except re.error:
        return re.compile(re.escape(pattern), re.I)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--article", metavar="N", help="current article number, e.g. 297 or 278-A")
    g.add_argument("--old", metavar="N", help="pre-2015 article number, e.g. 282")
    g.add_argument("--table", action="store_true", help="list every article heading as: new [old] title")
    ap.add_argument("--find", help="regex: matching paragraphs (+ context), or filter --table rows")
    ap.add_argument("--context", type=int, default=2, help="paragraphs shown after each --find match")
    ap.add_argument("--out", help="write the whole Code to this file")
    ap.add_argument("--no-cache", action="store_true", help="refetch instead of using a copy from the last 7 days")
    a = ap.parse_args()
    if not (a.article or a.old or a.table or a.find or a.out):
        ap.error("give --article N, --old N, --table, --find REGEX or --out FILE")

    books, failed = load(not a.no_cache)
    if not books:
        sys.exit("Could not reach library.laborlaw.ph: " + "; ".join(failed) + "\n" + FALLBACK)
    print("# Labor Code of the Philippines (PD 442, as amended), renumbered per DOLE Department Advisory "
          "No. 1, s. 2015.\n# Headings: current number, then the pre-2015 number in [brackets]. Cite both: "
          "Art. 297 [282].\n# Source: library.laborlaw.ph, an unofficial consolidation with occasional typos. "
          "Use it for numbering;\n# quote exact words from Lawphil (fetch.py pd 442, old numbers). For later "
          "amendments: python3 scripts/amendments.py pd 442 --article NEW,OLD")
    if failed:
        print("# WARNING: could not load " + "; ".join(failed) + ". Articles in those Books are missing. " + FALLBACK)
    print()

    if a.table:
        rows = table(books)
        if a.find:
            rx = compile_rx(a.find)
            rows = [r for r in rows if rx.search(r)]
        print("\n".join(rows) if rows else "(no matching article headings)")
        return
    if a.article or a.old:
        found = article(books, a.article, a.old)
        if not found:
            label = f"Art. {a.article}" if a.article else f"old Art. {a.old}"
            sys.exit(f"(no {label} found. It may have been repealed, or try --table to browse the headings.) "
                     + ("" if not failed else FALLBACK))
        for book, text in found:
            print(f"[{book}]\n{text}\n")
        return
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write("\n\n".join(f"===== {name} =====\n\n{text}" for name, text in books))
        print(f"wrote the renumbered Labor Code ({len(books)} Books) to {a.out}")
        return
    rx, paras = compile_rx(a.find), [p for _, p in paragraphs(books)]
    shown, out = set(), []
    for i, p in enumerate(paras):
        if rx.search(p):
            # back up to the article heading so every hit says which article it is in
            h = i
            while h > 0 and not HEAD.match(paras[h]) and i - h < 40:
                h -= 1
            for j in sorted({h, *range(max(0, i - 1), min(len(paras), i + 1 + a.context))}):
                if j not in shown:
                    shown.add(j)
                    out.append(paras[j])
            out.append("   ...")
    print("\n".join(out) if out else f"(no paragraph matches {a.find!r})")


if __name__ == "__main__":
    main()
