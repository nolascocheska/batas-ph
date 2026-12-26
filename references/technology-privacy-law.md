# Technology, Privacy and Digital Law (Philippines)

**Scope.** This file covers:
- **Data privacy:** the Data Privacy Act (RA 10173), its IRR, NPC issuances, and government data rules (EO 119, s. 2026; PhilSys; E-Governance Act).
- **Cybercrime:** RA 10175, *Disini*, cyberlibel (including the 2026 *Causing* ruling on prescription), and cybercrime warrants.
- **Electronic transactions and evidence:** RA 8792, the Rules on Electronic Evidence, e-signatures and notarization.
- **Online commerce:** the Internet Transactions Act (RA 11967).
- **Scams and identity:** SIM registration (RA 11934) and AFASA (RA 12010).
- **Online harms:** RA 9995, OSAEC (RA 11930), Safe Spaces Act, wiretapping.
- **Digital VAT** (RA 12023).
- **Connectivity:** the Public Service Act as amended, Konektadong Pinoy (RA 12234), free Wi-Fi, DICT, cybersecurity.
- **Innovation and AI:** innovation and startup laws, and AI governance (EO 131, s. 2026).
- **Gaming:** the POGO ban (EO 74, s. 2024 and RA 12312).

Status is **as of December 1, 2026**. Statutes and decisions were checked against lawphil through `scripts/fetch.py`. NPC and BSP circulars are not on lawphil. Where an issuance could not be confirmed against its official text, it is marked `[verify]`. Corporate, banking and IP matters are in `references/corporate-commercial-law.md`. VAT detail is in `references/tax-law.md`. Habeas data procedure is in `references/rules-of-court.md`.

## Contents
1. Data Privacy Act (RA 10173)
2. Government data, PhilSys, e-governance
3. Cybercrime Prevention Act (RA 10175) and *Disini*
4. Cyberlibel
5. Cybercrime investigation and warrants
6. E-commerce, electronic evidence, e-signatures, notarization
7. Internet Transactions Act (RA 11967)
8. Scams and identity: SIM Registration, AFASA
9. Online sexual harms and surveillance
10. Digital services VAT (RA 12023)
11. Telecoms and connectivity
12. Innovation and startups
13. AI governance, deepfakes, disinformation
14. Offshore and online gaming
15. Key numbers
16. Common questions
17. Reforms, pending bills and legal gaps
18. Verify with

---

## 1. Data Privacy Act (RA 10173, Aug. 15, 2012)
The IRR took effect in 2016. The National Privacy Commission (NPC) is attached to the DICT (Sec. 9). Doubts are resolved in favor of the data subject (Sec. 38).

### 1.1 Scope and key definitions
- **Coverage (Sec. 4).** All processing of personal information, by any natural or juridical person.
- **Extraterritorial reach (Sec. 6).** The Act reaches acts outside the Philippines if they relate to Filipino citizens or residents, or if the entity has a link to the Philippines, such as a contract made there, a business there, or data held there.
- **Exclusions (Sec. 4).** These are limited to the specific information involved:
  - (a)–(c) information about government officials' positions, government contractors' services, and discretionary government benefits.
  - (d) processing for **journalistic, artistic, literary or research** purposes.
  - (e) information needed for public-authority functions.
  - (f) bank and financial-institution data needed to comply with RA 9510 (credit information) and the AMLA, and other bank-secrecy laws.
  - (g) data of foreign residents collected under foreign law and processed in the Philippines (the outsourcing carve-out).
- **Journalists and sources.** Section 5 preserves press freedom and the journalists' privilege (RA 53).

| Term | Meaning | Sec. |
|---|---|---|
| Personal information | Any information from which an individual's identity is apparent or reasonably and directly ascertainable, alone or combined with other information | 3(g) |
| **Sensitive personal information (SPI)** | Race, ethnic origin, marital status, age, color, and religious, philosophical or political affiliations. Health, education, genetic or sexual life. Offenses and proceedings. **Government-issued identifiers** (SSS numbers, health records, licenses, tax returns). Information an EO or law classifies. | 3(l) |
| Privileged information | Privileged communication under the Rules of Court and laws | 3(k) |
| PIC / PIP | The controller decides on processing. The processor processes on the PIC's behalf. Individuals acting for personal, family or household purposes are excluded. | 3(h)–(i) |
| Processing | Any operation on data: collection, storage, use, consolidation, blocking, erasure and so on | 3(j) |

### 1.2 Lawful bases
| Personal information: **Sec. 12** (any one suffices) | SPI and privileged information: **Sec. 13** (processing prohibited unless one applies) |
|---|---|
| (a) Consent | (a) **Specific, prior consent**; for privileged information, the consent of all parties |
| (b) Contract with the data subject, or pre-contract steps at their request | (b) Required by laws or regulations that themselves protect the data, where consent is not required |
| (c) Legal obligation of the PIC | (c) Protection of life and health where the data subject cannot consent |
| (d) Vital interests, including life and health | (d) Non-commercial objectives of public organizations, limited to members, with consent and no transfer to third parties |
| (e) National emergency, public order and safety, or the functions of a public authority | (e) Medical treatment by a practitioner or institution with adequate protection |
| (f) **Legitimate interests** of the PIC or a third party, unless overridden by the data subject's fundamental rights | (f) Protection of lawful rights in court proceedings; establishment, exercise or defense of legal claims; or provision to a government or public authority |

- **Legitimate interest is not available for SPI.** For sensitive data, consent or a specific Sec. 13 ground is needed.
- **Consent** must be freely given, specific, informed, and evidenced by written, electronic or recorded means (Sec. 3(b)). NPC guidelines on consent (NPC Circular 2023-04, Nov. 7, 2023; chambers.com/articles/navigating-the-privacy-landscape-a-closer-look-at-consent-guidelines-in-the-philippines-6) call for granular, unbundled consent and bar pre-ticked boxes.
- **General principles (Sec. 11).** Transparency, legitimate purpose and proportionality. Data must be collected for declared, specified purposes, be accurate, be adequate and not excessive, and be kept only as long as necessary. Further processing must be compatible with the original purpose.

### 1.3 Data subject rights (Secs. 16–19)
- **The rights:**
  1. To be informed.
  2. To be told the details of the processing before entry or at the next practical opportunity: description, purposes, scope, recipients, identity of the PIC, retention, and the right to complain to the NPC.
  3. To reasonable access: contents, sources, recipients, manner, reasons, **automated decision-making**, last access date, and PIC identity.
  4. To dispute and correct.
  5. To suspend, withdraw, block, remove or destroy (erasure).
  6. To damages.
  7. To **data portability** in a structured electronic format (Sec. 18).
  8. To object. This right was added by the IRR.
- **Heirs and assigns** may invoke the rights (Sec. 17).
- **Not applicable (Sec. 19)** to data used only for scientific or statistical research with no decisions taken on the subject, or to **investigations of criminal, administrative or tax liability**.

