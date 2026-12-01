#!/usr/bin/env python3
"""
Index the parts of the Lawphil library that are static HTML (not behind its JSON API):
Supreme Court circulars / administrative matters / orders, Rules of Court pages,
Bar Matters, Bar Bulletins, Sandiganbayan, agency issuances (COMELEC, CSC, BSP,
DOLE, DENR, ...), ARMM Regional Assembly acts, Congress pages, and the
international collection (treaties, UN, WTO, international cases).

Output: data/indexes/lawphil-other.tsv  (section, title, date, detail, url)

Standard library only. One request at a time with a pause.
Usage: python3 scripts/crawl_lawphil_static.py
"""
import html
import os
import re
import sys
import time
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (compatible; ph-law-skill-indexer/1.0)"
PAUSE = 0.4
ROOT = "https://lawphil.net/"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "data", "indexes", "lawphil-other.tsv")

# (section label, start page, max depth of index-page following)
START = [
    ("SC Circulars", "courts/supreme/cn/cn.html", 1),
    ("SC Revised Circulars", "courts/supreme/rcn/rcn.html", 1),
    ("SC Administrative Supervision of Courts Circulars", "courts/supreme/asc/asc.html", 1),
    ("SC Revised ASC Circulars", "courts/supreme/rasc/rasc.html", 1),
    ("SC Administrative Circulars", "courts/supreme/ac/ac.html", 1),
    ("SC Revised Administrative Circulars", "courts/supreme/rac/rac.html", 1),
    ("SC Administrative Matters", "courts/supreme/am/am.html", 1),
    ("SC Administrative Orders", "courts/supreme/ao/ao.html", 1),
    ("SC Memorandum Circulars", "courts/supreme/mc/mc.html", 1),
    ("SC Memorandum Orders", "courts/supreme/mo/mo.html", 1),
    ("SC Supervisory Circulars", "courts/supreme/sc/sc.html", 1),
    ("SC Rules & Issuances", "courts/rules/sc_ri.html", 1),
    ("Rules of Court - Civil Procedure", "courts/rules/civil.html", 0),
    ("Rules of Court - Special Proceedings", "courts/rules/spro.html", 0),
    ("Rules of Court - Criminal Procedure", "courts/rules/crim.html", 0),
    ("Rules of Court - Evidence", "courts/rules/evid.html", 0),
    ("Legal Ethics", "courts/rules/ethics.html", 0),
    ("Bar Matters", "courts/bm/bm.html", 2),
    ("Bar Bulletins", "courts/bm/bulletin/bb.html", 1),
    ("Bar Exam Questions", "courts/bm/barQ/barQs.html", 1),
    ("Sandiganbayan", "courts/sandigan/sandigan.html", 1),
    ("Agency Issuances", "administ/administ.html", 2),
    ("COMELEC", "administ/comelec/comelec.html", 2),
    ("Civil Service Commission", "administ/csc/csc.html", 2),
    ("ARMM Regional Legislative Assembly (Muslim Mindanao Autonomy Acts)", "administ/mmaa/mmaa.html", 2),
    ("Senate", "congress/senate/senate.html", 1),
    ("House of Representatives", "congress/house/house.html", 1),
    ("Treaties & International Agreements", "international/treaties/treaties.html", 1),
    ("United Nations", "international/un/un.html", 1),
    ("World Trade Organization", "international/wto/wto.html", 1),
    ("International Cases", "international/int_cases/int_cases.html", 1),
]

MONTHS = "january|february|march|april|may|june|july|august|september|october|november|december"
DATE = re.compile(rf"\b(?:{MONTHS})\s+\d{{1,2}},\s*\d{{4}}\b", re.I)
TAG = re.compile(r"<[^>]+>")
WS = re.compile(r"\s+")
SKIP = re.compile(r"(scrpts|imgs|images|styls|sitemap|index\.html$|lawphil\.html$|^mailto:|^javascript:)", re.I)


def clean(s):
    return WS.sub(" ", html.unescape(TAG.sub(" ", s or ""))).strip()


def fetch(url):
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=45) as r:
                raw = r.read()
            for enc in ("utf-8", "cp1252"):
                try:
                    return raw.decode(enc)
                except UnicodeDecodeError:
                    pass
            return raw.decode("latin-1")
        except Exception as e:  # noqa: BLE001 - network errors of all kinds
            if getattr(e, "code", None) == 404:
                return ""
            time.sleep(2 ** attempt)
    return ""


def is_index(url):
    """Lawphil index pages are named after their folder: comres2024/comres2024.html."""
    p = urllib.parse.urlparse(url).path
    parts = p.strip("/").split("/")
    if len(parts) >= 2 and parts[-1] == parts[-2] + ".html":
        return True
    return False


