#!/usr/bin/env python3
"""
Search the local indexes of Philippine laws, issuances and decisions (data/indexes/*.tsv).

Examples:
    python3 scripts/search.py data privacy
    python3 scripts/search.py "anti-hazing" --type ra
    python3 scripts/search.py rice tariff --from 2019
    python3 scripts/search.py diborsyo                 # Filipino terms are expanded (-> divorce)
    python3 scripts/search.py --number 10173           # any document numbered 10173
    python3 scripts/search.py "psychological incapacity" --type juris --limit 40
    python3 scripts/search.py martial law --type proc,go,juris
    python3 scripts/search.py comelec resolution 2025 --type other

Every word must appear (AND). Use "a|b" inside one word for OR, e.g. "tax|taxation".
Types: name ra act ca bp pd eo ao mo mc proc go juris other (comma-separated). Default: all.
"name" is a curated table of popular/short/Filipino names ("Data Privacy Act", "Batas Kasambahay",
"Bawal Bastos Law") mapped to official numbers; those matches are listed first.
Otherwise results are newest first. Standard library only.
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(os.path.dirname(HERE), "data", "indexes")

FILES = {
    "ra": "republic-acts.tsv", "act": "acts.tsv", "ca": "commonwealth-acts.tsv",
    "bp": "batas-pambansa.tsv", "pd": "presidential-decrees.tsv", "eo": "executive-orders.tsv",
    "ao": "administrative-orders.tsv", "mo": "memorandum-orders.tsv", "mc": "memorandum-circulars.tsv",
    "proc": "proclamations.tsv", "go": "general-orders.tsv", "juris": "jurisprudence-*.tsv",
    "other": "lawphil-other.tsv", "name": "popular-names.tsv",
}

# Filipino -> English expansion so a Tagalog query still hits English-titled records.
FIL = {
    "batas": "law|act", "kautusan": "order", "proklamasyon": "proclamation", "diborsyo": "divorce",
    "diborsiyo": "divorce", "hiwalayan": "divorce|separation|annulment", "kasal": "marriage",
    "pagpapawalang-bisa": "annulment|nullity", "pamilya": "family", "anak": "child|children|filiation",
    "bata": "child|children|minor", "kabataan": "youth", "kababaihan": "women", "babae": "women|woman",
    "manggagawa": "labor|worker|employee", "trabaho": "labor|employment|work", "sahod": "wage",
    "suweldo": "wage|salary", "buwis": "tax|taxation", "lupa": "land", "lupain": "land",
    "magsasaka": "farmer|agrarian", "mangingisda": "fisherfolk|fisheries", "pangisdaan": "fisheries",
    "kalikasan": "environment|natural", "kapaligiran": "environment", "basura": "waste|solid waste",
    "tubig": "water", "kuryente": "electric|power|energy", "droga": "drug|dangerous drugs",
    "halalan": "election", "eleksyon": "election", "botante": "voter", "katiwalian": "graft|corruption",
    "korapsyon": "graft|corruption", "pandarambong": "plunder", "krimen": "crime|penal",
    "kulungan": "jail|prison|penal", "bilangguan": "prison|jail", "pulis": "police",
    "sundalo": "armed forces|military", "kalusugan": "health", "ospital": "hospital",
    "edukasyon": "education", "paaralan": "school", "guro": "teacher", "estudyante": "student",
    "kalakalan": "trade|commerce", "negosyo": "business|enterprise", "korporasyon": "corporation",
    "bangko": "bank", "pautang": "loan|credit|lending", "utang": "debt|loan|obligation",
    "kontrata": "contract", "upa": "rent|lease", "paupahan": "rent|lease", "pabahay": "housing",
    "katutubo": "indigenous", "may-kapansanan": "disability|disabled", "pwd": "disability|disabled",
    "matanda": "senior citizen|elderly", "nakatatanda": "senior citizen|elderly",
    "karahasan": "violence", "panggagahasa": "rape", "pang-aabuso": "abuse",
    "pagkamamamayan": "citizenship", "dayuhan": "alien|foreign", "imigrasyon": "immigration",
    "ofw": "migrant workers|overseas", "barangay": "barangay", "lalawigan": "province",
    "lungsod": "city", "bayan": "municipality|town", "pista": "holiday|festival", "piyesta": "holiday|festival",
    "pista opisyal": "holiday", "wika": "language", "filipino": "filipino",
    "konstitusyon": "constitution", "saligang-batas": "constitution", "korte": "court",
    "hukuman": "court|judiciary", "kataas-taasang hukuman": "supreme court",
    "privacy": "privacy", "datos": "data", "internet": "internet|cyber|online",
}


def expand(term):
    t = term.lower()
    if t in FIL:
        return f"(?:{re.escape(t)}|{FIL[t]})"
    return t if "|" in t else re.escape(t)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("terms", nargs="*")
    ap.add_argument("--type", default="", help="comma-separated: " + " ".join(FILES))
    ap.add_argument("--from", dest="yfrom", type=int)
    ap.add_argument("--to", dest="yto", type=int)
    ap.add_argument("--number", help="match the document number (e.g. 10173, 'A.M. No. 19-10-20-SC')")
    ap.add_argument("--limit", type=int, default=30)
    ap.add_argument("--urls", action="store_true", help="print full-text URLs on a second line")
    a = ap.parse_args()
    if not a.terms and not a.number and not (a.yfrom or a.yto or a.type):
        ap.error("give search words, --number, or a filter (--type/--from/--to)")

    types = [t.strip() for t in a.type.split(",") if t.strip()] or list(FILES)
    bad = [t for t in types if t not in FILES]
    if bad:
        ap.error(f"unknown type(s) {bad}")
    rxs = [re.compile(expand(t), re.I) for t in a.terms]
    numrx = re.compile(rf"(?<![\d-]){re.escape(a.number.strip())}(?![\d])", re.I) if a.number else None

    hits = []
    for t in types:
        for fn in sorted(glob.glob(os.path.join(INDEX, FILES[t]))):
            with open(fn, encoding="utf-8") as f:
                header = next(f).rstrip("\n").split("\t")
                other = header[0] == "section"
                names = header[0] == "name"
                for line in f:
                    c = line.rstrip("\n").split("\t")
                    if names:  # name, number, aliases
                        c += [""] * (3 - len(c))
                        number, date, title, extra, url, pdf = c[1], "", c[0], c[2], "", ""
                        hay = " ".join(c[:3])
                    elif other:  # section, title, date, detail, url
                        number, date, title, extra, url, pdf = c[1], c[2], c[3], c[0], c[4], ""
                        hay = " ".join(c[:4])
                    else:      # number, date, title, extra, url, pdf
                        c += [""] * (6 - len(c))
                        number, date, title, extra, url, pdf = c[:6]
                        hay = f"{number} {title} {extra}"
                    if numrx and not numrx.search(number):
                        continue
                    if rxs and not all(r.search(hay) for r in rxs):
                        continue
                    y = re.search(r"(\d{4})", date)
                    y = int(y.group(1)) if y else None
                    if a.yfrom and (not y or y < a.yfrom):
                        continue
                    if a.yto and (not y or y > a.yto):
                        continue
                    hits.append((date, t, number, title, extra, url or pdf))

    hits.sort(key=lambda h: (h[1] == "name", h[0]), reverse=True)
    print(f"{len(hits)} match(es){' - showing ' + str(a.limit) if len(hits) > a.limit else ''}")
    for date, t, number, title, extra, url in hits[: a.limit]:
        tag = f" [{extra}]" if t in ("juris", "other", "name") and extra else ""
        print(f"{t:5} | {number} | {date} | {title[:160]}{tag}")
        if a.urls:
            print(f"        {url}")


if __name__ == "__main__":
    main()