### 1.4 Security and breach notification
- **Security measures.** PICs must implement organizational, physical and technical safeguards proportionate to the data, the risk, their size and the cost (Sec. 20(a)–(c)).
- **Processors and staff.** Processors must apply the same measures (Sec. 20(d)). Staff confidentiality survives separation (Sec. 20(e)).
- **When to notify (Sec. 20(f)).** **Promptly notify the NPC and the affected data subjects** when SPI or information enabling identity fraud is reasonably believed acquired by an unauthorized person and a **real risk of serious harm** is likely.
- **Deadline.** **Within 72 hours** of knowledge or reasonable belief of the breach (IRR Sec. 38; **NPC Circular 16-03**, Personal Data Breach Management, Dec. 15, 2016). Circular 16-03 also requires breach response teams, documentation and annual incident reports.
- **Delay or exemption.** Notice may be delayed only as long as needed to determine scope, prevent further disclosure or restore integrity. The NPC may exempt or postpone notification, for example where it would hinder a criminal investigation.
- **Concealment** of a breach involving SPI is a crime (Sec. 30).
- **Security standards.** NPC Circular 2023-06 on the security of personal data in government and the private sector replaced the 2016 government-only circular (Cir. 16-01 repealed; effective Mar. 30, 2024; NPC FAQ, privacy.gov.ph/wp-content/uploads/2024/12/v12-19-2024_FAQ-NPC-Circular-2023-06_NNJ_JDN.pdf).

### 1.5 Accountability, outsourcing, data sharing, cross-border transfers
- **Accountability (Sec. 21).** The PIC stays responsible for data it transfers, **including abroad**. It must use contractual or other means to ensure a comparable level of protection, and must designate accountable individuals (a **DPO**, under IRR Sec. 26 and NPC Advisory 2017-01).
- **Subcontracting (Sec. 14).** Outsourcing is allowed, but the PIC must ensure safeguards. The IRR requires a written outsourcing agreement.
- **Data sharing.** NPC Circular 2020-03 sets the content and recommended use of **data sharing agreements**. Government sharing needs a legal basis. NPC Advisory 2025-01 (June 26, 2025) clarified that any sharing needs a Sec. 12 or 13 basis, and that DSAs are encouraged but not mandatory and need no NPC approval (connectontech.bakermckenzie.com/philippines-data-sharing-agreement-not-mandatory-per-the-npc).
- **Cross-border transfers.**
  - The Philippines has **no adequacy or whitelist regime**. Transfers rest on Sec. 21 accountability plus contractual safeguards. The Philippines participates in the Global CBPR framework. NPC Advisory 2024-01 (May 30, 2024) recognizes the voluntary use of model contractual clauses, such as the ASEAN MCCs and EU SCCs (privacy.gov.ph/wp-content/uploads/2024/06/Published-NPC-Advisory-No.-2024-01-Contractual-Clauses-for-Cross-Border-Transfers_30May24.pdf).
  - **Government data** has a separate regime under EO 119, s. 2026 (see §2).
- **Government agencies (Secs. 22–24).** Agency heads are responsible for SPI security. Off-site and online access to SPI is restricted. Government contractors are bound by the same duties.

### 1.6 The NPC: registration, enforcement, key issuances
- **Powers (Sec. 7).**
  - Rulemaking, receiving complaints, mediation, and **compliance and cease-and-desist orders**.
  - Banning processing that harms national security or public interest.
  - Recommending prosecution to the DOJ.
  - Imposing administrative fines under NPC rules.
- **Procedure.** NPC Circular 2021-01 (Rules of Procedure, as amended by NPC Circular 2024-01, Jan. 26, 2024; privacy.gov.ph/?p=45265). Complaints generally require prior notice to the PIC first.
- **Registration.**
  - Under IRR Sec. 47, a PIC or PIP with **250 or more employees**, or one processing **SPI of at least 1,000 individuals**, or whose processing is likely to pose a risk to data subjects or is not occasional, must register its data processing systems.
  - NPC Circular 2022-04 governs registration, DPO designation, notice of automated decision-making, and the Seal of Registration. It took effect Jan. 11, 2023, keeps the 250-employee and 1,000-SPI-subject triggers (Sec. 5), and makes registration valid for 1 year, renewable within 30 days before expiry (legal500.com/intelligence/philippines/privacy/all-things-registration-national-privacy-commission-issues-new-rules-on-registration-of-data-processing-systems) [verify: sector-specific list; NPC site blocks access].
- **Administrative fines.** NPC Circular 2022-01 sets fines as a percentage of annual gross income for grave and major infractions, plus fixed amounts for others: grave 0.5%–3%, major 0.25%–2%, other infractions ₱50k–₱200k, capped at ₱5M per act or omission; effective Aug. 27, 2022 (globalcompliancenews.com/2022/08/23/philippines-administrative-fines-for-data-privacy-infractions-to-be-imposed-starting-27-august-2022-160822/).
- **Key issuances** (confirm on privacy.gov.ph, which blocks automated fetching):

| Issuance | Subject | Status note |
|---|---|---|
| NPC Circular 16-03 | Personal data breach management (72 hours) | Core |
| NPC Advisory 2017-01 / 2017-03 | DPO designation / Privacy Impact Assessments | Core |
| NPC Circular 2020-01 | **Loan-related transactions**: online lenders may not harvest phone contacts or photos, or use them for collection | Core (online lending) |
| NPC Circular 2020-03 | Data sharing agreements | Core |
| NPC Circular 2021-01 | Rules of procedure | Amended by NPC Cir. 2024-01, effective Feb. 10, 2024 (privacy.gov.ph/?p=45265) |
| NPC Circular 2022-01 | Administrative fines | Core; effective Aug. 27, 2022 (globalcompliancenews.com, Aug. 23, 2022) |
| NPC Circular 2022-04 | Registration and DPO | Core; issued Dec. 5, 2022, effective Jan. 11, 2023 (legal500.com, SyCip summary) |
| NPC Circular 2023-04 | Consent | Core; issued Nov. 7, 2023 (digitalpolicyalert.org/change/5865) |
| NPC Circular 2023-06 | Security of personal data (government and private) | Core; effective Mar. 30, 2024; repealed Cir. 16-01 (NPC FAQ on Cir. 2023-06) |
| NPC Circular 2024-02 | **CCTV** systems: notice and signage, purpose limits, retention, access requests | Dated Aug. 9, 2024 (privacy.gov.ph/wp-content/uploads/2024/08/NPC-Circular-No.-2024-02-CCTV-Systems.pdf) |
| NPC Advisory 2024-04 (Dec. 2024) | **AI systems** processing personal data: transparency, accountability, fairness, data minimization, human oversight, rights over automated decisions | Dated Dec. 19, 2024 (privacy.gov.ph/wp-content/uploads/2024/12/Advisory-2024.12.19-Guidelines-on-Artificial-Intelligence-w-SGD.pdf) |

### 1.7 Criminal penalties (Secs. 25–37)
| Offense | Personal information | SPI | Sec. |
|---|---|---|---|
| Unauthorized processing (no consent or legal authority) | 1–3 yrs; ₱500k–₱2M | 3–6 yrs; ₱500k–₱4M | 25 |
| Access due to negligence | 1–3 yrs; ₱500k–₱2M | 3–6 yrs; ₱500k–₱4M | 26 |
| Improper disposal | 6 mos–2 yrs; ₱100k–₱500k | 1–3 yrs; ₱100k–₱1M | 27 |
| Processing for unauthorized purposes | 1 yr 6 mos–5 yrs; ₱500k–₱1M | 2–7 yrs; ₱500k–₱2M | 28 |
| Unauthorized access / intentional breach | 1–3 yrs; ₱500k–₱2M | (same) | 29 |
| Concealment of a security breach involving SPI | — | 1 yr 6 mos–5 yrs; ₱500k–₱1M | 30 |
| Malicious disclosure (unwarranted or false information) | 1 yr 6 mos–5 yrs; ₱500k–₱1M | (same) | 31 |
| Unauthorized disclosure to third parties | 1–3 yrs; ₱500k–₱1M | 3–5 yrs; ₱500k–₱2M | 32 |
| Combination or series of acts | 3–6 yrs; ₱1M–₱5M | | 33 |

