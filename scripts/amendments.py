#!/usr/bin/env python3
"""
List later laws whose titles cite a statute: the quick check for amendments.

    python3 scripts/amendments.py ra 8424 --section 24      # Tax Code: TRAIN, CMEPA... name Sec. 24 (*)
    python3 scripts/amendments.py act 3815 --article 315    # Revised Penal Code (also read RA 10951)
    python3 scripts/amendments.py ra 3019 --section 11      # finds BP 195 and RA 10910 (prescription)
    python3 scripts/amendments.py pd 442 --article 297,282  # Labor Code: give the new AND old number
    python3 scripts/amendments.py eo 209 --year 1987 --article 39   # Family Code: EO numbers repeat
    python3 scripts/amendments.py ra 10173 --all            # every later title citing it

Why: Lawphil and the E-Library show statutes AS ENACTED, so text from fetch.py can be decades out
of date (the Penal Code's 1930 peso amounts, the Tax Code's 1997 rates). Amending laws nearly
always cite the law they amend in their long titles: by number ("Section 21 of Republic Act No.
9165"), by number in words ("Republic Act Numbered thirty Hundred and Nineteen"), or by name ("the
National Internal Revenue Code of 1997, as Amended"), and they often list the sections they touch.
This scans the RA, PD, BP, EO, CA and Act indexes for later titles that cite the law, and stars (*)
the ones whose titles name the section/article asked about. Read a starred law before quoting that
provision, e.g. python3 scripts/fetch.py ra 10640 --find "Section 21".

Limits: titles are a strong signal, not proof. An omnibus law can amend a provision without naming
it in its title; a title can cite a law without amending it ("in relation to..."); and Supreme
Court rulings that strike provisions are not in titles (references/unconstitutional-and-gaps.md).
Labor Code titles use the article numbers of their day: old numbers before the 2015 renumbering.

fetch.py can import this: amendments.report(kind, number, date, provision) returns the lines to
print. Standard library only.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(os.path.dirname(HERE), "data", "indexes")

FILES = {
    "ra": ["republic-acts.tsv", "elib-republic-acts.tsv", "supplement-republic-acts.tsv"],
    "pd": ["presidential-decrees.tsv", "elib-presidential-decrees.tsv", "supplement-presidential-decrees.tsv"],
    "bp": ["batas-pambansa.tsv", "elib-batas-pambansa.tsv"],
    "eo": ["executive-orders.tsv", "elib-executive-orders.tsv"],
    "ca": ["commonwealth-acts.tsv", "elib-commonwealth-acts.tsv"],
    "act": ["acts.tsv", "elib-acts.tsv"],
}
SHORT = {"ra": "RA", "pd": "PD", "bp": "BP", "eo": "EO", "ca": "CA", "act": "Act"}
# How titles name each kind before the number
PREFIX = {
    "ra": r"(?:Republic\s+Act|R\.\s?A\.|\bRA)",
    "pd": r"(?:Presidential\s+Decree|P\.\s?D\.|\bPD)",
    "bp": r"(?:Batas\s+Pambansa|B\.\s?P\.|\bBP)",
    "eo": r"(?:Executive\s+Order|E\.\s?O\.|\bEO)",
    "ca": r"(?:Commonwealth\s+Act|C\.\s?A\.)",
    "act": r"(?<!Republic )(?<!Commonwealth )(?<!REPUBLIC )(?<!COMMONWEALTH )\bAct",
}
NUMWORD = r"(?:Numbered|Number|Nos?\.?|Blg\.?|Bilang)"
# Names a title may use instead of the number, beyond popular-names.tsv (spelling variants seen in titles)
NAME_VARIANTS = {
    ("ra", "8424"): [r"National\s+(?:Internal\s+)?Revenue\s+Code"],   # RA 11976 drops "Internal"
    ("ra", "9165"): [r"(?:Comprehensive\s+)?Dangerous\s+Drugs\s+Act\s+of\s+2002"],
    ("ra", "3019"): [r"Anti[-\s]?Graft\s+and\s+Corrupt\s+Practices\s+Act"],
    ("act", "3815"): [r"Revised\s+Penal\s+Code"],
    ("pd", "442"): [r"Labor\s+Code\s+of\s+the\s+Philippines"],
    ("eo", "209"): [r"Family\s+Code"],
    ("eo", "292"): [r"(?:Revised\s+)?Administrative\s+Code\s+of\s+1987"],
}
NOTES = {
    ("pd", "442"): "Labor Code titles use the article numbers of their day (old numbers before 2016): "
                   "pass both, e.g. --article 297,282. Current text: python3 scripts/labor_code.py --article 297.",
    ("act", "3815"): "RA 10951 (2017) re-set the amounts and fines across the Code without naming articles "
                     "in its title: read it for any amount-based penalty (theft, estafa, malicious mischief...).",
    ("ra", "8424"): "Many sections were rewritten more than once: read the NEWEST starred law first, then "
                    "references/tax-law.md.",
}

UNITS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve "
                                     "thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split())}
TENS = {w: 10 * i for i, w in enumerate("_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()) if w != "_"}
TAIL = re.compile(r"(\d+(?:\s*-\s*[A-Za-z0-9]+)?)\s*$")


def words_to_number(text):
    """'thirty Hundred and Nineteen' -> 3019, 'Twenty-Seven Hundred and Eleven' -> 2711,
    'Three Thousand Nineteen' -> 3019. Reads number words from the start; None if there are none."""
    total = current = 0
    seen = False
    for tok in re.split(r"[\s-]+", text.strip().lower()):
        if tok in UNITS:
            current += UNITS[tok]
        elif tok in TENS:
            current += TENS[tok]
        elif tok == "hundred" and seen:
            current *= 100
        elif tok == "thousand" and seen:
            total, current = total + current * 1000, 0
        elif tok == "and" and seen:
            continue
        else:
            break
        seen = True
    return total + current if seen else None


JUNK = re.compile(r"\s(?:[a-z]{2,4}\d{4}/|\S+\.(?:pdf|html|png)\b)")


def clean_title(title):
    """About 50 index titles carry scraped page residue ('... ra2004/pdra_9256_2004.pdf ...'), sometimes
    with a neighbouring law's title glued on; cut it so a law isn't matched by its neighbour's words."""
    return JUNK.split(title, 1)[0]


