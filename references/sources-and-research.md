# Sources and Research Methods

Scope: where Philippine legal materials live, what each source is good for, which ones scripts can reach and which need a real browser, how reliable each is, and step-by-step research procedures. Read this when a question needs something not in the local data, or when the local data may be stale. As of December 2026.

## Contents
1. What is in this skill's local data
2. Source directory (primary, official, secondary)
3. Access notes: what blocks scripts
4. Research procedures by task
5. Reliability and known data problems
6. Keeping the skill current

---

## 1. What is in this skill's local data

| Path | Contents | Size (Dec 2026) |
|---|---|---|
| `data/indexes/republic-acts.tsv` | Every Republic Act 1946 to present (plus IRRs Lawphil hosts): number, date, long title, links | ~12,000 |
| `data/indexes/acts.tsv`, `commonwealth-acts.tsv`, `batas-pambansa.tsv`, `presidential-decrees.tsv` | Pre-1946 Acts, Commonwealth Acts, Batas Pambansa, PDs | ~4,300 / 730 / 890 / 1,700 |
| `data/indexes/executive-orders.tsv`, `administrative-orders.tsv`, `memorandum-orders.tsv`, `memorandum-circulars.tsv`, `proclamations.tsv`, `general-orders.tsv` | Presidential issuances with the issuing president in `extra` | ~5,900 / 2,860 / 2,440 / 2,270 / 14,000 / 85 |
| `data/indexes/jurisprudence-<decade>.tsv` | Supreme Court decisions and resolutions 1901–2026: G.R./A.M. number, date, case title, ponente, links | ~67,000 |
| `data/indexes/lawphil-other.tsv` | SC circulars, administrative matters and orders, Rules of Court pages, Bar Matters and Bulletins, Bar exam questions, Sandiganbayan, COMELEC resolutions, agency issuances, ARMM acts, treaties, UN and WTO documents | ~1,100 |
| ↳ freshness of `lawphil-other.tsv` | Lawphil's static pages lag: **SC circulars to 1999, SC administrative matters to 2016, Bar Matters to 2023, COMELEC resolutions to May 2025** (see `latest_by_section` in MANIFEST.json). For newer SC rules use `rules-of-court.md` and sc.judiciary.gov.ph; for COMELEC use comelec.gov.ph | — |
| `data/indexes/elib-*.tsv` | **Supreme Court E-Library** indexes. Statutes and executive issuances (they fill Lawphil's gaps, e.g. PDs 1914–2036 and the 1949–50 RAs). **Letters of Instruction** (`elib-letters-of-instruction`) and **of Implementation**. The **National Administrative Register** (agency rules filed with the UP Law Center, 1941–2019: BIR, SEC, POEA, DOLE…). Recent **SC rules** (`elib-rules-of-court`: A.M.s to 2026). Records of the **1934–35 Constitutional Convention** and **1986 Constitutional Commission**, and the 1986 draft. SC decisions 1996– (cross-check) | see `COVERAGE.md` |
| `data/indexes/bangsamoro-*.tsv` | All 94 Bangsamoro Autonomy Acts (with official PDFs) and 213 Bangsamoro Parliament bills, from parliament.bangsamoro.gov.ph | 94 + 213 |
| `data/indexes/sandiganbayan-decisions.tsv`, `cta-decisions.tsv` | Sandiganbayan decisions and resolutions (2001–2024, from the court's media library) and Court of Tax Appeals decisions and resolutions (from its month-by-month search) | see `COVERAGE.md` |
| `data/indexes/supplement-*.tsv` | The last Republic Acts and PDs missing from both libraries (mostly General Appropriations Acts), from ChanRobles and Senate/DBM records | 15 |
| `data/indexes/popular-names.tsv` | Curated popular, short and Filipino names mapped to official numbers | ~230 |
| `data/indexes/MANIFEST.json` | Record counts and build date per collection | — |
| `data/constitutions/` | Full texts: 1987 (English and official Filipino), 1986 Freedom, 1973 (original and as amended), 1943, 1935 (with the 1940/1947 amendments), 1899 Malolos, 1897 Biak-na-Bato, 1898 Declaration of Independence, 1902 Philippine Organic Act, 1916 Jones Law, 1934 Tydings–McDuffie Act | 13 files |

Index rows hold **titles and links, not full text**. Use `scripts/fetch.py` for the text. Titles are the formal **long titles** ("An Act Protecting Individual Personal Information…"), so search in long-title vocabulary or rely on `popular-names.tsv`.

## 2. Source directory

### Primary and official

| Source | URL | Best for | Script access |
|---|---|---|---|
| **Lawphil Project** (Arellano Law Foundation) | lawphil.net | Statutes, executive issuances, SC decisions, SC issuances, constitutions, treaties. Fast and comprehensive | ✅ (JSON API `lawphil.net/api/public/<collection>`) |
| **Supreme Court E-Library** | elibrary.judiciary.gov.ph | Authoritative SC decisions, laws, executive issuances, Letters of Instruction, the National Administrative Register, SC rules, constitutional convention records. Indexed here as `elib-*`; use it to confirm Lawphil. Listings at `/thebookshelf/<shelf>` → `/docmonth/<Mon>/<YYYY>/<shelf>`; documents at `/thebookshelf/showdocs/<shelf>/<id>` | ✅ |
| **Supreme Court website** | sc.judiciary.gov.ph | Press briefers on new decisions, newly promulgated rules (A.M. Nos.), the Court's announcements | ✅ |
| **Official Gazette** | officialgazette.gov.ph | Official publication of laws and EOs (the effectivity reference), constitutions incl. the official Filipino text, SONAs, veto messages | ❌ 403 for scripts; open in a browser. Downloads under `/downloads/YYYY/MMmon/…pdf` sometimes work with curl |
| **Senate of the Philippines** | senate.gov.ph · legacy.senate.gov.ph/lis · ldr.senate.gov.ph | Senate bills, status and history, committee reports, journals, press releases, Senate copies of RAs | ❌ 403; browser or web search |
| **House of Representatives** | congress.gov.ph (legisdocs) | House bills, status, committee reports | ❌ 403; browser or web search |
| **ONAR (UP Law Center)** | onar.upd.edu.ph | National Administrative Register: filed agency rules and their filing dates (effectivity) | ⚠️ often unreachable |
| **Court of Appeals / Sandiganbayan / CTA** | ca.judiciary.gov.ph · sb.judiciary.gov.ph · cta.judiciary.gov.ph | Decisions of those courts | Varies |
| **Bangsamoro Parliament** | parliament.bangsamoro.gov.ph | Bangsamoro Autonomy Acts, bills | Varies |

### Agencies (regulations, circulars, opinions)

| Agency | Issuances to look for |
|---|---|
| BIR (bir.gov.ph) | Revenue Regulations (RR), RMCs, RMOs, rulings |
| DOF / BOC / BLGF | Department Orders, Customs Memorandum Orders, local finance circulars |
| SEC (sec.gov.ph) | Memorandum Circulars, SEC-OGC opinions |
| BSP (bsp.gov.ph) | Circulars, Memoranda; Manual of Regulations for Banks / NBFIs |
| Insurance Commission (insurance.gov.ph) | Circular Letters |
| DOLE (dole.gov.ph), NLRC, NCMB, NWPC/RTWPB (nwpc.dole.gov.ph) | Department Orders, Labor Advisories, wage orders per region |
| DMW (dmw.gov.ph) | Rules on OFW deployment, advisories |
| NPC (privacy.gov.ph) | NPC Circulars, Advisories, Advisory Opinions, decisions |
| DICT / NTC | Memorandum Circulars on telecoms, SIM registration, cybersecurity |
| DTI | Department Administrative Orders (consumer, e-commerce, product standards) |
| DENR / EMB / MGB | DAOs, ECC rules, mining orders |
| DHSUD / HSAC | Housing, subdivision and condominium rules |
| DOJ (doj.gov.ph) | DOJ Circulars (e.g. prosecution rules), DOJ Opinions |
| COMELEC (comelec.gov.ph) | Resolutions (election calendars, rules); `lawphil-other.tsv` indexes many |
| CSC (csc.gov.ph) | Memorandum Circulars, the 2017 RACCS (as amended) |
| COA (coa.gov.ph) | Circulars, audit rules, disallowance rules |
| Ombudsman (ombudsman.gov.ph) | Administrative Orders, rules of procedure |
| PSA (psa.gov.ph) | Civil registration rules (RA 9048/10172), PhilSys |
| BI (immigration.gov.ph) | Visa rules, operations orders |
| IPOPHL (ipophil.gov.ph) | IP rules, Memorandum Circulars |
| PCC (phcc.gov.ph) | Merger thresholds, rules |
| DBM (dbm.gov.ph) | GAA texts, budget circulars, veto messages |
| LGUs | Ordinances on each city or municipality's website or the sanggunian secretariat. No national database |

### Secondary (useful, not authoritative)
- ChanRobles Virtual Law Library (chanrobles.com): statutes and decisions; good for older materials.
- Jur.ph, Lawyerly.ph, Digest.ph: digests and indexes. Always confirm against the decision itself.
- Labor Law PH library (library.laborlaw.ph): curated labor statutes, DOLE orders and Labor Code rules (see `labor-law.md`).
- Respectable Philippine law reviews (UP, Ateneo, San Beda, UST, Arellano) and treatises (Tolentino, Paras, Bernas, Cruz, Agpalo, Regalado, Azucena, Reyes, Herrera). Cite them as commentary only.
- News for currency: Philippine News Agency (pna.gov.ph), Inquirer, Philstar, Rappler, GMA, ABS-CBN, BusinessWorld, BusinessMirror, Manila Bulletin, Daily Tribune, PCO releases.

### International
UN Treaty Collection (treaties.un.org); DFA (dfa.gov.ph) treaty information; ICC (icc-cpi.int, Situation in the Philippines); ICJ (icj-cij.org); PCA (pca-cpa.org); ITLOS (itlos.org); WTO (wto.org, Philippines member page and disputes); WIPO Lex (wipo.int/wipolex); International Seabed Authority (isa.org.jm); ASEAN (asean.org). See `international-law.md`.

## 3. Access notes: what blocks scripts

- **E-Library caveat:** its month listings for the Court of Appeals, CTA, Sandiganbayan, minute-resolution and several SC-issuance shelves return the **Supreme Court decisions list** under another shelf number. Those shelves are not indexed, and you should never cite an E-Library row from them as a CA, CTA or Sandiganbayan ruling.
- **Works with plain HTTP:** lawphil.net (HTML, PDFs, JSON API), elibrary.judiciary.gov.ph, sc.judiciary.gov.ph, library.laborlaw.ph, tl.wikisource.org.
- **Returns 403 to scripts:** officialgazette.gov.ph (HTML), senate.gov.ph and its subdomains, congress.gov.ph. Options:
  1. web search (search engines index these pages well);
  2. a real browser tool if the agent has one, reading pages only;
  3. Lawphil or the E-Library for the same document.
- Do not try to defeat bot protection or CAPTCHAs. Use another source instead.
- Many **recent laws (2023–2026) are PDF-only** on Lawphil. `fetch.py` downloads them to a temporary folder and prints the path, so read them with a PDF-capable tool. Some PDFs are scans with no text layer; for those, rely on the Official Gazette HTML or news summaries and say so.

## 4. Research procedures by task

### A. "What does the law say about X?"
1. Run `python3 scripts/search.py <keywords>` to find candidate laws. Try synonyms and long-title wording, and add `--type ra,name`.
2. Open the relevant topic file in `references/` for the legal framework and leading cases.
3. Quote the operative text. `python3 scripts/fetch.py ra <N> --section <n>` (or `--article <n>` for the codes) prints the whole provision, from its heading to the next heading. `--find "<keyword>"` locates a word but shows only the matching paragraph and the next three, so it can cut a long provision short. Widen `--context`, or switch to `--section`.
4. Check amendments by searching the law's number (e.g. `search.py "Republic Act No. 9165"`), which finds amending laws whose titles cite it. Also check the IRR (`fetch.py ra <N> --irr`) and SC rulings (`search.py <topic> --type juris`).
5. Check recency: `recent-developments.md` and, if the topic is active, a web search for news after the MANIFEST build date.

### B. "Find the case on Y" / "What is the doctrine on Z?"
1. Check `landmark-cases.md` and the topic file first.
2. Run `python3 scripts/search.py <party names or subject> --type juris`. Case titles are party names, so search names when known.
3. Read the ruling. `python3 scripts/fetch.py gr <G.R. No.> --ruling` prints the Court's own dispositive portion and the votes. A plain `--find "WHEREFORE"` can also hit the lower court's dispositive quoted near the top. Use `--find "<doctrine words>"` for the key paragraph, and quote both accurately.
4. Check whether a later en banc decision modified the doctrine. Search the doctrine name with `--from <year>`, and the web, e.g. psychological incapacity before and after *Tan-Andal* (2021).

### C. "What's the status of bill W?"
Follow `legislative-process.md` §6. The legislative sites block scripts, so use a web search, then report using the checklist in §7 with dates.

### D. "Is regulation/circular V still in force?"
Search the agency site and the web for later circulars amending or superseding it. Confirm ONAR filing if effectivity is disputed. Check SC or CA decisions that voided it.

### E. "Find the local ordinance on U in city T"
Search the web for `"Ordinance No." "<City>" <topic>` and the LGU website. Note that ordinances must be consistent with national law (`legal-system.md` §2).

### F. "Draft a bill / ordinance / memo"
Use `drafting-templates.md`. Research existing law first (procedure A) so the draft amends the right provisions.

## 5. Reliability and known data problems

- **Lawphil labels are occasionally wrong.** Example found during the build: the page for "RA 10867" contains the text of RA 10837 (a school law). RA 10867 is actually the NBI Reorganization and Modernization Act (approved June 23, 2016). `fetch.py` warns when a page's heading number differs from the number requested. Treat such warnings seriously and confirm with the Senate, the Official Gazette or the E-Library.
- **Dates can be off.** Example: Lawphil dates EO 110 (s. 2026) to Jan. 24, 2026, though it was issued around Mar. 24, 2026.
- **Some key codes are unamended or misnumbered at the source.** Lawphil shows the original text of the RPC (Act 3815), RA 3019 and the Civil Code (1949: majority at 21 in Art. 402, and the family-law titles the Family Code repealed). Its Family Code page leaves out Art. 253, so its last articles are numbered one lower than the official text (its "Article 255" is the retroactivity clause, officially Art. 256), and the effectivity clause appears as "Article 265" instead of Art. 257. The Labor Code turns up under three numberings. The SC E-Library copy of PD 442 is the 1974 decree (Termination by Employer is Art. 321). Lawphil uses the pre-2015 numbers (Art. 282). Current citations use the 2015 renumbering (Art. 297). `fetch.py` prints a NOTE above the text for documents with known source problems, so read it before quoting.
- **Number formats vary** ("Republic Act. No.11930", "Acts No. 12", suffixes like "-A"). The scripts normalize these. Search by `--number` when a title search fails.
- **Index lag.** Lawphil typically lists new laws within days to weeks, and full text may come later. For anything dated after `MANIFEST.json`'s build date, search the web.
- **Titles are not short titles.** Popular names live in `popular-names.tsv` (curated, about 230 entries). When the agent learns a new popular name with certainty, it can be added there.
- **Decisions:** the index holds G.R./A.M. numbers, dates, titles and ponentes. Many 2025–2026 decisions are PDF-only. Unofficial digests online often misstate holdings, so read the decision.
- **Secondary sites** copy each other's errors. Prefer primary sources for numbers, dates and quoted text.

## 6. Keeping the skill current

```bash
python3 scripts/build_index.py                # rebuild all API-backed indexes (~30–60 min, polite)
python3 scripts/build_index.py republic-acts executive-orders proclamations   # just the fast-moving ones
python3 scripts/crawl_lawphil_static.py       # SC issuances, COMELEC resolutions, treaties, etc.
python3 scripts/build_elibrary_index.py       # SC E-Library collections (~1 hour)
python3 scripts/build_elibrary_index.py --fill-titles elib-letters-of-instruction
python3 scripts/build_bangsamoro_index.py     # Bangsamoro Autonomy Acts and Parliament bills
python3 scripts/build_courts_index.py         # Sandiganbayan and CTA decisions
python3 scripts/coverage_report.py            # regenerate COVERAGE.md
```
After rebuilding, check `data/indexes/MANIFEST.json`. `records` should equal `source_total`, or nearly so. Update `references/recent-developments.md` by hand from news when major events happen.

### Known Lawphil text errors found during the build (Dec 2026)
- `ra_10867_2016.html` shows RA 10837 (a school law). RA 10867 is the NBI Reorganization and Modernization Act (June 23, 2016).
- EO 110 (s. 2026) is indexed as Jan. 24, 2026. Its own text and news give Mar. 24, 2026.
- LGC Sec. 39(b) on Lawphil reads "twenty-one (21)" for governor, vice-governor, Sangguniang Panlalawigan members, and mayor, vice-mayor and councilors of highly urbanized cities. The SC E-Library copy of RA 7160 reads **23**, the correct age, so Lawphil has a typo.
- Lawphil's pages for Act No. 3815 (Revised Penal Code) and RA 3019 show the **original** text, not as amended (e.g. RPC fine amounts predate RA 10951). RA 9006 Sec. 2 on Lawphil reads "The Senate shall…" where the law says "The State shall…".
- Lawphil's Civil Code (RA 386) is the 1949 text. Art. 402 still says majority begins at 21 (RA 6809 lowered it to 18), and Book I titles the Family Code repealed (Art. 254) appear unmarked.
- Lawphil's Family Code (EO 209, 1987) leaves out Art. 253 (summary proceedings under Arts. 41, 51, 69, 73, 96, 124 and 217). Its "Article 253" is officially Art. 254 (repealing clause), 254 is 255 (separability), 255 is 256 (retroactivity), and "Article 265" is Art. 257 (effectivity). The SC E-Library copy has the official numbers.
- Lawphil's Labor Code (PD 442) uses the pre-2015 article numbers. Its "Article 297" is an old provision on insurance policies, not termination. The SC E-Library's PD 442 is the unamended 1974 decree. Use the old/new table in `labor-law.md` §1.
- Some recent documents are listed in the index with a PDF link before Lawphil uploads the file (e.g. EO 131 s. 2026 returned 404 on Dec. 1, 2026). Try the Official Gazette in a browser, the PCO site, or news coverage. Read the amending laws (e.g. RA 10951 for RPC amounts) alongside them.
