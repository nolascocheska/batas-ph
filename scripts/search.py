#!/usr/bin/env python3
"""
Search the local indexes of Philippine laws, issuances and decisions (data/indexes/*.tsv).

Examples:
    python3 scripts/search.py data privacy law          # popular names are listed first
    python3 scripts/search.py "anti-hazing" --type ra
    python3 scripts/search.py rice tariff --from 2019
    python3 scripts/search.py diborsyo                 # Filipino terms are expanded (-> divorce)
    python3 scripts/search.py tanada tuvera --type juris   # accents optional: finds TAÑADA
    python3 scripts/search.py tan-andal --type juris   # decisions: search a party's name
    python3 scripts/search.py --number 10173           # any document numbered 10173
    python3 scripts/search.py martial law --type proc,go,juris
    python3 scripts/search.py comelec resolution 2025 --type other

How words match:
  - Every word must appear (AND), at the start of a word: "tax" finds taxation but not syntax,
    "rent" finds rental but not parent. Add --anywhere to match inside words too.
  - Case and accents don't matter: "tanada" finds TAÑADA.
  - Filler words (law, act, the, of, and, ng, sa, batas...) are optional, so "data privacy law"
    finds the Data Privacy Act. A quoted "two words" must appear together, in that order.
  - Use "a|b" inside one word for OR, e.g. "tax|taxation".
  - If no row has every word, the rows with the most words are listed instead, and the header
    says so.
Titles are in English, and decisions are titled by the parties' names, not the doctrine: search
"manalo", not "foreign divorce" (the guides name the leading cases). No match does not mean no law
exists: check the guides, and search the web for anything newer than the index.
Types (comma-separated; default all):
  name ra act ca bp pd loi loim eo ao mo mc proc go juris sb cta scrules nar const barmm other
  loi/loim = Letters of Instruction / of Implementation; scrules = SC rules (A.M.s) from the E-Library;
  nar = National Administrative Register (agency rules 1941-2019: BIR, SEC, POEA, DOLE...);
  const = constitutions + 1934-35 ConCon and 1986 ConCom records; barmm = Bangsamoro Autonomy
  Acts and Bangsamoro Parliament bills; sb = Sandiganbayan decisions (2001-2024); cta = Court of
  Tax Appeals decisions/resolutions; other = SC issuances, COMELEC resolutions, treaties (their
  "Annex" rows are hidden unless you search for "annex"). Court of Appeals decisions are not
  indexed (no bulk access). Rows from the Supreme Court E-Library are tagged [E-Lib].
"name" is a curated table of popular/short/Filipino names ("Data Privacy Act", "Batas Kasambahay",
"Bawal Bastos Law") mapped to official numbers; those matches are listed first.
Otherwise results are newest first. Standard library only.
"""
import argparse
import collections
import datetime
import glob
import json
import os
import re
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(os.path.dirname(HERE), "data", "indexes")

# Lawphil files first, then the Supreme Court E-Library equivalents (elib-*). A document present in
# both is shown once (the Lawphil row), so the E-Library mainly fills gaps.
FILES = {
    "name": ["popular-names.tsv"],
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
    "juris": ["jurisprudence-*.tsv", "elib-sc-decisions.tsv"],
    "scrules": ["elib-rules-of-court.tsv"],
    "nar": ["elib-national-administrative-register.tsv"],
    "const": ["elib-constitutions.tsv", "elib-concon-1934.tsv", "elib-concom-1986.tsv",
              "elib-draft-constitution-1986.tsv"],
    "barmm": ["bangsamoro-autonomy-acts.tsv", "bangsamoro-bills.tsv"],
    "sb": ["sandiganbayan-decisions.tsv"],
    "cta": ["cta-decisions.tsv"],
    "other": ["lawphil-other.tsv"],
}
TAIL = re.compile(r"(\d+(?:\s*-\s*[A-Za-z0-9]+)?)\s*$")
NO_DEDUPE = {"name", "other", "nar", "const", "scrules", "barmm", "sb", "cta"}

