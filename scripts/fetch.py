#!/usr/bin/env python3
"""
Fetch the full text of a Philippine law, issuance or decision as clean plain text.

Examples:
    python3 scripts/fetch.py ra 11232                          # Revised Corporation Code
    python3 scripts/fetch.py ra 10173 --section 12             # all of Section 12, up to Section 13
    python3 scripts/fetch.py ra 10173 --section 12,13,16       # several sections
    python3 scripts/fetch.py eo 209 --year 1987 --article 36   # one article of a code (Family Code)
    python3 scripts/fetch.py pd 442 --article 282              # Labor Code: Lawphil uses OLD numbers
    python3 scripts/fetch.py ra 11232 --toc                    # list the section and chapter headings
    python3 scripts/fetch.py gr 221029 --ruling                # the Court's own dispositive + votes
    python3 scripts/fetch.py pd 1083 --find "divorce" --context 1   # regex search inside the text
    python3 scripts/fetch.py gr 146710                         # consolidated: G.R. Nos. 146710-15
    python3 scripts/fetch.py eo 2 --year 2016                  # numbers repeat: pick by year or date
    python3 scripts/fetch.py ra 7160 --section 39 --elib       # read the SC E-Library copy instead
    python3 scripts/fetch.py https://lawphil.net/statutes/repacts/ra2012/ra_10173_2012.html
    python3 scripts/fetch.py ra 12327 --out /tmp/ra12327.txt

Document types (looked up in data/indexes/*.tsv):
    ra (Republic Act)  act  ca (Commonwealth Act)  bp (Batas Pambansa)  pd (Presidential Decree)
    loi (Letter of Instruction)  loim (Letter of Implementation)  eo (Executive Order)
    ao (Administrative Order)  mo (Memorandum Order)  mc (Memorandum Circular)  proc (Proclamation)
    go (General Order)  gr (G.R. No. / A.M. No. decision)  baa (Bangsamoro Autonomy Act)
For anything else in the indexes (agency rules, SC rules, constitutional records, CTA and
Sandiganbayan decisions), pass the URL that scripts/search.py --urls prints.

Sources are tried in order until one works: the index's text page (Lawphil first), a repaired
version of a malformed link, Lawphil's standard address for that number, the Supreme Court
E-Library copy, then PDFs. A page whose own heading shows a different number is replaced by
the next source that matches. Pages are cached for 24 hours (--refresh to re-download).

--section/--article print a provision from its heading up to the next heading, so a list of
conditions (a) to (f) is never cut off and "--section 4" never returns Sections 40-49. In an
amending law the quoted, amended text stays with the section that quotes it. --ruling prints the
decision's own dispositive portion (the last WHEREFORE before the final SO ORDERED), not the
lower court's dispositive that decisions quote near the top, plus the votes and links to separate
opinions. --find is a case-insensitive regex. Exit code 1 when nothing matches.

Known problems with a source page (old numbering, unamended text, typos, wrong dates) are kept
in data/source-notes.tsv and printed as NOTE lines whenever that document is fetched.

If only a PDF exists, it is downloaded and its path printed; read it with your PDF-capable file
reader (pdftotext is used automatically when installed). Standard library only (curl is used as
a fallback for sites whose TLS the bundled Python cannot negotiate).
"""
import argparse
import glob
import hashlib
import http.client
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

UA = "Mozilla/5.0 (compatible; ph-law-skill-fetcher/1.1)"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
INDEX = os.path.join(ROOT, "data", "indexes")
NOTES_FILE = os.path.join(ROOT, "data", "source-notes.tsv")
CACHE = os.path.join(tempfile.gettempdir(), "ph-law-cache")
PAGES = os.path.join(CACHE, "pages")
CACHE_TTL = 24 * 3600

# Lawphil index first; the Supreme Court E-Library index (elib-*) fills numbers Lawphil lacks.
TYPES = {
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
    "gr": ["jurisprudence-*.tsv", "elib-sc-decisions.tsv"],
    "baa": ["bangsamoro-autonomy-acts.tsv"],
}
UNIQUE = {"ra", "act", "ca", "bp", "pd", "baa"}  # numbers never repeat (EO, AO... restart per President)
# Never fall back to these E-Library copies, whatever data/source-notes.tsv says: the E-Library's
# PD 442 is the Labor Code as first signed in 1974, which later amendments rewrote.
NEVER_ELIB = {("pd", "442")}

