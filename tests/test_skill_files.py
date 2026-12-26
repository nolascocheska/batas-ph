"""The skill's own files: SKILL.md front matter and links, and scripts that compile and start anywhere."""
import glob
import os
import re
import unittest

from helpers import REFERENCES, ROOT, SCRIPTS, run


def read(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as f:
        return f.read()


class SkillMd(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = read("SKILL.md")
        m = re.match(r"---\n(.*?)\n---\n", cls.text, re.S)
        cls.front = m.group(1) if m else ""
        cls.body = cls.text[m.end():] if m else cls.text

    def field(self, key):
        m = re.search(rf"^{key}:\s*(.*)$", self.front, re.M)
        return m.group(1).strip().strip('"') if m else ""

    def test_front_matter_name(self):
        self.assertTrue(self.front, "SKILL.md must start with YAML front matter between --- lines")
        name = self.field("name")
        self.assertEqual(name, "batas-ph")
        self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
        self.assertLessEqual(len(name), 64)

    def test_description_fits_the_limit(self):
        # Agent Skills reject descriptions over 1,024 characters, and Claude.ai's upload check
        # rejects angle brackets. The description is also what triggers the skill: keep it whole.
        d = self.field("description")
        self.assertTrue(d, "description missing")
        self.assertLessEqual(len(d), 1024, f"description is {len(d)} characters")
        self.assertNotRegex(d, r"[<>]")

    def test_body_stays_short(self):
        # Long playbooks get skimmed; detail belongs in references/ (loaded on demand).
        self.assertLess(self.body.count("\n"), 500)

    def test_every_guide_is_routed(self):
        for path in sorted(glob.glob(os.path.join(REFERENCES, "*.md"))):
            rel = "references/" + os.path.basename(path)
            with self.subTest(guide=rel):
                self.assertTrue(rel in self.text, f"{rel} is not in SKILL.md: add it to the reference router")

    def test_long_guides_open_with_contents(self):
        # SKILL.md tells agents to read a guide's Contents first and then only the sections they need.
        for path in sorted(glob.glob(os.path.join(REFERENCES, "*.md"))):
            with open(path, encoding="utf-8") as f:
                lines = f.read().split("\n")
            if len(lines) <= 100:
                continue
            first = next((i for i, line in enumerate(lines) if line.startswith("## ")), None)
            with self.subTest(guide=os.path.basename(path)):
                self.assertIsNotNone(first, "no ## headings")
                self.assertTrue(lines[first].startswith("## Contents") and first < 40,
                                f"the first ## heading should be '## Contents', near the top (found line {first + 1}: "
                                f"{lines[first][:60]!r})")

    def test_in_page_links_resolve(self):
        # Contents entries are links like [Sentencing statutes](#8-sentencing-statutes). They break
        # when a heading is renamed and the list isn't (GitHub's anchor rules, repeats get -1, -2).
        docs = sorted(glob.glob(os.path.join(REFERENCES, "*.md"))) + \
            [os.path.join(ROOT, n) for n in ("SKILL.md", "README.md", "COVERAGE.md", "CONTRIBUTING.md")]
        for path in docs:
            with open(path, encoding="utf-8") as f:
                text = re.sub(r"```.*?```", "", f.read(), flags=re.S)
            anchors, seen = set(), {}
            for m in re.finditer(r"^#{1,6}\s+(.+?)\s*#*\s*$", text, re.M):
                slug = re.sub(r"[^\w\- ]", "", m.group(1).strip().lower()).replace(" ", "-")
                n = seen.get(slug, 0)
                seen[slug] = n + 1
                anchors.add(slug if n == 0 else f"{slug}-{n}")
            broken = sorted({a for a in re.findall(r"\]\(#([^)\s]+)\)", text) if a not in anchors})
            with self.subTest(doc=os.path.relpath(path, ROOT)):
                self.assertEqual(broken, [], "links to headings that don't exist (renamed?)")

    def test_paths_mentioned_exist(self):
        for doc in ("SKILL.md", "README.md", "CONTRIBUTING.md", "COVERAGE.md"):
            text = read(doc)
            for rel in sorted(set(re.findall(r"(?<![\w/.-])((?:references|scripts|data|evals|tests)/[\w./-]+\.(?:md|py|tsv|json))",
                                             text))):
                with self.subTest(doc=doc, path=rel):
                    self.assertTrue(os.path.exists(os.path.join(ROOT, rel)), f"{doc} mentions a missing file")


class Scripts(unittest.TestCase):
    def test_scripts_compile(self):
        # Compiled by the Python running the tests: run them with macOS's /usr/bin/python3 (3.9) too,
        # since that is what most users' agents call.
        for path in sorted(glob.glob(os.path.join(SCRIPTS, "*.py"))):
            with self.subTest(script=os.path.basename(path)):
                with open(path, encoding="utf-8") as f:
                    compile(f.read(), path, "exec")

    def test_help_works_from_another_folder(self):
        for script in ("search.py", "fetch.py"):
            with self.subTest(script=script):
                p = run(script, "--help")
                self.assertEqual(p.returncode, 0, p.stderr)
                self.assertIn("usage", p.stdout.lower())


if __name__ == "__main__":
    unittest.main()