- **Corporations:** responsible officers who participated or allowed the offense through gross negligence are liable. Courts may suspend the entity's rights, aliens are deported, and public officers are disqualified (Sec. 34).
- **Large scale:** the **maximum penalty** applies if **100 or more persons** are affected (Sec. 35).
- **Public officers:** an added disqualification for double the term of the penalty (Sec. 36).
- **Restitution** follows the Civil Code (Sec. 37).

### 1.8 Cases and remedies
- **Writ of habeas data.** A.M. No. 08-1-16-SC (2008) protects informational privacy where life, liberty or security is threatened.
  - *Vivares v. St. Theresa's College*, G.R. No. 202666, Sept. 29, 2014: restricted Facebook posts can carry a reasonable expectation of privacy, but the writ was denied on the facts.
  - *Lee v. Ilagan*, G.R. No. 203254, Oct. 8, 2014: the writ needs a nexus to the right to life, liberty or security.
- **Constitutional privacy.** *Ople v. Torres*, G.R. No. 127685, July 23, 1998, struck down an EO-created national ID for lack of a law. The PhilSys now has its law (RA 11055). *KMU v. Director-General*, G.R. No. 167798, Apr. 19, 2006, upheld a unified ID for government agencies.
- **Workplace.** Monitoring of government computers under a clear no-privacy policy was upheld in *Pollo v. Constantino-David*, G.R. No. 181881, Oct. 18, 2011.
- **Private actors.** Messenger chats obtained by a private person were admissible: the Bill of Rights binds the State, not private persons (*Cadajas v. People*, G.R. No. 247348, Nov. 16, 2021).
- **Civil damages** are also available under Civil Code Arts. 26 and 32.

---

## 2. Government data, PhilSys, e-governance
- **EO 119 (July 13, 2026): data classification and data residency.**
  - **Coverage.** Government data held by national agencies, GOCCs and SUCs, including government data processed by private contractors, PPP partners, public services and critical infrastructure. It does not cover private commercial data. Copies of IDs kept by businesses are not government data (Sec. 2).
  - **Classes.** **Restricted** (Top Secret, Secret, Confidential, Restricted) and **Open** (Sec. 4), assigned on a risk basis. Over-classification is prohibited (Secs. 5–6).
  - **Residency (Sec. 7).**
    - **Top Secret** data must stay in Philippine territory, including embassies.
    - **Confidential** data stays in the Philippines unless the **Joint Oversight Committee for Data Classification (JOC-DC)**, co-chaired by DICT and NSC, gives prior approval.
    - **Restricted** and open data may go on secure cloud platforms regardless of location, subject to encryption and cybersecurity requirements.
    - The text does not expressly assign Secret data to a tier [verify: JOC-DC guidelines (due ~Nov. 2026) not found].
  - **Cross-border transfer** of government personal data requires DPA-comparable protection (Sec. 8).
  - **Timelines.** Full compliance within **3 years**, phased: inventory in year 1, Top Secret and Secret data in year 2 (Sec. 15).
- **PhilSys Act (RA 11055, Aug. 6, 2018).**
  - Creates the PhilSys Number (PSN) and the PhilID (Sec. 7).
  - The PhilID or PSN is sufficient proof of identity once authenticated, and **private entities must accept it** (Sec. 12). Refusing to accept it is fined **₱500,000** (Sec. 19).
  - Unlawful disclosure is barred (Sec. 17).
  - Misuse is punished with **3–6 years** and ₱1M–₱3M for listed acts (Sec. 19).
- **E-Governance Act (RA 12254, Sept. 5, 2025; IRR Mar. 24, 2026).**
  - The DICT leads the government's digital transition.
  - Mandatory **privacy impact assessments** under NPC guidelines (Sec. 10).
  - Minimum information-security standards and protection of critical information infrastructure (Secs. 11–12).
  - Each agency must have a **CIO** (Secs. 17–18).
  - It also covers government websites and e-bulletins, data security, master data management, and the ICT Academy.
- **Other EOs.** EO 58, s. 2024 adopted the National Cybersecurity Plan 2023–2028. EO 126, s. 2026 created the COMPASS budget-transparency portal.

---

## 3. Cybercrime Prevention Act (RA 10175, Sept. 12, 2012)
| Category | Offenses | Sec. |
|---|---|---|
| Against confidentiality, integrity and availability | Illegal access; illegal interception; data interference; system interference; misuse of devices; **cyber-squatting** | 4(a) |
| Computer-related | Forgery; fraud; **identity theft** | 4(b) |
| Content-related | **Cybersex** (for favor or consideration); child pornography (RA 9775, one degree higher); ~~unsolicited commercial communications~~ (void); **libel** | 4(c) |
| Aiding, abetting and attempt | Valid only for some offenses (see *Disini*) | 5 |
| Any RPC or special-law crime committed through ICT | **Penalty one degree higher** | 6 |

- **Penalties (Sec. 8).**
  - 4(a) and 4(b) offenses: *prisión mayor* or a fine of at least **₱200,000** (up to the amount of the damage), or both.
  - Misuse of devices: *prisión mayor* or a fine of up to ₱500,000.
  - Attacks on **critical infrastructure**: *reclusión temporal* or a fine of at least ₱500,000.
  - Cybersex: *prisión mayor* or ₱200k–₱1M.
- **Jurisdiction (Sec. 21).** The **RTC**, including over Filipinos regardless of where the crime was committed. Jurisdiction also lies if an element occurred in the Philippines, if a computer system partly in the Philippines was used, or if damage was caused to a person in the Philippines. Designated cybercrime courts hear these cases.
- **Coordination.** The CICC (Sec. 24), the DOJ Office of Cybercrime, and the PNP-ACG and NBI-CCD.

**What survived *Disini v. Secretary of Justice*, G.R. No. 203335, Feb. 11, 2014 (MR resolved Apr. 22, 2014):**
| Struck down (void) | Upheld |
|---|---|
| **Sec. 4(c)(3)**, unsolicited commercial communications | Secs. 4(a)(1), (3), (6); 4(b)(3); 4(c)(1); 4(c)(2) |
| **Sec. 12**, real-time collection of traffic data without a warrant | Sec. 6 (one degree higher); Sec. 8 penalties |
| **Sec. 19**, DOJ power to restrict or block access to computer data | Secs. 13–15 and 17 (preservation, warrant-based disclosure, search, destruction); Sec. 20; CICC (Secs. 24, 26(a)) |
| **Sec. 5** (aiding, abetting, attempt) **as applied to** child pornography, unsolicited commercial communications and **online libel** | **Sec. 4(c)(4), online libel, valid only as to the original author** and **void as to those who simply receive the post and react to it** |
| **Sec. 7**, as it allows prosecution for both online libel and RPC libel, or for both online child pornography and RA 9775 (double jeopardy) | Sec. 7 otherwise, left to actual cases |

Because Sec. 19 is void, there is **no general executive power to block websites**. Specific statutes now supply targeted takedown powers:
- the DTI under RA 11967 (online listings);
- the BIR and NTC under RA 12023 (blocking non-compliant digital service providers);
- RA 11930 (child sexual abuse material);
- RA 12312 (gaming).

---

