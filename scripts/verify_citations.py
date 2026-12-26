#!/usr/bin/env python3
"""
Check the citations in a draft or guide against the local indexes.

    python3 scripts/verify_citations.py draft.md                 # every citation, with its status
    python3 scripts/verify_citations.py references/*.md --quiet  # problems and notes only
    cat draft.md | python3 scripts/verify_citations.py -         # read from stdin

What it checks:
  G.R. Nos.  "G.R. No. 221029, Apr. 24, 2018", "GR No. L-63915", "G.R. Nos. 1 & 2", "G.R. Blg. 1",
             e-filing numbers ("G.R. No. E-00411"),
             and Markdown tables with a "G.R. No." column. The number must exist; the year must
             match when a date follows (month or day first, English or Filipino: "Apr. 24, 2018",
             "24 April 2018", "Abril 24, 2018"); and the case name written before it ("*Republic v. Manalo*
             (G.R. No. ...") must share a party name with the index title. That last check catches
             a real G.R. No. attached to the wrong case, the most damaging citation error.
  Statutes   RA, PD, BP, Commonwealth Act and Act numbers must exist in their indexes. An Executive
             Order cited with its year ("EO 2, s. 2016", "Executive Order No. 70 (2018)") must
             exist in that year (EO numbers restart with each President).
  Names      A law's name written next to a number must belong to that number ("RA 9262
             (Anti-Hazing Act)" is flagged: both exist, but they are different laws). Only names in
             data/indexes/popular-names.tsv are judged; see scripts/check_law_names.py.
A citation dated after the index's newest decision, or an RA above the highest RA indexed, is a
note ("verify online"), not a problem; so is a miss on a line the author already marked "[verify]"
or "[unverified]". Exit code 1 if any problem is found. Standard library only.
"""
import bisect
import glob
import os
import re
import sys
import unicodedata

try:  # statute name/number pairs ("RA 9262 (Anti-Hazing Act)"); lives beside this script
    from check_law_names import Checker
except ImportError:  # pragma: no cover - the name check is skipped if the module is missing
    Checker = None

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(os.path.dirname(HERE), "data", "indexes")

MONTHS = {}  # English, then Filipino ("Abril 24, 2018"), month names
for _i, _names in enumerate([("jan", "january", "enero"), ("feb", "february", "pebrero", "febrero"),
                             ("mar", "march", "marso"), ("apr", "april", "abril"), ("may", "mayo"),
                             ("jun", "june", "hunyo"), ("jul", "july", "hulyo"), ("aug", "august", "agosto"),
                             ("sep", "sept", "september", "setyembre", "septiyembre", "setiyembre"),
                             ("oct", "october", "oktubre"), ("nov", "november", "nobyembre"),
                             ("dec", "december", "disyembre", "disiyembre")], 1):
    for _n in _names:
        MONTHS[_n] = _i
MON = "|".join(sorted(MONTHS, key=len, reverse=True))
DATE = re.compile(rf"\b({MON})\.?\s+\d{{1,2}},?\s+((?:18|19|20)\d\d)\b", re.I)  # April 24, 2018
DATE_DMY = re.compile(rf"\b\d{{1,2}}\s+({MON})\.?,?\s+((?:18|19|20)\d\d)\b", re.I)  # 24 April 2018


def find_date(s):
    """The first date in s, month first or day first: (month number, year) or (None, None)."""
    found = [m for m in (DATE.search(s), DATE_DMY.search(s)) if m]
    if not found:
        return None, None
    m = min(found, key=lambda x: x.start())
    return MONTHS[m.group(1).lower()], m.group(2)
GR = re.compile(r"\bG\.?\s?R\.?\s?(?:Nos?\.?|Blg\.?)\s*((?:L-|E-)?\d[\d-]*)", re.I)
ITALIC = re.compile(r"\*([^*\n]{3,160})\*|(?<![\w])_([^_\n]{3,160})_(?![\w])")
VERSUS = re.compile(r"\s(?:v\.|vs\.?|versus|laban sa)\s", re.I)
MARKED = re.compile(r"\[(?:verify|unverified)", re.I)  # the guides' own "not yet confirmed" flags