ITEM = re.compile(r"(\d+(?:-[A-Za-z])?(?:\([A-Za-z0-9]+\))*|[A-Za-z]+(?:-[A-Za-z]+)?)")
SEP = re.compile(r"\s*(,\s*and|,\s*&|,|and|&|to|through|thru)\s*", re.I)
PROV_START = re.compile(r"\b(?:Sections?|Secs?\.|Articles?|Arts?\.)\s+", re.I)


def provisions_in(title):
    """Section/article numbers a title names: 'Amending Sections 5, 6, 24 and 25' -> {'5','6','24','25'};
    'Sections Eight, Nine, Ten, Eleven, and thirteen' -> {'8','9','10','11','13'}; ranges expand."""
    found = set()
    for m in PROV_START.finditer(title):
        pos, prev, ranged = m.end(), None, False
        while True:
            im = ITEM.match(title, pos)
            if not im:
                break
            tok = im.group(1)
            if tok[0].isdigit():
                val = re.sub(r"\(.*$", "", tok).lower()
            else:
                n = words_to_number(tok)
                val = str(n) if n is not None else None
            if val is None:
                break
            if ranged and prev and prev.isdigit() and val.isdigit() and 0 < int(val) - int(prev) < 400:
                found.update(str(x) for x in range(int(prev), int(val) + 1))
            elif ranged and prev and re.fullmatch(r"\d+-[a-z]", prev) and re.fullmatch(r"\d+-[a-z]", val) \
                    and prev[:-2] == val[:-2] and prev[-1] < val[-1]:  # "266-A to 266-D"
                found.update(f"{val[:-2]}-{chr(x)}" for x in range(ord(prev[-1]), ord(val[-1]) + 1))
            found.add(val)
            prev, pos = val, im.end()
            sm = SEP.match(title, pos)
            if not sm:
                break
            ranged = sm.group(1).lower() in ("to", "through", "thru")
            pos = sm.end()
    return found