## 4. Cyberlibel
- **Elements.** RPC Arts. 353 and 355 libel, committed **through a computer system** (Sec. 4(c)(4)). Cyberlibel is not a new crime; it is libel with ICT as a qualifying means (*Disini*).
- **Penalty.** One degree higher than written libel under Sec. 6. SC Admin. Circular 08-2008 states a preference for fines in libel cases.
- **Who is liable.** The **original author**. People who merely like, comment on or share the post are not liable under *Disini*. A share that adds a new defamatory imputation can be a separate publication, so assess case by case. Aiding and abetting does not apply to cyberlibel.
- **Prescription is ONE YEAR, counted from discovery.**
  - *Causing v. People*, G.R. No. 258524. The **Decision of Oct. 11, 2023** (Third Division) held that cyberlibel prescribes in **one year** under RPC Art. 90(4), reckoned **from discovery by the offended party, the authorities or their agents** (Art. 91), not from posting.
  - The **En Banc Resolution of Apr. 8, 2026** denied the MRs of both the accused and the OSG. It reaffirmed the one-year period, rejected the OSG's **15-year** theory (Art. 90(2), afflictive penalty), and held that *Tolentino v. People* (unsigned 1st Division resolution, Aug. 6, 2018) is **not doctrinal**. Because there is no constructive-notice rule for online posts, discovery is a question of fact.
  - Prescription defenses usually need evidence at trial rather than a motion to quash. Leonen J.'s concurring opinion urged decriminalizing libel against public figures.
- **Venue.** Use RPC Art. 360 rules. Internet accessibility alone does not create venue. File where the offended party actually resided when the offense was committed, or, for a public officer, where they held office, or where the material was first published (*Bonifacio v. RTC of Makati*, G.R. No. 184800, May 5, 2010).
- **Double jeopardy.** A person cannot be charged with both online libel and RPC libel for the same post (*Disini*).

---

## 5. Cybercrime investigation and warrants
- **Preservation (Sec. 13, upheld).** Traffic data and subscriber information must be kept at least **6 months** from the transaction. Content data must be kept 6 months from receipt of a preservation order, with one 6-month extension. Data used as evidence is kept until the case ends.
- **Disclosure (Sec. 14).** Requires a court warrant. The service provider must comply within **72 hours**.
- **Search and seizure (Sec. 15).**
- **Custody (Sec. 16).** Data is deposited with the court within **48 hours** after the warrant period ends.
- **Destruction (Sec. 17).**
- **Rule on Cybercrime Warrants (A.M. No. 17-11-03-SC, effective Aug. 15, 2018; SC Res. of July 3, 2018, oca.judiciary.gov.ph/wp-content/uploads/2022/09/A.M.-No.-17-11-03-SC-dtd-07.03.18.pdf).** It creates four warrants:
  - the **WDCD** (to disclose computer data);
  - the **WICD** (to intercept computer data);
  - the **WSSECD** (search, seizure and examination of computer data);
  - the **WECD** (to examine data on an already-seized device).

  Warrants issue from the RTC where the offense was committed, or from designated cybercrime courts in Quezon City, Manila, Makati, Pasig, Cebu, Iloilo, Davao and Cagayan de Oro, enforceable nationwide. Warrants have a limited life of up to 10 days from issuance, extendible on motion for up to 10 more days (A.M. No. 17-11-03-SC Secs. 2.2, 2.5).
- **AFASA.** The BSP may apply for cybercrime warrants and issue Chapter IV orders in financial-account scam cases (RA 12010 Sec. 13).
- **Anti-Wiretapping Law (RA 4200).** Recording a private conversation without the consent of **all** parties is illegal, even for a participant (*Ramirez v. CA*, G.R. No. 93833, Sept. 28, 1995). Such recordings are inadmissible. Text and chat messages are not "communications" under RA 4200; their admissibility turns on authentication and privacy rules (*Cadajas*).

---

## 6. E-commerce, electronic evidence, e-signatures, notarization
- **E-Commerce Act (RA 8792, June 14, 2000).**
  - Data messages and electronic documents get legal recognition (Secs. 6–7). An **electronic signature** is equivalent to a handwritten one when a prescribed, non-alterable procedure identifies the signer and shows their approval (Sec. 8), and presumptions apply (Sec. 9).
  - Electronic originals (Sec. 10) and authentication (Sec. 11).
  - Electronic contracts are valid.
  - **Penalties (Sec. 33).** Hacking and **piracy** carry a fine of at least ₱100,000 (up to the amount of the damage) and 6 months–3 years (RA 8792 Sec. 33(a)–(b), lawphil.net/statutes/repacts/ra2000/ra_8792_2000.html). Consumer Act violations through electronic means get the Consumer Act penalties.
- **Rules on Electronic Evidence (A.M. No. 01-7-01-SC, effective Aug. 1, 2001, later extended to criminal cases).**
  - Electronic documents are the functional equivalent of paper.
  - Under the best evidence rule, a printout or output shown to accurately reflect the data is an "original" (Rule 4).
  - Authentication is by digital signature, security procedures or other evidence (Rule 5). Electronic signatures are covered in Rule 6.
  - Business records exception (Rule 8).
  - **Ephemeral electronic communications** (texts, chats, calls) are proven by the testimony of a party to them or a person with personal knowledge (Rule 11). For text messages as evidence, see *Vidallon-Magtolis v. Salud*, A.M. No. CA-05-20-P, Sept. 9, 2005.
  - A **fax is not an electronic data message** (*MCC Industrial Sales v. Ssangyong*, G.R. No. 170633, Oct. 17, 2007).
  - See also the 2019 Amendments to the Revised Rules on Evidence (A.M. No. 19-08-15-SC).
- **Notarization.**
  - The 2004 Rules on Notarial Practice (A.M. No. 02-8-13-SC) require **personal appearance**.
  - **Electronic notarization (current):** the **Rules on Electronic Notarization**, **A.M. No. 24-10-14-SC**, took effect in March 2025 and went live nationwide on Oct. 19, 2026. They **repealed** the 2020 Interim Rules on Remote Notarization of Paper Documents (A.M. No. 20-07-04-SC).
  - Notarization is now either traditional, with personal appearance under the 2004 Rules on Notarial Practice as amended, or electronic under A.M. No. 24-10-14-SC. Check each registry's acceptance (RD, LTO, SEC, banks), and read the rule (`python3 scripts/search.py notarization --type scrules --urls`).

---

## 7. Internet Transactions Act (RA 11967, Dec. 5, 2023)
- **Coverage.** B2B and B2C internet transactions under DTI jurisdiction, where a party is in the Philippines or the platform or merchant **avails of the Philippine market** with minimum contacts (Secs. 3, 5).
- **Equal treatment** of online and offline commerce (Sec. 6).
- **E-Commerce Bureau** under the DTI (Secs. 7–8). It runs the **Online Business Database** (Sec. 10) and an industry trustmark (Sec. 11).
- **DTI powers.**
  - Subpoena (Sec. 13) and compliance orders (Sec. 14).
  - **Ex parte takedown orders** against listings. The seller gets a hearing within **48 hours** of the order (Sec. 15). Other agencies can ask the DTI to issue takedowns.
  - A public **blacklist** (Sec. 16) and **online dispute resolution** (Sec. 17).
- **Obligations.**
  - E-marketplaces (Sec. 21) and other platforms (Sec. 22): verification of sellers, disclosure, takedown on notice, and cooperation.
  - E-retailers and merchants (Sec. 23): identity, product and price disclosure, and warranty compliance.
