## Why the last numbered items are missing

| Item | Searched | Likely reason |
|---|---|---|
| **PD 1978** (c. mid-1985) | Lawphil, SC E-Library, ChanRobles, Senate Legislative Reference Bureau (which has PD 1976 and 1979 but not 1978), web search | Probably never issued, or never published. Martial-law decree numbers were sometimes reserved and left unused, or issuances went unpublished. |
| **Acts 2620, 2664, 2788, 3387, 3399** (1916–1927) | Lawphil, SC E-Library, ChanRobles, Wikisource (the Senate site does not host pre-1935 Acts) | Not reproduced in any online collection. They would need the printed *Public Laws* volumes or Official Gazette archives (UP Law Library, National Library, Senate library). |

Recovered in this build: the 11 Republic Acts and 4 PDs that Lawphil and the E-Library both lacked are now indexed in `supplement-*.tsv`. Most were **budget laws**: General Appropriations Acts are thousands of pages long and are published separately by the DBM, so law libraries skip them.
- RA 10717, FY2016 GAA
- RA 11260, FY2019 GAA
- RA 11518, FY2021 GAA
- RA 11936, FY2023 GAA
- 1950s–60s appropriation acts: RA 575, 3100, 3101, 3845, 4856
- other gaps: RA 854, a franchise; RA 5532, a school conversion; PD 1085, the Manila Bay reclamation decree; PD 1906, 1948 and 1951

## Not covered, or only partly covered (and why)

| Area | Status | Why |
|---|---|---|
| **Court of Appeals decisions** | Not indexed | The CA publishes only the **last 7 days** of decisions as a list (services.ca.judiciary.gov.ph/recentdecisions). Older ones can be reached only by case-number search, so there is no bulk listing. The SC E-Library's CA shelf returns the Supreme Court list instead, and was deliberately skipped to avoid mislabeling. |
| **Sandiganbayan decisions** | **Indexed**: about 4,000 decisions and resolutions, 2001–2024 (`--type sb`) | Taken from the PDFs in the court's own media library. Rulings not posted there are missing, and 2025–2026 postings use other file names. |
| **CTA decisions** | **Indexed** from the CTA's own month-by-month search (`--type cta`) | Dated to the month only, as the CTA lists them. |
| **Senate and House bills** | Not indexed. Major 20th Congress bills are covered in `references/recent-developments.md`; Bangsamoro bills are indexed (`--type barmm`) | senate.gov.ph and congress.gov.ph return HTTP 403 to automated access. Bill research needs web search or a person in a browser. |
| **Agency rules after 2019** | Partial. The National Administrative Register index covers 1941–2019 (19,000+ rules) | ONAR (onar.upd.edu.ph) was unreachable. sec.gov.ph and bsp.gov.ph return 403. bir.gov.ph is a client-rendered app whose lists did not load even in a browser. Check each agency directly. |
| **IRRs** | Partial: those hosted by Lawphil, plus NAR entries to 2019 | IRRs are issued by agencies, not Congress, and no single public collection exists. |
| **Local ordinances** | Not indexed | There is no national ordinance database. Each of about 1,700 LGUs publishes, if at all, on its own site. |
| **Bangsamoro Autonomy Acts** | **Indexed: all 94** (`--type barmm`, `fetch.py baa N`) | From the Bangsamoro Parliament's official site. BAA 65's number is inferred, as noted in its entry. |
| **Treaties** | ~85 texts on Lawphil, plus `references/international-law.md` | The DFA treaty database is not publicly scrapable. Use the UN Treaty Collection for multilateral treaties. |
| **DOJ, SEC and BIR opinions; regional wage orders** | Not indexed | These are spread across agency sites, several of which block automated access. Wage orders: nwpc.dole.gov.ph. |
| **SC decisions after Aug. 2026** | Not yet in either library at build time | Publication lag. Use sc.judiciary.gov.ph and news. |
| **Full texts offline** | Only the constitutions are stored locally | Storing every text would take gigabytes. `fetch.py` pulls texts live, so the agent needs internet access. |

## Known source errors (found during the build)

- Lawphil `ra_10867_2016.html` shows RA 10837. RA 10867 is the NBI Reorganization and Modernization Act (June 23, 2016). `fetch.py` warns on such mismatches.
- EO 110 (s. 2026) is dated Jan. 24, 2026 on Lawphil. Its text and news give Mar. 24, 2026.
- LGC Sec. 39(b) on Lawphil reads "twenty-one (21)" for governors and highly-urbanized-city mayors. The SC E-Library copy reads **twenty-three (23)**, the correct figure, so Lawphil has a typo.
- Lawphil's pages for the Revised Penal Code (Act 3815) and RA 3019 show the original, unamended text.
- NIRC Sec. 311 (CREATE transitory incentives) on Lawphil's web text gives a 2024 sunset for two groups. The correct date is Dec. 31, **2034** for all three.
- RA 9006 Sec. 2 on Lawphil reads "The Senate shall…" where the law says "The State shall…".
- PD 1906's text (ChanRobles) is dated "Feb. 29, 1983", an impossible date. The neighboring decrees put it at Feb. 29, 1984.
- RA 11518 (FY2021 GAA) was signed Dec. 28, 2020 per the Palace and news. The Senate record lists Jan. 20, 2021.
- Lawphil applies the pre-1987 "L-" prefix to G.R. numbers inconsistently. The scripts match either form.
- Some newest issuances are listed with a PDF that isn't uploaded yet (e.g. EO 131 s. 2026 returned 404).
- The E-Library dates LOI No. 2 to Sept. 22, 1973. It was issued in 1972, right after Proclamation 1081.
- About 3% of sampled Lawphil links were dead (404), including 8 of 85 general orders.
- Many Letters of Instruction have no subject line in the E-Library listing. Their titles here are reconstructed from each document's opening lines (addressee + first sentence).

## Verification status of the guides

The guides mark unconfirmed facts with `[verify]` or `[unverified]`, and facts confirmed only from search snippets with ‡. Treat those as leads, not conclusions. Before relying on any specific number, run `scripts/fetch.py` for the primary text. Run `scripts/verify_citations.py` on drafts.

## How to help make it more complete

Found an error or a missing item? [Report it](https://github.com/nolascocheska/batas-ph/issues/new/choose) (no coding needed), or see [CONTRIBUTING.md](CONTRIBUTING.md).

1. **The five missing Acts and PD 1978:** check the printed *Public Laws* / Official Gazette volumes at the UP Law Library, the National Library or the Senate library.
2. **Bills:** with a browser, compile 20th Congress bill lists for the topics you care about from senate.gov.ph and congress.gov.ph.
3. **Agency rules after 2019:** pick priority agencies (BIR, SEC, BSP, DOLE…) and build indexes from their issuance pages, using a browser where scripts are blocked.
4. **Expert review:** a Philippine lawyer or law student reviewing one guide each.
5. **Rebuild regularly:** `build_index.py`, `crawl_lawphil_static.py`, `build_elibrary_index.py`, `build_bangsamoro_index.py`, `build_courts_index.py`, then `coverage_report.py`.
