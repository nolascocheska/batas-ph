# Contributing to Batas PH

Batas PH is used by people who rely on it for real questions about their rights, businesses and cases. If you find something wrong or missing, you can help fix it for everyone.

## Report a problem

You don't need to know Git or code. Open an issue and fill in the form:

- **[Wrong or outdated legal information](https://github.com/nolascocheska/batas-ph/issues/new?template=wrong-or-outdated.yml)**: a wrong section number, date or penalty, a law that was amended or repealed, or a guide that says something the law doesn't.
- **[Missing law, issuance or decision](https://github.com/nolascocheska/batas-ph/issues/new?template=missing-law.yml)**: something the indexes don't have. [COVERAGE.md](COVERAGE.md) lists the known gaps and why each exists.
- **[Script or skill bug](https://github.com/nolascocheska/batas-ph/issues/new?template=bug.yml)**: `search.py`, `fetch.py` or another script fails, or the AI skill misbehaves.
- **[Anything else](https://github.com/nolascocheska/batas-ph/issues/new)**, or browse the [open issues](https://github.com/nolascocheska/batas-ph/issues) first to see if it's already reported.

Please include a link to an **official source** (the law or decision itself, the Official Gazette, the SC E-Library or Lawphil). Corrections are checked against the source before they go in.

## Fix it yourself

Pull requests are welcome.

1. Fork the repo and make your change on a branch.
2. **Guides** (`references/*.md`): cite the law, section or G.R. number for every specific claim, keep the file's "as of" date current, and mark anything you couldn't confirm with `[verify]`.
3. **Indexes** (`data/indexes/`): don't edit the TSV files by hand. Change or run the builder scripts in `scripts/`, then run `python3 scripts/coverage_report.py`.
4. **Citations**: run `python3 scripts/verify_citations.py <file>` on any guide you changed.
5. Open a pull request that says what changed and links the source.

Contributors are credited in the repository's history and contributor list.

## Ground rules

- Official sources first: the text of the law or decision beats a summary or a news report.
- Never describe a bill as if it were law, or a repealed rule as if it were current.
- No legal advice for specific cases. Point people to a lawyer, the Public Attorney's Office (PAO) or IBP legal aid.
- Be kind. Many users are not lawyers, and many write in Filipino or Taglish.

Batas PH was created by [@nolascocheska](https://github.com/nolascocheska). By contributing, you agree that your contribution is released under the project's [MIT License](LICENSE).