- **Remedies.**
  - **Internal redress first.** The redress mechanism is deemed exhausted after **7 calendar days** unresolved (Sec. 24).
  - The **merchant is primarily liable** (Sec. 25).
  - The **e-marketplace or platform is subsidiarily liable** in specified cases, for example failing to act on notice about IP-infringing or taken-down goods, capped at direct damages (Sec. 26).
  - It is **solidarily liable** if it fails, after notice, to remove goods that are prohibited, unsafe or imminently injurious (Sec. 27).
  - Damages claims must be filed within **2 years** (Sec. 28).
- **Fines (Sec. 29).** Administrative fines escalate up to **₱1,000,000** for repeat non-compliance with compliance or takedown orders, and takedown can be imposed as a penalty. The law gave an **18-month** transition (Sec. 32), which has ended.
- **Interpretation (Sec. 34)** favors human dignity, consumer rights and privacy.

---

## 8. Scams and identity
**SIM Registration Act (RA 11934, Oct. 10, 2022; IRR Dec. 2022)**
- **Registration.** All SIMs are sold deactivated and activated only on registration with the PTE. Existing SIMs had **180 days** to register, with a DICT extension of up to **120 days**; the deadline ended in July 2023. Unregistered SIMs are deactivated (Sec. 4).
- **Data handling.** PTEs keep the SIM register for **10 years** after deactivation (Secs. 6, 10). The data is absolutely confidential (Sec. 9). Disclosure requires a **subpoena** in an investigation based on a sworn complaint, a court order, or the subscriber's consent (Secs. 9–10).
- **Penalties (Sec. 11).**
  - PTE non-compliance: ₱100k–₱1M, escalating.
  - Breach of confidentiality, willful or negligent: ₱500k–₱4M.
  - False information or fake IDs: 6 months–2 years or ₱100k–₱300k.
  - **Spoofing**: at least 6 years or ₱200,000, or both.
  - Selling stolen SIMs: 6 months–2 years.
  - Selling or transferring a registered SIM without re-registration: 6 months–6 years.

**Anti-Financial Account Scamming Act (AFASA, RA 12010, July 20, 2024)**
| Feature | Rule | Sec. |
|---|---|---|
| **Money muling** | Using, lending, renting, selling or opening accounts under false identity, or recruiting others to do so, to move proceeds of crime | 4(a) |
| **Social engineering** | Obtaining sensitive identifying information through deception, including by impersonating an institution or through electronic communications, leading to unauthorized access | 4(b) |
| **Economic sabotage** | 4(a) or (b) committed by **3 or more persons**, against **3 or more victims**, by **mass mailer**, or through human trafficking | 4(c) |
| Other offenses | Aiding, abetting or attempt; opening accounts under fictitious names; buying or selling accounts | 5 |
| Institutions' duty | Adequate risk controls: MFA, fraud management systems, enrollment and verification | 6 |
| **Temporary holding of disputed funds** | Up to **30 calendar days** under BSP rules, unless a court extends it. No liability for holding in good faith. Liability for failing to hold (Sec. 9) or holding improperly (Sec. 10). | 7–10 |
| Coordinated verification | Bank-secrecy laws do not bar it | 8 |
| **BSP inquiry** | The BSP may investigate accounts. RA 1405, 6426, 8367 and 10173 do not apply. | 12 |
| Penalties | 4(a): 6–8 yrs or ₱100k–₱500k. 4(b): 10–12 yrs or ₱500k–₱1M. **4(c): life imprisonment** or ₱1M–₱5M. Sec. 5: 4–6 yrs or ₱100k–₱200k. Malicious reporting: 1–5 yrs. | 16 |
| Victims of trafficking | Exempt from liability for acts done as a direct result of being trafficked | 20 |

- **IRR.** The BSP issued implementing rules: Circulars 1213 (IT risk management, Sec. 6), 1214 (BSP account inquiry) and 1215 (temporary holding and coordinated verification), all s. 2025 (resourcehub.bakermckenzie.com, Philippines "Key data and cybersecurity laws").
- **Practical steps for victims.** Report immediately to the bank or e-wallet; this triggers the hold and coordinated verification. Then go to the BSP Consumer Assistance Mechanism, the PNP-ACG or NBI-CCD, and the CICC (Inter-Agency Response Center hotline 1326; technology.inquirer.net/138441).
- **Access devices.** The Access Devices Regulation Act (RA 8484, as amended by RA 11449) still covers card fraud.

---

## 9. Online sexual harms and surveillance
| Law | Key rule | Penalty |
|---|---|---|
| **Anti-Photo and Video Voyeurism Act (RA 9995, Feb. 15, 2010)** | Taking photos or video of sexual acts or private areas without consent, and copying, selling, distributing, publishing or broadcasting them. **Consent to the recording is not consent to sharing.** | **3–7 years** and ₱100k–₱500k (Sec. 5) |
| **Safe Spaces Act (RA 11313, Apr. 17, 2019), Secs. 12–14** | **Gender-based online sexual harassment:** threats, unwanted sexual, misogynistic, transphobic or homophobic remarks, uploading or sharing photos or videos without consent, impersonation, cyberstalking | *Prisión correccional* (medium period) or **₱100k–₱500k**, or both (Sec. 14) |
| **Anti-OSAEC and Anti-CSAEM Act (RA 11930, lapsed into law July 30, 2022)** | Criminalizes online sexual abuse and exploitation of children and child sexual abuse or exploitation materials. **Internet intermediaries** must block or take down CSAEM **within 24 hours** of notice, report to the DOJ within **3 days**, and preserve data (subscriber and traffic data for 6 months, extendible). Duties extend to ISPs, platforms, payment providers and others. | Heavy penalties, including life imprisonment for some acts (RA 11930 Sec. 10: life imprisonment and at least ₱2M for Sec. 4(a)–(j); life and ₱5M–₱20M for Sec. 6) |
| Anti-Child Pornography Act (RA 9775, 2009) | Largely overlaps with and is strengthened by RA 11930. RA 10175 Sec. 4(c)(2) adds one degree. | — |
| Anti-VAWC (RA 9262) | Psychological violence includes harassment through electronic means against a woman or her child in a covered relationship | Per RA 9262 |
| Anti-Wiretapping (RA 4200) | See §5 | 6 months–6 years |

Remedies for **non-consensual intimate images or deepfakes**:
- criminal charges under RA 9995, the Safe Spaces Act and RA 11930, with cyber aggravation;
- an NPC complaint;
- a habeas data petition;
- platform takedown requests;
- civil damages under Civil Code Art. 26.

---

## 10. Digital services VAT (RA 12023, Oct. 2, 2024)
- **Coverage.** **12% VAT** on digital services consumed in the Philippines: search engines, online marketplaces, cloud services, online media and advertising, digital platforms and digital goods. Services of nonresident providers are deemed rendered in the Philippines if consumed there (NIRC Secs. 105, 108, as amended).
- **Collection.**
  - Resident and nonresident digital service providers (DSPs) assess and remit the VAT (Sec. 108-A).
  - For sales to **VAT-registered buyers**, the buyer withholds under a **reverse charge** within 10 days after the month (Sec. 114(D)).
  - Nonresident DSPs selling to non-VAT-registered consumers remit the VAT themselves. Platforms may be liable for nonresident sellers on their platform (Sec. 108-B).
