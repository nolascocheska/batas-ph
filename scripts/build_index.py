#!/usr/bin/env python3
"""
Rebuild the searchable indexes in data/indexes/ from the Lawphil Project
(Arellano Law Foundation, https://lawphil.net), which mirrors Philippine
statutes, executive issuances and Supreme Court decisions.

Standard library only. Polite by default (one request at a time, short pause).

Usage:
    python3 scripts/build_index.py                 # rebuild everything (~10-15 min)
    python3 scripts/build_index.py republic execord # rebuild only some collections
    python3 scripts/build_index.py --list           # show collection keys

Each collection becomes data/indexes/<key>.tsv with columns:
    number  date  title  extra  url  pdf
where `extra` is the issuing president (executive issuances) or the ponente
(decisions), and `url` / `pdf` are full-text links on lawphil.net.
Jurisprudence is split by decade (jurisprudence-1990s.tsv, ...) to keep files small.
"""
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://lawphil.net/api/public/"
UA = "Mozilla/5.0 (compatible; ph-law-skill-indexer/1.0)"
PAUSE = 0.3
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "data", "indexes")

# key: (api endpoint, number field, url base, url prefix, flat layout, label)
COLLECTIONS = {
    "republic-acts": ("republic", "ra_number", "https://lawphil.net/statutes/repacts", "ra", False,
                      "Republic Acts (1946-present) and their IRRs"),
    "acts": ("acts", "act_number", "https://lawphil.net/statutes/acts", "act", False,
             "Acts of the Philippine Commission / Legislature (1900-1935)"),
    "commonwealth-acts": ("commonwealth", "ca_number", "https://lawphil.net/statutes/comacts", "ca", False,
                          "Commonwealth Acts (1935-1946)"),
    "batas-pambansa": ("bataspambansa", "bp_number", "https://lawphil.net/statutes/bataspam", "bp", False,
                       "Batas Pambansa (1978-1985)"),
    "presidential-decrees": ("presidential", "pd_number", "https://lawphil.net/statutes/presdecs", "pd", True,
                             "Presidential Decrees (Marcos Sr., 1972-1986)"),
    "executive-orders": ("execord", "execord_number", "https://lawphil.net/executive/execord", "eo", False,
                         "Executive Orders"),
    "administrative-orders": ("ao", "ao_number", "https://lawphil.net/executive/ao", "ao", False,
                              "Administrative Orders (Office of the President)"),
    "memorandum-orders": ("mo", "mo_number", "https://lawphil.net/executive/mo", "mo", False,
                          "Memorandum Orders (Office of the President)"),
    "memorandum-circulars": ("mc", "mc_number", "https://lawphil.net/executive/mc", "mc", False,
                             "Memorandum Circulars (Office of the President)"),
    "proclamations": ("proclamations", "proc_number", "https://lawphil.net/executive/proc", "proc", False,
                      "Presidential Proclamations"),
    "general-orders": ("genor", "genor_number", "https://lawphil.net/executive/genor", "go", False,
                       "General Orders (incl. martial-law era)"),
    "jurisprudence": ("jurisprudence", None, "https://lawphil.net/judjuris", "", True,
                      "Supreme Court decisions and resolutions (1901-present)"),
}

TAG = re.compile(r"<[^>]+>")
WS = re.compile(r"\s+")


def clean(v):
    if v is None:
        return ""
    v = TAG.sub(" ", str(v))
    v = html.unescape(v)
    return WS.sub(" ", v).strip()


def get(endpoint, page, sort, year=None, month=None):
    params = {"rows": 100, "sort": sort, "search": "", "page": page}
    if year:
        params["year"] = year
    if month:
        params["month"] = month
    url = f"{API}{endpoint}?{urllib.parse.urlencode(params)}"
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode("utf-8", "replace"), strict=False)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ConnectionError) as e:
            wait = 2 ** attempt
            print(f"    retry {attempt + 1} on page {page} in {wait}s ({e})", file=sys.stderr)
            time.sleep(wait)
    raise RuntimeError(f"giving up on {url}")


def year_of(fn):
    m = re.search(r"_(\d{4})\.\w+$", fn or "")
    return m.group(1) if m else ""