STATUTES = {  # label: (regex, index files, closed series?)
    "RA": (re.compile(r"\b(?:R\.\s?A\.|RA|Rep(?:ublic|\.)\s+Act)\s*(?:Nos?\.?\s*)?(\d{1,5})\b"),
           ["republic-acts.tsv", "elib-republic-acts.tsv", "supplement-republic-acts.tsv"], False),
    "PD": (re.compile(r"\b(?:P\.\s?D\.|PD|Pres(?:idential|\.)\s+Decree)\s*(?:Nos?\.?\s*)?(\d{1,4})\b"),
           ["presidential-decrees.tsv", "elib-presidential-decrees.tsv",
            "supplement-presidential-decrees.tsv"], True),
    "BP": (re.compile(r"\b(?:B\.\s?P\.|BP|Batas\s+Pambansa)\s*(?:Blg\.?|Bilang|Nos?\.?)?\s*(\d{1,3})\b"),
           ["batas-pambansa.tsv", "elib-batas-pambansa.tsv"], True),
    "CA": (re.compile(r"\b(?:Commonwealth\s+Act\s*(?:Nos?\.?\s*)?|C\.\s?A\.\s*Nos?\.?\s*|CA\s+Nos?\.?\s*)(\d{1,3})\b"),
           ["commonwealth-acts.tsv", "elib-commonwealth-acts.tsv"], True),
    "Act": (re.compile(r"\bAct\s+Nos?\.?\s*(\d{1,4})\b"), ["acts.tsv", "elib-acts.tsv"], True),
}
NOT_ACT = re.compile(r"(?:Republic|Commonwealth|Autonomy|Organic|Bangsamoro|Rep\.)\s+$", re.I)
EO = re.compile(r"\b(?:E\.\s?O\.|EO|Exec(?:utive|\.)\s+Order)\s*(?:Nos?\.?\s*)?(\d{1,4})(?:-?[A-Z]\b)?"
                r"[^\n\d]{0,14}?(?:\bs\.\s*|series\s+of\s+|\(|,\s*)((?:19|20)\d\d)\b", re.I)

# Words too common in case names to tell two cases apart.
STOP = set("""people philippines philippine republic the of and court appeals commission commissioner
inc corp corporation co company ltd et al national city municipality municipal province provincial
hon honorable secretary office department bank board bureau authority council government executive
house senate representatives congress president in re matter petition for estate heirs spouses sps
atty jr sr ii iii iv de del dela la los las san santa sta laban sa mga ng at ang union workers labor
association ass assn employees federation party regional trial judge internal revenue civil service
elections comelec nlrc cir coa csc rtc sandiganbayan ombudsman justice general registrar development
insurance system gsis sss on by to with from vs versus pp ex rel""".split())


def fold(s):
    """Lowercase and strip accents, so 'Tañada' and 'TANADA' compare equal."""
    if not s.isascii():
        s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))
    return s.lower()


def rows(files):
    for name in files:
        for fn in sorted(glob.glob(os.path.join(INDEX, name))):
            with open(fn, encoding="utf-8") as f:
                next(f)
                for line in f:
                    yield line.rstrip("\n").split("\t")


def load_juris():
    """G.R. number -> [(date, title)], and the newest decision date in the index."""
    d, latest = {}, ""
    for c in rows(["jurisprudence-*.tsv", "elib-sc-decisions.tsv"]):
        if len(c) < 3:
            continue
        latest = max(latest, c[1])
        # Lawphil uses the pre-1987 "L-" prefix inconsistently: index the bare number. E-filing
        # numbers ("G.R. No. E-00411", 2025-) are a separate series: keep their "E-".
        for n in re.findall(r"E-?\d{3,6}|(?<![\dE-])(?:L-)?\d{3,6}", c[0], re.I):
            n = n.upper()
            n = "E-" + n[1:].lstrip("-") if n.startswith("E") else n.replace("L-", "")
            d.setdefault(n, []).append((c[1], c[2]))
    return d, latest


def load_numbers(files):
    s = set()
    for c in rows(files):
        if c[0].upper().startswith("IRR"):
            continue
        m = re.search(r"(\d+)(?:-[A-Z])?\s*$", c[0], re.I)
        if m:
            s.add(int(m.group(1)))
    return s


def load_known_gaps():
    """Numbers COVERAGE.md lists as missing from every online library: {"PD": {1978}, ...}."""
    gaps, path = {}, os.path.join(os.path.dirname(HERE), "COVERAGE.md")
    series = [("Republic Acts", "RA"), ("Commonwealth Acts", "CA"), ("Batas Pambansa", "BP"),
              ("Presidential Decrees", "PD"), ("Acts", "Act")]
    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        return gaps
    block = text.split("Exact missing numbers", 1)[-1].split("\n## ", 1)[0] if "Exact missing numbers" in text else ""
    for line in block.splitlines():
        m = re.match(r"\s*-\s*\*\*(.+?)\*\*\s*(.*)$", line)
        if m:
            label = next((lab for name, lab in series if m.group(1).startswith(name)), None)
            if label:
                gaps.setdefault(label, set()).update(int(n) for n in re.findall(r"\b\d+\b", m.group(2)))
    return gaps


