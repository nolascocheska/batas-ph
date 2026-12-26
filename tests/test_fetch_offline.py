"""scripts/fetch.py without the network: index lookups, the command-line paths that stop before
downloading, the source notes, and the text functions run on small hand-made pages."""
import contextlib
import html
import io
import os
import unittest

from helpers import ROOT, load, run

fetch = load("fetch.py")


class Lookup(unittest.TestCase):
    def test_finds_a_republic_act_in_lawphil_first(self):
        rows, others = fetch.lookup("ra", "10173")
        self.assertEqual(len(rows), 1)
        self.assertTrue(rows[0][0].endswith("10173"))
        self.assertIn("lawphil.net", rows[0][4] + rows[0][5])
        self.assertTrue(any(is_elib for _, is_elib in others), "the E-Library copy is kept as a fallback")

    def test_executive_order_numbers_repeat(self):
        rows, _ = fetch.lookup("eo", "2")
        self.assertGreaterEqual(len(rows), 10, "EO numbers restart with each President")
        rows, _ = fetch.lookup("eo", "209", year="1987")
        self.assertEqual(len(rows), 1)
        self.assertIn("family code", rows[0][2].lower())

    def test_decision_with_or_without_the_L_prefix(self):
        with_l, _ = fetch.lookup("gr", "L-63915")
        without, _ = fetch.lookup("gr", "63915")
        self.assertTrue(with_l)
        self.assertEqual(with_l, without)
        self.assertIn("tuvera", with_l[0][2].lower())

    def test_unknown_number(self):
        self.assertEqual(fetch.lookup("ra", "999999"), ([], []))


class CommandLine(unittest.TestCase):
    def test_ambiguous_number_lists_choices_and_stops(self):
        p = run("fetch.py", "eo", "2")
        self.assertEqual(p.returncode, 2)
        self.assertIn("--year 2016", p.stdout)

    def test_number_not_in_the_index(self):
        p = run("fetch.py", "ra", "999999")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("not found in local index", p.stdout + p.stderr)

    def test_unknown_type(self):
        p = run("fetch.py", "zz", "1")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("unknown type", p.stdout + p.stderr)


class SourceNotes(unittest.TestCase):
    """data/source-notes.tsv: warnings printed whenever a known-bad source page is fetched."""

    def test_outdated_lawphil_pages_carry_a_warning(self):
        # Lawphil shows these as first enacted; quoting them as current law gives wrong rates,
        # amounts, periods and article numbers.
        for kind, num, date, must in (("ra", "8424", "1997-12-11", "10963"), ("act", "3815", "1930-12-08", "10951"),
                                      ("pd", "442", "1974-05-01", "297"), ("ra", "3019", "1960-08-17", "10910")):
            with self.subTest(law=f"{kind} {num}"):
                self.assertIn(must, " ".join(note for _, note in fetch.notes_for(kind, num, date)))

    def test_every_note_points_to_an_indexed_document(self):
        path = os.path.join(ROOT, "data", "source-notes.tsv")
        if not os.path.exists(path):
            self.skipTest("no data/source-notes.tsv")
        for kind, num, year, prefer, note in fetch.load_notes():
            with self.subTest(note=f"{kind} {num} {year}"):
                self.assertTrue(fetch.lookup(kind, num, year or None)[0], "no such document in the index")
                self.assertIn(prefer, ("", "elib", "noelib"))
                self.assertTrue(note)


AMENDING_LAW = """Section 1. Section 11 of Republic Act No. 3019, as amended, is hereby further amended to read as follows:
"Sec. 11. Prescription of Offenses. - All offenses punishable under this Act shall prescribe in twenty years."
Section 2. Separability Clause. - Should any provision of this Act be declared invalid, the rest shall remain.
"""

NUMBERED = """Section 4. Four. - The main rule.
(a) first exception;
(b) second exception.
Section 4-A. Four-A. - An inserted section.
Section 40. Forty. - Another section.
SEC. 41. Forty-one. - Another section.
Section 5. Five. - The next section.
"""


def provision_text(text, kind, num):
    """The paragraphs of every matching block, without the '[next: ...]' pointer."""
    blocks, _ = fetch.provision(text, kind, num)
    return "\n".join("\n".join(lines) for lines, _ in blocks)