# Used only when data/source-notes.tsv is missing. Columns as in that file:
# kind, number, year (prefix of the document date, or ""), prefer, note.
# prefer: "elib" = read the SC E-Library copy first; "noelib" = never use the E-Library copy.
BUILTIN_NOTES = [
    ("pd", "442", "", "noelib",
     "Lawphil's Labor Code uses the OLD (pre-2015) article numbers. DOLE renumbered the Code (Department "
     "Advisory No. 1, s. 2015): Arts. 1-129 kept their numbers and later ones shifted, e.g. new Art. 297 = "
     "old Art. 282 (termination by employer) and new Art. 306 = old Art. 291 (money claims); this page's "
     "'Article 297' is an unrelated old provision. Pass the OLD number to --article and cite both: "
     "Art. 297 [282]. The SC E-Library copy is the decree as first signed in 1974, before later amendments "
     "rewrote it, so it is never used here. See references/labor-law.md section 1."),
    ("act", "3815", "", "",
     "Lawphil shows the Revised Penal Code as enacted in 1930, without later amendments. RA 10951 (2017) "
     "changed the property values and fines (theft, estafa and others), RA 8353 (1997) moved rape to "
     "Arts. 266-A to 266-D, RA 9346 (2006) prohibits the death penalty, and RA 10592 (2013) amended "
     "Arts. 29, 94 and 97-99 (preventive imprisonment, GCTA). Check the amendments before quoting amounts "
     "or penalties: search.py \"Act No. 3815\" --type ra"),
    ("ra", "8424", "", "",
     "Lawphil shows the Tax Code (NIRC) as enacted in 1997, e.g. its Sec. 24 has the 1997 rate table. Most "
     "key sections were rewritten by TRAIN (RA 10963), CREATE (RA 11534), the VAT-on-digital-services law "
     "(RA 12023), EOPT (RA 11976) and CREATE MORE (RA 12066), among others. Read the current wording in "
     "the amending law, e.g. fetch.py ra 10963 --find \"Section 24\". See references/tax-law.md."),
    ("ra", "3019", "", "",
     "Lawphil shows RA 3019 as enacted in 1960. BP 195 (1982) amended Secs. 8-11 and 13, and RA 10910 "
     "(2016) raised the prescriptive period from 15 to 20 years (Sec. 11 as amended)."),
    ("ra", "7160", "", "",
     "Lawphil's Sec. 39(b) reads 'twenty-one (21)' for governors, vice-governors, provincial board members "
     "and the mayors, vice-mayors and councilors of highly urbanized cities. The correct age is "
     "twenty-three (23), as in the SC E-Library copy (--elib)."),
    ("ra", "9006", "", "", "Lawphil's Sec. 2 reads 'The Senate shall...'; the law says 'The State shall...'."),
    ("eo", "209", "1987", "",
     "Lawphil's Family Code page leaves out Art. 253 (summary proceedings), so its last articles are "
     "misnumbered: its 'Article 253' is the official Art. 254 (repeal), 254 = 255 (separability), "
     "255 = 256 (retroactivity) and 'Article 265' = 257 (effectivity). The SC E-Library copy (--elib) has the "
     "official numbers."),
    ("ra", "386", "", "",
     "Lawphil shows the Civil Code as enacted in 1949, without marking later repeals. The Family Code "
     "(EO 209, 1987, Art. 254) repealed the titles on marriage, legal separation, property relations, "
     "paternity and filiation, support and parental authority, and the age of majority is 18, not 21 "
     "(RA 6809, 1989). Check that the article you cite is still in force."),
    ("ra", "10867", "", "elib",
     "Lawphil files RA 10837 (a Paranaque high school law) under RA 10867, in its index and on its page. "
     "RA 10867 is the NBI Reorganization and Modernization Act (June 23, 2016); the E-Library copy is used."),
    ("eo", "110", "2026", "", "Lawphil dates EO 110 (s. 2026) Jan. 24, 2026; its text and news give Mar. 24, 2026."),
    ("loi", "2", "1973", "",
     "The E-Library dates LOI No. 2 to Sept. 22, 1973. It was issued in 1972, right after Proclamation No. 1081."),
    ("pd", "1906", "", "", "The text is dated 'Feb. 29, 1983', an impossible date; neighboring decrees put it at Feb. 29, 1984."),
    ("ra", "11518", "", "", "Signed Dec. 28, 2020 per the Palace and news reports; the Senate record lists Jan. 20, 2021."),
]

BLOCK = {"p", "div", "br", "tr", "li", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote",
         "center", "table", "hr", "dir", "ul", "ol", "dd", "dt", "pre", "section", "article"}
DROP = {"script", "style", "noscript", "head", "nav", "footer", "form", "button", "select"}


class FetchError(Exception):
    """A URL could not be fetched, even after retries."""