def load_eo():
    d = {}
    for c in rows(["executive-orders.tsv", "elib-executive-orders.tsv"]):
        m = re.search(r"(\d+)(?:-[A-Z])?\s*$", c[0], re.I)
        if m and len(c) > 1:
            d.setdefault(int(m.group(1)), set()).add(c[1][:4])
    return d


def name_matches(case, titles):
    """True/False if the case name does/doesn't fit the index titles; None if it can't tell.
    A surname must appear as a word in a title. An all-caps acronym ("LLDA", "HRET") passes when
    its letters are initials of the title's words ("Laguna Lake Development Authority")."""
    strong, acronyms = [], []
    for raw in re.findall(r"[^\W\d_]+", case):
        f = fold(raw)
        if len(f) < 3 or f in STOP:
            continue
        (acronyms if raw.isupper() and len(raw) <= 6 else strong).append(f)
    if not strong and not acronyms:
        return None
    ftitles = [fold(t) for t in titles]
    if any(re.search(rf"\b{f}\b", t) for f in strong for t in ftitles):
        return True
    for t in ftitles:
        initials = "".join(w[0] for w in re.findall(r"[a-z]+", t) if w not in ("of", "the", "and", "on", "vs", "v"))
        if any(f in initials or set(f) <= set(initials) or re.search(rf"\b{f}\b", t) for f in acronyms):
            return True
    return False if strong else None


def case_before(text, pos, line_start):
    """The italic case name ("*X v. Y*") ending shortly before a G.R. citation on the same line."""
    best = None
    for m in ITALIC.finditer(text, line_start, pos):
        name = (m.group(1) or m.group(2)).strip()
        if VERSUS.search(f" {name} "):
            best = (m.end(), name)
    if best and pos - best[0] <= 60:
        return best[1]
    return None


def table_citations(lines):
    """Yield (line_no, number, year, month, case) from Markdown tables with a G.R. No. column."""
    i = 0
    while i < len(lines) - 1:
        if lines[i].lstrip().startswith("|") and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            head = [h.strip().lower() for h in lines[i].strip().strip("|").split("|")]
            g = next((k for k, h in enumerate(head) if re.search(r"\bg\.?\s?r\b", h)), None)
            if g is None:
                i += 2
                continue
            case_col = next((k for k, h in enumerate(head) if "case" in h), 0 if g else None)
            date_col = next((k for k, h in enumerate(head) if "date" in h or h == "year"), None)
            combined = case_col == g  # one cell holds "Case name, 105371, 1993"
            j = i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                cell = re.sub(r"[*_`]", "", cells[g]).strip() if g < len(cells) else ""
                if cell and not GR.search(cell):  # inline "G.R. No." citations are checked anyway
                    year = month = case = None
                    if combined:
                        m = re.search(r",\s*((?:L-|E-)?\d{3,6})\b(?:[^,]*?,\s*((?:18|19|20)\d\d)\b)?", cell)
                        if m:
                            case, year = cell[: m.start()].strip(), m.group(2)
                    else:  # the cell must start with the number (skips A.M. numbers and prose)
                        m = re.match(r"((?:L-|E-)?\d{3,6})\b", cell)
                        if m and case_col is not None and case_col < len(cells):
                            case = re.sub(r"[*_]", "", cells[case_col]).strip()
                        if m and date_col is not None and date_col < len(cells):
                            month, year = find_date(cells[date_col])
                            ym = re.search(r"\b(?:18|19|20)\d\d\b", cells[date_col])
                            if not year and ym:
                                year = ym.group(0)
                    if m:
                        case = case if case and VERSUS.search(f" {case} ") else None
                        yield j + 1, re.sub(r"^L-", "", m.group(1)), year, month, case
                j += 1
            i = j
        else:
            i += 1