class Provisions(unittest.TestCase):
    def test_whole_section_and_nothing_else(self):
        # The old --find "Section 4" printed the heading plus 3 paragraphs: long sections were cut
        # (RA 10173 Sec. 12 lost conditions (d)-(f)) and Sections 40-49 matched too.
        out = provision_text(NUMBERED, "section", "4")
        self.assertIn("(b) second exception", out)
        for other in ("4-A", "Forty", "Five"):
            self.assertNotIn(other, out)

    def test_lettered_and_abbreviated_headings(self):
        self.assertIn("inserted section", provision_text(NUMBERED, "section", "4-A"))
        self.assertNotIn("main rule", provision_text(NUMBERED, "section", "4-A"))
        self.assertIn("Forty-one", provision_text(NUMBERED, "section", "41"))

    def test_amending_law_keeps_the_quoted_text(self):
        out = provision_text(AMENDING_LAW, "section", "1")
        self.assertIn("twenty years", out)
        self.assertNotIn("Separability", out)
        quoted = provision_text(AMENDING_LAW, "section", "11")
        self.assertIn("twenty years", quoted)
        self.assertNotIn("Separability", quoted)

    def test_articles(self):
        code = ("Article 35. The following marriages shall be void.\nArticle 36. A marriage contracted by any party "
                "who was psychologically incapacitated shall likewise be void.\nArt. 37. Marriages between "
                "ascendants and descendants are incestuous.\n")
        out = provision_text(code, "article", "36")
        self.assertIn("psychologically incapacitated", out)
        self.assertNotIn("incestuous", out)
        self.assertNotIn("Article 35", out)

    def test_missing_section_says_what_exists(self):
        out, ok = fetch.show_provisions(NUMBERED, "section", ["99"])
        self.assertFalse(ok)
        self.assertIn("no Section 99", out)

    def test_table_of_contents(self):
        out = fetch.toc(NUMBERED)
        self.assertTrue(out.startswith("# 5 provisions"), out[:80])
        self.assertIn("Section 40", out)


DECISION = """The RTC disposed of the case as follows:
WHEREFORE, judgment is rendered in favor of the plaintiff.
SO ORDERED.
The CA affirmed. Hence, this petition.
We deny the petition.
WHEREFORE, the Petition is DENIED. The Decision of the Court of Appeals is AFFIRMED.
SO ORDERED.
Gesmundo, C.J., Leonen, Caguioa, and Lazaro-Javier, JJ., concur.
Footnotes
[1] Rollo, p. 3.
"""


class TextFunctions(unittest.TestCase):
    def test_ruling_is_the_courts_own_dispositive(self):
        out, found = fetch.ruling(DECISION)
        self.assertTrue(found)
        self.assertIn("Petition is DENIED", out)
        self.assertNotIn("in favor of the plaintiff", out, "that is the quoted RTC ruling")
        self.assertIn("concur", out)

    def test_mislabeled_page_is_detected(self):
        page = "REPUBLIC ACT No. 10837\nAN ACT SEPARATING THE PARANAQUE NATIONAL HIGH SCHOOL..."
        self.assertEqual(fetch.mismatch(page, "10867"), "10837")  # Lawphil's real mix-up
        self.assertIsNone(fetch.mismatch(page, "10837"))

    def test_lawphil_watermarks_are_removed(self):
        # Every <cite> found in 74 cached Lawphil pages (Dec. 16, 2026) held one of these watermark
        # tokens, written exactly like this in the HTML. They used to end up inside quotations
        # ("...shall remain valid.1âwphi1"). The long ones (over 24 characters of HTML) are the
        # second most common kind.
        marks = ["1&acirc;wphi1", "&#8466;&alpha;w&rho;hi&#2551", "lawphi1.net", "1avvphil.&ntilde;et",
                 "lawphil.net", "1a&#9077;&#9076;h!1", "1a&#x0448;phi1", "1awphil.net", "lawphil&#153;",
                 "&#5086;&alpha;w&rho;hi&#2551", "1awp++i1", "7!&#5500;dM&#5572;7", "1avvphi1",
                 "&lfloor;a&#x0448;&Rho;hi&lfloor;"]
        page = "<blockquote>" + "".join(f"<p>Sentence {i} stays.<cite>{m}</cite></p>" for i, m in enumerate(marks))
        page += "<p>Note<a class=\"nt\">12</a></p></blockquote>The Lawphil Project - Arellano Law Foundation footer"
        out = fetch.to_text(page, "https://lawphil.net/statutes/repacts/ra2016/ra_10910_2016.html")
        for i, m in enumerate(marks):
            with self.subTest(mark=m):
                self.assertIn(f"Sentence {i} stays.", out)
                self.assertNotIn(html.unescape(m).rstrip(";"), out)
        self.assertIn("Note[12]", out)
        self.assertNotIn("footer", out)

    def test_bad_regex_in_find_is_searched_as_text(self):
        # An unbalanced pattern such as "Art. 26(2" must not crash the script.
        with contextlib.redirect_stderr(io.StringIO()):
            out, found = fetch.find("Art. 26(2) A foreign divorce validly obtained abroad...", "Art. 26(2")
        self.assertTrue(found)
        self.assertIn("foreign divorce", out)


if __name__ == "__main__":
    unittest.main()
