#!/usr/bin/env python3
"""
Index the Supreme Court E-Library (https://elibrary.judiciary.gov.ph), the judiciary's own
library. It fills gaps in the Lawphil indexes and adds collections Lawphil lacks:
Letters of Instruction and of Implementation, the National Administrative Register (agency
rules), records of the 1934-35 Constitutional Convention and the 1986 Constitutional
Commission, and more.

Output: data/indexes/elib-<collection>.tsv (number, date, title, extra, url, pdf) and
MANIFEST.json entries. Standard library only; polite (one request at a time, short pause).

    python3 scripts/build_elibrary_index.py              # everything (~1 hour)
    python3 scripts/build_elibrary_index.py elib-presidential-decrees elib-letters-of-instruction
    python3 scripts/build_elibrary_index.py --list
    python3 scripts/build_elibrary_index.py --fill-titles elib-letters-of-instruction   # add missing subjects

Note: on the E-Library's month listings, the shelves for Court of Appeals, CTA and
Sandiganbayan decisions, minute resolutions and several SC issuance types return the
Supreme Court decisions list instead of their own documents, so they are deliberately
NOT indexed here (indexing them would mislabel SC decisions as other courts' rulings).
"""
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

BASE = "https://elibrary.judiciary.gov.ph/thebookshelf/"
UA = "Mozilla/5.0 (compatible; ph-law-skill-indexer/1.0)"
PAUSE = 0.35
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "data", "indexes")

# key: (shelf id, label)
SHELVES = {
    "elib-republic-acts": (2, "Republic Acts (E-Library)"),
    "elib-acts": (28, "Acts 1900-1935 (E-Library)"),
    "elib-commonwealth-acts": (29, "Commonwealth Acts (E-Library)"),
    "elib-batas-pambansa": (25, "Batas Pambansa (E-Library)"),
    "elib-presidential-decrees": (26, "Presidential Decrees (E-Library)"),
    "elib-letters-of-instruction": (34, "Letters of Instruction (martial-law era and after)"),
    "elib-letters-of-implementation": (33, "Letters of Implementation (1973-1985)"),
    "elib-general-orders": (30, "General Orders (E-Library)"),
    "elib-executive-orders": (5, "Executive Orders (E-Library)"),
    "elib-administrative-orders": (6, "Administrative Orders (E-Library)"),
    "elib-proclamations": (7, "Presidential Proclamations (E-Library)"),
    "elib-memorandum-circulars": (8, "Memorandum Circulars, OP (E-Library)"),
    "elib-memorandum-orders": (9, "Memorandum Orders, OP (E-Library)"),
    "elib-national-administrative-register": (10, "National Administrative Register: agency rules filed with the UP Law Center (1941-2019)"),
    "elib-constitutions": (3, "Constitutions (E-Library)"),
    "elib-concon-1934": (49, "Records of the 1934-35 Constitutional Convention"),
    "elib-concom-1986": (24, "Records of the 1986 Constitutional Commission"),
    "elib-draft-constitution-1986": (45, "1986 Draft Constitution"),
    "elib-rules-of-court": (11, "Rules of Court (E-Library)"),
    "elib-sc-decisions": (1, "Supreme Court Decisions / Signed Resolutions (E-Library, 1996-)"),
}

MONTHS = {m: i for i, m in enumerate(
    "january february march april may june july august september october november december".split(), 1)}
MON3 = {m[:3]: i for m, i in MONTHS.items()}
ENTRY = re.compile(
    r"<a href='(https://elibrary\.judiciary\.gov\.ph/thebookshelf/showdocs/\d+/\d+)'>\s*<STRONG>(.*?)</STRONG>"
    r"(.*?)</a>", re.S | re.I)
TAG = re.compile(r"<[^>]+>")


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(TAG.sub(" ", s or ""))).strip()


def get(url):
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return ""
            time.sleep(2 ** attempt)
        except Exception:  # noqa: BLE001 - network hiccups
            time.sleep(2 ** attempt)
    print(f"    giving up on {url}", file=sys.stderr)
    return ""


def iso(datestr, fallback):
    m = re.search(r"([A-Za-z]+)\.?\s+(\d{1,2}),?\s+(\d{4})", datestr or "")
    if m and m.group(1).lower() in MONTHS:
        return f"{m.group(3)}-{MONTHS[m.group(1).lower()]:02d}-{int(m.group(2)):02d}"
    return fallback


def parse_listing(page, fallback_date):
    rows = []
    for url, strong, rest in ENTRY.findall(page):
        number = clean(strong)
        small = re.search(r"<small>(.*?)</small>", rest, re.S | re.I)
        title = clean(small.group(1)) if small else ""
        tail = clean(re.sub(r"<small>.*?</small>", " ", rest, flags=re.S | re.I))
        rows.append([number, iso(tail, fallback_date), title, "", url, ""])
    return rows


