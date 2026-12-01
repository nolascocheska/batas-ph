#!/usr/bin/env python3
"""
Fetch the full text of a Philippine law, issuance or decision as clean plain text.

Examples:
    python3 scripts/fetch.py ra 11232                     # Revised Corporation Code
    python3 scripts/fetch.py ra 11232 --find "Section 23" # just that section (+ following paras)
    python3 scripts/fetch.py pd 1083 --find "divorce" --context 1
    python3 scripts/fetch.py gr 221029                    # Republic v. Manalo (G.R. No.)
    python3 scripts/fetch.py eo 2 --year 2016             # disambiguate by year
    python3 scripts/fetch.py https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html
    python3 scripts/fetch.py ra 12327 --out /tmp/ra12327.txt

Document types (looked up in data/indexes/*.tsv):
    ra (Republic Act)  act  ca (Commonwealth Act)  bp (Batas Pambansa)  pd (Presidential Decree)
    loi (Letter of Instruction)  loim (Letter of Implementation)  eo (Executive Order)
    ao (Administrative Order)  mo (Memorandum Order)  mc (Memorandum Circular)  proc (Proclamation)
    go (General Order)  gr (G.R. No. / A.M. No. decision)  baa (Bangsamoro Autonomy Act)
Lawphil is tried first; if it lacks the number, the Supreme Court E-Library index is used.
For anything else in the indexes (agency rules, SC rules, constitutional records), pass the URL
that scripts/search.py --urls prints.

If only a PDF exists (common for the newest laws), the PDF is downloaded to a cache
folder and its path printed: open it with your PDF-reading tool. Standard library only.
"""
import argparse
import glob
import html
import os
import re
import sys
import tempfile
import urllib.error
import urllib.request
from html.parser import HTMLParser

UA = "Mozilla/5.0 (compatible; ph-law-skill-fetcher/1.0)"
HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(os.path.dirname(HERE), "data", "indexes")
CACHE = os.path.join(tempfile.gettempdir(), "ph-law-cache")

# Lawphil index first; the Supreme Court E-Library index (elib-*) fills numbers Lawphil lacks.
TYPES = {
    "ra": ["republic-acts.tsv", "elib-republic-acts.tsv", "supplement-republic-acts.tsv"],
    "act": ["acts.tsv", "elib-acts.tsv"],
    "ca": ["commonwealth-acts.tsv", "elib-commonwealth-acts.tsv"],
    "bp": ["batas-pambansa.tsv", "elib-batas-pambansa.tsv"],
    "pd": ["presidential-decrees.tsv", "elib-presidential-decrees.tsv", "supplement-presidential-decrees.tsv"],
    "loi": ["elib-letters-of-instruction.tsv"],
    "loim": ["elib-letters-of-implementation.tsv"],
    "eo": ["executive-orders.tsv", "elib-executive-orders.tsv"],
    "ao": ["administrative-orders.tsv", "elib-administrative-orders.tsv"],
    "mo": ["memorandum-orders.tsv", "elib-memorandum-orders.tsv"],
    "mc": ["memorandum-circulars.tsv", "elib-memorandum-circulars.tsv"],
    "proc": ["proclamations.tsv", "elib-proclamations.tsv"],
    "go": ["general-orders.tsv", "elib-general-orders.tsv"],
    "gr": ["jurisprudence-*.tsv", "elib-sc-decisions.tsv"],
    "baa": ["bangsamoro-autonomy-acts.tsv"],
}

BLOCK = {"p", "div", "br", "tr", "li", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote",
         "center", "table", "hr", "dir", "ul", "ol", "dd", "dt", "pre", "section", "article"}
