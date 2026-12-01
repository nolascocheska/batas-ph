#!/usr/bin/env python3
"""
Index decisions of the Court of Tax Appeals and the Sandiganbayan from their own websites.

  CTA  (https://cta.judiciary.gov.ph): the site's month-by-month decisions/resolutions search
       -> data/indexes/cta-decisions.tsv  (case no., year-month, parties, division/type/disposal/nature, PDF link)
  Sandiganbayan (https://sb.judiciary.gov.ph): decisions/resolutions PDFs in the site's media library,
       filtered to files named like cases (SB-YY-CRM-..., Civil Case No. ..., SB-YY-SCA/AR ...)
       -> data/indexes/sandiganbayan-decisions.tsv

The Court of Appeals publishes only the last 7 days of decisions in bulk (older ones are reachable
only by case-number search), so CA decisions cannot be indexed this way.

    python3 scripts/build_courts_index.py            # both
    python3 scripts/build_courts_index.py cta        # or: sb
Standard library only; polite pauses.
"""
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (compatible; ph-law-skill-indexer/1.0)"
PAUSE = 0.4
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "data", "indexes")
MON = {m: i for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split(), 1)}


def req(url, data=None):
    body = urllib.parse.urlencode(data).encode() if data is not None else None
    headers = {"User-Agent": UA, "X-Requested-With": "XMLHttpRequest"}
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=body, headers=headers), timeout=60) as r:
                return r.read().decode("utf-8", "replace"), r.headers
        except Exception:  # noqa: BLE001
            time.sleep(2 ** attempt)
    return "", {}


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def write(name, rows, label, source, total=None):
    rows.sort(key=lambda r: r[1], reverse=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write("number\tdate\ttitle\textra\turl\tpdf\n")
        for r in rows:
            f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
    path = os.path.join(OUT, "MANIFEST.json")
    m = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    m[name[:-4]] = {"label": label, "records": len(rows), "source_total": total,
                    "latest_date": max((r[1] for r in rows), default=""), "source": source,
                    "built": time.strftime("%Y-%m-%d")}
    json.dump(m, open(path, "w", encoding="utf-8"), indent=2)
    print(f"wrote {len(rows)} rows to {name}", file=sys.stderr)


def cta():
    rows, seen = [], set()
    this_year = int(time.strftime("%Y"))
    for year in range(1955, this_year + 1):
        got_year = 0
        for month in range(1, 13):
            time.sleep(PAUSE)
            page, _ = req("https://cta.judiciary.gov.ph/resultset2",
                          {"divisionSel": "", "yearSel": year, "monthSel": month,
                           "caseType": "", "disposalType": "", "noc": ""})
            for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S):
                cells = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
                if len(cells) < 8:
                    continue
                title = re.search(r'title="([^"]*)"', cells[0])
                dl = re.search(r"href ?='([^']*download[^']*)'", tr)
                case = clean(cells[0])
                div, yr, mon, ctype, disp, nature = (clean(c) for c in cells[1:7])
                url = "https://cta.judiciary.gov.ph/" + dl.group(1).lstrip("/") if dl else ""
                key = (case, disp, url)
                if key in seen:
                    continue
                seen.add(key)
                number = f"CTA EB No. {case[3:]}" if case.startswith("EB ") else f"CTA Case No. {case}"
                date = f"{yr}-{MON.get(mon[:3].upper(), month):02d}"
                rows.append([number, date, clean(title.group(1)) if title else "",
                             f"{div}; {ctype}; {disp}; {nature}", url, url])
                got_year += 1
        if got_year:
            print(f"  CTA {year}: {got_year}", file=sys.stderr)
    write("cta-decisions.tsv", rows, "Court of Tax Appeals decisions and resolutions (cta.judiciary.gov.ph)",
          "cta.judiciary.gov.ph")


CASE = re.compile(r"(SB-\d{2}-(?:CRM|SCA|AR|CVL|A/R)-[\dA-Z-]+|Civil[ _-]Case[ _-]No[._ -]*[\dA-Z-]+|"
                  r"Crim(?:inal)?[ _-]Case[ _-]No[._ -]*[\dA-Z-]+)", re.I)


def sb():
    rows, page, total = [], 1, None
    while True:
        q = urllib.parse.urlencode({"per_page": 100, "page": page, "mime_type": "application/pdf",
                                    "_fields": "date,title,source_url"})
        body, hdr = req(f"https://sb.judiciary.gov.ph/wp-json/wp/v2/media?{q}")
        if not body:
            break
        total = int(hdr.get("X-WP-Total", 0) or 0)
        for it in json.loads(body):
            t = clean(it["title"]["rendered"])
            m = CASE.search(t)
            if not m:
                continue
            parts = t.split("_")
            when = re.search(r"(\d{1,2})_(\d{1,2})_(\d{4})", t)
            date = f"{when.group(3)}-{int(when.group(1)):02d}-{int(when.group(2)):02d}" if when else it["date"][:10]
            kind = parts[1] if len(parts) > 2 else ""
            parties = parts[3] if len(parts) > 3 else t
            rows.append([m.group(1).replace("_", " "), date, parties, kind, it["source_url"], it["source_url"]])
        if page >= int(hdr.get("X-WP-TotalPages", 1) or 1):
            break
        page += 1
        time.sleep(PAUSE)
    write("sandiganbayan-decisions.tsv", rows,
          "Sandiganbayan decisions and resolutions (PDFs in sb.judiciary.gov.ph media library)",
          "sb.judiciary.gov.ph", total)


if __name__ == "__main__":
    which = sys.argv[1:] or ["cta", "sb"]
    if "sb" in which:
        sb()
    if "cta" in which:
        cta()