def extract(page_url, body):
    """Yield (title, date, detail, url, is_index) for each link in content rows / list items."""
    b = body[body.find("<body"):] if "<body" in body else body
    seen = set()
    # Table rows first: link text + remaining cell text is the subject.
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", b, re.S | re.I):
        cells = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S | re.I)
        for m in re.finditer(r'<a[^>]+(?:href|xref)="([^"#]+)"[^>]*>(.*?)</a>', row, re.S | re.I):
            href, text = m.group(1), clean(m.group(2))
            if SKIP.search(href) or not text:
                continue
            url = urllib.parse.urljoin(page_url, href)
            if url in seen:
                continue
            seen.add(url)
            rowtext = clean(row)
            d = DATE.search(rowtext)
            others = [clean(c) for c in cells if m.group(0) not in c]
            detail = " ".join(o for o in others if o and o != text)[:400]
            yield text, d.group(0) if d else "", detail, url
    # Then any other links (list pages such as treaties.html).
    for m in re.finditer(r'<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', b, re.S | re.I):
        href, text = m.group(1), clean(m.group(2))
        if SKIP.search(href) or not text:
            continue
        url = urllib.parse.urljoin(page_url, href)
        if url in seen:
            continue
        seen.add(url)
        yield text, "", "", url


AGENCIES = {
    "comelec": "COMELEC Resolutions", "csc": "Civil Service Commission", "bsp": "Bangko Sentral ng Pilipinas",
    "dar": "Dept. of Agrarian Reform", "doj": "Dept. of Justice", "dof": "Dept. of Finance",
    "denr": "DENR", "dole": "DOLE", "coa": "Commission on Audit", "lra": "Land Registration Authority",
    "philpost": "PhilPost", "op": "Office of the President", "ovp": "Office of the Vice President",
    "mmaa": "ARMM Regional Legislative Assembly (Muslim Mindanao Autonomy Acts)",
}
KEEP_EXTERNAL = ("Treaties", "United Nations", "World Trade", "International", "Senate", "House")


def refine(label, url):
    """Label rows by where the document lives, not by which start page reached it."""
    m = re.search(r"lawphil\.net/administ/([a-z0-9-]+)/", url)
    if m:
        return AGENCIES.get(m.group(1), m.group(1).upper() + " issuances")
    if "/congress/senate/" in url:
        return "Senate"
    if "/congress/house/" in url:
        return "House of Representatives"
    return label


def keep(label, url):
    internal = "lawphil.net/" in url
    return internal or label.startswith(KEEP_EXTERNAL)


def main():
    rows, visited = [], set()
    for label, start, depth in START:
        queue = [(ROOT + start, 0)]
        n0 = len(rows)
        while queue:
            url, d = queue.pop(0)
            if url in visited:
                continue
            visited.add(url)
            body = fetch(url)
            time.sleep(PAUSE)
            if not body:
                continue
            for title, date, detail, link in extract(url, body):
                internal = link.startswith(ROOT) or link.startswith("http://lawphil.net/")
                if internal and (is_index(link) or link.endswith(("/administ.html",))) and d < depth:
                    queue.append((link, d + 1))
                    continue
                if internal and is_index(link):
                    continue
                # Stay inside the section's own folder tree for internal links, keep external refs.
                rows.append([label, title, date, detail, link])
        print(f"{label}: {len(rows) - n0} links", file=sys.stderr)
    # de-duplicate by (section, url)
    out, seen = [], set()
    for r in rows:
        r[0] = refine(r[0], r[4])
        if not keep(r[0], r[4]) or r[4].endswith((".html#top",)):
            continue
        k = (r[0], r[4])
        if k not in seen:
            seen.add(k)
            out.append(r)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("section\ttitle\tdate\tdetail\turl\n")
        for r in out:
            f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
    print(f"wrote {len(out)} rows to {OUT}", file=sys.stderr)
    write_manifest(out)


def write_manifest(rows):
    """Record per-section freshness so users can see how current each part is."""
    import json
    mon = {m: i for i, m in enumerate(MONTHS.split("|"), 1)}
    latest = {}
    for r in rows:
        d = re.match(r"([A-Za-z]+)\s+(\d{1,2}),\s*(\d{4})", r[2] or "")
        if d and d.group(1).lower() in mon:
            iso = f"{d.group(3)}-{mon[d.group(1).lower()]:02d}-{int(d.group(2)):02d}"
            latest[r[0]] = max(latest.get(r[0], ""), iso)
    path = os.path.join(os.path.dirname(OUT), "MANIFEST.json")
    m = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    m["lawphil-other"] = {
        "label": "Static Lawphil sections: SC issuances, Bar matters, COMELEC resolutions, agency issuances, treaties, UN/WTO",
        "records": len(rows), "source_total": None,
        "latest_date": max(latest.values(), default=""),
        "latest_by_section": dict(sorted(latest.items())),
        "built": time.strftime("%Y-%m-%d"),
        "note": "Coverage is whatever Lawphil has posted on these static pages; check latest_by_section.",
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(m, f, indent=2)


if __name__ == "__main__":
    main()