DROP = {"script", "style", "noscript", "head", "nav", "footer", "form", "button", "select"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.drop = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in DROP:
            self.drop += 1
        elif tag in BLOCK:
            self.out.append("\n")
        elif tag in ("td", "th"):
            self.out.append("  ")
        elif tag == "a":
            # footnote markers: <a class="nt">12</a> -> [12]
            if dict(attrs).get("class") == "nt":
                self.out.append("[")
                self._nt = True

    def handle_endtag(self, tag):
        if tag in DROP and self.drop:
            self.drop -= 1
        elif tag in BLOCK:
            self.out.append("\n")
        elif tag == "a" and getattr(self, "_nt", False):
            self.out.append("]")
            self._nt = False

    def handle_data(self, data):
        if not self.drop:
            self.out.append(data)

    def text(self):
        t = "".join(self.out).replace("\r", "")
        t = re.sub(r"[ \t\xa0]+", " ", t)
        t = re.sub(r" *\n *", "\n", t)
        t = re.sub(r"\n{3,}", "\n\n", t)
        return t.strip()


def to_text(raw_html, url=""):
    h = raw_html
    if "lawphil.net" in url:
        i = h.find("menu.js")
        if i != -1:
            j = h.find("<blockquote", i)
            h = h[j if j != -1 else i:]
        k = h.find("The Lawphil Project - Arellano Law Foundation")
        if k != -1:
            h = h[:k]
    elif "elibrary.judiciary.gov.ph" in url:
        i = h.find('class="single_content"')
        if i != -1:
            h = h[h.find(">", i) + 1:]
        k = h.find("<!-- footer template -->")
        if k != -1:
            h = h[:k]
        h = re.sub(r"<a[^>]*showdocsfriendly[^>]*>.*?</a>", "", h, flags=re.S)
    p = Text()
    p.feed(h)
    t = p.text()
    if "chanrobles.com" in url:  # drop site chrome and the inline watermark tokens
        m = re.search(r"(REPUBLIC\s+ACT|PRESIDENTIAL\s+DECREE|COMMONWEALTH\s+ACT|BATAS\s+PAMBANSA|EXECUTIVE\s+ORDER|ACT)\s+NO", t)
        if m:
            t = t[m.start():]
        t = t.split("Back to Home")[0]
        t = re.sub(r"\s*chan\s?robles\s?virtual\s?(?:law\s?)?library\s*", " ", t, flags=re.I)
        t = re.sub(r"[ \t]+", " ", t).strip()
    return t


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data, ctype = r.read(), r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        if url.lower().endswith(".pdf"):
            sys.exit(f"HTTP {e.code} fetching {url}\nLawphil lists this document but the file is not "
                     "available (often the newest issuances, before upload). Try the Official Gazette "
                     "(open in a browser), the issuing agency's site, or a web search for the title.")
        sys.exit(f"HTTP {e.code} fetching {url}\n"
                 "The page may not exist under that address. For decisions, Lawphil's pattern is "
                 "https://lawphil.net/judjuris/juri<YYYY>/<mon><YYYY>/gr_<number>_<YYYY>.html "
                 "(pre-1987: gr_l-<number>_<YYYY>.html). Also try the SC E-Library or a web search.")
    except urllib.error.URLError as e:
        sys.exit(f"Network error fetching {url}: {e.reason}")
    return data, ctype


def decode(data):
    for enc in ("utf-8", "cp1252"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            pass
    return data.decode("latin-1")


TAIL = re.compile(r"(\d+(?:\s*-\s*[A-Za-z0-9]+)?)\s*$")


def lookup(kind, num, year=None, irr=False):
    """Find index rows for a document. Source numbering is inconsistent
    ("Republic Act. No.11930", "Acts No. 12", "PD No. 1-A"), so non-decision types
    are matched on the trailing number within that type's own index file."""
    if kind not in TYPES:
        sys.exit(f"unknown type {kind!r}; use one of: {', '.join(TYPES)}")
    groups = [sorted(glob.glob(os.path.join(INDEX, pat))) for pat in TYPES[kind]]
    if not any(groups):
        sys.exit(f"no index files for {kind!r} in {INDEX}; run scripts/build_index.py")
    num = num.strip()
    if kind == "gr":
        n = re.sub(r"^(g\.?\s*r\.?|gr|a\.?\s*m\.?)\s*(nos?\.?)?\s*", "", num, flags=re.I).strip()
        n = re.sub(r"^L-", "", n, flags=re.I)  # Lawphil uses the "L-" prefix inconsistently
        rx = re.compile(rf"(?<![\w-])(?:L-)?{re.escape(n)}(?![\w-])", re.I)
    hits = []
    for files in groups:  # Lawphil group first; stop at the first group that has the document
        for fn in files:
            with open(fn, encoding="utf-8") as f:
                next(f)
                for line in f:
                    c = line.rstrip("\n").split("\t")
                    if len(c) < 6:
                        continue
                    if kind == "gr":
                        ok = bool(rx.search(c[0]))
                    else:
                        is_irr = c[0].upper().startswith("IRR")
                        m = TAIL.search(c[0])
                        ok = bool(m) and re.sub(r"\s", "", m.group(1)).lower() == num.lower() and is_irr == irr
                    if ok and (not year or c[1].startswith(str(year))):
                        hits.append(c)
        if hits:
            break
    return hits


PATTERNS = {  # Lawphil's usual layout: <base>/<prefix><year>/<prefix>_<num>_<year>.html
    "ra": ("https://lawphil.net/statutes/repacts", "ra"), "act": ("https://lawphil.net/statutes/acts", "act"),
    "ca": ("https://lawphil.net/statutes/comacts", "ca"), "bp": ("https://lawphil.net/statutes/bataspam", "bp"),
    "pd": ("https://lawphil.net/statutes/presdecs", "pd"), "eo": ("https://lawphil.net/executive/execord", "eo"),
    "ao": ("https://lawphil.net/executive/ao", "ao"), "mo": ("https://lawphil.net/executive/mo", "mo"),
    "mc": ("https://lawphil.net/executive/mc", "mc"), "proc": ("https://lawphil.net/executive/proc", "proc"),
    "go": ("https://lawphil.net/executive/genor", "go"),
}


def guess_url(kind, num, year):
    if kind not in PATTERNS or not year.isdigit():
        return ""
    base, p = PATTERNS[kind]
    url = f"{base}/{p}{year}/{p}_{num.lower()}_{year}.html"
    try:
        urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}, method="HEAD"), timeout=30)
        print(f"# (no link in index; using Lawphil's standard URL {url})", file=sys.stderr)
        return url
    except Exception:  # noqa: BLE001
        return ""


