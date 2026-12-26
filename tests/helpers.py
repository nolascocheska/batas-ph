"""Shared helpers for the batas-ph tests. Standard library only; nothing here touches the network."""
import atexit
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
INDEX = os.path.join(ROOT, "data", "indexes")
REFERENCES = os.path.join(ROOT, "references")

# Agents run the scripts from the user's project folder, not from the skill, so the tests do too.
OUTSIDE = tempfile.mkdtemp(prefix="batas-ph-tests-")
atexit.register(shutil.rmtree, OUTSIDE, True)


def run(script, *args, stdin=None, timeout=180):
    """Run scripts/<script> with this Python from a folder outside the skill."""
    return subprocess.run([sys.executable, os.path.join(SCRIPTS, script)] + [str(a) for a in args],
                          cwd=OUTSIDE, input=stdin, capture_output=True, text=True, timeout=timeout,
                          env=dict(os.environ, PYTHONIOENCODING="utf-8"))


def load(script):
    """Import scripts/<script> as a module without running its main()."""
    name = "batas_" + os.path.splitext(script)[0]
    spec = importlib.util.spec_from_file_location(name, os.path.join(SCRIPTS, script))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def fold(s):
    """Lower-case and strip accents (TAÑADA -> tanada)."""
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def search_rows(stdout):
    """search.py result lines ('type | number | date | title [extra]') as dicts, in printed order."""
    rows = []
    for line in stdout.splitlines():
        parts = line.split(" | ", 3)
        if len(parts) == 4 and parts[0].strip() and not line[:1].isspace():
            rows.append({"type": parts[0].strip(), "number": parts[1].strip(), "date": parts[2].strip(),
                         "title": parts[3].strip(), "line": line})
    return rows


MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
     "november", "december"], 1)}


def iso(date):
    """'2026-08-26', '2026-11', 'April 15, 1999' or 'December 8,2022' -> 'YYYY[-MM[-DD]]'; '' if unreadable.
    Day 00 means "day unknown": a Sandiganbayan file name gives one ruling's date as 12_0_2022."""
    d = date.strip()
    m = re.fullmatch(r"(\d{4})(?:-(\d{2})(?:-(\d{2}))?)?", d)
    if m:
        month, day = int(m.group(2) or 1), int(m.group(3) or 1)
        return d if 1 <= month <= 12 and 0 <= day <= 31 else ""
    m = re.fullmatch(r"([A-Za-z]+)\.?\s+(\d{1,2}),?\s*(\d{4})", d)
    if m and m.group(1).lower() in MONTHS and 1 <= int(m.group(2)) <= 31:
        return f"{m.group(3)}-{MONTHS[m.group(1).lower()]:02d}-{int(m.group(2)):02d}"
    return ""


def tsv(name):
    """(header, rows) of data/indexes/<name>."""
    with open(os.path.join(INDEX, name), encoding="utf-8") as f:
        header = next(f).rstrip("\n").split("\t")
        rows = [line.rstrip("\n").split("\t") for line in f]
    return header, rows


# Every numbered series, Lawphil first, then the SC E-Library, then the hand-made supplements.
SERIES = {
    "ra": ["republic-acts.tsv", "elib-republic-acts.tsv", "supplement-republic-acts.tsv"],
    "act": ["acts.tsv", "elib-acts.tsv"],
    "ca": ["commonwealth-acts.tsv", "elib-commonwealth-acts.tsv"],
    "bp": ["batas-pambansa.tsv", "elib-batas-pambansa.tsv"],
    "pd": ["presidential-decrees.tsv", "elib-presidential-decrees.tsv", "supplement-presidential-decrees.tsv"],
    "eo": ["executive-orders.tsv", "elib-executive-orders.tsv"],
}
SERIES_NAMES = [("Republic Act", "ra"), ("Commonwealth Act", "ca"), ("Batas Pambansa", "bp"),
                ("Presidential Decree", "pd"), ("Executive Order", "eo"), ("Act", "act")]
TAIL = re.compile(r"(\d+)(?:\s*-\s*[A-Za-z0-9]+)?\s*$")


def series_numbers(kind):
    """{number: set of years} for one series across all its index files (IRR rows excluded)."""
    out = {}
    for name in SERIES[kind]:
        if not os.path.exists(os.path.join(INDEX, name)):
            continue
        for r in tsv(name)[1]:
            if r[0].upper().startswith("IRR"):
                continue
            m = TAIL.search(r[0])
            if m:
                out.setdefault(int(m.group(1)), set()).add(r[1][:4] if len(r) > 1 else "")
    return out
