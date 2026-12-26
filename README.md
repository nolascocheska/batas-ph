# Batas PH: an AI agent skill for Philippine law

*Batas* means "law" in Filipino. Created by **[@nolascocheska](https://github.com/nolascocheska)**.

A drop-in **Agent Skill** that turns an AI assistant into a careful Philippine legal researcher. It works in **English, Filipino and Taglish**.

It covers:
- the 1987 Constitution (including the official Filipino text) and all earlier constitutions;
- Republic Acts, Commonwealth Acts, Acts and Batas Pambansa;
- Presidential Decrees, executive orders, administrative orders, memorandum orders and circulars, proclamations and general orders;
- Supreme Court decisions and issuances, and the Rules of Court;
- bills and the legislative process;
- laws declared unconstitutional and legal gaps;
- treaties, the ICC, the West Philippine Sea, the WTO, WIPO and the ISA;
- every major practice area.

## What's inside

| Path | What it is |
|---|---|
| `SKILL.md` | The playbook the agent follows: research method, answer formats, Philippine-specific traps, and a router to the guides |
| `references/` | 23 expert guides (the long ones open with a Contents list): legal system, legislative process, recent developments (2025–2026), constitutional and administrative law, criminal, civil and family, labor, tax, corporate and commercial, small business, technology and privacy, elections and local government, environment and land, human rights and social legislation, immigration and citizenship, Rules of Court, landmark cases, unconstitutional laws and legal gaps, international law, sources, citation, Filipino legal language, drafting templates |
| `data/indexes/` | Searchable indexes (TSV) of about **160,000 distinct documents** (227,000+ rows) from two libraries. From the **Lawphil Project:** every Republic Act, Act, Commonwealth Act, Batas Pambansa, PD, EO, AO, MO, MC, proclamation and general order, ~67,000 Supreme Court decisions (1901–2026), SC circulars, COMELEC resolutions and treaties. From the **Supreme Court E-Library:** Lawphil's missing laws (missing RAs went from 304 to 11 and PDs from 383 to 5), **1,450 Letters of Instruction**, **19,000+ agency rules** from the National Administrative Register (BSP, BIR, BOC, POEA, LTO, SEC, DENR…, 1941–2019), recent SC rules to 2026, and the 1934–35 and 1986 constitutional convention records. From the **Bangsamoro Parliament:** all 94 Bangsamoro Autonomy Acts and 213 regional bills. From the courts' own sites: about 4,000 **Sandiganbayan** decisions (2001–2024) and **Court of Tax Appeals** decisions. Supplements recover the last missing RAs and PDs, so Republic Acts are 12,327 of 12,327. Plus a curated popular-names table. See `COVERAGE.md` |
| `data/constitutions/` | Full texts of 13 charters: 1987 (English and official Filipino), 1986 Freedom Constitution, 1973 (original and as amended), 1943, 1935 (with the 1940/1947 amendments), 1899 Malolos, 1897 Biak-na-Bato, 1898 Declaration of Independence, 1902 Philippine Organic Act, 1916 Jones Law, 1934 Tydings–McDuffie Act |
| `data/source-notes.tsv` | Known problems with specific source pages (e.g. Lawphil's Tax Code is the 1997 text; its Labor Code uses the pre-2015 article numbers). `fetch.py` prints them as `NOTE:` lines |
| `scripts/search.py` | Search the indexes. Words match at the start of a word, case and accents don't matter ("tanada" finds TAÑADA), and common Filipino words and popular names are understood |
| `scripts/fetch.py` | Fetch the full official text of any law, issuance or decision, or just what you need: one section or article (`--section`, `--article`), the headings (`--toc`), or a decision's own dispositive portion and votes (`--ruling`) |
| `scripts/verify_citations.py` | Check a draft's citations against the indexes: G.R. numbers, their dates and case names; RA, PD, BP, Act and EO numbers; and law names written next to a number (with `scripts/check_law_names.py`) |
| `scripts/amendments.py` | List the later laws whose titles cite a statute (by number, by number in words, or by name), starring those that name a given section or article. Lawphil shows codes as first enacted, so this is the quick check before quoting a provision. `fetch.py` prints the same list above a statute's text |
| `scripts/labor_code.py` | The Labor Code with its current (2015) article numbers and the old ones in brackets, by new number (`--article 297`), old number (`--old 282`) or keyword. Lawphil's copy keeps the old numbers |
| `scripts/build_index.py`, `scripts/crawl_lawphil_static.py`, `scripts/build_elibrary_index.py`, `scripts/build_bangsamoro_index.py`, `scripts/build_courts_index.py` | Rebuild the indexes from Lawphil, the SC E-Library, the Bangsamoro Parliament, the Sandiganbayan and the CTA |
| `scripts/coverage_report.py` | Regenerate `COVERAGE.md` (exact missing numbers, sources, known gaps) |
| `scripts/export_obsidian.py` | Export the guides and constitutions as linked Obsidian notes |

The scripts need only **Python 3**, with no extra packages.

## Install

**Claude Code** (personal skill, available in every project):
```bash
git clone https://github.com/nolascocheska/batas-ph.git ~/.claude/skills/batas-ph
```
Or put it in a project at `.claude/skills/batas-ph/`. Claude loads it automatically whenever a question involves Philippine law.

**Claude.ai / Claude desktop app:** zip the folder (with `SKILL.md` at the top level of the zip) and upload it under *Settings → Capabilities → Skills*.

**Other agents and frameworks** (Agent SDK, custom GPT-style agents, LangChain, etc.):
- Use `SKILL.md` as the system or skill prompt.
- Make `references/` and `data/` readable by the agent.
- Expose `scripts/search.py` and `scripts/fetch.py` as tools (each is a simple command-line call that prints text).

## Use it in Obsidian

The guides and every constitution are also packaged as **linked Obsidian notes**. There's a "Batas PH – Start Here" hub, readable note names, tags, and cross-references converted into `[[links]]`, so the graph view and backlinks work.

1. Download **`batas-ph-obsidian.zip`** from this repo's [Releases](https://github.com/nolascocheska/batas-ph/releases/latest) page.
2. Unzip it. You get a folder named **`Batas PH`**.
3. Move that folder into your vault:
   - **iPhone/iPad:** Files app → On My iPhone (or iCloud Drive) → Obsidian → your vault.
   - **Android:** your vault's folder.
   - **Computer:** your vault folder.
4. In Obsidian, open **Batas PH – Start Here**.

The large index files and scripts aren't included, since they aren't notes. To regenerate the notes after an update, or to write them straight into a vault on a computer:
```bash
python3 scripts/export_obsidian.py --out "/path/to/your/vault"
```

## Try it

```bash
python3 scripts/search.py data privacy law          # popular names come first
python3 scripts/search.py diborsyo                  # Filipino words work too
python3 scripts/search.py tanada tuvera --type juris  # accents optional
python3 scripts/fetch.py ra 10173 --section 12      # exactly Section 12
python3 scripts/fetch.py gr 221029 --ruling         # the Court's dispositive portion + votes
python3 scripts/amendments.py ra 8424 --section 24  # which later laws rewrote Tax Code Sec. 24
python3 scripts/labor_code.py --article 297         # Labor Code by its current number
python3 scripts/search.py --type ra --from 2026     # this year's Republic Acts
printf 'Republic v. Manalo, G.R. No. 221029, Apr. 24, 2018' | python3 scripts/verify_citations.py -
```
Run the scripts from the repository folder, or call them by full path from anywhere.

## Keep it current

Laws change constantly. Each index's build date is in `data/indexes/MANIFEST.json`, and `search.py` prints the range on its first line. To refresh:
```bash
python3 scripts/build_index.py              # Lawphil's numbered collections and decisions, about 10–15 minutes
python3 scripts/crawl_lawphil_static.py     # SC issuances, COMELEC resolutions, treaties, etc.
python3 scripts/build_elibrary_index.py     # SC E-Library collections, about an hour
python3 scripts/build_bangsamoro_index.py   # Bangsamoro Autonomy Acts and Parliament bills
python3 scripts/build_courts_index.py       # Sandiganbayan and Court of Tax Appeals decisions
python3 scripts/coverage_report.py          # rewrite COVERAGE.md (edit scripts/coverage_static.md for its prose)
```
Update `references/recent-developments.md` when big things happen (new laws, major rulings, bills passed).

## Important

- **Not legal advice.** This skill helps an AI explain Philippine law accurately and point to primary sources. For a specific case, consult a lawyer. The Public Attorney's Office (PAO) and IBP legal aid help those who qualify.
- **Sources.** Index data comes from the [Lawphil Project](https://lawphil.net) of the Arellano Law Foundation and the [Supreme Court E-Library](https://elibrary.judiciary.gov.ph), both credited and linked. Historical charters (1897, 1898, 1902, 1916, 1934) are Wikisource transcriptions, marked as such. The official Filipino text of the 1987 Constitution comes from the [Official Gazette](https://www.officialgazette.gov.ph). Philippine statutes, decisions and official issuances are not subject to copyright (RA 8293, Sec. 176). The guides were written for this skill and cite their sources.
- **Accuracy.** Each reference file states its "as of" date. Items marked `[verify]` or `[unverified]` should be checked before relying on them. The scripts warn when a source page looks mislabeled.

## Found a mistake? Help fix it

Laws change, and sources sometimes get things wrong. If you spot a wrong section number, an outdated or repealed rule, a missing law or a broken script, please report it so it can be corrected for everyone. No coding needed: just fill in a short form.

- [Report wrong or outdated legal information](https://github.com/nolascocheska/batas-ph/issues/new?template=wrong-or-outdated.yml)
- [Report a missing law, issuance or decision](https://github.com/nolascocheska/batas-ph/issues/new?template=missing-law.yml)
- [Report a script or skill bug](https://github.com/nolascocheska/batas-ph/issues/new?template=bug.yml)
- [See open issues](https://github.com/nolascocheska/batas-ph/issues)

Want to fix it yourself? Pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Created and maintained by **[@nolascocheska](https://github.com/nolascocheska)**. If you use, share or build on Batas PH, please credit @nolascocheska and link back to this repository. Contributors who report or fix errors are credited in the issue tracker and the repository's history.

Legal texts and index data come from these sources, with thanks:
- [Lawphil Project](https://lawphil.net), Arellano Law Foundation: statutes, issuances and jurisprudence
- [Supreme Court E-Library](https://elibrary.judiciary.gov.ph): decisions, issuances, Letters of Instruction and the National Administrative Register
- [Official Gazette](https://www.officialgazette.gov.ph): the official Filipino text of the 1987 Constitution
- [Bangsamoro Parliament](https://parliament.bangsamoro.gov.ph): Bangsamoro Autonomy Acts and bills
- [Sandiganbayan](https://sb.judiciary.gov.ph) and [Court of Tax Appeals](https://cta.judiciary.gov.ph): their decisions and resolutions
- [ChanRobles Virtual Law Library](https://www.chanrobles.com) and the Senate Legislative Reference Bureau: the last statutes missing from the other libraries
- [Wikisource](https://en.wikisource.org): transcriptions of the historical charters

## License

Code and original guides: MIT, © 2026 [@nolascocheska](https://github.com/nolascocheska). Primary legal materials: public domain, as Philippine government works.
