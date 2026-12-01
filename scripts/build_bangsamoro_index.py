#!/usr/bin/env python3
"""
Index the laws and bills of the Bangsamoro Parliament (BARMM) from its official website,
https://parliament.bangsamoro.gov.ph (WordPress API + each item's page).

Output:
  data/indexes/bangsamoro-autonomy-acts.tsv  (BAA number, date approved, title, session, page URL, PDF)
  data/indexes/bangsamoro-bills.tsv          (bill number if shown, date, title, status, page URL, PDF)

    python3 scripts/build_bangsamoro_index.py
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

API = "https://parliament.bangsamoro.gov.ph/wp-json/wp/v2/"
UA = "Mozilla/5.0 (compatible; ph-law-skill-indexer/1.0)"
PAUSE = 0.4
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "data", "indexes")


def get(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                return r.read().decode("utf-8", "replace"), r.headers
        except Exception:  # noqa: BLE001
            time.sleep(2 ** attempt)
    return "", {}


def text(h):
    h = re.sub(r"<script.*?</script>|<style.*?</style>", " ", h, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def listing(kind):
    items, page = [], 1
    while True:
        q = urllib.parse.urlencode({"per_page": 100, "page": page, "_fields": "id,date,link,title"})
        body, hdr = get(f"{API}{kind}?{q}")
        if not body:
            break
        batch = json.loads(body)
        items += batch
        if page >= int(hdr.get("X-WP-TotalPages", 1) or 1):
            break
        page += 1
        time.sleep(PAUSE)
    return items


def mdy(s):
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})", s or "")
    return f"{m.group(3)}-{int(m.group(1)):02d}-{int(m.group(2)):02d}" if m else ""


def build(kind, out, numrx, label):
    rows = []
    items = listing(kind)
    print(f"[{kind}] {len(items)} items", file=sys.stderr)
    for it in items:
        time.sleep(PAUSE)
        page, _ = get(it["link"])
        t = text(page)
        num = re.search(numrx, t)
        approved = re.search(r"Date (?:Approved|Filed|Enacted)\s*:\s*(\d{1,2}/\d{1,2}/\d{4})", t)
        status = re.search(r"(?:Status|Bill Status)\s*:\s*([A-Za-z ,/-]{3,60}?)(?:\s+[A-Z][a-z]+\s*:|$)", t)
        session = re.search(r"Session Approved\s*:\s*(\d+)", t)
        pdf = re.search(r'href="(https://parliament\.bangsamoro\.gov\.ph/wp-content/uploads/[^"]+\.pdf)"', page)
        extra = "; ".join(x for x in [
            f"session {session.group(1)}" if session else "",
            status.group(1).strip() if status else ""] if x)
        rows.append([
            f"{label} {num.group(1)}" if num else label,
            mdy(approved.group(1)) if approved else it["date"][:10],
            text(it["title"]["rendered"]),
            extra,
            it["link"],
            pdf.group(1) if pdf else "",
        ])
    rows.sort(key=lambda r: r[1], reverse=True)
    with open(os.path.join(OUT, out), "w", encoding="utf-8", newline="\n") as f:
        f.write("number\tdate\ttitle\textra\turl\tpdf\n")
        for r in rows:
            f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
    path = os.path.join(OUT, "MANIFEST.json")
    m = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    m[out[:-4]] = {"label": f"Bangsamoro Parliament: {label}s", "records": len(rows), "source_total": len(items),
                   "latest_date": max((r[1] for r in rows), default=""), "source": "parliament.bangsamoro.gov.ph",
                   "built": time.strftime("%Y-%m-%d")}
    json.dump(m, open(path, "w", encoding="utf-8"), indent=2)
    print(f"[{kind}] wrote {len(rows)} rows to {out}", file=sys.stderr)


if __name__ == "__main__":
    build("bta-acts", "bangsamoro-autonomy-acts.tsv", r"\bBAA\s*(?:No\.?)?\s*(\d+)", "Bangsamoro Autonomy Act No.")
    build("bta-bills", "bangsamoro-bills.tsv", r"\b(?:Parliament |PB |BTA )?Bill\s*No\.?\s*(\d+)", "Parliament Bill No.")
