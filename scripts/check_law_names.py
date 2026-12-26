#!/usr/bin/env python3
"""
Catch a real law number paired with the wrong law's name, e.g. "RA 9262 (Anti-Hazing Act)" or
"the Data Privacy Act (RA 10175)". Every number in such a citation exists, so an existence
check passes it; this is the most common way an AI-written citation goes wrong.

    python3 scripts/check_law_names.py draft.md [more.md ...]

How it decides (conservative, to keep false alarms rare):
  - only a name written right next to the number counts: "Name (RA N)", "Name, RA N",
    "RA N (Name)", "RA N, the Name", "RA N, otherwise known as the Name";
  - the name must be one the curated table data/indexes/popular-names.tsv gives to a
    DIFFERENT law (names not in the table are never judged);
  - and the cited law's own index title must share no distinctive word with that name, so
    amending laws ("RA 11862 ... Anti-Trafficking in Persons Act") and older versions pass.
Covers RA, PD, BP, CA, Act and EO numbers. Exit code 1 if a mismatch is found.
verify_citations.py runs this check too. Standard library only.
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(os.path.dirname(HERE), "data", "indexes")

FILES = {
    "ra": ["republic-acts.tsv", "elib-republic-acts.tsv", "supplement-republic-acts.tsv"],
    "pd": ["presidential-decrees.tsv", "elib-presidential-decrees.tsv", "supplement-presidential-decrees.tsv"],
    "bp": ["batas-pambansa.tsv", "elib-batas-pambansa.tsv"],
    "ca": ["commonwealth-acts.tsv", "elib-commonwealth-acts.tsv"],
    "act": ["acts.tsv", "elib-acts.tsv"],
    "eo": ["executive-orders.tsv", "elib-executive-orders.tsv"],
}
LABEL = {"ra": "RA", "pd": "PD", "bp": "BP", "ca": "CA", "act": "Act No.", "eo": "EO"}
SERIES = [("ra", r"Republic\s+Act"), ("pd", r"Presidential\s+Decree"), ("bp", r"Batas\s+Pambansa"),
          ("ca", r"Commonwealth\s+Act"), ("eo", r"Executive\s+Order"), ("act", r"Act")]

CITES = [  # (series, regex with the number in group 1)
    ("ra", r"\b(?:R\.\s?A\.|RA|Rep(?:ublic|\.)\s*Act)\s*(?:No\.?\s*)?(\d{1,5})\b"),
    ("pd", r"\b(?:P\.\s?D\.|PD|Pres(?:idential|\.)\s*Decree)\s*(?:No\.?\s*)?(\d{1,4})\b"),
    ("bp", r"\b(?:B\.\s?P\.|BP|Batas\s+Pambansa)\s*(?:Blg\.?|Bilang|No\.?)?\s*(\d{1,3})\b"),
    ("ca", r"\b(?:C\.\s?A\.\s*No\.?|CA\s+No\.?|Commonwealth\s+Act\s*(?:No\.?)?)\s*(\d{1,3})\b"),
    ("act", r"(?<!Republic )(?<!Commonwealth )(?<!Rep\. )\bAct\s+No\.?\s*(\d{1,4})\b"),
    ("eo", r"\b(?:E\.\s?O\.|EO|Exec(?:utive|\.)\s*Order)\s*(?:No\.?\s*)?(\d{1,4})\b"),
]
LAWISH = re.compile(r"\b(?:Act|Law|Code|Decree|Charter|Batas)\b", re.I)
# Glue allowed between a name and its number: "Name (RA N)", "Name [RA N]", "Name or RA N";
# "RA N (Name)", "RA N, the Name", "RA N, otherwise known as the Name". Anything else, even a
# bare comma (lists: "RA 10173, Cybercrime Prevention Act (RA 10175)"), is not judged.
BEFORE_GAP = re.compile(r"^[\s\"”’']*(?:\(|\[|\s+or\s+)[\s\"“‘']*$", re.I)
AFTER_GAP = re.compile(r"^[\s,\"“‘']*(?:[(\[]|(?:(?:or|also|otherwise|known|as|the|a\.k\.a\.|aka|i\.e\.)(?=[\s,\"“‘'])"
                       r"[\s,\"“‘']*)+)[\s\"“‘'(\[]*$", re.I)
GENERIC = set("""act acts law laws code decree decrees charter batas of the and for on in to a an or by with
philippines philippine filipino republic national anti new revised amended amendment amendments amending
expanded enhanced comprehensive special general system reform year providing other purposes certain
regulation regulating strengthening establishing creating""".split())


def norm(s):
    s = s.lower().replace("ñ", "n")
    s = re.sub(r"^\s*the\s+", "", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def words(s):
    return {w[:-1] if w.endswith("s") and len(w) > 4 else w for w in norm(s).split() if not w.isdigit()} - GENERIC


def drop_year(s):
    return re.sub(r",?\s+of\s+(?:19|20)\d\d\s*$", "", s.strip())


def load_names():
    """name variant (normalized) -> set of (series, number), from the popular-names table."""
    names = {}
    path = os.path.join(INDEX, "popular-names.tsv")
    with open(path, encoding="utf-8") as f:
        next(f)
        for line in f:
            c = line.rstrip("\n").split("\t") + ["", ""]
            key = None
            for series, rx in SERIES:
                m = re.match(rf"{rx}\s+(?:No\.|Blg\.)\s*(\d+)", c[1], re.I)
                if m:
                    key = (series, m.group(1))
                    break
            if not key:
                continue
            for alias in [c[0]] + [a.strip() for a in c[2].split(";")]:
                if alias and LAWISH.search(alias) and len(norm(alias)) > 6:
                    for variant in {alias, drop_year(alias)}:
                        names.setdefault(norm(variant), set()).add(key)
    return names


def load_titles():
    """(series, number) -> all index titles for that number (EO numbers repeat: all of them)."""
    titles = {}
    for series, files in FILES.items():
        for pat in files:
            for fn in glob.glob(os.path.join(INDEX, pat)):
                with open(fn, encoding="utf-8") as f:
                    next(f)
                    for line in f:
                        c = line.split("\t")
                        if len(c) < 3 or c[0].upper().startswith("IRR"):
                            continue
                        m = re.search(r"(\d+)\s*$", c[0])
                        if m:
                            titles.setdefault((series, m.group(1).lstrip("0") or "0"), []).append(c[2])
    return titles


class Checker:
    def __init__(self):
        self.names = load_names()
        self.titles = load_titles()
        variants = sorted({v for v in self.names}, key=len, reverse=True)
        # match the written form loosely: any run of spaces/punctuation between words
        alts = [r"[\s\-–,.'’]+".join(map(re.escape, v.split())) for v in variants]
        self.name_rx = re.compile(r"(?<![\w-])(" + "|".join(alts) + r")(?:,?\s+of\s+(?:19|20)\d\d)?(?![\w-])", re.I)
        self.cite_rx = [(s, re.compile(rx)) for s, rx in CITES]

    def check(self, text):
        """Yield (line number, message) for each name/number mismatch."""
        for lineno, line in enumerate(text.split("\n"), 1):
            names = [(m.start(), m.end(), m.group(0)) for m in self.name_rx.finditer(line)]
            if not names:
                continue
            cites = [(series, c.start(), c.end(), c.group(1).lstrip("0") or "0")
                     for series, rx in self.cite_rx for c in rx.finditer(line)]
            for start, end, written in names:
                pairs = []
                for series, s, e, num in cites:
                    if end <= s and BEFORE_GAP.match(line[end:s]):
                        pairs.append((series, num, line[end:s]))
                    elif start >= e and AFTER_GAP.match(line[e:start]):
                        gap = line[e:start]
                        # "RA 9995, the Safe Spaces Act and RA 11930" is a list, not "RA 9995, i.e. ..."
                        listed = re.match(r"\s*(?:,|and\b|or\b|&)", line[end:]) and any(end < s2 <= end + 60 for _, s2, _, _ in cites)
                        if re.search(r"[(\[]", gap) or not listed:
                            pairs.append((series, num, gap))
                if len(pairs) > 1:  # a name between two numbers belongs to the bracketed one
                    pairs = [p for p in pairs if re.search(r"[(\[]", p[2])]
                    if len(pairs) != 1:
                        continue
                for series, num, _ in pairs:
                    msg = self.judge(series, num, written)
                    if msg:
                        yield lineno, msg

    def judge(self, series, num, written):
        variants = {norm(written), norm(drop_year(written))}
        owners = set().union(*(self.names.get(v, set()) for v in variants))
        if not owners or (series, num) in owners:
            return None
        titles = self.titles.get((series, num), [])
        if not titles:  # number unknown here; the existence checks report that
            return None
        if words(written) & set().union(*(words(t) for t in titles)):
            return None  # shares a subject word: an amending law or an older version
        named = ", ".join(sorted(f"{LABEL[s]} {n}" for s, n in owners))
        return (f"'{written.strip()}' is {named} in popular-names.tsv, but it is paired with "
                f"{LABEL[series]} {num} ('{titles[0][:90]}'). Check which law you mean.")


def main(argv):
    files = [a for a in argv if not a.startswith("--")]
    if not files:
        sys.exit(__doc__)
    checker, bad = Checker(), 0
    for fn in files:
        with open(fn, encoding="utf-8") as f:
            for line, msg in checker.check(f.read()):
                bad += 1
                print(f"{fn}:{line}: name/number mismatch: {msg}")
    print(f"{bad} name/number mismatch(es)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