def list_marker(style, n):
    """The label a browser shows for item n of <ol type=style>: a, b... aa; i, ii...; 1, 2..."""
    if style in ("a", "A"):
        s = ""
        while n > 0:
            n, r = divmod(n - 1, 26)
            s = chr(97 + r) + s
        return s.upper() if style == "A" else s
    if style in ("i", "I"):
        s = ""
        for value, numeral in ((1000, "m"), (900, "cm"), (500, "d"), (400, "cd"), (100, "c"), (90, "xc"),
                               (50, "l"), (40, "xl"), (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
            while n >= value:
                s, n = s + numeral, n - value
        return s.upper() if style == "I" else s
    return str(n)


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.drop, self._nt, self.pre, self.lists = [], 0, False, 0, []

    def handle_starttag(self, tag, attrs):
        if tag in DROP:
            self.drop += 1
            return
        if tag in BLOCK:
            self.out.append("\n")
        if tag == "pre":
            self.pre += 1
        elif tag == "ol":
            # The SC E-Library writes "(a)", "(b)"... as <ol type="a">: the browser draws the letters,
            # so without this the text would lose the labels that provisions are cited by.
            d = dict(attrs)
            start = d.get("start") or "1"
            self.lists.append([d.get("type") or "1", int(start) - 1 if start.isdigit() else 0])
        elif tag == "ul":
            self.lists.append(None)
        elif tag == "li" and self.lists and self.lists[-1] is not None:
            self.lists[-1][1] += 1
            self.out.append(f"({list_marker(*self.lists[-1])}) ")
        elif tag in ("td", "th"):
            self.out.append("  ")
        elif tag == "a" and dict(attrs).get("class") == "nt":  # footnote markers: <a class="nt">12</a> -> [12]
            self.out.append("[")
            self._nt = True

    def handle_endtag(self, tag):
        if tag in DROP:
            if self.drop:
                self.drop -= 1
            return
        if tag in BLOCK:
            self.out.append("\n")
        if tag == "pre" and self.pre:
            self.pre -= 1
        elif tag in ("ol", "ul") and self.lists:
            self.lists.pop()
        elif tag == "a" and self._nt:
            self.out.append("]")
            self._nt = False

    def handle_data(self, data):
        if not self.drop:
            # Line breaks inside HTML text are just spaces (the E-Library wraps every ~70 characters);
            # only tags like <p> and <br> end a line. <pre> keeps its layout.
            self.out.append(data if self.pre else re.sub(r"\s+", " ", data))

    def text(self):
        t = "".join(self.out).replace("\r", "")
        t = re.sub(r"[ \t\xa0]+", " ", t)
        t = re.sub(r" *\n *", "\n", t)
        t = re.sub(r"\n{3,}", "\n\n", t)
        return t.strip()


def separate_opinions(raw_html, url):
    """Lawphil decision pages list the ponencia and separate opinions as '♦ <kind>, <a id=so ...>'."""
    found = []
    for kind, href, who in re.findall(r"(?:&#9830;|&diams;|♦)\s*([^<]{2,60}?),?\s*<a[^>]*id=\"?so\"?[^>]*"
                                      r"href=\"([^\"]+)\"[^>]*>([^<]+)</a>", raw_html, re.I):
        absolute = urllib.parse.urljoin(url, href)
        if absolute.split("#")[0] != url.split("#")[0]:
            found.append(f"{kind.strip()}, {who.strip()}: {absolute}")
    return found


def to_text(raw_html, url=""):
    h = raw_html
    if "lawphil.net" in url:
        i = h.find("menu.js")
        if i != -1:
            j = h.find("<blockquote", i)
            h = h[j if j != -1 else i:]
        k = h.find("The Lawphil Project - Arellano Law Foundation")
        if k != -1:
            h = h[:k]
        # watermark tokens hidden in <cite> tags ("1âwphi1", "1awphil.net", "lawphil™") would otherwise be
        # glued onto the quoted text
        # (on 74 sampled pages every <cite> was a watermark, none with a space, some 30+ characters of entities)
        h = re.sub(r"<cite>[^<\s]{1,60}</cite>", "", h, flags=re.I)
    elif "elibrary.judiciary.gov.ph" in url:
        i = h.find('class="single_content"')
        if i != -1:
            h = h[h.find(">", i) + 1:]
        k = h.find("<!-- footer template -->")
        if k != -1:
            h = h[:k]
        h = re.sub(r"<a[^>]*showdocsfriendly[^>]*>.*?</a>", "", h, flags=re.S)
    p = Text()
    p.feed(h)
    t = p.text()
    if "lawphil.net" in url:  # watermarks outside <cite>, e.g. "Article 255.ℒαwρhi৷ Inte..."
        t = re.sub(r"(?<![/:A-Za-z0-9])[1l]\s?[aâ]\s?[wш]\s?[pρ]\s?h\s?[iî][l1৷]?1?(?:\.n[eé]t|™)?"
                   r"|ℒαwρhi৷", "", t)
    if "chanrobles.com" in url:  # drop site chrome and the inline watermark tokens
        m = re.search(r"(REPUBLIC\s+ACT|PRESIDENTIAL\s+DECREE|COMMONWEALTH\s+ACT|BATAS\s+PAMBANSA|EXECUTIVE\s+ORDER|ACT)\s+NO", t)
        if m:
            t = t[m.start():]
        t = t.split("Back to Home")[0]
        t = re.sub(r"\s*chan\s?robles\s?virtual\s?(?:law\s?)?library\s*", " ", t, flags=re.I)
        t = re.sub(r"[ \t]+", " ", t).strip()
    return t


# ---------- network ----------

def curl_get(url):
    """Fallback for TLS errors: Apple's bundled Python 3.9 uses LibreSSL 2.8, which some government
    sites (e.g. www.bir.gov.ph) reject; the system curl negotiates them fine."""
    exe = shutil.which("curl")
    if not exe:
        raise FetchError("TLS error and no curl to fall back on")
    fd, path = tempfile.mkstemp()
    os.close(fd)
    try:
        r = subprocess.run([exe, "-sSL", "--fail", "--max-time", "60", "-A", UA, "-o", path,
                            "-w", "%{content_type}", url], capture_output=True, timeout=90)
        if r.returncode != 0:
            raise FetchError("curl: " + (r.stderr.decode("utf-8", "replace").strip() or f"exit {r.returncode}")[:200])
        with open(path, "rb") as f:
            return f.read(), r.stdout.decode("utf-8", "replace").strip()
    finally:
        os.unlink(path)


def http_get(url, refresh=False):
    """GET with a 24-hour disk cache and retries on transient errors. Raises FetchError."""
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()
    body, ctype_file = os.path.join(PAGES, key), os.path.join(PAGES, key + ".type")
    if not refresh and os.path.exists(body) and time.time() - os.path.getmtime(body) < CACHE_TTL:
        with open(body, "rb") as f:
            data = f.read()
        ctype = ""
        if os.path.exists(ctype_file):
            with open(ctype_file, encoding="utf-8") as f:
                ctype = f.read()
        return data, ctype
    last = "network error"
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                data, ctype = r.read(), r.headers.get("Content-Type", "")
            break
        except urllib.error.HTTPError as e:
            if e.code not in (408, 429, 500, 502, 503, 504):  # permanent: try the next source instead
                raise FetchError(f"HTTP {e.code}")
            last = f"HTTP {e.code}"
        except (urllib.error.URLError, OSError, http.client.HTTPException) as e:  # resets, timeouts, TLS
            last = str(getattr(e, "reason", None) or e) or e.__class__.__name__
            if re.search(r"SSL|TLS|CERTIFICATE", last, re.I):
                try:
                    data, ctype = curl_get(url)
                    break
                except FetchError as ce:
                    raise FetchError(f"{last}; {ce}")
        if attempt < 2:
            time.sleep(1.5 * (attempt + 1))
    else:
        raise FetchError(last)
    os.makedirs(PAGES, exist_ok=True)
    with open(body, "wb") as f:
        f.write(data)
    with open(ctype_file, "w", encoding="utf-8") as f:
        f.write(ctype)
    return data, ctype


def decode(data):
    for enc in ("utf-8", "cp1252"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            pass
    return data.decode("latin-1")


# ---------- finding the document in the indexes ----------

TAIL = re.compile(r"(\d+(?:\s*-\s*[A-Za-z0-9]+)?)\s*$")


def _matcher(kind, num, irr):
    num = num.strip()
    if kind == "gr":
        n = re.sub(r"^(g\.?\s*r\.?|gr|a\.?\s*m\.?)\s*(nos?\.?)?\s*", "", num, flags=re.I).strip()
        n = re.sub(r"^L-", "", n, flags=re.I)  # Lawphil uses the "L-" prefix inconsistently
        # a bare number also finds a consolidated range: 146710 -> "G.R. Nos. 146710-15"
        rx = re.compile(rf"(?<![\w-])(?:L-)?{re.escape(n)}(?=$|[^\w-]|-\d)", re.I)
        return lambda c: bool(rx.search(c[0]))

    def ok(c):
        is_irr = c[0].upper().startswith("IRR")
        m = TAIL.search(c[0])
        return bool(m) and re.sub(r"\s", "", m.group(1)).lower() == num.lower() and is_irr == irr
    return ok


def is_elib(files):
    return any(os.path.basename(fn).startswith("elib-") for fn in files)


def _groups(kind, prefer_elib=False):
    if kind not in TYPES:
        sys.exit(f"unknown type {kind!r}; use one of: {', '.join(TYPES)}")
    groups = [sorted(glob.glob(os.path.join(INDEX, pat))) for pat in TYPES[kind]]
    if not any(groups):
        sys.exit(f"no index files for {kind!r} in {INDEX}; run scripts/build_index.py")
    if prefer_elib:
        groups.sort(key=lambda g: not is_elib(g))
    return groups


def _scan(files, ok, year=None):
    """Matching rows, one per link (some indexes list a document twice, e.g. with a title typo)."""
    hits, seen = [], set()
    for fn in files:
        with open(fn, encoding="utf-8") as f:
            next(f)
            for line in f:
                c = line.rstrip("\n").split("\t")
                if len(c) < 6:
                    c += [""] * (6 - len(c))
                if ok(c) and (not year or c[1].startswith(str(year))):
                    key = c[4] or c[5] or (c[0], c[1])
                    if key not in seen:
                        seen.add(key)
                        hits.append(c)
    return hits


def lookup(kind, num, year=None, irr=False, prefer_elib=False):
    """Rows for a document from the first library that has it (Lawphil unless prefer_elib), and the
    matching rows of the other libraries (fallbacks). Source numbering is inconsistent ("Republic
    Act. No.11930", "Acts No. 12", "PD No. 1-A"), so non-decision types are matched on the trailing
    number within that type's own index files."""
    groups, ok = _groups(kind, prefer_elib), _matcher(kind, num, irr)
    per_group = [(_scan(files, ok, year), is_elib(files)) for files in groups]
    for k, (rows, _) in enumerate(per_group):
        if rows:
            others = [(c, el) for j, (g, el) in enumerate(per_group) if j != k for c in g]
            return rows, others
    return [], []


def choose(hits, a, kind):
    """One row, or exit listing the options. EO/AO/MO/proclamation numbers restart with each
    President, and a G.R. No. can cover a decision and later resolutions: never guess silently."""
    if a.pick:
        if not 1 <= a.pick <= len(hits):
            sys.exit(f"--pick must be between 1 and {len(hits)}")
        return hits[a.pick - 1]
    if len(hits) == 1:
        return hits[0]
    years = [h[1][:4] for h in hits]
    print(f"{len(hits)} documents match {kind.upper()} {a.number}. Re-run with the option shown to pick one:")
    for h in hits[:40]:
        if h[1] and years.count(h[1][:4]) == 1:
            opt = f"--year {h[1][:4]}"
        else:  # same year: the full date narrows it; same date too: add --pick
            same = [x for x in hits if x[1] == h[1]]
            opt = f"--year {h[1]}" if len(same) == 1 else f"--year {h[1]} --pick {same.index(h) + 1}"
        print(f"  {opt:<30} {h[0]} | {h[1]} | {h[2][:90]}\n  {'':<30} {h[4] or h[5]}")
    if len(hits) > 40:
        print(f"  ... and {len(hits) - 40} more: narrow with --year")
    sys.exit(2)


def load_notes():
    """Known problems with source pages: data/source-notes.tsv, columns kind, number, year, [prefer,]
    note. Falls back to BUILTIN_NOTES when the file is missing."""
    if not os.path.exists(NOTES_FILE):
        return BUILTIN_NOTES
    rows = []
    with open(NOTES_FILE, encoding="utf-8") as f:
        header = [h.strip().lower() for h in next(f, "").rstrip("\n").split("\t")]
        has_prefer = "prefer" in header
        for line in f:
            c = line.rstrip("\n").split("\t")
            if len(c) < 4 or not c[0].strip() or c[0].startswith("#"):
                continue
            if has_prefer:
                c += [""] * (5 - len(c))
                kind, num, year, prefer, note = c[:5]
            else:
                kind, num, year, note = c[:4]
                prefer = ""
            rows.append((kind.strip().lower(), num.strip().lower(), year.strip(), prefer.strip().lower(), note.strip()))
    return rows


def notes_for(kind, num, date):
    """(prefer, note) pairs for this document."""
    if not num:
        return []
    return [(p, n) for k, nu, y, p, n in load_notes()
            if k == kind and nu == num.strip().lower() and (not y or (date or "").startswith(y))]


PATTERNS = {  # Lawphil's usual layout: <base>/<prefix><year>/<prefix>_<num>_<year>.html
    "ra": ("https://lawphil.net/statutes/repacts", "ra"), "act": ("https://lawphil.net/statutes/acts", "act"),
    "ca": ("https://lawphil.net/statutes/comacts", "ca"), "bp": ("https://lawphil.net/statutes/bataspam", "bp"),
    "pd": ("https://lawphil.net/statutes/presdecs", "pd"), "eo": ("https://lawphil.net/executive/execord", "eo"),
    "ao": ("https://lawphil.net/executive/ao", "ao"), "mo": ("https://lawphil.net/executive/mo", "mo"),
    "mc": ("https://lawphil.net/executive/mc", "mc"), "proc": ("https://lawphil.net/executive/proc", "proc"),
    "go": ("https://lawphil.net/executive/genor", "go"),
}


def standard_url(kind, num, year, irr=False):
    if kind not in PATTERNS or not year.isdigit():
        return ""
    base, p = PATTERNS[kind]
    return f"{base}/{p}{year}/{'irr' if irr else p}_{num.lower()}_{year}.html"


def repaired(url):
    """Lawphil's listings contain a few malformed links ('go_5_2006_html', missing '.html')."""
    out = []
    if url.endswith("_html"):
        out.append(url[:-5] + ".html")
    last = url.rsplit("/", 1)[-1]
    if "lawphil.net" in url and last and "." not in last and not url.endswith("_html"):
        out.append(url + ".html")
    return out


def is_pdf(url):
    return url.lower().split("?")[0].endswith(".pdf")


def candidates(kind, num, row, others, irr, prefer_elib=False, no_elib=False):
    """Links to try, best first: text pages (the chosen row, repaired links, Lawphil's standard
    address, the other libraries' copies of the same document), then PDFs."""
    if kind in UNIQUE:
        same = others
    elif kind == "gr":  # a later resolution can share the G.R. No.: require the same date
        same = [(c, el) for c, el in others if c[1] == row[1]]
    else:
        same = [(c, el) for c, el in others if c[1][:4] == row[1][:4]]
    if no_elib:
        same = [(c, el) for c, el in same if not el]
    alt = [c for c, el in same]
    if prefer_elib:
        alt.sort(key=lambda c: "elibrary" not in (c[4] + c[5]))
    url, pdf = row[4], row[5]
    pages = ([url] if url and not is_pdf(url) else []) + (repaired(url) if url else [])
    pages.append(standard_url(kind, num, row[1][:4], irr))
    pages += [c[4] for c in alt if c[4] and not is_pdf(c[4])]
    pdfs = ([url] if url and is_pdf(url) else []) + ([pdf] if pdf else [])
    pdfs += [u for c in alt for u in (c[4], c[5]) if u and is_pdf(u)]
    if prefer_elib and alt:  # the E-Library copy before Lawphil's pages
        pages = [c[4] for c in alt if c[4] and not is_pdf(c[4])] + pages
    out = (pdfs + pages) if kind == "baa" else (pages + pdfs)  # a BAA's HTML page is metadata only
    seen, uniq = set(), []
    for u in out:
        if u and u not in seen and not (no_elib and "elibrary.judiciary.gov.ph" in u):
            seen.add(u)
            uniq.append(u)
    return uniq


def pdf_path(url):
    base = re.sub(r"[^A-Za-z0-9._-]", "_", url.split("?")[0].rsplit("/", 1)[-1]) or "document"
    if not base.lower().endswith(".pdf"):
        base += ".pdf"
    return os.path.join(CACHE, hashlib.sha1(url.encode("utf-8")).hexdigest()[:8] + "-" + base)


def pdf_text(path):
    """Text layer of a PDF via pdftotext when it is installed; '' for scans or if unavailable."""
    exe = shutil.which("pdftotext")
    if not exe:
        return ""
    try:
        out = subprocess.run([exe, "-layout", path, "-"], capture_output=True, timeout=120)
        t = out.stdout.decode("utf-8", "replace")
    except Exception:  # noqa: BLE001
        return ""
    return t if len(re.sub(r"\s", "", t)) > 200 else ""


def retrieve(urls, refresh=False):
    """Try each URL in turn. Returns (kind, payload, url, notes): kind 'text' (payload = (plain text,
    raw HTML)) or 'pdf' (payload = local path); (None, None, None, notes) if all fail."""
    notes, stub = [], None
    for i, url in enumerate(urls):
        try:
            data, ctype = http_get(url, refresh)
        except FetchError as e:
            notes.append(f"{url} -> {e}")
            continue
        if data[:5] == b"%PDF-" or "pdf" in (ctype or "").lower() or is_pdf(url):
            if data[:5] != b"%PDF-":  # an error page served under a .pdf address
                notes.append(f"{url} -> not a PDF (file not uploaded yet?)")
                continue
            os.makedirs(CACHE, exist_ok=True)
            path = pdf_path(url)
            with open(path, "wb") as f:
                f.write(data)
            return "pdf", path, url, notes
        raw = decode(data)
        text = to_text(raw, url)
        if len(text) < 400 and i < len(urls) - 1:  # a stub or listing page; keep looking
            notes.append(f"{url} -> only {len(text)} characters of text")
            stub = stub or (text, raw, url)
            continue
        return "text", (text, raw), url, notes
    if stub:
        return "text", (stub[0], stub[1]), stub[2], notes
    return None, None, None, notes


def mismatch(text, number):
    """The document number in the page's own heading, if it differs from the one requested."""
    nums = re.findall(r"(?:REPUBLIC ACT|PRESIDENTIAL DECREE|BATAS PAMBANSA|COMMONWEALTH ACT|EXECUTIVE ORDER|"
                      r"LETTERS? OF INSTRUCTIONS?|LETTER OF IMPLEMENTATION|ACT)\s+(?:NO|BLG)[.:]?\s*(\d+(?:-[A-Z])?)",
                      text[:2500], re.I)
    if nums and number.lower() not in [n.lower() for n in nums]:
        return nums[0]
    return None


# ---------- parts of a text: --section, --article, --toc ----------

QUOTES = "\"'“”‘’"
# "Section 12.", "SEC. 12 -", "Art. 266-A.", "Seksyon 3:", and RA 9994's "Section 4 Section 4 of ..."
HEAD = re.compile(r"^([\"'“”‘’]?)\s*(SECTION|SEC|SEKSYON|SEK|ARTICLE|ARTIKULO|ART)\s*\.?\s*"
                  r"(\d+(?:\s*-?\s*[A-Z](?![A-Z]))?)(?=\s*(?:[.:\-–—]|$)|\s+(?:SECTION|SEC)\b)", re.I)
GROUP = re.compile(r"^[\"'“”‘’]?\s*(?:(?:BOOK|TITLE|CHAPTER|PART|SUBCHAPTER|RULE)\s+"
                   r"(?:[IVXLC]+|\d+)\b|ARTICLE\s+[IVXLC]+\b)", re.I)


def norm_num(s):
    return re.sub(r"[\s-]", "", s).upper()


def heading(p):
    """('section'|'article', number, quoted) for a provision heading; ('group', None, quoted) for a
    Book/Title/Chapter/Part/Rule heading or a short ALL-CAPS line (chapter names, signatures)."""
    quoted = p[:1] in QUOTES
    m = HEAD.match(p)
    if m:
        return ("section" if m.group(2).upper().startswith(("SEC", "SEK")) else "article"), norm_num(m.group(3)), quoted
    bare = p.strip(QUOTES + " ")
    if GROUP.match(p) or (len(bare) <= 80 and re.search(r"[A-Z]{2}", bare) and not re.search(r"[a-z]", bare)
                          and bare[:1] not in "(0123456789" and not re.fullmatch(r"[Xx.\s]+", bare)):
        return "group", None, quoted
    return None


def provision(text, kind, num):
    """Blocks (paragraphs, next heading) for each '<kind> <num>' heading, up to the next heading.
    Inside an unquoted provision, quoted headings are amendment text and belong to it; a quoted
    provision ends at the next heading of any kind."""
    paras = [p.strip() for p in text.split("\n") if p.strip()]
    heads = [heading(p) for p in paras]
    want = norm_num(num)
    blocks, covered = [], set()
    for i, h in enumerate(heads):
        if not h or h[0] != kind or h[1] != want or i in covered:
            continue
        j = i + 1
        while j < len(paras):
            hj = heads[j]
            if hj and (h[2] or not hj[2]) and (hj[0] in ("group", "section") or (kind == "article" and hj[0] == "article")):
                break
            j += 1
        covered.update(range(i, j))
        blocks.append((paras[i:j], paras[j] if j < len(paras) else ""))
    return blocks, heads


def numkey(n):
    m = re.match(r"(\d+)(.*)", n or "")
    return (int(m.group(1)), m.group(2)) if m else (0, n or "")


def show_provisions(text, kind, nums):
    """Returns (output, found_all)."""
    out, ok = [], True
    for num in nums:
        blocks, heads = provision(text, kind, num)
        if not blocks:
            ok = False
            other = "article" if kind == "section" else "section"
            found = sorted({h[1] for h in heads if h and h[0] == kind}, key=numkey)
            msg = f"(no {kind.title()} {num} heading found"
            if any(h and h[0] == other and h[1] == norm_num(num) for h in heads):
                msg += f"; there is an {other.title()} {num}: use --{other} {num}"
            elif found:
                msg += f"; this text has {len(found)} {kind} headings, {found[0]} to {found[-1]} (--toc lists them)"
            else:
                msg += f"; this text has no '{kind.title()} N.' headings"
            out.append(msg + ". Or use --find with a regex.)")
            continue
        for k, (lines, nxt) in enumerate(blocks, 1):
            if len(blocks) > 1:
                out.append(f"--- {kind} {num}: match {k} of {len(blocks)} ---")
            out.extend(lines)
            out.append(f"[next: {nxt[:100]}]" if nxt else "[end of text]")
        out.append("")
    return "\n".join(out).strip(), ok


def caption(line):
    """A provision heading cut at its caption: 'Section 12. Criteria for Lawful Processing...'."""
    cap = re.split(r"\s[–—-]\s|\.\s[–—-]|\s[–—-](?=[A-Z])", line, maxsplit=1)[0]
    return cap if len(cap) <= 110 else cap[:100].rstrip() + "…"


def toc(text, limit=250):
    """Division headings (BOOK/TITLE/CHAPTER... with their titles) and provision captions. Codes with
    more than `limit` provisions get one line per division with its provision range instead."""
    lines = [p.strip() for p in text.split("\n") if p.strip()]
    items, nprov = [], 0
    for i, line in enumerate(lines):
        h = heading(line)
        if not h:
            continue
        if h[0] == "group":
            if not GROUP.match(line):  # bare ALL-CAPS lines (titles, signatures) only label a division
                continue
            label = line[:110]
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            nh = heading(nxt) if nxt else None
            if len(line) < 30 and nxt and len(nxt) < 110 and (not nh or (nh[0] == "group" and not GROUP.match(nxt))):
                label = f"{line} — {nxt}"
            items.append(("s", "", label))
        else:
            nprov += 1
            items.append(("p", h[1], ("    " if h[2] else "  ") + caption(line)))
    if not items:
        return "(no section, article or chapter headings found; use --find)"
    if nprov > limit:
        out, pending, first, last = [], None, None, None
        for typ, num, label in items + [("s", "", None)]:
            if typ == "p":
                first = first or num
                last = num
                continue
            if pending is not None or first:
                out.append((pending or "(before the first division)") + (f"  [{first}–{last}]" if first else ""))
            pending, first, last = label, None, None
        return (f"# {nprov} provisions; divisions shown with their provision ranges "
                f"(read one with --section N / --article N)\n" + "\n".join(out))
    return f"# {nprov} provisions\n" + "\n".join(label for _, _, label in items)


# ---------- decisions: --ruling ----------

DISPO = re.compile(r"^\W{0,3}(WHEREFORE|ACCORDINGLY|IN VIEW (?:OF|WHEREOF)|PREMISES CONSIDERED|"
                   r"FOR (?:THESE|THE FOREGOING|ALL THE FOREGOING|THE REASONS)|IN LIGHT OF|"
                   r"CONSIDERING THE FOREGOING|ALL TOLD)", re.I)
SO_ORDERED = re.compile(r"^\W{0,3}SO ORDERED\b|^\W{0,3}IT IS SO ORDERED\b", re.I)
# E-Library pages carry the separate opinions after the decision, under headings like these.
OPINION_HEAD = re.compile(r"^(?:SEPARATE\s+)?(?:(?:CONCURRING|DISSENTING)(?:\s+AND\s+(?:CONCURRING|DISSENTING))?\s+)?"
                          r"OPINION\.?$")


def main_end(paras):
    """Index where the main opinion ends: its footnotes or the first separate opinion."""
    seen_so = False
    for i, p in enumerate(paras):
        s = p.strip()
        seen_so = seen_so or bool(SO_ORDERED.match(s))
        if s.lower() in ("footnotes", "endnotes") or (i > 20 and OPINION_HEAD.match(s)) \
                or (seen_so and re.match(r"^\[1\]\s", s)):
            return i
    return len(paras)


def ruling(text):
    """The decision's own dispositive portion: the last WHEREFORE-type paragraph before the final
    SO ORDERED (earlier SO ORDEREDs usually close quoted lower-court rulings), plus the votes.
    Returns (output, found)."""
    paras = [p for p in text.split("\n") if p.strip()]
    end = main_end(paras)
    so = [i for i in range(end) if SO_ORDERED.match(paras[i])]
    if so:
        last = so[-1]
        lo = max(so[-2] + 1 if len(so) > 1 else 0, last - 40)
        window = [i for i in range(lo, last + 1) if DISPO.match(paras[i])]
        wherefore = [i for i in window if DISPO.match(paras[i]).group(1).upper() == "WHEREFORE"]
        start = (wherefore or window or [max(lo, last - 3)])[-1]
        votes = paras[last + 1:min(end, last + 15)]
        part = paras[start:last + 1] + (["", "Votes / separate opinions noted:"] + votes if votes else [])
        return "\n".join(part), True
    dispo = [i for i in range(end) if DISPO.match(paras[i])]
    if dispo:
        return ("\n".join(paras[dispo[-1]:dispo[-1] + 6]) +
                "\n(no 'SO ORDERED' found; showing the last dispositive paragraph)"), True
    return "(no dispositive portion found; use --find to search the text)", False


def find(text, rx, context=3):
    """Returns (output, found)."""
    paras = [p for p in text.split("\n") if p.strip()]
    try:
        r = re.compile(rx, re.I)
    except re.error as e:  # e.g. --find "Art. 26(2": search for the literal text instead
        print(f"# (--find {rx!r} is not a valid regex ({e}); searching for it as plain text)", file=sys.stderr)
        r = re.compile(re.escape(rx), re.I)
    shown, out = set(), []
    for i, p in enumerate(paras):
        if r.search(p):
            for j in range(max(0, i - 1), min(len(paras), i + 1 + context)):
                if j not in shown:
                    shown.add(j)
                    out.append(paras[j])
            out.append("   ...")
    if out:
        return "\n".join(out), True
    hint = ""
    m = re.search(r"(sec(?:tion)?|art(?:icle)?)\W*(\d+)", rx, re.I)
    if m:
        flag = "--article" if m.group(1).lower().startswith("art") else "--section"
        hint = f" Try {flag} {m.group(2)}, which also matches 'SEC.'/'Art.' style headings."
    return f"(no paragraph matches {rx!r}.{hint})", False


def amendment_lines(kind, num, date, provision):
    """'Amended by' report from scripts/amendments.py when that module is present (optional)."""
    try:
        sys.path.insert(0, HERE)
        import amendments  # noqa: E402
        return list(amendments.report(kind, num, date, provision))
    except Exception:  # noqa: BLE001 - missing module or a failure there must not block the text
        return []


def truncate(text, max_chars):
    if max_chars and len(text) > max_chars:
        return text[:max_chars] + f"\n\n[... truncated at {max_chars} chars; narrow it down or use --out]"
    return text


FAIL_HELP = ("Try the SC E-Library (elibrary.judiciary.gov.ph), the Official Gazette (officialgazette.gov.ph, "
             "open in a browser), the issuing agency's site, or a web search for the exact title. Newly listed "
             "issuances often have no file uploaded yet. Lawphil's decision pattern is "
             "https://lawphil.net/judjuris/juri<YYYY>/<mon><YYYY>/gr_<number>_<YYYY>.html "
             "(pre-1987: gr_l-<number>_<YYYY>.html).")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", help="document type (ra, pd, eo, gr, ...) or a URL")
    ap.add_argument("number", nargs="?", help="number, e.g. 11232 or 221029")
    ap.add_argument("--year", help="when numbers repeat (EOs, AOs, decisions...): the year, or YYYY-MM-DD")
    ap.add_argument("--pick", type=int, help="when several documents still match, take the Nth listed")
    ap.add_argument("--irr", action="store_true", help="with 'ra N': fetch that law's IRR if Lawphil has it")
    ap.add_argument("--elib", action="store_true", help="prefer the SC E-Library copy (to cross-check a suspect page)")
    ap.add_argument("--section", help="print these sections, e.g. 12 or 12,13,16-A")
    ap.add_argument("--article", help="print these articles, e.g. 36 or 266-A (codes)")
    ap.add_argument("--toc", action="store_true", help="list the section, article and chapter headings")
    ap.add_argument("--ruling", action="store_true", help="decisions: the Court's own dispositive portion + votes")
    ap.add_argument("--find", help="regex: print only matching paragraphs (+ context)")
    ap.add_argument("--context", type=int, default=3, help="with --find: paragraphs to show after each match")
    ap.add_argument("--max-chars", type=int, default=60000)
    ap.add_argument("--out", help="write the full text to this file instead of stdout")
    ap.add_argument("--refresh", action="store_true", help="ignore the 24-hour page cache")
    a = ap.parse_args()

    kind, meta, pdf, notes = a.what.lower(), None, "", []
    if a.what.startswith("http"):
        urls = [a.what] + repaired(a.what)
    else:
        if not a.number:
            ap.error("number required")
        hits, others = lookup(kind, a.number, a.year, a.irr, a.elib)
        if not hits:
            sys.exit(f"not found in local index: {a.what} {a.number}"
                     f"{' (' + a.year + ')' if a.year else ''}{' IRR' if a.irr else ''}. Try scripts/search.py "
                     f"--number {a.number}, or the index may be stale (laws after the MANIFEST.json build date "
                     "need a web search).")
        meta = choose(hits, a, kind)
        pdf = meta[5]
        notes = notes_for(kind, a.number, meta[1])
        prefer_elib = a.elib or any(p == "elib" for p, _ in notes)
        no_elib = (any(p == "noelib" for p, _ in notes) or (kind, a.number.strip().lower()) in NEVER_ELIB) \
            and not a.elib
        urls = candidates(kind, a.number, meta, others, a.irr, prefer_elib, no_elib)
        print(f"# {meta[0]} ({meta[1]})\n# {meta[2]}\n# source: {meta[4] or meta[5]}\n", file=sys.stderr)

    got, payload, used, tried = retrieve(urls, a.refresh)
    if not got:
        lines = "\n".join("  " + n for n in tried)
        msg = "Could not retrieve the text from any source. Tried:\n" + lines + "\n"
        if tried and all("HTTP 403" in n for n in tried):
            msg += ("Every source answered HTTP 403. That usually means this environment's network blocks the site "
                    "(a sandbox or proxy), not that the page is missing: try a web search or a browser tool.\n")
        sys.exit(msg + FAIL_HELP)
    if tried:
        print("# (fell back: " + "; ".join(tried) + f")\n# using {used}", file=sys.stderr)

    if got == "pdf":
        text = pdf_text(payload)
        if not text:
            for _, n in notes:
                print("NOTE: " + n)
            print(f"PDF document. Downloaded to: {payload}\nRead it with your PDF-capable file reader (e.g. the Read "
                  f"tool). If it is a scan with no text layer, say so and rely on another copy. Source: {used}")
            return
        raw = ""
    else:
        text, raw = payload
        if not text.strip():
            sys.exit(f"{used} has no readable text: it may be built by JavaScript, or be a login or consent page. "
                     f"Try a browser tool, the PDF, or another source.\n" + FAIL_HELP)

    # Lawphil occasionally files a document under the wrong number. When the page's own heading
    # disagrees, try the remaining sources (e.g. the E-Library copy) before falling back to a warning.
    check = bool(a.number) and kind in ("ra", "pd", "bp", "ca", "act", "eo", "loi", "loim") and not a.irr
    bad = mismatch(text, a.number) if check else None
    if bad and used in urls and urls.index(used) + 1 < len(urls):
        got2, payload2, used2, _ = retrieve(urls[urls.index(used) + 1:], a.refresh)
        if got2 == "text" and not mismatch(payload2[0], a.number):
            print(f"NOTE: {used} is mislabeled (its heading says No. {bad}); using {used2} instead.")
            text, raw, used, bad = payload2[0], payload2[1], used2, None
    if bad:
        print(f"WARNING: you asked for {a.what.upper()} {a.number} but this page's heading says No. {bad}. The "
              f"source may be mislabeled - verify against the PDF, the Official Gazette, or the Senate's records "
              f"before relying on it.\n")
    for _, n in notes:
        print("NOTE: " + n + "\n")
    if meta and kind in ("ra", "pd", "bp", "eo", "ca", "act") and not a.irr:
        report = amendment_lines(kind, a.number, meta[1], a.section or a.article)
        if report:
            print("\n".join(report) + "\n")

    opinions =separate_opinions(raw, used) if raw and (kind == "gr" or "/judjuris/" in used) else []

    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"wrote {len(text)} chars to {a.out}")
        if pdf and used != pdf:
            print(f"(PDF version: {pdf})")
        for o in opinions:
            print(f"(separate opinion: {o})")
        return

    found = True
    if a.toc:
        out = toc(text)
    elif a.ruling:
        out, found = ruling(text)
    elif a.section or a.article:
        parts = []
        for flag, kind_ in ((a.section, "section"), (a.article, "article")):
            if flag:
                part, ok = show_provisions(text, kind_, [s.strip() for s in flag.split(",") if s.strip()])
                parts.append(part)
                found = found and ok
        if a.find:
            part, ok = find(text, a.find, a.context)
            parts.append(part)
            found = found and ok
        out = "\n\n   ...\n\n".join(parts)
    elif a.find:
        out, found = find(text, a.find, a.context)
    else:
        out = text
    print(truncate(out, a.max_chars))
    if opinions and (a.ruling or not (a.find or a.section or a.article or a.toc)):
        print("\nSeparate opinions (fetch each URL to read it):\n" + "\n".join("  " + o for o in opinions))
    if pdf and used != pdf and (not found or not (a.find or a.section or a.article or a.ruling or a.toc)):
        print(f"\n[PDF version: {pdf}]")
    if not found:
        sys.exit(1)


if __name__ == "__main__":
    main()