def show(text, find=None, context=3, max_chars=None):
    if find:
        paras = [p for p in text.split("\n") if p.strip()]
        rx = re.compile(find, re.I)
        shown, out = set(), []
        for i, p in enumerate(paras):
            if rx.search(p):
                for j in range(max(0, i - 1), min(len(paras), i + 1 + context)):
                    if j not in shown:
                        shown.add(j)
                        out.append(paras[j])
                out.append("   ...")
        text = "\n".join(out) if out else f"(no paragraph matches {find!r})"
    if max_chars and len(text) > max_chars:
        text = text[:max_chars] + f"\n\n[... truncated at {max_chars} chars; use --find or --out]"
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", help="document type (ra, pd, eo, gr, ...) or a URL")
    ap.add_argument("number", nargs="?", help="number, e.g. 11232 or 221029")
    ap.add_argument("--year", help="pick the record from this year when numbers repeat (EOs, AOs...)")
    ap.add_argument("--irr", action="store_true", help="with 'ra N': fetch that law's IRR if Lawphil has it")
    ap.add_argument("--find", help="regex: print only matching paragraphs (+ context)")
    ap.add_argument("--context", type=int, default=3, help="paragraphs to show after each match")
    ap.add_argument("--max-chars", type=int, default=60000)
    ap.add_argument("--out", help="write full text to this file instead of stdout")
    a = ap.parse_args()

    if a.what.startswith("http"):
        url, pdf, meta = a.what, "", None
    else:
        if not a.number:
            ap.error("number required")
        hits = lookup(a.what.lower(), a.number, a.year, a.irr)
        if not hits:
            sys.exit(f"not found in local index: {a.what} {a.number}"
                     f"{' (' + a.year + ')' if a.year else ''}. Try scripts/search.py, or the index may be stale.")
        if len(hits) > 1:
            # EO/AO/MO/proclamation numbers restart with each President, and decisions can share
            # a G.R. No. with later resolutions: never guess silently.
            print(f"{len(hits)} documents match {a.what.upper()} {a.number}. Re-run with --year YYYY to pick one:")
            for h in hits[:25]:
                print(f"  --year {h[1][:4]}  {h[0]} | {h[1]} | {h[2][:100]}")
            sys.exit(2)
        meta = hits[0]
        url, pdf = meta[4], meta[5]
        print(f"# {meta[0]} ({meta[1]})\n# {meta[2]}\n# source: {url or pdf}\n", file=sys.stderr)

    if not url and not pdf and meta is not None:
        url = guess_url(a.what.lower(), a.number, meta[1][:4])
    if not url and pdf:
        url = pdf
    if not url:
        sys.exit("No full-text link recorded for this item, and Lawphil's usual URL pattern didn't work.\n"
                 "Try: the Supreme Court E-Library (elibrary.judiciary.gov.ph), the Official Gazette "
                 "(officialgazette.gov.ph, open in a browser), or a web search for the exact title.")
    if url.lower().endswith(".pdf"):
        os.makedirs(CACHE, exist_ok=True)
        path = os.path.join(CACHE, os.path.basename(url))
        if not os.path.exists(path):
            data, _ = get(url)
            with open(path, "wb") as f:
                f.write(data)
        print(f"PDF only. Downloaded to: {path}\nOpen it with your PDF reader tool (e.g. Read). Source: {url}")
        return
    data, ctype = get(url)
    if "pdf" in (ctype or "").lower() or data[:5] == b"%PDF-":  # e.g. CTA download links
        os.makedirs(CACHE, exist_ok=True)
        path = os.path.join(CACHE, re.sub(r"[^A-Za-z0-9._-]", "_", url.rsplit("/", 1)[-1]) + ".pdf")
        with open(path, "wb") as f:
            f.write(data)
        print(f"PDF document. Downloaded to: {path}\nOpen it with your PDF reader tool (e.g. Read). Source: {url}")
        return
    text = to_text(decode(data), url)
    # Lawphil occasionally files a document under the wrong number; warn when the page disagrees.
    if a.number and a.what.lower() in ("ra", "pd", "bp", "ca", "act", "eo", "loi", "loim") and not a.irr:
        head = text[:2500]
        nums = re.findall(r"(?:REPUBLIC ACT|PRESIDENTIAL DECREE|BATAS PAMBANSA|COMMONWEALTH ACT|"
                          r"EXECUTIVE ORDER|LETTERS? OF INSTRUCTIONS?|LETTER OF IMPLEMENTATION|ACT)\s+(?:NO|BLG)[.:]?\s*(\d+(?:-[A-Z])?)", head, re.I)
        if nums and a.number.lower() not in [n.lower() for n in nums]:
            print(f"WARNING: you asked for {a.what.upper()} {a.number} but this page's heading says "
                  f"No. {nums[0]}. The source may be mislabeled - verify against the PDF, the Official "
                  f"Gazette, or the Senate's records before relying on it.\n", file=sys.stderr)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"wrote {len(text)} chars to {a.out}")
        if pdf:
            print(f"(PDF version: {pdf})")
        return
    print(show(text, a.find, a.context, a.max_chars))
    if pdf and not a.find:
        print(f"\n[PDF version: {pdf}]")


if __name__ == "__main__":
    main()