def links(key, rec):
    endpoint, numkey, base, prefix, flat, _ = COLLECTIONS[key]
    url = (rec.get("url") or "").replace("\\", "/")
    pdf = (rec.get("pdf_path") or "").replace("\\", "/") if rec.get("pdf_availability") else ""
    if key == "jurisprudence":
        h = url if url.startswith("http") else (f"{base}/{url}" if url else "")
        p = f"{base}/{pdf}" if pdf else ""
        return h, p
    if url and not url.startswith("http"):
        url = f"{base}/{url}" if flat else f"{base}/{prefix}{year_of(url)}/{url}"
    if pdf:
        pdf = f"{base}/pdf/{pdf}" if flat else f"{base}/{prefix}{year_of(pdf)}/pdf/{pdf}"
    return url, pdf


def row(key, rec):
    _, numkey, *_ = COLLECTIONS[key]
    if key == "jurisprudence":
        number = rec.get("gr_number") or rec.get("am_number") or ""
        title = rec.get("citation")
        extra = rec.get("ponente")
    elif key == "presidential-decrees":
        number = rec.get(numkey)
        title = rec.get("citation") or rec.get("subject")
        extra = rec.get("tenure")
    else:
        number = rec.get(numkey)
        title = rec.get("description") or rec.get("citation")
        extra = rec.get("tenure")
    date = (rec.get("date") or "")[:10]
    url, pdf = links(key, rec)
    return [clean(number), date, clean(title), clean(extra), url, pdf]


def sweep(endpoint, recs, sort="az", year=None, month=None):
    """Page through the collection (or one year/month slice) and add every row to recs.
    The API's valid sort values are newest, oldest, az, za. "az" orders by document number,
    which is unique, so pages don't shift (sorting on dates alone repeats rows that share a date)."""
    first = get(endpoint, 1, sort, year, month)
    total = first.get("total") or 0
    recs.update({r["id"]: r for r in first.get("data", [])})
    last = first.get("last_page") or 1
    for page in range(2, last + 1):
        time.sleep(PAUSE)
        recs.update({r["id"]: r for r in get(endpoint, page, sort, year, month).get("data", [])})
        if page % 100 == 0:
            print(f"    page {page}/{last} ({len(recs)} rows so far)", file=sys.stderr)
    return total


def archives(endpoint):
    req = urllib.request.Request(f"{API}archives/{endpoint}", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def scrape(key):
    endpoint = COLLECTIONS[key][0]
    recs = {}
    total = sweep(endpoint, recs, "az")
    if len(recs) < total:  # belt and braces: a second ordering, then per-year slices
        print(f"  {key}: {len(recs)}/{total} after az pass; trying 'oldest'", file=sys.stderr)
        sweep(endpoint, recs, "oldest")
    if len(recs) < total:
        print(f"  {key}: {len(recs)}/{total}; slicing by year", file=sys.stderr)
        for y in sorted(archives(endpoint)):
            time.sleep(PAUSE)
            sweep(endpoint, recs, "az", y)
    return recs, total


def write(path, rows):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("number\tdate\ttitle\textra\turl\tpdf\n")
        for r in rows:
            f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")


def main(argv):
    if "--list" in argv:
        for k, v in COLLECTIONS.items():
            print(f"{k:24} {v[5]}")
        return
    keys = [a for a in argv if not a.startswith("-")] or list(COLLECTIONS)
    os.makedirs(OUT, exist_ok=True)
    manifest_path = os.path.join(OUT, "MANIFEST.json")
    manifest = {}
    if os.path.exists(manifest_path):
        with open(manifest_path, encoding="utf-8") as f:
            manifest = json.load(f)
    for key in keys:
        if key not in COLLECTIONS:
            sys.exit(f"unknown collection {key!r}; try --list")
        print(f"[{key}] scraping...", file=sys.stderr)
        recs, total = scrape(key)
        rows = [row(key, r) for r in recs.values()]
        rows.sort(key=lambda r: (r[1], r[0]), reverse=True)
        if key == "jurisprudence":
            for old in os.listdir(OUT):
                if old.startswith("jurisprudence-"):
                    os.remove(os.path.join(OUT, old))
            by_decade = {}
            for r in rows:
                d = (r[1][:3] + "0s") if r[1][:3].isdigit() else "undated"
                by_decade.setdefault(d, []).append(r)
            for d, rs in by_decade.items():
                write(os.path.join(OUT, f"jurisprudence-{d}.tsv"), rs)
        else:
            write(os.path.join(OUT, f"{key}.tsv"), rows)
        manifest[key] = {
            "label": COLLECTIONS[key][5],
            "records": len(rows),
            "source_total": total,
            "latest_date": max((r[1] for r in rows if r[1]), default=""),
            "built": time.strftime("%Y-%m-%d"),
        }
        print(f"[{key}] {len(rows)} rows (source reports {total})", file=sys.stderr)
        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2)


if __name__ == "__main__":
    main(sys.argv[1:])