def popular_names(kind, num):
    """Names like 'Revised Penal Code' that later titles use instead of the number."""
    pats = list(NAME_VARIANTS.get((kind, num.lower()), []))
    fn = os.path.join(INDEX, "popular-names.tsv")
    if os.path.exists(fn):
        with open(fn, encoding="utf-8") as f:
            next(f)
            for line in f:
                c = line.rstrip("\n").split("\t")
                if len(c) < 2:
                    continue
                m = re.match(r"(Republic Act|Act|Commonwealth Act|Batas Pambansa|Presidential Decree|Executive Order)"
                             r"\s+(?:No\.|Blg\.)\s*(\S+)$", c[1].strip())
                if not m or m.group(2).lower() != num.lower():
                    continue
                k = {"Republic Act": "ra", "Act": "act", "Commonwealth Act": "ca", "Batas Pambansa": "bp",
                     "Presidential Decree": "pd", "Executive Order": "eo"}[m.group(1)]
                if k != kind:
                    continue
                name = re.sub(r"\s*\(.*?\)\s*", " ", c[0])
                name = re.sub(r"\s+of\s+(?:the\s+Philippines|\d{4})\b.*$", "", name, flags=re.I).strip()
                if len(name) >= 12 and len(name.split()) >= 2:
                    pats.append(r"\b" + r"[-\s]+".join(re.escape(w) for w in re.split(r"[-\s]+", name)) + r"\b")
    return pats


def citation_matcher(kind, num):
    """A function title -> bool: does this title cite <kind> <num>?"""
    names = popular_names(kind, num)
    digit_rx = re.compile(PREFIX[kind] + r"\s*" + NUMWORD + r"?\s*" + re.escape(num) + r"(?!\d|-[A-Za-z0-9])", re.I)
    name_rx = re.compile("|".join(f"(?:{p})" for p in names), re.I) if names else None
    words_rx = re.compile(PREFIX[kind] + r"\s+" + NUMWORD + r"\s+([A-Za-z][A-Za-z\s-]{2,80})", re.I)
    use_number = not (kind == "eo" and names)  # EO numbers restart per President: trust the name when known

    def cites(title):
        if name_rx and name_rx.search(title):
            return True
        if not use_number:
            return False
        if digit_rx.search(title):
            return True
        if num.isdigit():
            for m in words_rx.finditer(title):
                if words_to_number(m.group(1)) == int(num):
                    return True
        return False
    return cites, names


def find_law(kind, num, year=None):
    """Index rows (number, date, title) for the law itself; several if the number repeats."""
    rows, seen = [], set()
    for pat in FILES[kind]:
        fn = os.path.join(INDEX, pat)
        if not os.path.exists(fn):
            continue
        with open(fn, encoding="utf-8") as f:
            next(f)
            for line in f:
                c = line.rstrip("\n").split("\t")
                if len(c) < 3 or c[0].upper().startswith("IRR") or (year and not c[1].startswith(str(year))):
                    continue
                m = TAIL.search(c[0])
                if m and re.sub(r"\s", "", m.group(1)).lower() == num.lower() and c[1][:10] not in seen:
                    seen.add(c[1][:10])
                    rows.append(c[:3])
    return rows


