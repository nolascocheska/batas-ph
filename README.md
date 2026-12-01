# Batas PH: an AI agent skill for Philippine law

*Batas* means "law" in Filipino.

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
| `references/` | 20+ expert guides: legal system, legislative process, recent developments (2025–2026), constitutional and administrative law, criminal, civil and family, labor, tax, corporate and commercial, technology and privacy, elections and local government, environment and land, human rights and social legislation, immigration and citizenship, Rules of Court, landmark cases, unconstitutional laws and legal gaps, international law, sources, citation, Filipino legal language, drafting templates |
| `data/indexes/` | Searchable indexes (TSV) of **115,000+** records scraped from the Lawphil Project: every Republic Act, Act, Commonwealth Act, Batas Pambansa, PD, EO, AO, MO, MC, proclamation and general order, ~67,000 Supreme Court decisions (1901–2026), SC circulars and administrative matters, COMELEC resolutions, treaties, plus a curated popular-names table |
| `data/constitutions/` | Full texts: 1987 (English and official Filipino), 1986 Freedom Constitution, 1973, 1943, 1935, Malolos (1899) |
| `scripts/search.py` | Search the indexes (understands Filipino keywords and popular names) |
| `scripts/fetch.py` | Fetch the full official text of any law, issuance or decision, or just one section |
| `scripts/verify_citations.py` | Check G.R. numbers and RA numbers in a draft against the indexes |
| `scripts/build_index.py`, `scripts/crawl_lawphil_static.py` | Rebuild the indexes from Lawphil to stay current |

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

## Try it

```bash
python3 scripts/search.py data privacy act
python3 scripts/search.py diborsyo
python3 scripts/fetch.py ra 10173 --find "Section 12"
python3 scripts/fetch.py gr 221029 --find "WHEREFORE"
python3 scripts/search.py --type ra --from 2026
```

## Keep it current

Laws change constantly. The indexes in this release were built on **December 1, 2026** (see `data/indexes/MANIFEST.json`). To refresh:
```bash
python3 scripts/build_index.py            # all API-backed collections, about 30–60 minutes
python3 scripts/crawl_lawphil_static.py   # SC issuances, COMELEC resolutions, treaties, etc.
```
Update `references/recent-developments.md` when big things happen (new laws, major rulings, bills passed).

## Important

- **Not legal advice.** This skill helps an AI explain Philippine law accurately and point to primary sources. For a specific case, consult a lawyer. The Public Attorney's Office (PAO) and IBP legal aid help those who qualify.
- **Sources.** Index data comes from the [Lawphil Project](https://lawphil.net) of the Arellano Law Foundation, which the skill credits and links back to. The official Filipino text of the 1987 Constitution comes from the [Official Gazette](https://www.officialgazette.gov.ph). Philippine statutes, decisions and official issuances are not subject to copyright (RA 8293, Sec. 176). The guides were written for this skill and cite their sources.
- **Accuracy.** Each reference file states its "as of" date. Items marked `[verify]` or `[unverified]` should be checked before relying on them. The scripts warn when a source page looks mislabeled.

## License

Code and original guides: MIT. Primary legal materials: public domain, as Philippine government works.
