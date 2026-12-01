#!/usr/bin/env python3
"""
Check case and statute citations in Markdown/text files against the local indexes.

    python3 scripts/verify_citations.py references/*.md        # check reference files
    python3 scripts/verify_citations.py my_memo.md --quiet     # only problems

For every "G.R. No. 12345, Month D, YYYY" (or "G.R. No. L-12345 ... YYYY") it checks that a
decision with that number exists and that the year matches. For every "RA/R.A./Republic Act
No. N" it checks the number exists in the Republic Acts index. Use it on your own drafts before
sending: a wrong G.R. number or a nonexistent RA number is the most damaging kind of error.
Exit code 1 if any problem is found. Standard library only.
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(os.path.dirname(HERE), "data", "indexes")
MONTHS = ("jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec|january|february|march|april|june|july|"
          "august|september|october|november|december")
GR = re.compile(rf"G\.\s?R\.\s?Nos?\.\s*((?:L-)?\d[\d-]*)[^\n]{{0,80}}?\b(?:{MONTHS})\.?\s+\d{{1,2}},?\s+((?:19|20)\d\d)", re.I)
GR_BARE = re.compile(r"G\.\s?R\.\s?Nos?\.\s*((?:L-)?\d[\d-]*)", re.I)
RA = re.compile(r"\b(?:R\.\s?A\.|RA|Rep(?:ublic|\.)\s*Act)\s*(?:No\.?\s*)?(\d{1,5})\b")


def load_juris():
    d = {}
    for fn in glob.glob(os.path.join(INDEX, "jurisprudence-*.tsv")) + glob.glob(os.path.join(INDEX, "elib-sc-decisions.tsv")):
        with open(fn, encoding="utf-8") as f:
            next(f)
            for line in f:
                c = line.split("\t")
                # Lawphil uses the pre-1987 "L-" prefix inconsistently: index both forms
                for n in re.findall(r"(?:L-)?(\d{3,6})", c[0]):
                    d.setdefault(n, set()).add(c[1][:4])
    return d


def load_ra():
    s = set()
    for p in (os.path.join(INDEX, "republic-acts.tsv"), os.path.join(INDEX, "elib-republic-acts.tsv")):
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            next(f)
            for line in f:
                num = line.split("\t", 1)[0]
                if num.upper().startswith("IRR"):
                    continue
                m = re.search(r"(\d+)\s*$", num)
                if m:
                    s.add(int(m.group(1)))
    return s


def main(argv):
    quiet = "--quiet" in argv
    files = [a for a in argv if not a.startswith("--")]
    if not files:
        sys.exit(__doc__)
    juris, ras = load_juris(), load_ra()
    max_ra = max(ras) if ras else 0
    problems = checked = 0
    for fn in files:
        text = open(fn, encoding="utf-8").read()
        seen = set()
        for m in GR.finditer(text):
            num, year = m.group(1).upper().rstrip("-"), m.group(2)
            # consolidated numbers ("146710-15", "L-32613-14"): check the first one
            num = re.sub(r"^((?:L-)?\d+)-\d+$", r"\1", num)
            num = num[2:] if num.startswith("L-") else num
            key = (num, year)
            if key in seen:
                continue
            seen.add(key)
            checked += 1
            line = text.count("\n", 0, m.start()) + 1
            years = juris.get(num)
            if not years:
                problems += 1
                print(f"{fn}:{line}: G.R. No. {num} ({year}) NOT FOUND in index")
            elif year not in years:
                problems += 1
                print(f"{fn}:{line}: G.R. No. {num} dated {year}, index has {sorted(years)}")
            elif not quiet:
                print(f"{fn}:{line}: ok G.R. No. {num} ({year})")
        for m in RA.finditer(text):
            n = int(m.group(1))
            if n in seen or n < 1:
                continue
            seen.add(n)
            checked += 1
            if n not in ras and n <= max_ra:
                problems += 1
                line = text.count("\n", 0, m.start()) + 1
                print(f"{fn}:{line}: RA {n} not in Republic Acts index (could be a Lawphil gap; verify)")
            elif n > max_ra:
                line = text.count("\n", 0, m.start()) + 1
                print(f"{fn}:{line}: RA {n} is newer than the index (max RA {max_ra}); verify online")
    print(f"\nchecked {checked} citations, {problems} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
