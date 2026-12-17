# Tests

Offline checks for the scripts and the shipped indexes. Standard library only, no network, about a minute:

```bash
python3 -m unittest discover -s tests           # from the skill's root folder
python3 -m unittest discover -s tests -v        # one line per test
python3 -m unittest test_search                 # one file (run from inside tests/)
```

Run them with the Python your agent uses. On a Mac that is often the system `/usr/bin/python3` (3.9), so new syntax breaks the skill for many users. The scripts run from a temporary folder outside the skill, as an agent runs them from a user's project.

| File | What it protects |
|---|---|
| `test_skill_files.py` | SKILL.md front matter (name; description ≤ 1,024 characters, no `<` or `>`). Every guide is in the router, and every file the docs mention exists. Guides over 100 lines open with `## Contents`, and every in-page link (`](#anchor)`) points to a real heading. Every script compiles. `--help` works from another folder |
| `test_data.py` | Index files have the right columns and real dates (none in the future), and their links are web addresses. MANIFEST.json counts match the files. No RA, Act, CA, BP or PD number goes missing beyond the known gaps in COVERAGE.md. Every popular name points to an indexed law (and EOs to the right year) |
| `test_search.py` | Word-start matching ("rent" finds rental, not parent), whole-word Filipino keywords and numbers, optional accents, popular names first, newest-first sorting for both date styles, filters and errors. Also `scripts/amendments.py`: the Tax Code's later laws include TRAIN and CREATE, with TRAIN starred for Sec. 24 |
| `test_fetch_offline.py` | Index lookups (EO numbers repeat; the `L-` prefix is optional), the command-line paths that stop before downloading, whole-section and whole-article extraction (including quoted text in amending laws), the Court's own dispositive portion, mislabeled-page detection, Lawphil watermark removal, and the warnings on outdated Lawphil pages |
| `test_verify_citations.py` | Exit code 1 on a wrong year, an unknown G.R. No. or a real number attached to the wrong case. Notes, not problems, for laws newer than the index and lines marked `[verify]`. The guides and SKILL.md must cite nothing that fails |

When a test fails after you rebuild the indexes, read its message before changing the test. These tests exist to catch rebuilds that silently drop rows and pages that come back mislabeled.