def main(argv):
    quiet = "--quiet" in argv
    files = [a for a in argv if not a.startswith("--")]
    if not files:
        sys.exit(__doc__)
    juris, latest = load_juris()
    latest_ym = (int(latest[:4]), int(latest[5:7])) if latest[:4].isdigit() else (0, 0)
    stat = {k: load_numbers(v[1]) for k, v in STATUTES.items()}
    eos = load_eo()
    gaps = load_known_gaps()
    names = Checker() if Checker else None
    problems = notes = checked = 0

    for fn in files:
        text = sys.stdin.read() if fn == "-" else open(fn, encoding="utf-8").read()
        starts = [0] + [m.end() for m in re.finditer(r"\n", text)]
        lines = text.split("\n")
        seen = set()

        def report(kind, line, msg):
            nonlocal problems, notes
            if kind == "problem" and MARKED.search(lines[line - 1]):
                kind, msg = "note", msg + " [line already marked for verification]"
            if kind == "problem":
                problems += 1
            elif kind == "note":
                notes += 1
            if kind != "ok" or not quiet:
                tag = {"ok": "ok", "note": "NOTE", "problem": "PROBLEM"}[kind]
                print(f"{fn}:{line}: {tag}: {msg}")

        def check_gr(line, num, year, month, case):
            nonlocal checked
            key = ("GR", num, year, fold(case or ""))
            if key in seen:
                return
            seen.add(key)
            checked += 1
            label = f"G.R. No. {num}" + (f" ({year})" if year else "")
            found = juris.get(num)
            if not found:
                if year and (int(year), month or 0) > latest_ym:
                    return report("note", line, f"{label} is newer than the index (decisions to {latest}); verify online")
                return report("problem", line, f"{label} NOT FOUND in index (unpublished resolutions and very "
                                               f"recent rulings can be missing; verify the number)")
            years = sorted({d[:4] for d, _ in found})
            if year and year not in years:
                return report("problem", line, f"G.R. No. {num} dated {year}, but the index has it in {', '.join(years)}")
            if case:
                titles = [t for d, t in found if not year or d.startswith(year)]
                if name_matches(case, titles) is False:
                    return report("problem", line, f"{label}: case name '{case}' does not match the index title "
                                                   f"'{titles[0][:90]}' (wrong number, or wrong case?)")
            report("ok", line, label + (f" {case}" if case else ""))

        for m in GR.finditer(text):
            num = m.group(1).upper().rstrip("-")
            num = re.sub(r"^((?:L-)?\d+)-\d+$", r"\1", num)  # consolidated "146710-15": check the first
            num = num[2:] if num.startswith("L-") else num
            line_no = bisect.bisect_right(starts, m.start())
            line_start = starts[line_no - 1]
            # a date belongs to this citation if it follows within 100 chars, before any other G.R.
            tail = text[m.end(): m.end() + 100].split("\n")[0]
            nxt = GR.search(tail)
            month, year = find_date(tail[: nxt.start()] if nxt else tail)
            check_gr(line_no, num, year, month, case_before(text, m.start(), line_start))

        for line_no, num, year, month, case in table_citations(lines):
            check_gr(line_no, num, year, month, case)

        for label, (rx, _, closed) in STATUTES.items():
            nums = stat[label]
            top = max(nums) if nums else 0
            for m in rx.finditer(text):
                if label == "Act" and NOT_ACT.search(text[max(0, m.start() - 20): m.start()]):
                    continue
                n = int(m.group(1))
                if n < 1 or (label, n) in seen:
                    continue
                seen.add((label, n))
                checked += 1
                line_no = bisect.bisect_right(starts, m.start())
                if n in nums:
                    report("ok", line_no, f"{label} {n}")
                elif n > top and not closed:
                    report("note", line_no, f"{label} {n} is newer than the index (highest {top}); verify online")
                elif n > top:
                    report("problem", line_no, f"{label} {n} does not exist (the series ends at {top})")
                elif n in gaps.get(label, ()):
                    report("note", line_no, f"{label} {n} is a known gap: no online library has it (COVERAGE.md); "
                                            f"verify against a printed source")
                else:
                    report("problem", line_no, f"{label} {n} not in the {label} index (see COVERAGE.md for "
                                               f"known gaps; otherwise check the number)")

        for m in EO.finditer(text):
            n, year = int(m.group(1)), m.group(2)
            if ("EO", n, year) in seen:
                continue
            seen.add(("EO", n, year))
            checked += 1
            line_no = bisect.bisect_right(starts, m.start())
            years = eos.get(n, set())
            if year in years:
                report("ok", line_no, f"EO {n}, s. {year}")
            elif year > latest[:4]:
                report("note", line_no, f"EO {n}, s. {year} is newer than the index; verify online")
            elif years:
                report("problem", line_no, f"EO {n} not found for {year}; the index has EO {n} in "
                                           f"{', '.join(sorted(years))}")
            else:
                report("problem", line_no, f"EO {n} ({year}) not in the EO index; verify the number and year")

        if names:
            for line_no, msg in names.check(text):
                report("problem", line_no, "name/number mismatch: " + msg)

    print(f"\nchecked {checked} citations: {problems} problem(s), {notes} note(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