# Words people add to a query that official titles often lack ("data privacy LAW" vs "Data Privacy
# Act"). They are dropped unless the query has nothing else.
FILLER = {"law", "laws", "act", "acts", "the", "of", "and", "on", "for", "to", "a", "an",
          "ng", "sa", "ang", "mga", "batas"}


def _fold_table():
    """Accented Latin letters -> base letters (ñ -> n, é -> e), curly quotes and dashes -> plain.
    Built once so fold() runs at C speed: the indexes are 200,000+ rows."""
    t = {0x2018: "'", 0x2019: "'", 0x201C: '"', 0x201D: '"', 0x2013: "-", 0x2014: "-", 0xA0: " "}
    for cp in range(0xC0, 0x250):
        base = "".join(c for c in unicodedata.normalize("NFKD", chr(cp)) if not unicodedata.combining(c))
        if base and base != chr(cp):
            t[cp] = base.lower()
    return t


FOLD = _fold_table()


def fold(s):
    """Lower-case, straighten quotes and dashes, and strip accents, so "tanada" matches TAÑADA."""
    s = s.lower()
    return s if s.isascii() else s.translate(FOLD)


MONTHS = {m: i for i, m in enumerate(
    ("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"), 1)}
WORD_DATE = re.compile(r"([A-Za-z]{3,})\.?\s*(\d{1,2})?\s*,?\s*(\d{4})")


def iso(date):
    """ISO form of the dates some indexes spell out ("March 12, 2025", "December 8,2022"), so that
    sorting is by date rather than by month name. ISO input and unparseable text pass through."""
    d = date.strip()
    if not d or d[:4].isdigit():
        return d
    m = WORD_DATE.match(d)
    if m and m.group(1)[:3].lower() in MONTHS:
        month = MONTHS[m.group(1)[:3].lower()]
        return f"{m.group(3)}-{month:02d}" + (f"-{int(m.group(2)):02d}" if m.group(2) else "")
    y = re.search(r"\b(1[89]\d\d|20\d\d)\b", d)
    return y.group(1) if y else d


def dedupe_key(t, number, date):
    """Rows for the same document (a Lawphil row and its E-Library copy) share a key. An IRR never
    shares its law's key. Decisions are keyed by G.R. number alone, and same_doc() then uses the
    dates to tell a copy from a different decision or resolution under the same number."""
    if t in NO_DEDUPE:
        return None
    if t == "juris":
        m = re.search(r"(\d{3,6})", number)
        return (t, m.group(1)) if m else None
    m = TAIL.search(number)
    if not m:
        return None
    irr = number.lstrip().upper().startswith("IRR")
    return (t, irr, re.sub(r"\s", "", m.group(1)).lower(), date[:4])


def _day(d):
    try:
        return datetime.date.fromisoformat(d[:10])
    except ValueError:
        return None


# data/source-notes.tsv lists known errors in the source libraries (a page showing another law, an
# unamended text, a wrong date). Matching rows are flagged, and prefer=elib swaps in the E-Library row.
KIND_OF = (("republic act", "ra"), ("presidential decree", "pd"), ("executive order", "eo"),
           ("batas pambansa", "bp"), ("commonwealth act", "ca"), ("act no", "act"),
           ("letter of instruction", "loi"), ("letters of instruction", "loi"))


def load_notes():
    notes = {}
    try:
        with open(os.path.join(os.path.dirname(INDEX), "source-notes.tsv"), encoding="utf-8") as f:
            next(f)
            for line in f:
                c = line.rstrip("\n").split("\t") + [""] * 5
                if c[0] and c[1]:
                    notes.setdefault((c[0].strip().lower(), c[1].strip().lower()), []).append(
                        (c[2].strip(), c[3].strip().lower(), c[4].strip()))
    except (OSError, StopIteration):
        pass
    return notes


NOTES = load_notes()