def later_laws(kind, num, date, provisions=()):
    """[(starred, date, kind, number, title)] for later statutes whose titles cite this one."""
    cites, _ = citation_matcher(kind, num)
    want = {p.strip().lower().rstrip(".") for p in provisions if p.strip()}
    rows, seen = [], set()
    for k, files in FILES.items():
        for pat in files:
            fn = os.path.join(INDEX, pat)
            if not os.path.exists(fn):
                continue
            with open(fn, encoding="utf-8") as f:
                next(f)
                for line in f:
                    c = line.rstrip("\n").split("\t")
                    if len(c) < 3 or c[1][:10] <= date[:10]:
                        continue
                    if c[0].upper().startswith(("IRR", "REVISED IRR")) or c[2].lower().startswith("implementing rules"):
                        continue
                    m = TAIL.search(c[0])
                    title = clean_title(c[2])
                    if not m or not cites(title):
                        continue
                    no = re.sub(r"\s", "", m.group(1))
                    key = (k, no.lower(), c[1][:4])
                    if (k, no.lower()) == (kind, num.lower()) or key in seen:
                        continue
                    seen.add(key)
                    starred = bool(want and want & provisions_in(title))
                    rows.append((starred, c[1][:10], k, no, title))
    rows.sort(key=lambda r: (r[0], r[1]), reverse=True)
    return rows


def report(kind, num, date, provision=None, limit=10):
    """Lines (each starting with '#') to print above a fetched statute."""
    kind, num = kind.lower(), str(num).strip()
    if kind not in FILES:
        return []
    provs = [p for p in re.split(r"[,\s]+", provision or "") if p]
    rows = later_laws(kind, num, date, provs)
    label = f"{SHORT[kind]} {num}"
    lines = [f"# AS ENACTED: Lawphil and the E-Library usually show {label} without later amendments."]
    note = NOTES.get((kind, num.lower()))
    if note:
        lines.append(f"# TIP: {note}")
    if not rows:
        lines.append(f"# No later law in the index cites {label} in its title. Amendments are still possible "
                     "(omnibus laws, SC rulings): check the topic guide.")
        return lines
    starred = [r for r in rows if r[0]]
    what = f"; * = title names {'/'.join(provs)}" if provs else ""
    lines.append(f"# {len(rows)} later law(s) cite {label} in their titles (newest first{what}):")
    shown = rows if limit is None else (starred + [r for r in rows if not r[0]])[:max(limit, len(starred))]
    for s, d, k, no, title in shown:
        t = re.sub(r"^an?\s+act\s+", "", title, flags=re.I)
        lines.append(f"#  {'*' if s else ' '} {SHORT[k]} {no} ({d}) {t[:160]}")
    if len(shown) < len(rows):
        lines.append(f"#    ...{len(rows) - len(shown)} more: python3 scripts/amendments.py {kind} {num} --all")
    if provs and not starred:
        lines.append(f"#    No title names {'/'.join(provs)}; check the newest laws above and the topic guide.")
    return lines


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kind", choices=sorted(FILES), help="ra, pd, bp, eo, ca or act")
    ap.add_argument("number", help="e.g. 8424, 3815, 442")
    ap.add_argument("--year", help="the law's year, when its number repeats (EOs)")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--section", metavar="N", help="star titles naming this section (comma-separate several)")
    g.add_argument("--article", metavar="N", help="star titles naming this article (comma-separate several)")
    ap.add_argument("--limit", type=int, default=15, help="rows to show (starred rows always shown)")
    ap.add_argument("--all", action="store_true", help="show every row")
    a = ap.parse_args()

    num = a.number.strip()
    hits = find_law(a.kind, num, a.year)
    if not hits:
        sys.exit(f"{SHORT[a.kind]} {num}{' (' + a.year + ')' if a.year else ''} is not in the local index. "
                 "Check the number with scripts/search.py.")
    if len(hits) > 1:
        print(f"{len(hits)} documents are numbered {SHORT[a.kind]} {num}. Re-run with --year YYYY:")
        for h in hits:
            print(f"  --year {h[1][:4]}  {h[0]} | {h[1]} | {h[2][:100]}")
        sys.exit(2)
    number, date, title = hits[0]
    print(f"# {number} ({date}): {title[:200]}")
    for line in report(a.kind, num, date, a.section or a.article, None if a.all else a.limit):
        print(line)


if __name__ == "__main__":
    main()
