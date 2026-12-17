# Rules of Court and Procedure: Deadlines, Remedies, Special Rules

Scope:
- the deadlines that matter most;
- the current Rules of Court and major SC procedural issuances, with A.M. numbers and effectivity dates;
- the special writs (amparo, habeas data, kalikasan);
- small claims and summary procedure;
- rules for lawyers and judges (CPRA);
- court technology and notarial rules.

For courts and jurisdiction, see `legal-system.md` §8. Always confirm periods against the current rule text (`python3 scripts/search.py "A.M. No." --type other`, the SC E-Library, or the SC website), because the SC amends rules often. As of December 1, 2026.

## Contents
- [Key periods (quick table)](#key-periods-quick-table)
- [Recent SC rules and issuances indexed from the SC E-Library (2023–2026)](#recent-sc-rules-and-issuances-indexed-from-the-sc-e-library-20232026)
- [Current rules and SC procedural issuances (detail)](#current-rules-and-sc-procedural-issuances-detail)
  - [2A. Core rules](#2a-core-rules)
  - [2B. Special writs and protective rules](#2b-special-writs-and-protective-rules)
  - [2C. Criminal process, warrants and plea bargaining](#2c-criminal-process-warrants-and-plea-bargaining)
  - [2D. First-level courts: summary procedure and small claims](#2d-first-level-courts-summary-procedure-and-small-claims)
  - [2E. Lawyers, judges and court personnel](#2e-lawyers-judges-and-court-personnel)
  - [2F. Courts, technology and notarial practice](#2f-courts-technology-and-notarial-practice)
  - [2G. Strategy, style and other items](#2g-strategy-style-and-other-items)

## Key periods (quick table)

| Step | Period | Source |
|---|---|---|
| Answer to complaint | **30 calendar days** from service of summons | Rule 11, Sec. 1 (2019 amendments) |
| Motion for reconsideration / new trial | Within the period to appeal (15 days); no second MR of a judgment | Rule 37; Rule 52 |
| Ordinary appeal (RTC → CA) | **15 days** from notice (30 days if a record on appeal is required); **fresh 15-day period** from receipt of the order denying MR (*Neypes v. CA*, G.R. No. 141524, Sept. 14, 2005) | Rule 41 |
| Petition for review (RTC in appellate capacity → CA) | 15 days (extension 15 days; a further 15 only for the most compelling reason) | Rule 42 |
| Appeal from quasi-judicial agencies → CA | 15 days | Rule 43 |
| Petition for review on certiorari → SC | **15 days** (extension up to 30 days) | Rule 45 |
| Certiorari / prohibition / mandamus | **60 days** from notice of judgment or of denial of MR | Rule 65, Sec. 4 (A.M. No. 07-7-12-SC) |
| COMELEC / COA decisions → SC | 30 days (MR interrupts; at least 5 days remain) | Rule 64 |
| Petition for relief from judgment | 60 days from knowledge **and** 6 months from entry | Rule 38 |
| Annulment of judgment | Extrinsic fraud: 4 years from discovery; lack of jurisdiction: before laches/estoppel | Rule 47 |
| Execution | By motion within 5 years from entry; by action (revival) within 10 years | Rule 39, Sec. 6 |
| Criminal appeal | 15 days from promulgation (fresh-period rule applies) | Rule 122, Sec. 6 |
| Counter-affidavit in preliminary investigation | 10 days from receipt of subpoena under the Rules of Court (check the current DOJ-NPS rules for prosecutors) | Rule 112, Sec. 3 |
| Delivery of detained person to judicial authority (warrantless arrest) | 12 / 18 / 36 hours (light / correctional / afflictive or capital penalties) | RPC Art. 125 |
| Labor Arbiter → NLRC appeal | 10 calendar days (bond required for monetary awards) | Labor Code Art. 229 [223] |
| Tax assessment protest / CTA appeal | 30 days / 30 days from decision or from lapse of 180 days | NIRC Sec. 228; RA 1125 Sec. 11 |
| Small claims | Decided on the hearing day; **final and unappealable** (remedy: Rule 65 only) | Rules on Expedited Procedures in the First Level Courts |

## Recent SC rules and issuances indexed from the SC E-Library (2023–2026)

These come straight from the E-Library's Rules of Court shelf (`python3 scripts/search.py <words> --type scrules --urls`; read the rule itself before relying on it). Dates are as listed by the E-Library: usually promulgation, not effectivity.

| A.M. No. | Date listed | Subject |
|---|---|---|
| 24-07-24-SC | Aug. 26, 2026 | Institutionalizing support for developmental and social change lawyering |
| 25-11-29-SC | Apr. 15, 2026 | **Rule on the Civil Forfeiture of POGO-Related Assets** (RA 12312, Sec. 15) |
| 25-11-28-SC | Feb. 18, 2026 | **Governance framework on human-centered augmented intelligence (AI) in the judiciary** |
| 21-12-04-SC | Dec. 15, 2025 | IRR of the Filipino Sign Language Act in the courts |
| 25-04-04-SC | Nov. 11, 2025 | **2025 Code of Judicial Conduct and Accountability** |
| 24-11-02-SC | Nov. 4, 2025 | Amended guidelines on videoconferencing |
| 25-06-11-SC | Oct. 28, 2025 | **2025 Code of Conduct and Accountability for Court Officials and Personnel** |
| 25-09-16-SC | Sept. 30, 2025 | 2025 Transitory Rules on Electronic Filing and Service in the Supreme Court |
| 24-10-05-SC | Aug. 12, 2025 | 2025 amendments to Rule 138 (attorneys and admission to the bar) |
| 25-05-16-SC | July 1, 2025 | Transition to electronic filing in the Supreme Court |
| 22-11-01-SC | Apr. 8, 2025 | Rules (and Manual) on the Unified Legal Aid Service (ULAS) |
| 22-03-29-SC | Apr. 8, 2025 | **Rules on Extradition Proceedings** |
| 25-02-17-SC | Mar. 4, 2025 | Letters of request for taking evidence abroad under the 1970 Hague Evidence Convention |
| 25-01-13-SC | Feb. 4, 2025 | Nullity and annulment of marriage brought under Rule 13-A |
| 24-10-14-SC | Feb. 4, 2025 | **Rules on Electronic Notarization**: effective March 2025; repealed the 2020 remote-notarization rules (A.M. No. 20-07-04-SC); live nationwide Oct. 19, 2026 |
| 23-10-18-SC | Feb. 4, 2025 | Further amendments to Adm. Circ. No. 83-2015 (promulgation, publication and posting of decisions) |
| 24-02-06-SC | Nov. 5, 2024 | **Rule on Family Mediation** |
| 22-02-19-SC | Dec. 5, 2023 | **Rules on the Anti-Terrorism Act of 2020 and Related Laws** |
| 25-03-14-SC | Oct. 7, 2026 | Recognition of foreign divorce (see table above; not on the E-Library shelf as of Dec. 1, 2026) |

The shelf also holds the historical rules: the 1900 Code of Criminal Procedure (General Order No. 58), the 1918 and 1964 Rules of Court, the 1985 and 1988 Rules on Criminal Procedure, the 1989 Rules on Evidence, the 1997 Rules of Civil Procedure and the 2000 Revised Rules of Criminal Procedure.

Computation: exclude the first day, include the last. If the last day is a Saturday, Sunday or legal holiday, file the next working day (Rule 22). Periods for filing pleadings are calendar days.

## Current rules and SC procedural issuances (detail)

> Base text: the **1997 Rules of Civil Procedure as amended in 2019**, the **2000 Revised Rules of Criminal Procedure** (A.M. No. 00-5-03-SC, approved Oct 3, 2000; effective Dec 1, 2000 (resolution text, lawphil am_00-5-03_2000)), and the **Revised Rules on Evidence as amended in 2019**. No approved overhaul of the criminal procedure rules was found as of Dec 2026. Regional consultations began in Aug 2024 and a writeshop was reported in 2025 (Tribune, Aug 10, 2024; Malaya on the writeshop ending Apr 9 in Baguio).

### 2A. Core rules

| Rule / issuance | A.M. No. | Approved | Effective | What it does | Source |
|---|---|---|---|---|---|
| 2019 Amendments to the 1997 Rules of Civil Procedure | 19-10-20-SC | Oct 15, 2019 | **May 1, 2020** | Overhauls Rules 1–71 (calendar days, stricter pleadings with evidence attached, electronic service, mandatory pre-trial, modes of discovery). | lawphil.net/courts/rules/am_19-10-20-sc_2019.html |
| 2019 Amendments to the Revised Rules on Evidence | 19-08-15-SC | Oct 8, 2019 | **May 1, 2020** | Revises Rules 128–134 (e.g., original document rule, expanded hearsay exceptions, disputable presumptions). | lawphil.net/courts/rules/am_19-08-15-sc_2019.html |
| Revised Guidelines for Continuous Trial of Criminal Cases | 15-06-10-SC | Apr 25, 2017 | **Sep 1, 2017** | Strict timelines, prohibited motions, limits on postponement. | pnl-law.com advisory |
| Judicial Affidavit Rule | 12-8-8-SC | Sep 4, 2012 | **Jan 1, 2013** | Judicial affidavits replace direct testimony; applies to pending cases. | lawphil.net/courts/supreme/am/am_12-8-8-sc_2012.html |
| Rules on Electronic Evidence | 01-7-01-SC | Jul 17, 2001 | **Aug 1, 2001** | Admissibility and authentication of electronic documents and data messages; e-signatures. | lawphil (A.M. page and index) |
| Rule on DNA Evidence | 06-11-5-SC | Oct 2, 2007 | **Oct 15, 2007** | DNA testing orders, admissibility, post-conviction DNA testing. | chanrobles (A.M. text) |
| Special Rules of Court on ADR | 07-11-08-SC | Sep 1, 2009 | **Oct 30, 2009** | Court proceedings on arbitration: referral, interim measures, vacation and enforcement of awards. | lawphil A.M. page |

### 2B. Special writs and protective rules

| Rule | A.M. No. | Approved | Effective | Summary | Source |
|---|---|---|---|---|---|
| Rule on the Writ of Amparo | 07-9-12-SC | Sep 25, 2007 | **Oct 24, 2007** | Remedy for actual or threatened extralegal killings and enforced disappearances (now also red-tagging threats; see *Deduro* 2023). | chanrobles (A.M. text) |
| Rule on the Writ of Habeas Data | 08-1-16-SC | Jan 22, 2008 | **Feb 2, 2008** | Remedy against unlawful collection or keeping of personal data that affects life, liberty or security. | lawphil (A.M. text) |
| Rules of Procedure for Environmental Cases | 09-6-8-SC | Apr 13, 2010 | **Apr 29, 2010** (15 days after publication) | Writ of kalikasan, writ of continuing mandamus, TEPO, anti-SLAPP, precautionary principle. | lawphil A.M. page and index |
| Rule on Violence Against Women and Their Children | 04-10-11-SC | Oct 19, 2004 | **Nov 15, 2004** (Sec. 45) | Procedure for protection orders under RA 9262. | lawphil A.M. index and text |
| Rule on Declaration of Absolute Nullity / Annulment of Marriages | 02-11-10-SC | Mar 4, 2003 | **Mar 15, 2003** | Art. 36 and annulment procedure; only the husband or wife may file (see *Quirit-Figarido* 2024). | lawphil A.M. page |
| Revised Rule on Children in Conflict with the Law | 02-1-18-SC | Nov 24, 2009 (2019 revision approved Jan 22, 2019) | Dec 1, 2009; 2019 revision effective **Jul 7, 2019** | Court procedure under RA 9344 as amended by RA 10630. | lawphil A.M. page; pnl-law, platonmartinez advisories |

### 2C. Criminal process, warrants and plea bargaining

| Rule / issuance | A.M. / G.R. | Date | Effective | Summary | Source |
|---|---|---|---|---|---|
| Rule on Cybercrime Warrants | A.M. 17-11-03-SC | Jul 3, 2018 | **Aug 15, 2018** | Four warrants under RA 10175: disclosure (WDCD), interception (WICD), search–seizure–examination (WSSECD), examination (WECD). | Justitia mirror of the A.M.; pnl-law |
| Rules on the Use of Body-Worn Cameras in the Execution of Warrants | A.M. 21-06-08-SC | Jun 29, 2021 (released Jul 9) | **Jul 31, 2021** (on publication) | At least one body-worn camera plus an alternative recorder when serving arrest and search warrants; non-compliance affects admissibility and may mean contempt. Repealed the Manila/QC executive judges' authority to issue warrants enforceable nationwide (A.M. 03-8-02-SC Ch. V §12). | Philstar (Aug 2, 2021); accralaw |
| Search warrants | Rule 126 (2000 Rules of Criminal Procedure) | — | — | General rule. The nationwide-warrant exception for Manila/QC executive judges was repealed in 2021 (above). No 2024–2026 amendment found. | accralaw; lawphil |
| Plea Bargaining Framework in Drugs Cases | A.M. 18-03-16-SC | Apr 10, 2018 | — | Table of allowable lesser pleas under RA 9165 (after *Estipona*, 2017). | SC e-Library (via *Montierro*) |
| *People v. Montierro*, guidelines (with A.M. 21-07-16-SC) | G.R. 254564 & 254974 | Jul 26, 2022 (EB) | — | Courts may approve a plea despite a prosecution objection based solely on DOJ circulars; framework controls. | lawphil index; SC e-Library |
| *Aquino v. People*, updated plea-bargaining guidelines | G.R. 259094 | Jan 28, 2025 (EB) | — | Grounds the prosecution does not raise are waived; the trial court must rule on every ground raised; new Guidelines 11–14. | lawphil juri2025/jan2025/gr_259094_2025.html |
| Recognition of the DOJ's 2024 NPS Rules on Preliminary Investigation and Inquest | A.M. 24-02-09-SC | May 28, 2024 (EB Res.) | Upon DOJ promulgation | SC recognized DOJ authority to issue the 2024 DOJ-NPS Rules. Inconsistent provisions of **Rule 112** are deemed **repealed** once those rules are promulgated, without prejudice to a new SC rule. (The DOJ rules' filing standard is not stated in this resolution. DOJ DC 015, s. 2024, Rule II Sec. 5 requires "prima facie evidence with reasonable certainty of conviction," and DC 015 was upheld in *Meking v. Remulla*, G.R. No. 280455, Nov 11, 2025.) | lawphil juri2024/may2024/am_24-02-09-sc_2024.html |
| ATA proscription proceedings rules (*Calleja*, 2021, called for rules) | A.M. 22-02-19-SC, Rules on the ATA of 2020 and Related Laws (Rule 3: CA proscription) | Dec 5, 2023 | **Jan 15, 2024** | Also covers warrantless detention, surveillance and freeze orders, and designation. | SC E-Library text |
| Rules on Extradition Proceedings | A.M. 22-03-29-SC | Apr 8, 2025 | **Nov 10, 2025** (published Oct 25) | Summary extradition proceedings; decide within 30 days; CA appeal resolved within 90 days. | Philstar (Oct 27, 2025); Chambers |

### 2D. First-level courts: summary procedure and small claims

| Rule | A.M. No. | Approved | Effective | Summary | Source |
|---|---|---|---|---|---|
| **Rules on Expedited Procedures in the First Level Courts** | 08-8-7-SC (2022) | Mar 1, 2022 | **Apr 11, 2022** | Merges Summary Procedure and Small Claims. **Small claims:** up to ₱1,000,000 excluding interest and costs. **Summary civil:** other claims up to ₱2,000,000; forcible entry and unlawful detainer regardless of amount (attorney's fees capped at ₱100k). **Summary criminal:** penalty up to 1 year or fine up to ₱50,000 (₱150,000 for damage to property under RPC Art. 365). | legaldex (A.M. text) |
| Earlier Small Claims rules (superseded) | 08-8-7-SC | Oct 1, 2008; amended Nov 3, 2009, Feb 15, 2010; revised Feb 1, 2016 | — | Historical. | lawphil A.M. index |
| 1991 Revised Rule on Summary Procedure (superseded by the 2022 Expedited Rules) | — (En Banc Resolution) | Oct 15, 1991 | **Nov 15, 1991** (Sec. 23) | Historical. | chanrobles (resolution text) |

### 2E. Lawyers, judges and court personnel

| Rule / issuance | A.M. No. | Approved | Effective | Summary | Source |
|---|---|---|---|---|---|
| **Code of Professional Responsibility and Accountability (CPRA)** | 22-09-01-SC | Apr 11, 2023 | **May 29, 2023** | Replaced the 1988 CPR; six canons, with sanctions built in. | chanrobles (text); Tribune (Sep 10, 2023) |
| Further Amendments to **Rule 140** (discipline of members and personnel of the Judiciary) | 21-08-09-SC | Feb 22, 2022 | **Apr 18, 2022** (published Apr 3) | Single disciplinary framework for all Judiciary members and personnel. | legaldex (resolution text) |
| Judicial Integrity Board and Corruption Prevention and Investigation Office | 18-01-05-SC | Oct 2, 2018 (amended Jul 7, 2020) | 20 days after publication | Created the JIB and CPIO. | legaldex; lawphil index |
| JIB reorganized into a **Judicial Integrity Office** | 23-12-05-SC | Mar 4, 2025 | 15 days after publication in two newspapers (resolution text) **[exact date unverified]** (publication date not found) | Single Judicial Integrity Officer replaces the five-member board. | lawphil juri2025/mar2025/am_23-12-05_2025.html |
| 2025 Code of Judicial Conduct and Accountability | 25-04-04-SC | Nov 11, 2025 (SC E-Library text) | **Dec 21, 2025** | New ethics code for justices and judges. | lawphil 2026 A.M. citing it |
| 2025 Code of Conduct and Accountability for Court Officials and Personnel | 25-06-11-SC | Oct 28, 2025 | **Dec 21, 2025** | Replaces the 2004 Code of Conduct for Court Personnel. | Philstar (Oct 31, 2025); lawyerly |
| Rules on Unified Legal Aid Service (ULAS) | 22-11-01-SC | **Aug 20, 2024** (ULAS Manual Sec. 2, SC E-Library) | Feb 3, 2025 per Philstar/GMA (one firm says Jan 1, 2025) | 60 hours of legal aid every 3 years for lawyers; ULAS Manual approved Apr 8, 2025. | Philstar (Nov 23, 2024); GMA |
| 2026 Rules on MCLE | **[A.M. no. unverified]** (official text not found) | Apr 22, 2026 | **[unverified]** (not in Tribune; official text not found) | Still 36 units per 3-year cycle; general or focused tracks; up to 15 units credited from ULAS. | Tribune (Sep 23, 2026) |
| Rules on Support for Developmental and Social Change Lawyering | 24-07-24-SC | Aug 26, 2026 | On complete publication (Sec. 48) **[date unverified]** (publication date not found) | Accreditation and grants for public-interest law groups. | Tribune (Oct 23, 2026) |
| 2025 Amendments to Rule 138 (bar admission: electronic, regionalized bar) | 24-10-05-SC | Aug 12, 2025 | **Nov 3, 2025** (resolution, SC E-Library) | Makes the electronic, regionalized bar exam the norm. | lawphil rules index; SC E-Library |
| 2026 Amendments to Rule 138-A (law student practice) | 19-03-24-SC | Jan 28, 2026 | **[unverified]** (notice excerpt omits effectivity clause) | Removes fees, sets certification deadlines, aligns the rule with the CPRA. | lawphil rules index and text |

### 2F. Courts, technology and notarial practice

| Rule / issuance | A.M. No. | Approved | Effective | Summary | Source |
|---|---|---|---|---|---|
| Guidelines on the Conduct of Videoconferencing | 20-12-01-SC | Dec 9, 2020 | **Jan 16, 2021** | Remote hearings made a permanent option in all courts. | legaldex; platonmartinez |
| Amendments to the Videoconferencing Guidelines | 24-11-02-SC (SC E-Library) | Nov 4, 2025 (announced Feb 3, 2026) | **Feb 16, 2026** (Sec. 48) | Access points for litigants without internet, more overseas venues, judges may preside remotely, disruption treated as contempt. | GMA; Tribune (Feb 22, 2026) |
| Interim Guidelines for Online Filing | SC Memorandum | Aug 4, 2020 | — | Online filing of initiatory pleadings during the pandemic. | lawphil rules index |
| Guidelines on the Transition to Electronic Filing in the SC | 25-05-16-SC | Jul 1, 2025 | Jul 1, 2025 (Sec. 8); mandatory e-filing from **Oct 1, 2025** | Listed SC pleadings must be e-filed (Philippine Judiciary Platform). | Chambers Litigation 2026 guide; SC E-Library text |
| Efficient Use of Paper Rule | 11-9-4-SC | Nov 13, 2012 | **Jan 1, 2013** | Paper format and size rules. | ERC Res. No. 02, s. 2013 and CIAC Res. No. 02-2013 (NAR) |
| 2004 Rules on Notarial Practice | 02-8-13-SC | Jul 6, 2004 | **Aug 1, 2004** | Core notarial rules. | legaldex |
| 2020 Interim Rules on Remote Notarization of Paper Documents | 20-07-04-SC | Jul 14, 2020 | 15 days after publication **[exact date unverified]** | Notarizing paper documents via videoconference. | lawphil rules index |
| **Rules on Electronic Notarization** | 24-10-14-SC | Feb 4, 2025 | **Mar 24, 2025** (published Mar 9) | Electronic notaries, remote e-notarization, central notarial database. | Tribune (Mar 10, 2025); cruzmarcelo |
| **Amendments on recognition of foreign divorce** (new Rule 39 §48-A; presumptions under Rule 131 §3; rebuttal by certified foreign law under Rule 132 §24) | 25-03-14-SC | **Oct 7, 2026** | 15 days after posting on the SC website (Oct 30, 2026 per Conventus) | Filipino spouses need prove only the **fact of divorce**, not the foreign law. Divorce is presumed to give the alien spouse capacity to remarry unless the decree shows a limited divorce. Sworn translations are presumed accurate. A petition for judicial recognition and the Art. 26(2) requirements remain. | Tribune (Oct 8, 2026), read directly; Conventus Law |
| Judiciary AI Governance Framework ("human-centered augmented intelligence") | 25-11-28-SC | Feb 18, 2026 | Phased rollout | AI may not be the sole basis of a decision; AI use must be disclosed; no AI tool without En Banc approval. | Daily Guardian (single news source) |
| 2020 Revised Rules of Procedure for IP Rights Cases | 10-3-10-SC | Oct 19, 2020 | **Nov 16, 2020** | IP litigation procedure. | lawphil rules index; SC PIO via PIA (Oct 17, 2020) |
| Guidelines on community service in lieu of imprisonment (RA 11362) | 20-06-14-SC | Oct 19, 2020 | — | Community service penalty procedure. | lawphil rules index |
| Rules on Liquidation of Closed Banks | 19-12-02-SC | Feb 18, 2020 | — | Bank liquidation proceedings. | lawphil rules index |
| Interim Guidelines for Sandiganbayan Remote Hearings | 20-06-05-SB | Jul 14, 2020 | — | Remote hearings in the Sandiganbayan. | lawphil rules index |

### 2G. Strategy, style and other items

| Item | Status |
|---|---|
| **Strategic Plan for Judicial Innovations 2022–2027 (SPJI)** | Exists (2022–2027); launched Oct 14, 2022 (Manila Bulletin, Oct 14, 2022; Philstar, Oct 16, 2022). |
| **SC Stylebook** | Snippets say A.M. No. 22-11-17-SC, launched Jan 31, 2024, "First Edition, 2023". **[unverified — SC site unreachable]**. No separate 2025/2026 citation rule found. |
| Financial Rehabilitation Rules (12-12-11-SC); AMLA asset preservation rules (05-11-04-SC) | FR Rules: A.M. 12-12-11-SC, Aug 27, 2013, effective 15 days after publication (resolution text via legaldex). AMLA civil forfeiture/asset preservation rule: A.M. 05-11-04-SC, Nov 15, 2005, effective Dec 15, 2005 (*Republic v. Glasgow*, G.R. 170281, 2008; *Yambao v. Republic*, G.R. 171054, Jan 26, 2021). |
| Rule on Family Mediation (24-02-06-SC); rules on refugee/stateless naturalization; international child abduction rule | Family Mediation: Nov 5, 2024, effective 15 calendar days after publication; repeals A.M. 10-4-16-SC (SC E-Library). Facilitated Naturalization of Refugees and Stateless Persons: A.M. 21-07-22-SC, Feb 15, 2022 (SC news release, Feb 2022). International Child Abduction Cases: A.M. 22-09-15-SC, Oct 18, 2022, effective 15 days after publication (Sec. 43, legaldex text; OCA Circ. No. 88-2023). |
| Possible 2025–2026 items seen only in headlines | Firearms: *Baclig II v. People*, G.R. 252644, Apr 8, 2026 (EB), adopted guidelines on seized firearms under RA 10591; reported Jun 2026 (SC E-Library). The "Oct 2025 plea-bargaining update" is a late report of *Aquino v. People* (Jan 28, 2025, above), first reported Jun 2025 (ABS-CBN, Jun 3, 2025). |