def note_for(t, number, date):
    """(prefer, note) from source-notes.tsv for this row, or None."""
    if not NOTES or number.lstrip().upper().startswith("IRR"):
        return None
    kind = t
    if t == "name":
        low = number.lower()
        kind = next((k for prefix, k in KIND_OF if low.startswith(prefix)), None)
    m = TAIL.search(number)
    if not kind or not m:
        return None
    for year, prefer, note in NOTES.get((kind, re.sub(r"\s", "", m.group(1)).lower()), []):
        if not year or not date or date.startswith(year):
            return prefer, note
    return None


def same_doc(dates, date):
    """A decision row duplicates one already seen if they are dated within a week of each other."""
    for d in dates:
        if d == date:
            return True
        a, b = _day(d), _day(date)
        if a and b:
            if abs((a - b).days) <= 7:
                return True
        elif d[:4] == date[:4]:
            return True
    return False


# Filipino -> English expansion so a Tagalog query still hits English-titled records.
FIL = {
    "batas": "law|act", "kautusan": "order", "proklamasyon": "proclamation", "diborsyo": "divorce",
    "diborsiyo": "divorce", "hiwalayan": "divorce|separation|annulment", "kasal": "marriage",
    "pagpapawalang-bisa": "annulment|nullity", "pamilya": "family", "anak": "child|children|filiation",
    "bata": "child|children|minor", "kabataan": "youth", "kababaihan": "women", "babae": "women|woman",
    "manggagawa": "labor|worker|employee", "trabaho": "labor|employment|work", "sahod": "wage",
    "suweldo": "wage|salary", "sweldo": "wage|salary", "buwis": "tax|taxation", "lupa": "land",
    "lupain": "land", "magsasaka": "farmer|agrarian", "mangingisda": "fisherfolk|fisheries",
    "pangisdaan": "fisheries", "kalikasan": "environment|natural", "kapaligiran": "environment",
    "basura": "waste|solid waste", "tubig": "water", "kuryente": "electric|power|energy",
    "droga": "drug|dangerous drugs", "halalan": "election", "eleksyon": "election", "botante": "voter",
    "katiwalian": "graft|corruption", "korapsyon": "graft|corruption", "pandarambong": "plunder",
    "krimen": "crime|penal", "kulungan": "jail|prison|penal", "bilangguan": "prison|jail",
    "pulis": "police", "sundalo": "armed forces|military", "kalusugan": "health", "ospital": "hospital",
    "edukasyon": "education", "paaralan": "school", "guro": "teacher", "estudyante": "student",
    "kalakalan": "trade|commerce", "negosyo": "business|enterprise", "korporasyon": "corporation",
    "bangko": "bank", "pautang": "loan|credit|lending", "utang": "debt|loan|obligation",
    "kontrata": "contract", "upa": "rent|lease", "paupahan": "rent|lease", "pabahay": "housing",
    "mana": "succession|inheritance|estate", "pamana": "succession|inheritance|estate",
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


def words_of(terms):
    """Query words, with two-word Filipino keys rejoined ("pista opisyal") and filler words dropped
    unless nothing else is left. Returns (words, ignored_filler)."""
    words, i = [], 0
    terms = [t for t in terms if t.strip()]
    while i < len(terms):
        if i + 1 < len(terms) and fold(f"{terms[i]} {terms[i + 1]}") in FIL:
            words.append(f"{terms[i]} {terms[i + 1]}")
            i += 2
        else:
            words.append(terms[i])
            i += 1
    ignored = [w for w in words if fold(w) in FILLER]
    if len(ignored) == len(words):
        return words, []
    return [w for w in words if fold(w) not in FILLER], ignored


def pattern(term, anywhere=False):
    """Matcher for one query word: its OR-alternatives and Filipino expansions, tested against
    fold()ed text. Unless anywhere=True, each alternative must start a word; a Filipino keyword
    must be a whole word ("bata" must not hit "Batangas") and so must a number ("22" not "220").
    Returns (alternatives, regex): a plain substring test on the alternatives rejects most rows
    before the slower word-boundary regex runs."""
    alts = {}  # alternative -> must it end at a word boundary too?
    for a in fold(term).split("|"):
        a = a.strip()
        if not a:
            continue
        alts.setdefault(a, a in FIL or a[-1].isdigit())
        for e in FIL.get(a, "").split("|") if a in FIL else []:
            alts.setdefault(e, e[-1].isdigit())
    parts = []
    for a, whole in alts.items():
        p = re.escape(a)
        if not anywhere:
            p = r"(?<!\w)" + p + (r"(?!\w)" if whole else "")
        parts.append(p)
    return tuple(alts), re.compile("(?:" + "|".join(parts) + ")")


def has(test, text):
    """Does one query word (a pattern() result) occur in fold()ed text?"""
    alts, rx = test
    return any(a in text for a in alts) and rx.search(text) is not None


def rows(types):
    """Every index row of the given types as (type, elib, number, date, title, extra, url, haystack)."""
    for t in types:
        for pat in FILES[t]:
            for fn in sorted(glob.glob(os.path.join(INDEX, pat))):
                elib = os.path.basename(fn).startswith("elib-")
                with open(fn, encoding="utf-8") as f:
                    header = next(f).rstrip("\n").split("\t")
                    other = header[0] == "section"
                    names = header[0] == "name"
                    for line in f:
                        c = line.rstrip("\n").split("\t")
                        if names:  # name, number, aliases
                            c += [""] * (3 - len(c))
                            yield t, elib, c[1], "", c[0], c[2], "", " ".join(c[:3])
                        elif other:  # section, title, date, detail, url
                            c += [""] * (5 - len(c))
                            yield t, elib, c[1], iso(c[2]), c[3], c[0], c[4], " ".join(c[:4])
                        else:  # number, date, title, extra, url, pdf
                            c += [""] * (6 - len(c))
                            yield t, elib, c[0], c[1], c[2], c[3], c[4] or c[5], f"{c[0]} {c[2]} {c[3]}"


def search(terms, types, yfrom=None, yto=None, number=None, anywhere=False):
    """Returns a dict: hits (date, type, number, title, extra, url, source_note), newest first with
    popular names on top; ignored (filler words dropped); hidden (matching Annex rows skipped);
    partial (None, or (k, n) when no row had all n words and the hits are the rows with k of them)."""
    words, ignored = words_of(terms)
    rxs = [pattern(w, anywhere) for w in words]
    numrx = re.compile(rf"(?<![\d-]){re.escape(number.strip())}(?![\d])", re.I) if number else None
    want_annex = any(fold(w).startswith("annex") for w in words)

    def candidates():
        for t, elib, num, date, title, extra, url, hay in rows(types):
            if numrx and not numrx.search(num):
                continue
            if yfrom or yto:
                y = re.search(r"(\d{4})", date)
                y = int(y.group(1)) if y else None
                if (yfrom and (not y or y < yfrom)) or (yto and (not y or y > yto)):
                    continue
            yield t, elib, num, date, title, extra, url, hay

    def annex(t, num):
        return t == "other" and not want_annex and num.lower().startswith("annex")

    def collect(matching):
        hits, seen = [], {}
        for t, elib, num, date, title, extra, url in matching:
            note = note_for(t, num, date)
            if note and note[0] == "elib" and not elib and t != "name":
                continue  # the source notes say this library row is wrong: keep the E-Library copy
            k = dedupe_key(t, num, date)
            if k is not None:
                if k in seen and (t != "juris" or same_doc(seen[k], date)):
                    continue
                seen.setdefault(k, []).append(date)
            if elib:
                extra = (extra + " " if extra else "") + "E-Lib"
            hits.append((date, t, num, title, extra, url, note[1] if note and note[1] else ""))
        hits.sort(key=lambda h: (h[1] == "name", h[0]), reverse=True)
        return hits

    hidden = 0
    matched = []
    for t, elib, num, date, title, extra, url, hay in candidates():
        if rxs:
            h = fold(hay)
            if not all(has(r, h) for r in rxs):
                continue
        if annex(t, num):
            hidden += 1
            continue
        matched.append((t, elib, num, date, title, extra, url))
    hits, partial = collect(matched), None
    if not hits and len(rxs) > 1:  # nothing has every word: show the rows with the most of them
        scored = []
        for t, elib, num, date, title, extra, url, hay in candidates():
            if annex(t, num):
                continue
            h = fold(hay)
            n = sum(1 for r in rxs if has(r, h))
            if n:
                scored.append((n, (t, elib, num, date, title, extra, url)))
        if scored:
            best = max(n for n, _ in scored)
            hits = collect(row for n, row in scored if n == best)
            partial = (best, len(rxs))
    return {"hits": hits, "ignored": ignored, "hidden": hidden, "partial": partial}


def built_range():
    """The build dates recorded in MANIFEST.json, e.g. "2026-12-01 to 2026-12-16"."""
    try:
        with open(os.path.join(INDEX, "MANIFEST.json"), encoding="utf-8") as f:
            m = json.load(f)
    except (OSError, ValueError):
        return ""
    ds = sorted({v["built"] for v in m.values() if isinstance(v, dict) and v.get("built")})
    return "" if not ds else ds[0] if len(ds) == 1 else f"{ds[0]} to {ds[-1]}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("terms", nargs="*")
    ap.add_argument("--type", default="", help="comma-separated: " + " ".join(FILES))
    ap.add_argument("--from", dest="yfrom", type=int)
    ap.add_argument("--to", dest="yto", type=int)
    ap.add_argument("--number", help="match the document number (e.g. 10173, 'A.M. No. 19-10-20-SC')")
    ap.add_argument("--limit", type=int, default=30)
    ap.add_argument("--urls", action="store_true", help="print full-text URLs on a second line")
    ap.add_argument("--anywhere", action="store_true", help="match words inside other words too")
    a = ap.parse_args()
    if not a.terms and not a.number and not (a.yfrom or a.yto or a.type):
        ap.error("give search words, --number, or a filter (--type/--from/--to)")

    types = [t.strip() for t in a.type.split(",") if t.strip()] or list(FILES)
    bad = [t for t in types if t not in FILES]
    if bad:
        ap.error(f"unknown type(s) {bad}")
    r = search(a.terms, types, a.yfrom, a.yto, a.number, a.anywhere)
    hits, built = r["hits"], built_range()

    if r["partial"]:
        k, n = r["partial"]
        head = f"0 rows match all {n} words; closest: {len(hits)} row(s) matching {k} of them"
    else:
        head = f"{len(hits)} match(es)"
    if len(hits) > a.limit:
        head += f" - showing {a.limit}"
        counts = collections.Counter(h[1] for h in hits)
        if len(counts) > 1:
            head += " (" + ", ".join(f"{t} {c}" for t, c in counts.most_common()) + "; narrow with --type/--from)"
    if r["ignored"]:
        head += f" [ignored filler words: {' '.join(r['ignored'])}]"
    if r["hidden"]:
        head += f" [{r['hidden']} Annex rows hidden]"
    if built:
        head += f" · indexes built {built}"
    print(head)
    notes = {}
    for date, t, number, title, extra, url, note in hits[: a.limit]:
        tag = f" [{extra}]" if extra and (t in ("juris", "other", "name", "nar") or "E-Lib" in extra) else ""
        if note:
            notes.setdefault(note, number)
            tag += " [! source note below]"
        print(f"{t:5} | {number} | {date} | {title[:160]}{tag}")
        if a.urls:
            print(f"        {url}")
    for note, number in notes.items():
        first = re.split(r"(?<=[a-z0-9)])\.\s", note, maxsplit=1)[0].rstrip(".")
        print(f"! {number}: {first[:300]}.")
    if (not hits or r["partial"]) and a.terms:
        tips = ["fewer or more general English words (titles are in English)"]
        if not a.anywhere:
            tips.append("--anywhere matches inside words")
        if "juris" in types:
            tips.append("decision titles are party names, so search a party (the guides name the leading cases)")
        tips.append("no match does not mean no law exists: check the guides, and search the web "
                    "for anything newer than the index")
        print("tips: " + "; ".join(tips))


if __name__ == "__main__":
    main()
