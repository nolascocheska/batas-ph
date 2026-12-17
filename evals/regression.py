#!/usr/bin/env python3
"""
Regression checks for the batas-ph scripts: one check per bug that was found, so it stays fixed.
The scripts are run the way an agent runs them (command line), so the checks work with any
version of the code.

    python3 evals/regression.py                  # offline checks: search.py, verify_citations.py
    python3 evals/regression.py --online         # plus fetch.py checks (needs internet, 1-3 min)
    python3 evals/regression.py -k fetch         # only checks whose name contains "fetch"
    python3 evals/regression.py --root /other/copy/of/batas-ph --online

Exit code 1 if any check fails. Standard library only. To add a check, append to CHECKS:
the command, an optional input file, and what the output must (or must not) contain.
"""
import argparse
import glob
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (name, needs internet, what it guards, command after "python3", input text for {file} or None,
#  expectations: ("exit", n) | ("exit_not", n) | ("has", regex) | ("lacks", regex))
# Regexes are matched against stdout + stderr together, case-sensitively unless they say (?i).
CHECKS = [
    # ---- search.py -------------------------------------------------------------------------
    ("search-popular-name-first", False,
     'a popular name finds the law: "data privacy act" -> RA 10173 among the first results',
     ["scripts/search.py", "data", "privacy", "act", "--limit", "5"], None,
     [("exit", 0), ("has", r"Republic Act No\. 10173")]),
    ("search-filipino-term", False,
     "Filipino keywords are expanded: diborsyo -> divorce (PD 1083, Muslim divorce)",
     ["scripts/search.py", "diborsyo", "--limit", "10"], None,
     [("exit", 0), ("has", r"1083")]),
    ("search-filipino-filler-words", False,
     'Taglish filler words are not required matches: "kasambahay po" still finds RA 10361',
     ["scripts/search.py", "kasambahay", "po", "--limit", "10"], None,
     [("exit", 0), ("has", r"10361")]),
    ("search-number", False,
     "--number finds a statute by number",
     ["scripts/search.py", "--number", "10173", "--limit", "20"], None,
     [("exit", 0), ("has", r"Republic Act No\. 10173")]),
    ("search-juris-topic-hint", False,
     "a topic search of decisions explains that decision titles are party names (no silent 0)",
     ["scripts/search.py", "illegal", "dismissal", "--type", "juris"], None,
     [("has", r"(?i)part(y|ies)")]),

    # ---- verify_citations.py ---------------------------------------------------------------
    ("verify-good-case-passes", False,
     "a correct case citation passes",
     ["scripts/verify_citations.py", "{file}"],
     "Psychological incapacity is a legal concept: *Tan-Andal v. Andal*, G.R. No. 196359, May 11, 2021.\n",
     [("exit", 0)]),
    ("verify-wrong-gr-for-case", False,
     "a real G.R. No. attached to the wrong case is caught (Manalo's number under Tan-Andal's name)",
     ["scripts/verify_citations.py", "{file}"],
     "As held in *Tan-Andal v. Andal*, G.R. No. 221029, April 24, 2018.\n",
     [("exit", 1), ("has", r"221029")]),
    ("verify-nonexistent-gr", False,
     "a G.R. No. that does not exist is caught",
     ["scripts/verify_citations.py", "{file}"],
     "See *Dela Cruz v. Santos*, G.R. No. 999999, January 5, 2015.\n",
     [("exit", 1), ("has", r"999999")]),
    ("verify-wrong-year", False,
     "a real G.R. No. with the wrong year is caught",
     ["scripts/verify_citations.py", "{file}"],
     "*Tan-Andal v. Andal*, G.R. No. 196359, May 11, 2019.\n",
     [("exit", 1), ("has", r"196359")]),
    ("verify-bare-gr-checked", False,
     'a G.R. No. without a full date ("(2015)") is still checked',
     ["scripts/verify_citations.py", "{file}"],
     "See G.R. No. 999999 (2015).\n",
     [("exit", 1), ("has", r"999999")]),
    ("verify-newer-than-index-not-error", False,
     "a decision newer than the index (Lagman v. Congress, Oct. 7, 2026) is a note to verify, not an error",
     ["scripts/verify_citations.py", "{file}"],
     "*Lagman v. Congress*, G.R. No. 271059, Oct. 7, 2026.\n",
     [("exit", 0)]),
    ("verify-nonexistent-pd", False,
     "PD numbers are checked too (the series ends at 2036)",
     ["scripts/verify_citations.py", "{file}"],
     "Under PD 9999, the penalty is doubled.\n",
     [("exit", 1), ("has", r"9999")]),
    ("verify-law-name-mismatch", False,
     'a real RA number under the wrong law\'s name is caught: "RA 9262 (Anti-Hazing Act of 2018)"',
     ["scripts/verify_citations.py", "{file}"],
     "Under RA 9262 (Anti-Hazing Act of 2018), hazing is punished.\n",
     [("exit", 1), ("has", r"(?i)hazing")]),
    ("verify-law-name-mismatch-reversed", False,
     'the name-first form is caught too: "Data Privacy Act of 2012 (RA 10175)"',
     ["scripts/verify_citations.py", "{file}"],
     "The Data Privacy Act of 2012 (RA 10175) protects personal data.\n",
     [("exit", 1), ("has", r"10175")]),
    ("verify-law-list-not-flagged", False,
     "a list of laws is not mistaken for a name/number pair (no false alarm)",
     ["scripts/verify_citations.py", "{file}"],
     "She filed criminal charges under RA 9995, the Safe Spaces Act and RA 11930.\n",
     [("exit", 0)]),
    ("verify-amending-law-not-flagged", False,
     "an amending law named after the law it amends is not flagged (no false alarm)",
     ["scripts/verify_citations.py", "{file}"],
     "RA 11862 (Expanded Anti-Trafficking in Persons Act of 2022) amended RA 9208 "
     "(Anti-Trafficking in Persons Act of 2003).\n",
     [("exit", 0)]),
    # Cases below were set by the verify_citations.py rewrite (output tags "ok:", "NOTE:",
    # "PROBLEM:"; exit 1 only when there is a PROBLEM).
    ("verify-parenthetical-case-ok", False,
     "a correct citation in parentheses passes (Causing v. People, the cyberlibel prescription case)",
     ["scripts/verify_citations.py", "{file}"],
     "*Causing v. People* (G.R. No. 258524, Oct. 11, 2023).\n",
     [("exit", 0), ("lacks", r"PROBLEM")]),
    ("verify-gr-without-periods", False,
     '"GR No." without periods is read as a G.R. citation',
     ["scripts/verify_citations.py", "{file}"],
     "*Republic v. Manalo* (GR No. 221029, April 24, 2018).\n",
     [("exit", 0), ("has", r"221029")]),
    ("verify-wrong-case-parenthetical", False,
     "a real number under the wrong case name is caught in the parenthetical form too",
     ["scripts/verify_citations.py", "{file}"],
     "*Nacar v. Gallery Frames* (G.R. No. 221029, Apr. 24, 2018).\n",
     [("exit", 1), ("has", r"PROBLEM.*does not match the index title")]),
    ("verify-bare-gr-no-date", False,
     "a bare G.R. No. with no date at all is still looked up",
     ["scripts/verify_citations.py", "{file}"],
     "G.R. No. 999999.\n",
     [("exit", 1), ("has", r"PROBLEM.*NOT FOUND")]),
    ("verify-future-date-is-note", False,
     "a date after the index's last decision gives a NOTE, not a PROBLEM (far-future date so it never rots)",
     ["scripts/verify_citations.py", "{file}"],
     "G.R. No. 999998, Jan. 5, 2099.\n",
     [("exit", 0), ("has", r"NOTE.*newer than the index")]),
    ("verify-accent-and-l-prefix", False,
     "accents and the pre-1987 L- prefix match (Tañada v. Tuvera, G.R. No. L-63915)",
     ["scripts/verify_citations.py", "{file}"],
     "*Tañada v. Tuvera* (G.R. No. L-63915, Dec. 29, 1986).\n",
     [("exit", 0), ("lacks", r"PROBLEM")]),
    ("verify-efiling-number", False,
     "e-filing G.R. numbers (E-02865) are recognized",
     ["scripts/verify_citations.py", "{file}"],
     "*Sumiton v. COA* (G.R. No. E-02865, Feb. 18, 2026).\n",
     [("exit", 0), ("lacks", r"PROBLEM")]),
    ("verify-acronym-case-name", False,
     "an acronym case name matches the title's initials (LLDA = Laguna Lake Development Authority)",
     ["scripts/verify_citations.py", "{file}"],
     "*LLDA v. Court of Appeals*, G.R. No. 110120, Mar. 16, 1994.\n",
     [("exit", 0), ("lacks", r"PROBLEM")]),
    ("verify-already-marked", False,
     "a citation the writer already marked [verify] is a NOTE, not a PROBLEM",
     ["scripts/verify_citations.py", "{file}"],
     "G.R. No. 270929 [verify]\n",
     [("exit", 0), ("has", r"NOTE.*already marked")]),
    ("verify-supplement-ra", False,
     "RAs recovered in supplement-republic-acts.tsv count as existing (RA 11936, FY2023 GAA)",
     ["scripts/verify_citations.py", "{file}"],
     "See RA 11936.\n",
     [("exit", 0), ("lacks", r"PROBLEM")]),
    ("verify-series-ends", False,
     "PD and BP numbers past the end of their series are caught",
     ["scripts/verify_citations.py", "{file}"],
     "P.D. No. 9999 and BP 950.\n",
     [("exit", 1), ("has", r"PROBLEM.*series ends at"), ("has", r"950")]),
    ("verify-known-gaps-are-notes", False,
     "numbers COVERAGE.md lists as known gaps (Act 2620, PD 1978) are NOTEs, not PROBLEMs",
     ["scripts/verify_citations.py", "{file}"],
     "Act No. 2620 and PD 1978.\n",
     [("exit", 0), ("has", r"NOTE.*known gap")]),
    ("verify-eo-series-year", False,
     "an EO is checked against its series year: EO 2 s. 2016 exists, EO 2 of 2017 does not",
     ["scripts/verify_citations.py", "{file}"],
     "EO 2, s. 2016 covers the executive branch.\nExecutive Order No. 2 (2017) is cited wrongly.\n",
     [("exit", 1), ("has", r"PROBLEM.*not found for 2017"), ("lacks", r":1: PROBLEM")]),
    ("verify-table-rows", False,
     "citations in Markdown tables are checked row by row (row 2 has the wrong case name)",
     ["scripts/verify_citations.py", "{file}"],
     "| Case | G.R. No. | Date |\n|---|---|---|\n| Oposa v. Factoran | 101083 | Jul 30, 1993 |\n"
     "| Chavez v. Wrongname | 101083 | Jul 30, 1993 |\n",
     [("exit", 1), ("has", r":4: PROBLEM"), ("lacks", r":3: PROBLEM")]),
    ("verify-right-name-number-ok", False,
     "a correct name/number pair passes",
     ["scripts/verify_citations.py", "{file}"],
     "The Data Privacy Act of 2012 (RA 10173) applies.\n",
     [("exit", 0), ("lacks", r"PROBLEM")]),
    ("verify-stdin", False,
     "verify_citations.py reads a draft from stdin with '-'",
     ["scripts/verify_citations.py", "{stdin}"],
     "G.R. No. 999999",
     [("exit", 1), ("has", r"999999"), ("lacks", r"Traceback")]),
    ("verify-guides-clean", False,
     "the skill's own guides and docs have no citation PROBLEMs",
     ["scripts/verify_citations.py", "references/*.md", "SKILL.md", "README.md", "COVERAGE.md",
      "CONTRIBUTING.md", "--quiet"], None,
     [("exit", 0)]),

    # ---- fetch.py (internet) ---------------------------------------------------------------
    ("fetch-section-complete", True,
     "--section prints the whole provision: DPA Sec. 12 has six bases, (a) to (f) legitimate interests",
     ["scripts/fetch.py", "ra", "10173", "--section", "12"], None,
     [("exit", 0), ("has", r"\(f\)"), ("has", r"legitimate interests")]),
    ("fetch-section-boundary", True,
     "--section 1 stops before Section 2 (and never returns Sections 10-19)",
     ["scripts/fetch.py", "ra", "9262", "--section", "1"], None,
     [("exit", 0), ("has", r"Short Title"), ("lacks", r"(?im)^\W*SEC(TION)?\.?\s*2\b")]),
    ("fetch-article-family-code", True,
     "--article works on codes, and EO numbers are picked by year (Family Code = EO 209, 1987)",
     ["scripts/fetch.py", "eo", "209", "--year", "1987", "--article", "36"], None,
     [("exit", 0), ("has", r"psychologically incapacitated")]),
    ("fetch-labor-code-old-numbering-note", True,
     "fetching the Labor Code warns that Lawphil uses the pre-2015 article numbers",
     ["scripts/fetch.py", "pd", "442", "--article", "282"], None,
     [("exit", 0), ("has", r"(?i)termination by employer"), ("has", r"(?i)\bold\b|original|renumber")]),
    ("fetch-consolidated-gr", True,
     '"gr 146710" finds the consolidated "G.R. Nos. 146710-15" (Estrada v. Desierto)',
     ["scripts/fetch.py", "gr", "146710", "--find", "SO ORDERED", "--context", "0"], None,
     [("exit", 0), ("has", r"(?i)estrada")]),
    ("fetch-same-date-duplicates", True,
     "a decision listed twice with the same date and link is fetchable (G.R. No. 217448)",
     ["scripts/fetch.py", "gr", "217448", "--find", "SO ORDERED", "--context", "0"], None,
     [("exit", 0), ("has", r"(?i)estalil")]),
    ("fetch-elib-list-letters", True,
     "E-Library text keeps (a)/(b) labels drawn by <ol type=a> and joins lines wrapped mid-sentence",
     ["scripts/fetch.py", "https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/26/25306",
      "--find", "Termination by Employer", "--context", "2"], None,
     [("exit", 0), ("has", r"An employer may terminate an employment without a definite period"),
      ("has", r"\(a\) The closing or cessation")]),
    ("fetch-lgc-39b-note", True,
     "fetching the LGC flags Lawphil's Sec. 39(b) typo (21 instead of twenty-three)",
     ["scripts/fetch.py", "ra", "7160", "--section", "39"], None,
     [("exit", 0), ("has", r"(?i)twenty-three|\(23\)")]),
    ("fetch-mislabeled-page", True,
     "Lawphil's RA 10867 page holds RA 10837's text: warn, or switch to a correct copy",
     ["scripts/fetch.py", "ra", "10867", "--max-chars", "4000"], None,
     [("has", r"(?i)warning|mislabel|national bureau of investigation")]),
    ("fetch-prints-amendments", True,
     "fetching an as-enacted section lists the laws that amended it: RA 3019 Sec. 11 (Lawphil: ten years) "
     "-> RA 10910 starred",
     ["scripts/fetch.py", "ra", "3019", "--section", "11"], None,
     [("exit", 0), ("has", r"\* RA 10910")]),

    # ---- amendments.py ---------------------------------------------------------------------
    ("amendments-stars-section", False,
     "laws whose titles name the section are starred: NIRC Sec. 24 -> TRAIN (RA 10963) and CMEPA (RA 12214)",
     ["scripts/amendments.py", "ra", "8424", "--section", "24"], None,
     [("exit", 0), ("has", r"\* RA 10963"), ("has", r"\* RA 12214")]),
    ("amendments-number-in-words", False,
     'old titles that spell numbers out are matched: BP 195 amends Section "Eleven" of "Republic Act '
     'Numbered thirty Hundred and Nineteen" (RA 3019)',
     ["scripts/amendments.py", "ra", "3019", "--section", "11"], None,
     [("exit", 0), ("has", r"\* BP 195"), ("has", r"\* RA 10910")]),
    ("amendments-name-variant", False,
     'a title naming the Tax Code without "Internal" or a number is found (RA 11976, Ease of Paying Taxes)',
     ["scripts/amendments.py", "ra", "8424", "--all"], None,
     [("exit", 0), ("has", r"RA 11976")]),
    ("amendments-ignores-scraped-residue", False,
     "a title with a neighbour's title glued on (RA 9256 carries RA 9255's) is not reported; the real "
     "amendment of Family Code Art. 176 (RA 9255) is starred",
     ["scripts/amendments.py", "eo", "209", "--year", "1987", "--article", "176", "--all"], None,
     [("exit", 0), ("has", r"\* RA 9255"), ("lacks", r"RA 9256")]),
    ("amendments-eo-needs-year", False,
     "EO numbers restart per President: without --year it lists the candidates instead of guessing",
     ["scripts/amendments.py", "eo", "209"], None,
     [("exit", 2), ("has", r"--year 1987")]),

    # ---- labor_code.py (renumbered Labor Code, library.laborlaw.ph) ------------------------
    ("labor-code-current-number", True,
     "--article 297 returns today's Art. 297 [282] (just causes) whole, through (e)",
     ["scripts/labor_code.py", "--article", "297"], None,
     [("exit", 0), ("has", r"ART\. 297\. \[282\] Termination by Employer"), ("has", r"\(e\) Other causes analogous")]),
    ("labor-code-old-number", True,
     "--old 291 finds the money-claims article under its current number, Art. 306",
     ["scripts/labor_code.py", "--old", "291"], None,
     [("exit", 0), ("has", r"ART\. 306\. \[291\] Money Claims")]),
]


def run(check, root, tmp):
    """Run one check. Placeholders: {file} = a temp file holding the input text; {stdin} = "-"
    with the input text piped in. Arguments with * are expanded inside the tested folder."""
    name, online, why, argv, text, expects = check
    args, stdin = [], None
    for arg in argv:
        if arg == "{file}":
            path = os.path.join(tmp, f"{name}.md")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            args.append(path)
        elif arg == "{stdin}":
            args.append("-")
            stdin = text
        elif "*" in arg:
            args.extend(sorted(os.path.relpath(p, root) for p in glob.glob(os.path.join(root, arg))) or [arg])
        else:
            args.append(arg)
    try:
        p = subprocess.run([sys.executable] + args, cwd=root, input=stdin, capture_output=True, text=True,
                           timeout=240)
        code, out = p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired:
        return ["timed out after 240 s"], ""
    problems = []
    for kind, want in expects:
        if kind == "exit" and code != want:
            problems.append(f"exit code {code}, expected {want}")
        elif kind == "exit_not" and code == want:
            problems.append(f"exit code {code}, expected anything else")
        elif kind == "has" and not re.search(want, out, re.M):
            problems.append(f"output lacks /{want}/")
        elif kind == "lacks" and re.search(want, out, re.M):
            problems.append(f"output contains /{want}/")
    return problems, out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--online", action="store_true", help="also run fetch.py checks (needs internet)")
    ap.add_argument("--root", default=ROOT, help="the batas-ph folder to test (default: this one)")
    ap.add_argument("-k", dest="pattern", help="only checks whose name contains this text")
    ap.add_argument("-v", "--verbose", action="store_true", help="show output for passing checks too")
    a = ap.parse_args()
    chosen = [c for c in CHECKS if (a.online or not c[1]) and (not a.pattern or a.pattern in c[0])]
    skipped = sum(1 for c in CHECKS if c[1] and not a.online)
    failed = 0
    with tempfile.TemporaryDirectory() as tmp:
        for check in chosen:
            problems, out = run(check, a.root, tmp)
            print(f"{'FAIL' if problems else 'PASS'}  {check[0]:<38} {check[2]}")
            if problems or a.verbose:
                for p in problems:
                    print(f"      - {p}")
                tail = "\n".join(out.strip().splitlines()[-6:])
                print("      output: " + tail.replace("\n", "\n              ")[:900])
            failed += bool(problems)
    print(f"\n{len(chosen) - failed} passed, {failed} failed"
          + (f", {skipped} online checks skipped (add --online)" if skipped else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