def scrape(key):
    shelf, label = SHELVES[key]
    page = get(f"{BASE}{shelf}")
    months = list(dict.fromkeys(re.findall(r"href='(" + re.escape(BASE) + r"docmonth/[^']+)'", page)))
    rows = parse_listing(page, "")  # some shelves list documents directly
    for i, murl in enumerate(months):
        m = re.search(r"docmonth/(\w+)/(\d{4})/", murl)
        fallback = f"{m.group(2)}-{MON3.get(m.group(1).lower()[:3], 1):02d}" if m else ""
        time.sleep(PAUSE)
        rows += parse_listing(get(murl), fallback)
        if i and i % 100 == 0:
            print(f"  {key}: month {i}/{len(months)} ({len(rows)} rows)", file=sys.stderr)
    # de-duplicate by URL
    seen, out = set(), []
    for r in rows:
        if r[4] not in seen:
            seen.add(r[4])
            if key == "elib-national-administrative-register":
                r[3] = r[0].split(" ")[0]  # issuing agency, e.g. BIR, POEA, SEC
            out.append(r)
    out.sort(key=lambda r: (r[1], r[0]), reverse=True)
    return out, label, len(months)


def summarize(body):
    """Build a subject line for documents without a heading (typical of Letters of Instruction):
    'Subject Matter: X' if present, else 'TO: <addressee> - <first directive sentence>'."""
    body = body.split("<!-- footer template -->")[0]
    text = re.sub(r"<\s*(br|/p|p|/div|div|/tr|/li)[^>]*>", "\n", body, flags=re.I)
    lines = [clean(x) for x in html.unescape(TAG.sub(" ", text)).split("\n")]
    lines = [x for x in lines if x and not x.startswith("[") and "printer friendly" not in x.lower()]
    for x in lines:
        m = re.match(r"subject(?: matter)?\s*:\s*(.+)", x, re.I)
        if m:
            return m.group(1)[:200]
    to = ""
    for i, x in enumerate(lines):
        if re.match(r"TO\s*:", x, re.I):
            to = x.rstrip("-– ")
            if len(to) < 45 and i + 1 < len(lines) and len(lines[i + 1]) < 80:
                to += ", " + lines[i + 1]  # addressee's office is usually on the next line
            break
    body_line = next((x for x in lines if len(x) > 60 and not re.match(r"(TO|FROM)\s*:", x, re.I)), "")
    if len(body_line) > 200:
        body_line = body_line[:200].rsplit(" ", 1)[0] + "…"
    return (f"{to} - {body_line}" if to and body_line else to or body_line)[:280]


def fill_titles(key):
    """Some listings (notably Letters of Instruction) omit the subject line. Read each such
    document's own page and take its heading so the entry becomes searchable."""
    path = os.path.join(OUT, f"{key}.tsv")
    lines = open(path, encoding="utf-8").read().splitlines()
    header, rows = lines[0], [(l.split("\t") + [""] * 6)[:6] for l in lines[1:]]
    todo = [r for r in rows if not r[2]]
    print(f"[{key}] filling {len(todo)} missing titles", file=sys.stderr)
    for i, r in enumerate(todo):
        time.sleep(PAUSE)
        page = get(r[4])
        body = page[page.find("single_content"):] if "single_content" in page else page
        h3 = re.search(r"<H3[^>]*>(.*?)</H3>", body, re.S | re.I)
        title = clean(h3.group(1)) if h3 else ""
        if not title:
            title = summarize(body)
        r[2] = title
        if i and i % 200 == 0:
            print(f"  {key}: {i}/{len(todo)}", file=sys.stderr)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(header + "\n")
        for r in rows:
            f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")


def main(argv):
    if "--fill-titles" in argv:
        for key in [a for a in argv if not a.startswith("-")]:
            fill_titles(key)
        return
    if "--list" in argv:
        for k, (s, label) in SHELVES.items():
            print(f"{k:42} shelf {s:>2}  {label}")
        return
    keys = [a for a in argv if not a.startswith("-")] or list(SHELVES)
    os.makedirs(OUT, exist_ok=True)
    mpath = os.path.join(OUT, "MANIFEST.json")
    for key in keys:
        if key not in SHELVES:
            sys.exit(f"unknown collection {key!r}; try --list")
        print(f"[{key}] scraping...", file=sys.stderr)
        rows, label, nmonths = scrape(key)
        with open(os.path.join(OUT, f"{key}.tsv"), "w", encoding="utf-8", newline="\n") as f:
            f.write("number\tdate\ttitle\textra\turl\tpdf\n")
            for r in rows:
                f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
        m = json.load(open(mpath, encoding="utf-8")) if os.path.exists(mpath) else {}
        m[key] = {"label": label, "records": len(rows), "source_total": None, "months_listed": nmonths,
                  "latest_date": max((r[1] for r in rows if r[1]), default=""),
                  "source": "elibrary.judiciary.gov.ph", "built": time.strftime("%Y-%m-%d")}
        with open(mpath, "w", encoding="utf-8") as f:
            json.dump(m, f, indent=2)
        print(f"[{key}] {len(rows)} rows from {nmonths} months", file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1:])