- **Registration.** Nonresident DSPs must register if sales exceed the **₱3,000,000** VAT threshold, through a simplified automated BIR system (Sec. 236).
- **Enforcement.** The BIR can **block** a non-compliant DSP through the DICT and NTC (Sec. 115 as amended).
- **Timing.** Nonresident DSPs became liable **120 days after the IRR took effect** (Sec. 14). The IRR is RR 3-2025, which made nonresident DSPs liable from **June 2, 2025** (as confirmed by RR 14-2025; kpmg.com/ph/en/insights/2025/06/vat-registration-woes-again-for-nrdsps.html).
- **Creative industries.** 5% of the incremental revenue goes to the creative industries for 5 years.
- Details are in the tax file.

---

## 11. Telecoms and connectivity
- **Public Service Act as amended (RA 11659, Mar. 21, 2022).**
  - **Telecommunications is no longer a public utility.** It can be up to 100% foreign-owned, but it is **critical infrastructure**.
  - Nationals of non-reciprocating states are capped at **50%** (Sec. 25).
  - Foreign SOEs are barred from new investment (Sec. 24).
  - The President may block foreign-control deals within 60 days (Sec. 23).
  - Telcos need **ISO information-security certification** (Sec. 26) and an annual performance audit that includes cybersecurity (Sec. 29). See the corporate file, §3.4.
- **Konektadong Pinoy Act (RA 12234; lapsed into law Aug. 24, 2025; IRR Dec. 1, 2025).**
  - **Who it covers.** Data transmission industry participants (DTIPs): ISPs, VoIP providers, satellite operators, and value-added and data providers (Secs. 3–4).
  - **No franchise needed.** DTIPs **register with the NTC** (Sec. 8). Spectrum still needs NTC authorization, and international gateways and backbones need NTC authorization.
  - **Foreign entry** is subject to the FIA and the Public Service Act (Sec. 8).
  - **Cybersecurity certification** to ISO standards is required **within 2 years of registration**. Failure leads to suspension and then removal from the registry (Secs. 9, 21).
  - **Spectrum.** A Spectrum Management Policy Framework, with recall of unused or underused spectrum (Sec. 10). The PCC reviews assignments, and import permits not acted on in 7 days are deemed approved.
  - **Access.** Open, fair, reasonable and non-discriminatory access to listed infrastructure. Providers with significant market power need NTC-approved reference access offers (Secs. 12–13).
  - **Direct satellite access** without leasing from PTEs (Sec. 14).
  - **Also:** performance standards (Sec. 15), infrastructure sharing (Sec. 16), a **Dig Once** policy (Sec. 17), user rights (Sec. 25), and limits on injunctions against the NTC (Sec. 27).
  - **Transition.** Existing franchises continue (Sec. 30).
- **Other connectivity laws.**
  - The **Free Internet Access in Public Places Act (RA 10929, Aug. 2, 2017)** covers government offices, schools, parks, plazas, libraries, hospitals and terminals, and is implemented by the DICT.
  - **RA 7925** (Public Telecommunications Policy Act).
  - **DICT Act (RA 10844, 2016).**
  - **EO 32, s. 2023** streamlined permits for telecommunications and internet infrastructure.

## 12. Innovation and startups
- **Philippine Innovation Act (RA 11293, Apr. 17, 2019).** Creates the National Innovation Council, an innovation agenda and an Innovation Fund, and supports MSME innovation.
- **Innovative Startup Act (RA 11337, Apr. 26, 2019).**
  - The DTI, DOST and DICT are the lead host agencies.
  - Benefits include startup grants, a venture fund, simplified registration, and startup visas and permits for foreign founders and employees.
  - Endorsed startups may be foreign-owned with a reduced **US$100,000** minimum (FIA Sec. 7 as amended by RA 11647).
- **EO 86, s. 2025** authorizes a **digital nomad visa** [verify: DFA implementing rules not yet found].

## 13. AI governance, deepfakes, disinformation
- **Elections:** COMELEC **Res. No. 11064** (Sept. 17, 2024) and **11064-A** (Nov. 13, 2024) regulate AI, deepfakes and social media in campaigns for the 2025 cycle. *Erice v. COMELEC* (G.R. No. 277608, July 8, 2025) limits COMELEC's power to disqualify by resolution and stresses free speech. Details are in `elections-local-government.md` §5.
- **No AI statute exists as of December 2026.** No Republic Act on AI or deepfakes appears in the RA index through RA 12327 (Nov. 12, 2026).
- **EO 131 (Nov. 12, 2026): AI Governance Framework and National AI Council (NAIC).**
  - It is the current AI governance instrument. It adopts a national AI governance framework that builds on the national AI strategy (NAIS-PH).
  - The framework's pillars include ethics and human-centric principles, and standards and assurance (risk-based toolkit, AI impact assessments, regulatory sandboxes, grievance mechanisms).
  - The **NAIC** is an **inter-agency coordinating body, not a regulator**. Reported composition: chaired by the Executive Secretary, with the DEPDev Secretary as vice chair and secretariat, and members from DICT, DOST, DTI, DOF, DepEd, DOLE, DBM, CHED, TESDA and one private-sector representative (newsbytes.ph/?p=113077, Nov. 2026).
  - The framework is reviewed at least every 2 years. EO 131 imposes **no licensing, penalties or registration on private AI developers**.
  - **Existing regulators keep their powers.** The NPC enforces the DPA on AI that processes personal data (NPC Advisory 2024-04, Dec. 19, 2024; see §1.6). The DTI enforces against unfair practices, the SEC and BSP oversee fintech AI, and IPOPHL handles IP.
- **Laws that apply to AI harms today:**
  - **DPA:** a lawful basis for training data, transparency, rights over automated decisions (Sec. 16(c)(6)), and PIAs.
  - **Consumer Act and RA 11967** for deceptive AI claims.
  - **RA 8293** for copyright in training data and outputs. Fair use is case by case; there is no text-and-data-mining exception. Human authorship is presumed for protection.
  - **Cyberlibel and RPC** for defamatory deepfakes.
  - **RA 9995, Safe Spaces Act, RA 11930** for sexual deepfakes. RA 11930 covers computer-generated CSAEM (RA 11930 Sec. 3(a)(2), (c)).
  - **RA 10175 Sec. 4(b)(3)** for identity theft.
  - **Election rules:** COMELEC guidelines on AI and deepfakes in campaigns (Res. No. 11064, as amended by 11064-A) [verify: no post-2025 resolution found].
- **Pending in the 20th Congress (as of late 2026).**
  - AI regulation and AI-in-elections bills; deepfake bills.
  - The **Digital Media Anti-False Information Act (HB 9465)** passed the House on 3rd reading on June 3, 2026 and is pending in Senate committee. Critics cite vague definitions, 6–12 year penalties and takedown powers.
  - A **Cybersecurity Act** bill.
  - See `references/recent-developments.md`. **Never present bill provisions as law.**

## 14. Offshore and online gaming
- **EO 74 (Nov. 5, 2024).**
  - Immediately banned POGOs, internet gaming licensees and other offshore gaming. PAGCOR and other zone authorities were barred from issuing licenses.
  - All operations had to **cease by Dec. 31, 2024**.
  - Inter-agency TWGs were set up for enforcement and worker transition.
