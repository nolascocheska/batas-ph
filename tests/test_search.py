"""scripts/search.py, run as an agent runs it (from another folder). Offline: it reads only the indexes."""
import os
import re
import unittest

from helpers import SCRIPTS, fold, iso, run, search_rows, tsv


def search(*args):
    p = run("search.py", *args)
    return p, search_rows(p.stdout)


def word_start(word, text):
    return re.search(r"(?<!\w)" + re.escape(word), fold(text)) is not None


class WordMatching(unittest.TestCase):
    def test_words_match_at_the_start_of_words(self):
        # "rent" used to hit Different, Parent and Government Controlled (RA 11701, night-shift
        # differential), drowning the rent-control laws.
        p, rows = search("rent", "--type", "ra", "--limit", "200")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(rows)
        full = {}  # search.py prints titles cut at 160 characters: check the whole index row
        for name in ("republic-acts.tsv", "elib-republic-acts.tsv", "supplement-republic-acts.tsv"):
            for c in tsv(name)[1]:
                full.setdefault(c[0], " ".join(c[:4]))
        for r in rows:
            with self.subTest(row=r["line"][:100]):
                self.assertTrue(word_start("rent", full.get(r["number"], r["line"])), "no word starts with 'rent'")
        self.assertFalse(any(r["number"].endswith("11701") for r in rows))

    def test_anywhere_restores_substring_matching(self):
        p, rows = search("rent", "--type", "ra", "--anywhere", "--limit", "5000")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(any(r["number"].endswith("11701") for r in rows))

    def test_filipino_keyword_is_a_whole_word(self):
        # "upa" (rent) must not hit Muntinlupa or Dagupan.
        p, rows = search("upa", "--type", "ra", "--limit", "200")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(rows)
        for r in rows:
            t = fold(r["title"])
            if re.search(r"muntinlupa|dagupan", t):
                with self.subTest(row=r["line"][:100]):
                    self.assertRegex(t, r"(?<!\w)(?:upa|rent|lease)", "matched only inside a place name")

    def test_filipino_keyword_expands(self):
        p, rows = search("diborsyo")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertGreaterEqual(len(rows), 1)

    def test_accents_are_optional(self):
        p, rows = search("tanada", "tuvera", "--type", "juris")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(any("63915" in r["number"] for r in rows), "Tañada v. Tuvera, G.R. No. L-63915")

    def test_numbers_are_whole(self):
        p, rows = search("22", "--type", "bp")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(rows)
        self.assertRegex(rows[0]["number"], r"(?<!\d)22$")
        self.assertFalse(any(re.search(r"(?<!\d)220$", r["number"]) for r in rows))


class Ranking(unittest.TestCase):
    def test_popular_name_comes_first_and_filler_is_reported(self):
        p, rows = search("data", "privacy", "law")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(rows)
        self.assertEqual(rows[0]["number"], "Republic Act No. 10173")
        self.assertIn("ignored filler words: law", p.stdout)

    def test_newest_first_with_iso_dates(self):
        p, rows = search("--type", "ra", "--from", "2026", "--limit", "10")
        self.assertEqual(p.returncode, 0, p.stderr)
        dates = [r["date"] for r in rows]
        self.assertEqual(dates, sorted(dates, reverse=True))
        newest_lawphil = max(r[1] for r in tsv("republic-acts.tsv")[1])  # Lawphil rows are never deduped away
        self.assertGreaterEqual(dates[0], newest_lawphil)

    def test_newest_first_with_month_name_dates(self):
        # lawphil-other.tsv writes dates as "April 15, 1999". Sorting those as text ordered them by
        # month name, so a September 2023 COMELEC resolution outranked the May 2025 ones.
        p, rows = search("comelec", "resolution", "--type", "other", "--limit", "15")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(rows)
        dates = [iso(r["date"]) for r in rows]
        self.assertEqual(dates, sorted(dates, reverse=True), "rows must be newest first")
        expected = max(iso(c[2]) for c in tsv("lawphil-other.tsv")[1]
                       if re.search(r"(?<!\w)comelec", fold(" ".join(c[:4])))
                       and re.search(r"(?<!\w)resolution", fold(" ".join(c[:4]))))
        self.assertEqual(dates[0], expected)

    def test_annexes_do_not_crowd_out_resolutions(self):
        p, rows = search("comelec", "resolution", "--type", "other", "--limit", "5")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertFalse([r["number"] for r in rows if r["number"].lower().startswith("annex")])


class Options(unittest.TestCase):
    def test_number_lookup(self):
        p, rows = search("--number", "10173")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("Republic Act No. 10173", [r["number"] for r in rows])

    def test_year_filters(self):
        p, rows = search("tax", "--type", "ra", "--from", "2018", "--to", "2019", "--limit", "100")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(rows)
        self.assertTrue(all("2018" <= r["date"][:4] <= "2019" for r in rows))

    def test_unknown_type_is_an_error(self):
        p = run("search.py", "tax", "--type", "nosuchtype")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("nosuchtype", p.stderr)

    def test_amendments_lists_later_laws(self):
        # Lawphil shows the Tax Code as enacted in 1997; TRAIN and CREATE rewrote it. The check
        # lives in scripts/amendments.py (search.py --amendments was the first plan).
        if os.path.exists(os.path.join(SCRIPTS, "amendments.py")):
            p = run("amendments.py", "ra", "8424", "--section", "24", "--all")
        elif "--amendments" in run("search.py", "--help").stdout:
            p = run("search.py", "--amendments", "ra", "8424", "--section", "24")
        else:
            self.skipTest("no amendments check yet")
        self.assertEqual(p.returncode, 0, p.stderr)
        for law in ("10963", "11534"):  # TRAIN, CREATE
            self.assertRegex(p.stdout, rf"(?<!\d){law}(?!\d)")
        starred = [line for line in p.stdout.splitlines() if re.match(r"#?\s*\*", line)]
        self.assertTrue(any(re.search(r"(?<!\d)10963(?!\d)", line) for line in starred),
                        "TRAIN's title names Section 24, so it should be starred")


if __name__ == "__main__":
    unittest.main()
