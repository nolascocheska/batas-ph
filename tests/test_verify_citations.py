"""scripts/verify_citations.py: the command-line contract (exit code 1 on problems) and the guides."""
import glob
import os
import tempfile
import unittest

from helpers import REFERENCES, ROOT, run


def check(text, *flags):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(text)
    try:
        return run("verify_citations.py", f.name, *flags)
    finally:
        os.unlink(f.name)


class Contract(unittest.TestCase):
    def test_correct_citations_pass(self):
        p = check("*Republic v. Manalo*, G.R. No. 221029, April 24, 2018, applied Art. 26(2).\n"
                  "See RA 10173, PD 442 and Batas Pambansa Blg. 22.\n")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)

    def test_wrong_year_is_a_problem(self):
        p = check("*Republic v. Manalo*, G.R. No. 221029, April 24, 2019.\n")
        self.assertEqual(p.returncode, 1, p.stdout)
        self.assertIn("221029", p.stdout)

    def test_wrong_year_in_a_filipino_date_is_a_problem(self):
        p = check("Ayon sa *Republic v. Manalo*, G.R. No. 221029, Abril 24, 2019.\n")
        self.assertEqual(p.returncode, 1, p.stdout)
        self.assertIn("2019", p.stdout)

    def test_wrong_year_in_a_day_first_date_is_a_problem(self):
        p = check("*Republic v. Manalo*, G.R. No. 221029, 24 April 2019.\n")
        self.assertEqual(p.returncode, 1, p.stdout)

    def test_right_year_in_filipino_and_day_first_dates_passes(self):
        p = check("*Republic v. Manalo* (G.R. No. 221029, Abril 24, 2018).\n"
                  "*Tañada v. Tuvera*, G.R. No. L-63915, 29 December 1986.\n")
        self.assertEqual(p.returncode, 0, p.stdout)

    def test_unknown_decision_is_a_problem(self):
        p = check("*People v. Nobody*, G.R. No. 999999, Jan. 5, 2020.\n")
        self.assertEqual(p.returncode, 1, p.stdout)
        self.assertIn("999999", p.stdout)

    def test_real_number_on_the_wrong_case_is_a_problem(self):
        # The most damaging error: a real G.R. No. attached to another case's name.
        p = check("*Tañada v. Tuvera*, G.R. No. 221029, April 24, 2018.\n")
        self.assertEqual(p.returncode, 1, p.stdout)

    def test_newer_than_the_index_is_only_a_note(self):
        p = check("A future law, RA 99999, may change this.\n")
        self.assertEqual(p.returncode, 0, p.stdout)
        self.assertIn("99999", p.stdout)

    def test_line_marked_for_verification_is_only_a_note(self):
        p = check("*People v. Nobody*, G.R. No. 999999, Jan. 5, 2020 [verify].\n")
        self.assertEqual(p.returncode, 0, p.stdout)

    def test_reads_stdin(self):
        p = run("verify_citations.py", "-", stdin="G.R. No. 221029, April 24, 2019.\n")
        self.assertEqual(p.returncode, 1, p.stdout)


class Guides(unittest.TestCase):
    def test_guides_and_playbook_cite_only_what_exists(self):
        files = sorted(glob.glob(os.path.join(REFERENCES, "*.md"))) + [os.path.join(ROOT, "SKILL.md")]
        p = run("verify_citations.py", *files, "--quiet")
        problems = [line for line in p.stdout.splitlines() if "PROBLEM" in line]
        self.assertEqual(p.returncode, 0, "\n".join(problems[:20]) or p.stdout[-2000:])


if __name__ == "__main__":
    unittest.main()