- **Anti-POGO Act of 2025 (RA 12312, Oct. 23, 2025).**
  - Bans offshore gaming and related services: service providers, gaming content providers, equipment and local agents (Secs. 2–4).
  - **Revokes all POGO licenses** and the licensing power of PAGCOR, economic zones, TIEZA and freeports (Sec. 5).
  - Cancels AEPs and visas (Sec. 6).
  - Makes violations an **AMLA predicate offense** (Sec. 8).
  - Bans recruitment for offshore gaming, treating it as a trafficking-type offense (Sec. 9).
  - Sets up a DOLE worker-transition program (Sec. 10) and an oversight committee (Sec. 11).
  - **Penalties (Sec. 13):**
    - First offense: **6–8 years** and a fine of **₱300,000–₱15M** (signed text, lawphil.net/statutes/repacts/ra2025/pdf/ra_12312_2025.pdf, p. 8). The lawphil HTML text wrongly drops the ₱300,000 floor and reads "not less than ₱15M".
    - Second offense: 8 yrs 1 day–10 yrs and ₱15M–₱30M.
    - Third offense: 10 yrs 1 day–12 yrs and ₱30M–₱50M.
    - Responsible officers are liable, aliens are deported, public officials get the maximum, and **probation is unavailable**.
  - Repealed the POGO tax law, **RA 11590** (Sec. 18).
- **Domestic online gambling.**
  - PAGCOR-licensed e-games and online casinos for local players remain legal, but under scrutiny.
  - **E-sabong** operations remain suspended nationwide under EO 9, s. 2022 (Sec. 1, lawphil.net/executive/execord/eo2022/eo_9_2022.html; still enforced per 2025 PAGCOR and DICT statements).
  - Bills to ban or tightly regulate online gambling (age limits, e-wallet delinking, advertising bans) are pending. See `recent-developments.md`.

---

## 15. Key numbers
| Item | Number | Source |
|---|---|---|
| Breach notification to NPC and data subjects | 72 hours | DPA Sec. 20(f); IRR Sec. 38; NPC Cir. 16-03 |
| Registration trigger (IRR) | 250+ employees, or SPI of 1,000+ individuals, or risky or non-occasional processing | IRR Sec. 47; NPC Cir. 2022-04 Sec. 5 (250 / 1,000 / risk triggers) |
| Large-scale aggravation | 100+ data subjects → maximum penalty | DPA Sec. 35 |
| DPA penalty range | 6 months–7 years; ₱100k–₱5M | DPA Secs. 25–33 |
| Combination of DPA offenses | 3–6 yrs; ₱1M–₱5M | DPA Sec. 33 |
| PhilID refusal fine | ₱500,000 | RA 11055 Sec. 19 |
| EO 119 full compliance | 3 years (phased) | EO 119 Sec. 15 |
| Cyber penalty uplift | One degree higher | RA 10175 Sec. 6 |
| Hacking fine floor | ₱200,000 (prisión mayor) | RA 10175 Sec. 8 |
| Preservation of traffic and subscriber data | 6 months (+6) | RA 10175 Sec. 13 |
| Disclosure compliance / deposit with court | 72 hours / 48 hours | RA 10175 Secs. 14, 16 |
| Cyberlibel prescription | 1 year from discovery | *Causing v. People* (2023 Decision; Apr. 8, 2026 En Banc Resolution) |
| ITA internal redress | 7 calendar days | RA 11967 Sec. 24 |
| ITA takedown hearing | Within 48 hours of the order | RA 11967 Sec. 15 |
| ITA damages prescription | 2 years | RA 11967 Sec. 28 |
| SIM data retention | 10 years after deactivation | RA 11934 Secs. 6, 10 |
| SIM spoofing | At least 6 years or ₱200k | RA 11934 Sec. 11(e) |
| AFASA hold on disputed funds | Up to 30 days | RA 12010 Sec. 7 |
| AFASA economic sabotage | 3+ offenders / 3+ victims / mass mailer → life imprisonment | RA 12010 Secs. 4(c), 16 |
| OSAEC takedown / DOJ report | 24 hours / 3 days | RA 11930 |
| Voyeurism | 3–7 yrs; ₱100k–₱500k | RA 9995 Sec. 5 |
| Online sexual harassment | ₱100k–₱500k and/or prisión correccional (medium) | RA 11313 Sec. 14 |
| Digital services VAT | 12%; ₱3M registration threshold | RA 12023 |
| Konektadong Pinoy cybersecurity certification | Within 2 years of NTC registration | RA 12234 Sec. 9 |
| Spectrum import permit deemed approved | 7 days | RA 12234 Sec. 10(g) |
| Critical infrastructure cap (non-reciprocating) | 50% | RA 11659 Sec. 25 |
| Anti-POGO (1st offense) | 6–8 yrs and a fine of **₱300,000–₱15M** (signed text; the lawphil HTML wrongly reads "not less than ₱15M") | RA 12312 Sec. 13 |
| POGO cessation deadline | Dec. 31, 2024 | EO 74 Sec. 2(d) |
| Startup FIA minimum | US$100,000 | FIA Sec. 7 (RA 11647) |

