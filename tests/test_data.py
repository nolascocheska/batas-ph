"""Integrity of the shipped indexes in data/indexes. These catch a rebuild that silently drops rows,
writes malformed lines or garbles dates, the failure mode that matters most for a legal index."""
import glob
import json
import os
import re
import unittest

from helpers import INDEX, SERIES_NAMES, TAIL, iso, series_numbers, tsv

STANDARD = ["number", "date", "title", "extra", "url", "pdf"]
OTHER = ["section", "title", "date", "detail", "url"]  # lawphil-other.tsv
NAMES = ["name", "number", "aliases"]  # popular-names.tsv

# Numbers that no available library has (COVERAGE.md explains each). A rebuild may fill these,
# but must never lose any other number.
KNOWN_MISSING = {"act": {2620, 2664, 2788, 3387, 3399}, "pd": {1978}}
LAST_ISSUED = {"pd": 2036}  # the series is closed; the highest PD ever issued


class Files(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.names = sorted(os.path.basename(f) for f in glob.glob(os.path.join(INDEX, "*.tsv")))
        cls.tables = {n: tsv(n) for n in cls.names}
        with open(os.path.join(INDEX, "MANIFEST.json"), encoding="utf-8") as f:
            cls.manifest = json.load(f)

    def test_headers_and_row_widths(self):
        for name, (header, rows) in self.tables.items():
            with self.subTest(file=name):
                self.assertIn(header, (STANDARD, OTHER, NAMES))
                bad = [i + 2 for i, r in enumerate(rows) if len(r) != len(header)]
                self.assertEqual(bad[:10], [], f"lines without {len(header)} tab-separated columns")

    def test_dates_are_real_dates_and_not_in_the_future(self):
        newest_build = max(v.get("built", "") for v in self.manifest.values())
        for name, (header, rows) in self.tables.items():
            if "date" not in header:
                continue
            di = header.index("date")
            with self.subTest(file=name):
                unreadable = [r[di] for r in rows if r[di].strip() and not iso(r[di])]
                self.assertEqual(unreadable[:10], [], "dates must be YYYY[-MM[-DD]] (or 'Month D, YYYY' in "
                                                      "lawphil-other.tsv)")
                future = [r[di] for r in rows if iso(r[di]) > newest_build]
                self.assertEqual(future[:10], [], f"dated after the newest build ({newest_build})")

    def test_links_are_web_addresses(self):
        for name, (header, rows) in self.tables.items():
            cols = [header.index(c) for c in ("url", "pdf") if c in header]
            with self.subTest(file=name):
                bad = [r[c] for r in rows for c in cols if r[c] and not r[c].startswith(("https://", "http://"))]
                self.assertEqual(bad[:10], [])

    def test_manifest_counts_match_the_files(self):
        for key, entry in sorted(self.manifest.items()):
            files = [n for n in self.names if n == key + ".tsv"] or \
                    [n for n in self.names if re.fullmatch(re.escape(key) + r"-\d{4}s\.tsv|" + re.escape(key) + r"-undated\.tsv", n)]
            with self.subTest(collection=key):
                self.assertTrue(files, "MANIFEST.json lists a collection with no index file")
                self.assertEqual(sum(len(self.tables[n][1]) for n in files), entry.get("records"))


class Completeness(unittest.TestCase):
    def test_numbered_series_have_no_new_gaps(self):
        for kind in ("ra", "act", "ca", "bp", "pd"):
            nums = series_numbers(kind)
            highest = LAST_ISSUED.get(kind, max(nums))
            missing = set(range(1, highest + 1)) - set(nums)
            with self.subTest(series=kind):
                self.assertEqual(sorted(missing - KNOWN_MISSING.get(kind, set())), [],
                                 "numbers missing from every library: a rebuild dropped rows?")

    def test_newest_republic_act_did_not_go_backwards(self):
        # RA 12327 (Nov. 12, 2026) was the newest RA when the indexes were first built.
        self.assertGreaterEqual(max(series_numbers("ra")), 12327)


class PopularNames(unittest.TestCase):
    def test_every_popular_name_points_to_an_indexed_law(self):
        _, rows = tsv("popular-names.tsv")
        cache = {}
        for name, number, aliases in rows:
            kind = next((k for prefix, k in SERIES_NAMES if number.startswith(prefix)), None)
            m = TAIL.search(number)
            with self.subTest(name=name, number=number):
                self.assertIsNotNone(kind, "number must start with Republic Act, Act, Executive Order...")
                self.assertIsNotNone(m)
                nums = cache.setdefault(kind, series_numbers(kind))
                self.assertIn(int(m.group(1)), nums, "no such law in the indexes (typo in the number?)")
                issued = re.search(r"\bissued (\d{4})\b", aliases)
                if issued:  # EO numbers restart with each President: the stated year must exist
                    self.assertIn(issued.group(1), nums[int(m.group(1))])


if __name__ == "__main__":
    unittest.main()
