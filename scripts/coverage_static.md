## Not covered, or only partly covered

| Area | Status | Why / where to look instead |
|---|---|---|
| **Bills** (Senate, House) | Not indexed. Narrative coverage of major 20th Congress bills is in `references/recent-developments.md` | senate.gov.ph and congress.gov.ph block automated access. Use web search, or a browser |
| **Court of Appeals, CTA, Sandiganbayan decisions** | Not indexed | The E-Library's monthly listings for these shelves return the Supreme Court list instead, so they were deliberately skipped to avoid mislabeling. Use ca.judiciary.gov.ph, cta.judiciary.gov.ph, sb.judiciary.gov.ph |
| **Agency rules after 2019** | Partial. The National Administrative Register index stops at 2019 | Check each agency's site (BIR, SEC, BSP, DOLE, NPC, etc.) and ONAR (onar.upd.edu.ph) |
| **IRRs** | Partial (the IRRs Lawphil hosts) | Agency websites; NAR entries up to 2019 |
| **Local ordinances** | Not indexed | No national database. Use each LGU's website or sanggunian |
| **Bangsamoro Autonomy Acts** | Not indexed | parliament.bangsamoro.gov.ph; Wikisource has some |
| **Treaties** | ~85 texts on Lawphil plus the guide in `references/international-law.md` | UN Treaty Collection, DFA |
| **DOJ, SEC and BIR opinions/rulings; regional wage orders** | Not indexed | Agency websites; nwpc.dole.gov.ph for wage orders |
| **SC decisions after Aug. 2026** | Not yet on Lawphil or the E-Library listings at build time | sc.judiciary.gov.ph; news |
| **Full texts offline** | Only the constitutions are stored. Everything else is fetched live | Needs internet access when answering |

## Known source errors (found during the build)

- Lawphil `ra_10867_2016.html` shows RA 10837. RA 10867 is the NBI Reorganization and Modernization Act (June 23, 2016). `fetch.py` warns on such mismatches.
- EO 110 (s. 2026) is dated Jan. 24, 2026 on Lawphil. Its text and news give Mar. 24, 2026.
- LGC Sec. 39(b) on Lawphil reads "twenty-one (21)" for governors and highly-urbanized-city mayors. The age long applied is 23.
- Lawphil's pages for the Revised Penal Code (Act 3815) and RA 3019 show the original, unamended text.
- RA 9006 Sec. 2 on Lawphil reads "The Senate shall…" where the law says "The State shall…".
- Lawphil applies the pre-1987 "L-" prefix to G.R. numbers inconsistently. The scripts match either form.
- Some newest issuances are listed with a PDF that isn't uploaded yet (e.g. EO 131 s. 2026 returned 404).
- The E-Library dates LOI No. 2 to Sept. 22, 1973. It was issued in 1972, right after Proclamation 1081.
- About 3% of sampled Lawphil links were dead (404), including 8 of 85 general orders.
- Many Letters of Instruction have no subject line in the E-Library listing. Their titles here are reconstructed from the documents' opening lines (addressee + first sentence).

## Verification status of the guides

The guides mark unconfirmed facts with `[verify]` or `[unverified]`, and facts confirmed only from search-engine snippets with ‡. Treat those as leads, not conclusions. Before relying on any specific number, run `scripts/fetch.py` for the primary text. Run `scripts/verify_citations.py` on drafts to catch bad G.R. and RA numbers.

## How to help make it more complete

1. **Verification pass:** check `[verify]` items against primary sources and remove the marks.
2. **Agency rules:** for a priority agency, add an index of its issuances (e.g. BIR RRs/RMCs, DOLE DOs, SEC MCs).
3. **Bills:** with a browser, compile the 20th Congress bill list for the topics you care about.
4. **Expert review:** a Philippine lawyer or law student reviewing one guide each is the surest path to credibility.
5. **Rebuild regularly:** run `python3 scripts/build_index.py`, `python3 scripts/crawl_lawphil_static.py`, `python3 scripts/build_elibrary_index.py`, then `python3 scripts/coverage_report.py`.