## 16. Common questions
1. **Do we always need consent to process personal data?** No. Section 12 lists six bases, including contract, legal obligation and legitimate interest. **Sensitive** data under Sec. 13 needs specific consent or a listed exception, and legitimate interest cannot be used for it.
2. **We had a breach. When must we report?** Within **72 hours** of knowing or reasonably believing it happened, to the NPC and the affected data subjects. This applies if SPI or information enabling identity fraud was likely acquired and serious harm is likely. Concealing a breach involving SPI is a crime (DPA Secs. 20(f), 30; NPC Cir. 16-03).
3. **Do we have to register with the NPC?** Yes, if you have 250 or more employees, process SPI of 1,000 or more people, or do risky or non-occasional processing (IRR Sec. 47). Check NPC Circular 2022-04 for current mandatory categories (Sec. 5; effective Jan. 11, 2023; registration renewed yearly). Even without registration, you need a DPO and must comply with the DPA.
4. **Pwede ko bang i-post sa Facebook ang CCTV video ng nagnakaw sa tindahan ko?** Delikado. Personal information ang mukha sa CCTV. Ang pag-post sa publiko ay iba sa layuning panseguridad at maaaring lumabag sa DPA (Secs. 11, 25, 32). Puwede rin itong maging cyberlibel kung may paninirang-puri. Mas ligtas na ibigay ang footage sa pulis o barangay at gamitin bilang ebidensya. Sundin ang NPC guidelines sa CCTV (NPC Circular 2024-02, Aug. 9, 2024).
5. **Na-scam ako sa e-wallet o bangko. Ano ang gagawin ko?** I-report agad sa bangko o e-wallet para ma-trigger ang **temporary holding ng pondo nang hanggang 30 araw** at ang coordinated verification sa ilalim ng AFASA (RA 12010 Secs. 7–8). Kung hindi nila hinold ang pondo kahit dapat, sila ang mananagot (Sec. 9). Magreklamo rin sa BSP, PNP-ACG o NBI, at sa CICC (hotline 1326 ng Inter-Agency Response Center). Krimen sa AFASA ang money mule at social engineering.
6. **How long do I have to file a cyberlibel complaint?** **One year from discovery** of the post by you, the authorities or their agents (*Causing v. People*, G.R. No. 258524, Decision Oct. 11, 2023; En Banc Resolution Apr. 8, 2026). The 12- or 15-year theories are rejected. Keep proof of when you discovered the post.
7. **Nag-share lang ako ng post na mapanirang-puri. Mananagot ba ako sa cyberlibel?** Ayon sa *Disini* (2014), ang orihinal na may-akda lang ang mananagot. Hindi saklaw ang mga "simply receive the post and react to it," gaya ng nag-like, nag-comment o nag-share. Pero kung may idinagdag kang sarili mong mapanirang paratang, puwede itong ituring na bagong publikasyon. Iwasan ito.
8. **Can my employer monitor my work email and chats?** Generally yes, for legitimate purposes, if there is a clear, disclosed policy and the monitoring is proportionate (DPA Secs. 11–12(f); *Pollo v. Constantino-David*, 2011). Secretly recording voice calls is barred by RA 4200.
9. **Can I secretly record a phone call I'm part of?** No. RA 4200 requires the consent of all parties, even for a participant (*Ramirez v. CA*, 1995), and the recording is inadmissible. Screenshots of chats are treated differently (*Cadajas*, 2021).
10. **Are e-signatures valid on contracts?** Yes (RA 8792 Sec. 8; Rules on Electronic Evidence Rules 5–6). But documents that must be **notarized** still need personal appearance under the 2004 Notarial Rules, or electronic notarization (in person or remote) before a commissioned electronic notary under A.M. No. 24-10-14-SC. That rule took effect in March 2025, **repealed** the 2020 remote-notarization rules (A.M. No. 20-07-04-SC), and went live nationwide on Oct. 19, 2026 (A.M. No. 24-10-14-SC, Repealing Clause; newsbytes.ph/2026/10/19/sc-rolls-out-electronic-notarization-nationwide/).
11. **An online seller didn't deliver. What are my options?** Use the platform's redress mechanism first; it is deemed exhausted after 7 days. Then file with the DTI, which can order compliance or takedown, or go to court. The seller is primarily liable, and the platform may be subsidiarily or solidarily liable in listed cases. You have 2 years to claim damages (RA 11967 Secs. 24–28).
12. **Does the DPA apply to a foreign app with no Philippine office?** Yes, if it processes data of Filipinos or residents and has a Philippine link, such as targeting the market or a contract made in the Philippines (DPA Sec. 6). The ITA also reaches platforms that avail of the Philippine market (RA 11967 Sec. 5).
13. **Why did my Netflix or cloud bill go up?** Under RA 12023, 12% VAT applies to digital services consumed in the Philippines, including services from nonresident providers.
14. **Is there an AI law?** No statute yet. EO 131 (Nov. 12, 2026) sets an AI governance framework and a coordinating National AI Council, with no private licensing. The DPA, as applied by NPC Advisory 2024-04 (Dec. 19, 2024), plus consumer, IP and criminal laws cover AI harms.
15. **May nag-circulate na deepfake na hubad ako. Ano ang kaso?** Puwedeng kasuhan sa ilalim ng RA 9995 (voyeurism), Safe Spaces Act Sec. 12 (online sexual harassment), at cyber aggravation sa RA 10175. Kung menor de edad ang biktima, RA 11930 (OSAEC/CSAEM) ang dapat. Puwede ring magreklamo sa NPC, humingi ng writ of habeas data, at mag-request ng takedown sa platform. Wala pang hiwalay na batas sa deepfake.
16. **Can I start an ISP without a congressional franchise now?** Yes. Under the Konektadong Pinoy Act, data transmission providers register with the NTC. You still need NTC spectrum authorization and gateway or backbone authority, and ISO cybersecurity certification within 2 years (RA 12234 Secs. 8–9, 14).
17. **Are POGOs still allowed?** No. EO 74 ended operations by Dec. 31, 2024, and RA 12312 now bans offshore gaming outright with 6–12-year penalties and no probation.

## 17. Reforms, pending bills and legal gaps (as of December 2026)
- **AI.** No statute. EO 131 is coordination-only. AI and deepfake bills are pending, but there are no binding AI risk rules, no AI incident reporting, and no provenance or watermark mandates.
- **Disinformation.** HB 9465 (Digital Media Anti-False Information Act) passed the House and is pending in the Senate. It raises free-speech concerns: vagueness and executive takedowns, especially after *Disini* voided Sec. 19.
- **Libel decriminalization.** It is urged in Leonen J.'s concurring opinion in *Causing* (2026) and by bills: SB 250, 476 and 810, and HB 441, 1188 and 6187 (CHR statement, Jan. 28, 2026, chr.gov.ph/chr-supports-legislative-initiatives-to-decriminalize-libel-and-cyberlibel/). Cyberlibel remains criminal.
- **DPA amendment bills** (on the NPC's powers, fines and cross-border rules) recur [verify: 20th Congress bill numbers not found]. The NPC's administrative fines rest on circulars rather than express statutory fine schedules, which invites challenges.
- **Cybersecurity Act.** Pending. The current framework is EO 58, s. 2024, the RA 12254 CII provisions, and RA 11659 audits.
- **Website blocking.** There is no general power since *Disini*. Sector-specific powers exist under RA 11967, RA 12023, RA 11930 and RA 12312. There is no anti-piracy site-blocking law (corporate file §13).
- **Online gambling law** is pending. E-wallet delinking and advertising limits rest on regulator action.
- **Electronic notarization** is now available: A.M. No. 24-10-14-SC took effect in March 2025 (published Mar. 9, 2025, effective 15 days later) and went live nationwide on Oct. 19, 2026 through SC-accredited platforms (tribune.net.ph/2025/03/10/sc-greenlights-e-notarization-approves-landmark-rules; newsbytes.ph/2026/10/19/sc-rolls-out-electronic-notarization-nationwide/).
- **Gaps.**
  - SIM registration has not stopped spoofing or scam texts.
  - AFASA depends on BSP rules for holds.
  - The DPA has no private right of action beyond damages and the criminal route.
  - There is no data-breach compensation fund.
  - Children's online privacy and age assurance rely on NPC guidance and RA 11930 rather than a dedicated statute.

## 18. Verify with
```bash
python3 scripts/fetch.py ra 10173 --find "Section 12"            # lawful bases
python3 scripts/fetch.py ra 10173 --find "Section 20"            # security and breach notice
python3 scripts/fetch.py ra 10173 --find "Section 35"            # large-scale (100 persons)
python3 scripts/fetch.py ra 10175 --find "Section 13"            # preservation
python3 scripts/fetch.py https://lawphil.net/judjuris/juri2014/feb2014/gr_203335_2014.html   # Disini
python3 scripts/fetch.py https://lawphil.net/judjuris/juri2026/apr2026/gr_258524_2026.html   # Causing (En Banc Res.)
python3 scripts/fetch.py ra 11967 --find "Section 26"            # platform subsidiary liability
python3 scripts/fetch.py ra 12010 --find "Section 7"             # 30-day hold
python3 scripts/fetch.py ra 11934 --find "Section 11"            # SIM penalties
python3 scripts/fetch.py ra 12234 --find "Section 8"             # NTC registration, no franchise
python3 scripts/fetch.py ra 12312 --find "Section 13"            # Anti-POGO penalties (HTML drops the ₱300k floor; check the PDF, p. 8)
python3 scripts/fetch.py ra 12023 --find "108-A"                 # digital services VAT
python3 scripts/fetch.py eo 119 --year 2026 --find "Section 7"   # data residency
python3 scripts/search.py "artificial intelligence" --type eo    # EO 131 (PDF-only on lawphil)
python3 scripts/search.py "habeas data" --type juris              # habeas data cases (juris titles are party names)
python3 scripts/search.py cybercrime --type ra
```
NPC circulars and advisories (privacy.gov.ph), BSP AFASA rules, SEC lending MCs and SC notarial rules are not reliably on lawphil, and privacy.gov.ph blocks automated fetching. Confirm them with a web search before quoting numbers or dates.
