# Landmark Philippine Supreme Court Decisions

Scope: about 200 leading Supreme Court decisions in 12 areas, each with its G.R. No., date and a one-line doctrine. It includes about 33 decisions from 2022–2026. Use it to find the right case quickly, then read the decision itself:
- `python3 scripts/fetch.py gr <G.R. No.> --find "<doctrine words>"`
- or the Lawphil URL pattern `https://lawphil.net/judjuris/juri<YYYY>/<mon><YYYY>/gr_<number>_<YYYY>.html`

Search for more cases with `python3 scripts/search.py <party or subject> --type juris`. Remember that only the SC en banc can reverse a doctrine; check for later rulings before relying on an older one. As of December 1, 2026.


**How this list was checked**
- Every G.R. No. and date below was matched against a Lawphil decision page or Lawphil's jurisprudence index (lawphil.net/judjuris/…), unless the entry is marked **[unverified]**.
- For 2022–2026 entries, the doctrine line comes from the decision's own text: the opening, the holding passages and the dispositive. File paths are listed in the appendix.
- For older classics, the doctrine line is the standard textbook statement of the holding. Their dispositives were re-read only where it mattered; see `unconstitutional-and-gaps.md` and `rules-of-court.md`.
- "EB" means En Banc and "Div" means Division. A date in parentheses is a later resolution on a motion for reconsideration (MR).
- Web search was exhausted partway through this research. Some 2025–2026 rulings may therefore be missing; they are listed under "Not found / not verified" at the end.

## Contents
1. [Constitutional / Political](#1-constitutional--political)
2. [Human Rights and Criminal Procedure](#2-human-rights-and-criminal-procedure)
3. [Criminal Law](#3-criminal-law)
4. [Civil and Family Law](#4-civil-and-family-law)
5. [Property, Land and Agrarian Law](#5-property-land-and-agrarian-law)
6. [Labor Law](#6-labor-law)
7. [Taxation](#7-taxation)
8. [Corporate and Commercial](#8-corporate-and-commercial-incl-economic-provisions-of-the-constitution)
9. [Administrative Law and Public Officers](#9-administrative-law-and-public-officers)
10. [Election Law](#10-election-law)
11. [Environmental Law](#11-environmental-law)
12. [Technology, Privacy and Cyber](#12-technology-privacy-and-cyber)
- Appendix A: Lawphil paths read for the 2022–2026 decisions
- Appendix B: not found / not verified (do not cite without checking)

Each section is one table (case, G.R. No., date, doctrine), so `grep -n "<party or doctrine word>"` on this file is usually faster than reading it whole.

---

## 1. Constitutional / Political

| Case | G.R. No. | Date | Doctrine |
|---|---|---|---|
| Angara v. Electoral Commission | L-45081 | Jul 15, 1936 | Judicial review ("judicial supremacy" in allocating constitutional powers). The Electoral Commission has exclusive jurisdiction over election contests of legislators. |
| Calalang v. Williams | 47800 **[unverified — not on Lawphil; secondary copies only]** | Dec 2, 1940 **[unverified — official text (70 Phil. 726) unread]** | Police power to regulate traffic upheld. Classic definition of social justice ("humanization of laws and the equalization of social and economic forces"). |
| Ichong v. Hernandez | L-7995 | May 31, 1957 | Retail Trade Nationalization Law upheld. Police power prevails over treaty obligations, and the alien/citizen classification is reasonable. |
| Javellana v. Executive Secretary | L-36142 | Mar 31, 1973 | Ratification Cases: no further judicial obstacle to the 1973 Constitution being in force (political question). |
| Tañada v. Tuvera | L-63915 | Apr 24, 1985 (Dec 29, 1986) | Laws, PDs and EOs of general application must be published in full before they take effect. "Unless otherwise provided" refers to the date of effectivity, not to publication itself. |
| Marcos v. Manglapus | 88211 | Sep 15, 1989 (Oct 27, 1989) | Residual powers of the President: the government may bar the Marcoses' return on national-security grounds. The right to return is not absolute. |
| Santiago v. COMELEC | 127325 | Mar 19, 1997 | RA 6735 is inadequate to implement the people's initiative to amend the Constitution. |
| Chavez v. PCGG | 130716 | Dec 9, 1998 | The right to information covers negotiations on ill-gotten wealth. The PCGG–Marcos compromise agreements are void. |
| Estrada v. Desierto | 146710-15 | Mar 2, 2001 | Estrada resigned under the "totality test" (acts before, during and after). Arroyo is the legitimate President. EDSA II was an exercise of people power, not a revolution. |
| Republic v. Sandiganbayan (Ramas & Dimaano) | 104768 | Jul 21, 2003 | The Bill of Rights was inoperative during the 1986 interregnum, but the ICCPR and UDHR protections remained. Items seized beyond the warrant are inadmissible. |
| Francisco v. House of Representatives | 160261 | Nov 10, 2003 | Impeachment is "initiated" by filing plus referral to the Committee on Justice, so a second complaint within one year is barred. House impeachment rules are subject to judicial review. |
| Senate v. Ermita | 169777 | Apr 20, 2006 | EO 464 §§2(b) and 3 are void. Executive privilege must be invoked by or for the President, and the question hour is distinct from inquiries in aid of legislation. |
| David v. Macapagal-Arroyo | 171396 | May 3, 2006 | PP 1017 is valid as a calling-out power. It is void insofar as it commands enforcement of laws unrelated to lawless violence, or of "decrees". An emergency declaration does not allow takeover of private business without a law. "Acts of terrorism" in GO 5 is void. Doctrine on liberal standing. |
| Lambino v. COMELEC | 174153 | Oct 25, 2006 | An initiative petition must show the full text to the signatories. A shift to a parliamentary system is a revision, which is beyond people's initiative. |
| Neri v. Senate Committees | 180643 | Mar 25, 2008 | The presidential communications privilege (with its elements) was upheld against a Senate inquiry. Senate rules of inquiry must be published. |
| Province of North Cotabato v. GRP Peace Panel (MOA-AD) | 183591 | Oct 14, 2008 | The MOA-AD is unconstitutional: its "associative relationship" presupposes statehood, and it violated the rights to information and consultation. |
| De Castro v. JBC | 191002 | Mar 17, 2010 | The midnight-appointment ban (Art. VII §15) does not cover Supreme Court appointments. |
| Vinuya v. Romulo | 162230 | Apr 28, 2010 | Whether to espouse comfort-women claims is a foreign-relations question committed to the Executive. |
| Biraogo v. Philippine Truth Commission | 192935 | Dec 7, 2010 | EO 1 (Truth Commission) violates equal protection by singling out the Arroyo administration. |
| Bayan Muna v. Romulo | 159618 | Feb 1, 2011 | The RP–US Non-Surrender Agreement is valid as an executive agreement. |
| Gutierrez v. House Committee on Justice | 193459 | Feb 15, 2011 | The one-year bar runs from referral to the Committee on Justice. Simultaneous referral of several complaints is allowed. |
| Magallona v. Ermita | 187167 | Aug 16, 2011 | The Baselines Law (RA 9522) is valid. UNCLOS does not reduce territory, and the "regime of islands" for KIG and Scarborough is permissible. |
| Pimentel v. Office of the Executive Secretary | 158088 | Jul 6, 2005 | The President has no ministerial duty to transmit a signed treaty (Rome Statute) to the Senate. |
| Belgica v. Ochoa (PDAF) | 208566 | Nov 19, 2013 | Pork barrel is unconstitutional: post-enactment intervention by legislators and lump-sum allocations violate separation of powers, non-delegation, checks and balances, and local autonomy. |
| Imbong v. Ochoa (RH Law) | 204819 | Apr 8, 2014 | The RH Law is not unconstitutional, except provisions that coerce conscientious objectors or dispense with spousal or parental consent. Life begins at fertilization. |
| Araullo v. Aquino (DAP) | 209287 | Jul 1, 2014 (Feb 3, 2015) | DAP acts are void: early "savings", cross-border augmentation, and funding of non-GAA items (Art. VI §25(5)). The operative fact doctrine was applied. |
| Saguisag v. Ochoa (EDCA) | 212426 | Jan 12, 2016 (Jul 26, 2016) | EDCA is valid as an executive agreement implementing the MDT and VFA. Art. XVIII §25 is not triggered. |
| Ocampo v. Enriquez | 225973 | Nov 8, 2016 | Burial of Marcos at the Libingan ng mga Bayani is not grave abuse; no law prohibits it. |
| Lagman v. Medialdea | 231658 | Jul 4, 2017 | Proclamation 216 (Mindanao martial law) upheld. Art. VII §18 review is sui generis, and the standard is sufficiency of factual basis (probable cause). |
| Padilla v. Congress | 231671 | Jul 25, 2017 | Congress need not convene in joint session to review a martial-law proclamation unless it means to revoke it. |
| Lagman v. Pimentel / Lagman v. Medialdea | 235935; 243522 | Feb 6, 2018; Feb 19, 2019 | Extensions of Mindanao martial law upheld; Congress has discretion over the length of an extension. |
| Mandanas v. Ochoa | 199802 | Jul 3, 2018 | The LGU "just share" is based on all national taxes. "Internal revenue" in LGC §284 is unconstitutional and deleted. The ruling applies prospectively. |
| Gios-Samar v. DOTC | 217158 | Mar 12, 2019 | Hierarchy of courts: direct resort to the SC is allowed only for pure questions of law. "Transcendental importance" does not cure factual disputes. |
| Falcis v. Civil Registrar General | 217910 | Sep 3, 2019 | Same-sex marriage petition dismissed (no actual case, no standing, hierarchy of courts). The Court noted that the Constitution's text "does not define or restrict marriage on the basis of sex". |
| Pangilinan v. Cayetano (ICC withdrawal) | 238875 | Mar 16, 2021 | Dismissed as moot. The President cannot unilaterally withdraw from a treaty that later legislation affirms and implements, and a statute prevails over a treaty. |
| Calleja v. Executive Secretary (Anti-Terrorism Act) | 252578 | Dec 7, 2021 | ATA (RA 11479) largely upheld. Struck down: the "not intended to cause death…" clause in the §4 proviso, and the second mode of designation in §25(2). The CA was directed to draft rules for proscription proceedings. |
| Bayan Muna v. Arroyo (JMSU) | 182734 | Jan 10, 2023 | The tripartite JMSU (PNOC, CNOOC, PetroVietnam) is unconstitutional. Exploration of natural resources must be under the State's full control and supervision (Art. XII §2). |
| Trillanes v. Medialdea | 241494 | Apr 3, 2024 | Proclamation 572 (voiding Trillanes's amnesty) is void, on due process and equal protection grounds. |
| Westfall v. Locsin | 250763 | Apr 16, 2024 (EB) | Functional immunity of ADB officials covers only official acts, not ultra vires acts. Courts may inquire into the factual basis of an immunity claim. |
| Province of Sulu v. Medialdea | 242255 | Sep 9, 2024 (Nov 26, 2024) | The Bangsamoro Organic Law (RA 11054) is valid, but Sulu, which voted "No", is not part of BARMM. Plebiscite results count per province. |
| Republic v. Association of Barangay Councils (Baguio) | 207118 | Apr 22, 2025 (EB) | Barangays may hold fund-raising bingo without PAGCOR or national permits, as an exercise of local autonomy. |
| Duterte v. House of Representatives | 278353 & 278359 | Jul 25, 2025 (EB) | The Articles of Impeachment against VP Sara Duterte are barred by the one-year rule (Art. XI §3(5)) and void ab initio. The Senate acquired no jurisdiction, and due process applies to impeachment. |
| Ali v. Bangsamoro Transition Authority Parliament | E-02219 & E-02235 | Sep 30, 2025 (EB) | BAA No. 77 and BAA No. 58 (BARMM parliamentary districts) are unconstitutional. The BTA was ordered to redraw districts by Oct 30, 2025, and the first BARMM parliamentary election was effectively reset. |
| Pimentel III v. House (PhilHealth fund transfer) | 274778, 275405 & 276233 | Dec 3, 2025 (EB) | Special Provision 1(d), Ch. XLIII of the 2024 GAA, DOF Circular 003-2024, and the ₱60B transfer of PhilHealth funds are void (Art. VI §§25(2), 25(5), 29(3); Art. II §15; Art. XIII §11). The remaining ₱29.9B transfer is barred, and ₱60B must be restored in the 2026 GAA. |
| Duterte v. House (Resolution on MR) | 278353 & 278359 | Jan 28, 2026 (EB) | MR denied with finality, with clarifications. Impeachment is legal-political, not purely political, and due process applies. A "session day" for the 10-session-day rule is a calendar day on which the House holds session. Sets out when first-mode and second-mode complaints are "initiated". |

## 2. Human Rights and Criminal Procedure

| Case | G.R. No. | Date | Doctrine |
|---|---|---|---|
| Stonehill v. Diokno | L-19550 | Jun 19, 1967 | General warrants are void. Adopted the exclusionary rule (abandoning Moncado). |
| People v. Galit | L-51770 | Mar 20, 1985 | A custodial confession obtained without counsel or a valid waiver is inadmissible. |
| People v. Marti | 81561 | Jan 18, 1991 | The Bill of Rights binds the State, not private persons; a private forwarder's search is admissible. |
| Ebralinag v. Division Superintendent of Schools of Cebu | 95770 | Mar 1, 1993 | Expelling Jehovah's Witness pupils for refusing the flag salute violates religious freedom. |
| People v. Doria | 125299 | Jan 22, 1999 | Buy-bust (entrapment, objective test) is distinguished from instigation. Requisites of the plain-view doctrine. |
| People v. Mahinay | 122485 | Feb 1, 1999 | Restates the rights of a person under custodial investigation (Miranda-type guidelines). |
| Secretary of Justice v. Lantion | 139465 | Jan 18, 2000 (Oct 17, 2000) | On MR, an extraditee has no right to notice and hearing at the evaluation stage. |
| Estrada v. Escritor | A.M. No. P-02-1651 | Jun 22, 2006 | Benevolent neutrality and the compelling-state-interest test; religious exemption granted. |
| Bayan v. Ermita | 169838 | Apr 25, 2006 | BP 880 is a valid content-neutral regulation. "Calibrated Preemptive Response" is void, and freedom parks are mandated. |
| Government of Hong Kong SAR v. Olalia | 153675 | Apr 19, 2007 | Bail is available in extradition on clear and convincing proof that the extraditee is not a flight risk. |
| Chavez v. Gonzales | 168338 | Feb 15, 2008 | Official warnings to media over the "Garci" tapes are an unconstitutional prior restraint. Content-based restraints are presumed invalid. |
| Secretary of National Defense v. Manalo | 180906 | Oct 7, 2008 | First amparo ruling: the right to security means freedom from fear. |
| Razon v. Tagitis | 182498 | Dec 3, 2009 | Enforced disappearance: the standard is substantial evidence weighed in its totality, and state responsibility and accountability are defined. |
| Luz v. People | 197788 | Feb 29, 2012 | Apprehension for a fine-only traffic violation is not an arrest, so the ensuing search is void. |
| Garcia v. Drilon | 179267 | Jun 25, 2013 | The VAWC law (RA 9262) is valid; its gender-based classification is reasonable. |
| Enrile v. Sandiganbayan | 213847 | Aug 18, 2015 | Bail granted on humanitarian grounds (age and health; not a flight risk). |
| Dela Cruz v. People | 209387 | Jan 11, 2016 | Routine port security searches are reasonable and are a valid exception to the warrant requirement. |
| People v. Manago | 212340 | Aug 17, 2016 | A search incidental to arrest must be substantially contemporaneous with, and confined to, the lawful arrest. |
| Veridiano v. People | 200370 | Jun 7, 2017 | Stop-and-frisk needs more than one suspicious circumstance personally observed by the officer; a tip alone is not enough. |
| Estipona v. Lobrigo | 226679 | Aug 15, 2017 | §23 RA 9165 (ban on plea bargaining) is unconstitutional because it encroaches on the SC's rule-making power. |
| People v. Lim | 231989 | Sep 4, 2018 | Guidelines on §21 RA 9165 chain of custody: officers must state compliance or justify lapses, and prosecutors and courts must screen for this. |
| Inmates of New Bilibid Prison v. De Lima | 212719 | Jun 25, 2019 | The IRR's prospective-only application of GCTA (RA 10592) is invalid; penal laws favorable to the accused apply retroactively. |
| People v. Sapla | 244045 | Jun 16, 2020 | A warrantless search based solely on an unverified anonymous tip is invalid. |
| Cadajas v. People | 247348 | Nov 16, 2021 | The exclusionary and privacy guarantees bind the State; messages obtained by a private person are admissible. |
| People v. Montierro (with A.M. 18-03-16-SC and 21-07-16-SC) | 254564 | Jul 26, 2022 (EB) | Plea bargaining in drug cases: courts follow the SC framework and may approve a plea over a prosecution objection based solely on a DOJ circular. Guidelines issued. |
| People v. Casa | 254208 | Aug 16, 2022 (EB) | §21 RA 9165: only the insulating witnesses' signatures on the inventory are mandatory; the accused need not sign. Lim guidelines reiterated; acquittal. |
| Deduro v. Vinoya | 254753 | Jul 4, 2023 (EB) | "Red-tagging, vilification, labelling, and guilt by association" are threats to life, liberty or security that may justify a writ of amparo. |
| Guinto v. DOJ | 249027 | Apr 3, 2024 (EB) | Provisions of the 2019 Revised IRR of RA 10592 disqualifying PDLs "subsequently convicted by final judgment" (heinous-crime exclusion) from GCTA are nullified, and GCTA must be recomputed. |
| XXX v. People | 252739 | Apr 16, 2024 (EB) | Marital infidelity causing mental or emotional anguish is psychological violence under §5(i) RA 9262. |
| Aquino v. People | 259094 | Jan 28, 2025 (EB) | Montierro guidelines refined: grounds of objection the prosecution does not raise are waived, and the trial court must hear every ground raised. Adds guidelines on remand. |

## 3. Criminal Law

| Case | G.R. No. | Date | Doctrine |
|---|---|---|---|
| Intod v. CA | 103119 | Oct 21, 1992 | Impossible crime includes factual impossibility (firing into an empty room). |
| People v. Echegaray | 117472 | Feb 7, 1997 | The death penalty law (RA 7659) was upheld (penalty later abolished by RA 9346). |
| People v. Genosa | 135981 | Jan 15, 2004 | Battered woman syndrome recognized, with its elements (later codified in RA 9262 §26). |
| Valenzuela v. People | 160188 | Jun 21, 2007 | There is no frustrated theft; theft is consummated on unlawful taking. |
| Ivler v. Modesto-San Pedro | 172716 | Nov 17, 2010 | Reckless imprudence is a single crime; a prior conviction for the lighter consequence bars a second prosecution. |
| Villareal v. People (Lenny Villa hazing) | 151258 | Feb 1, 2012 (Dec 1, 2014) | Hazing death treated as reckless imprudence resulting in homicide; dolo and culpa distinguished. |
| Bongalon v. People | 169533 | Mar 20, 2013 | Child abuse under RA 7610 requires intent to debase or degrade; otherwise the act may be only slight physical injuries. |
| Corpuz v. People | 180016 | Apr 29, 2014 | The Court refused to judicially adjust RPC value thresholds; that is for Congress (later done by RA 10951). |
| Dungo v. People | 209464 | Jul 1, 2015 | Anti-Hazing Law: presence during hazing is prima facie evidence of participation; malum prohibitum. |
| People v. Jugueta | 202124 | Apr 5, 2016 | Standardized civil indemnity and moral and exemplary damages for heinous crimes. |
| People v. Amarela | 225642-43 | Jan 17, 2018 | Abandons the "Maria Clara" assumption that a woman would not falsely cry rape; testimony must be scrutinized on its own merits. |
| People v. Tulagan | 227363 | Mar 12, 2019 | Harmonized RPC rape and sexual assault with RA 7610 §5(b): nomenclature and penalties depend on the victim's age. |

## 4. Civil and Family Law

| Case | G.R. No. | Date | Doctrine |
|---|---|---|---|
| Van Dorn v. Romillo | L-68470 | Oct 8, 1985 | A foreign divorce obtained by the alien spouse binds that spouse, who can no longer claim conjugal property. |
| Eastern Shipping Lines v. CA | 97412 | Jul 12, 1994 | Rules on legal interest on obligations and damages (later modified by Nacar). |
| Santos v. CA | 112019 | Jan 4, 1995 | Psychological incapacity requires gravity, juridical antecedence and incurability. |
| Republic v. Molina | 108763 | Feb 13, 1997 | The Molina guidelines on Art. 36, later relaxed by Tan-Andal. |
| Garcia v. Recio | 138322 | Oct 2, 2001 | Both the foreign divorce and the foreign law must be proved as facts. |
| Republic v. Orbecido | 154380 | Oct 5, 2005 | Art. 26(2) applies when the Filipino spouse later naturalizes abroad and obtains a divorce; citizenship is reckoned at the time of divorce. |
| Silverio v. Republic | 174689 | Oct 22, 2007 | No law allows changing sex or name entries because of sex reassignment. |
| Republic v. Cagandahan | 166676 | Sep 12, 2008 | An intersex (CAH) person may correct the sex entry, respecting the person's self-determination. |
| Corpuz v. Sto. Tomas | 186571 | Aug 11, 2010 | Only the Filipino spouse may invoke Art. 26(2), but an alien may seek recognition of the foreign judgment. |
| Fujiki v. Marinay | 196049 | Jun 26, 2013 | A foreign judgment nullifying a bigamous marriage may be recognized under Rule 108; the prior spouse has standing. |
| Nacar v. Gallery Frames | 189871 | Aug 13, 2013 | Legal interest is 6% p.a. from Jul 1, 2013 (BSP-MB Circular 799), modifying Eastern Shipping. |
| Republic v. Albios | 198780 | Oct 16, 2013 | A marriage of convenience (for immigration) is not void for lack of consent. |
| Grande v. Antonio | 206248 | Feb 18, 2014 | An illegitimate child is not compelled to use the father's surname; RA 9255 is permissive. |
| Republic v. Manalo | 221029 | Apr 24, 2018 | Art. 26(2) applies even when the Filipino spouse initiated the foreign divorce. |
| Tan-Andal v. Andal | 196359 | May 11, 2021 | Psychological incapacity is a legal, not medical, concept. No expert is required, and proof must be clear and convincing. "Incurability" is in the legal sense, and Molina's medical-root requirement is abandoned. |
| Aquino v. Aquino | 208912 | Dec 7, 2021 | Art. 992 reinterpreted: a nonmarital child may inherit from a grandparent by right of representation (Art. 982). |
| Republic v. Ng (Sono) | 249238 | Feb 27, 2024 (EB) | Japanese divorce by mutual agreement: the foreign law must be proved, so the case was remanded for proof of Japanese law. *Superseded procedurally by A.M. No. 25-03-14-SC (Oct 2026), which presumes foreign law.* |
| Quirit-Figarido v. Figarido | 259520 | Nov 5, 2024 (EB) | A spouse who knowingly entered the bigamous marriage lacks standing to seek its nullity; only the aggrieved or injured spouse may sue (A.M. 02-11-10-SC). |
| Cabutaje v. Republic | 248569 | Jan 15, 2025 (Div) | Applies Tan-Andal to declare a marriage void for psychological incapacity on totality of evidence (illustrates post-Tan-Andal practice). |
| Republic v. Tangarorang | 272006 | Feb 5, 2025 (Div) | Legitimated children keep their legitimacy after an Art. 36 nullity decree (Art. 54). |

## 5. Property, Land and Agrarian Law

| Case | G.R. No. | Date | Doctrine |
|---|---|---|---|
| Republic v. Vda. de Castellvi | L-20620 | Aug 15, 1974 | Requisites of "taking" in eminent domain; value is fixed at the time of taking. |
| EPZA v. Dulay | L-59603 | Apr 29, 1987 | Determining just compensation is a judicial function; PD valuation formulas do not bind courts. |
| Ass'n of Small Landowners v. Secretary of Agrarian Reform | 78742 | Jul 14, 1989 | CARP upheld as "revolutionary" expropriation; payment partly in bonds is allowed. |
| Cruz v. Secretary of DENR (IPRA) | 135385 | Dec 6, 2000 | IPRA challenge dismissed on a 7–7 tie; native title and ancestral domain stand. |
| Chavez v. Public Estates Authority (Amari) | 133250 | Jul 9, 2002 | Reclaimed and submerged lands are inalienable public domain; the PEA–Amari JVA is void. |
| Republic v. T.A.N. Properties | 154953 | Jun 26, 2008 | A registration applicant must prove that the land is alienable and disposable through the DENR Secretary's original classification plus a CENRO/PENRO certification. |
| Secretary of DENR v. Yap (Boracay) | 167707 | Oct 8, 2008 | Boracay was unclassified public forest until Proc. 1064 (2006). Possession before classification vests no title. |
| Heirs of Malabanan v. Republic | 179987 | Apr 29, 2009 (Sep 3, 2013) | PD 1529 §14(1): the land must be alienable and disposable at filing. §14(2): acquisitive prescription requires an express declaration that the land is patrimonial. |
| Hacienda Luisita v. PARC | 171101 | Jul 5, 2011 (Nov 22, 2011) | Stock distribution plan revoked and land distributed to farmworker beneficiaries; just compensation is reckoned at the time of taking (Nov 21, 1989). |
| Alfonso v. Land Bank | 181912 | Nov 29, 2016 | DAR valuation formulas bind courts, which may deviate only with reasoned justification. |

## 6. Labor Law

| Case | G.R. No. | Date | Doctrine |
|---|---|---|---|
| Brent School v. Zamora | 48494 | Feb 5, 1990 | Fixed-term employment is valid if knowingly agreed and not meant to circumvent security of tenure. |
| Sonza v. ABS-CBN | 138051 | Jun 10, 2004 | A celebrity talent was an independent contractor under the four-fold and control tests. |
| Duncan Association v. Glaxo Wellcome | 162994 | Sep 17, 2004 | A policy against relationships with employees of competitors is a valid management prerogative. |
| Agabon v. NLRC | 158693 | Nov 17, 2004 | Dismissal for just cause without procedural due process is valid but earns nominal damages (₱30k); Serrano v. NLRC abandoned. |
| Jaka Food Processing v. Pacot | 151378 | Mar 28, 2005 | Authorized-cause dismissal without notice earns higher nominal damages (₱50k). |
| Star Paper v. Simbol | 164774 | Apr 12, 2006 | A no-spouse employment policy is invalid absent reasonable business necessity. |
| Serrano v. Gallant Maritime | 167614 | Mar 24, 2009 | The "3 months per year of unexpired term" cap in RA 8042 §10 is unconstitutional (equal protection, substantive due process). |
| Sameer Overseas Placement v. Cabiles | 170139 | Aug 5, 2014 | The same cap re-inserted by RA 10022 §7 is void again; OFWs get salaries for the full unexpired term. |
| Fuji Television v. Espiritu | 204944-45 | Dec 3, 2014 | Four-fold test applied; successive fixed-term engagements yielded regular employment; illegal dismissal. |
| Leus v. St. Scholastica's College Westgrove | 187226 | Jan 28, 2015 | Pre-marital pregnancy is not "disgraceful or immoral" under public and secular morality, so the dismissal was illegal. |

## 7. Taxation

| Case | G.R. No. | Date | Doctrine |
|---|---|---|---|
| Lutz v. Araneta | L-7859 | Dec 22, 1955 | A tax with a regulatory purpose (sugar stabilization) is valid under police power and serves a public purpose. |
| CIR v. Algue | L-28896 | Feb 17, 1988 | Taxes are the lifeblood of government, but must be collected reasonably and under law. |
| Tolentino v. Secretary of Finance (EVAT I) | 115455 | Aug 25, 1994 (Oct 30, 1995) | RA 7716 upheld. A revenue bill need only originate in the House; the Senate may propose a substitute. |
| Lung Center v. Quezon City | 144104 | Jun 29, 2004 | A charitable institution is exempt from RPT only for portions actually, directly and exclusively used for charity. |
| Abakada Guro v. Ermita (EVAT II) | 168056 | Sep 1, 2005 | RA 9337 upheld in full, including the standby authority to raise VAT to 12% (no undue delegation). |
| MIAA v. CA | 155650 | Jul 20, 2006 | MIAA is a government instrumentality, not a GOCC; airport lands are public dominion and exempt from RPT. |
| Planters Products v. Fertiphil | 166006 | Mar 14, 2008 | The LOI 1465 levy is invalid as a tax not for a public purpose (it benefited a private firm). |
| CREBA v. Romulo | 160756 | Mar 9, 2010 | MCIT and the creditable withholding tax regime on real estate sales are valid. |
| CIR v. Aichi Forging | 184823 | Oct 6, 2010 | The 120+30-day periods for VAT refunds are mandatory. |
| Diaz v. Secretary of Finance | 193007 | Jul 19, 2011 | Tollway fees are subject to VAT. |
| CIR v. San Roque Power | 187485 | Feb 12, 2013 (Oct 8, 2013) | The 120+30-day periods are mandatory and jurisdictional, subject to a BIR Ruling DA-489-03 window (Dec 10, 2003 to Oct 6, 2010). |
| Tinio v. Duterte (TRAIN) | 236118 | Jan 24, 2023 (EB) | The TRAIN Act (RA 10963) is not unconstitutional. Enrolled bill doctrine applies, and quorum objections raise internal House rules only. |
| McDonald's Phil. Realty v. CIR | 247737 | Aug 8, 2023 (EB) | The extraordinary 10-year assessment period (NIRC §222(a)) needs proven falsity or fraud plus due process; otherwise the assessment has prescribed and is void. |
| Manila Peninsula Hotel v. CIR | 229338 | Apr 17, 2024 (Div) | Item 11 of RMC 46-2008 and RMC 31-2011 are void for adding conditions not found in NIRC §108(B)(4). |
| Subic Bay Freeport Chamber of Commerce v. DOF | 266016 | Feb 4, 2025 (EB) | CREATE IRR Rule 18 §5, RR 21-2021 and RMCs 24-2022 and 49-2022 are void insofar as they limit VAT zero-rating on local purchases to registered export enterprises. |

## 8. Corporate and Commercial (incl. economic provisions of the Constitution)

| Case | G.R. No. | Date | Doctrine |
|---|---|---|---|
| Tayag v. Benguet Consolidated | L-23145 | Nov 29, 1968 | A probate court may declare stock certificates lost and order new ones issued when the foreign administrator refuses to surrender them; a corporation is a creature of the State. |
| Manila Prince Hotel v. GSIS | 122156 | Feb 3, 1997 | The Filipino First policy (Art. XII §10) is self-executing; Manila Hotel is part of national patrimony. |
| Strategic Alliance Dev't Corp. v. Radstock | 178158 | Dec 4, 2009 (EB) | The PNCC–Radstock compromise is void as a disposition of government assets prejudicial to the State. |
| Gamboa v. Teves | 176579 | Jun 28, 2011 (Oct 9, 2012) | "Capital" in Art. XII §11 means shares entitled to vote for directors; the 60–40 rule applies. |
| Narra Nickel v. Redmont | 195580 | Apr 21, 2014 | The Grandfather Rule applies when there is doubt about 60–40 Filipino ownership; the control test applies first. |
| Roy v. Herbosa | 207246 | Nov 22, 2016 | SEC MC 8 (2013) is consistent with Gamboa. |
| SEC v. 1Accountants Party-List | 246027 | Jan 28, 2025 (EB) | On a second MR, the SEC's auditor-accreditation rules (RA 8799 IRR Rule 68 ¶3; SEC MC 13-2009) are valid; the State's regulation of professions prevails. |

## 9. Administrative Law and Public Officers

| Case | G.R. No. | Date | Doctrine |
|---|---|---|---|
| Ang Tibay v. CIR | L-46496 | Feb 27, 1940 | The cardinal primary requirements of due process in administrative proceedings. |
| Ynot v. IAC | L-74457 | Mar 20, 1987 | EO 626-A (summary confiscation of carabaos) violates due process. |
| Arias v. Sandiganbayan | 81563 | Dec 19, 1989 | Heads of office may reasonably rely on subordinates (Arias doctrine). |
| Civil Liberties Union v. Executive Secretary | 83896 | Feb 22, 1991 | EO 284 is void: Cabinet members may not hold other offices except as the Constitution allows (Art. VII §13). |
| Fabian v. Desierto | 129742 | Sep 16, 1998 | RA 6770 §27 (appeal of Ombudsman administrative rulings to the SC) is invalid; such appeals go to the CA under Rule 43. |
| Pimentel v. Aguirre | 132988 | Jul 19, 2000 | The President only exercises general supervision over LGUs; AO 372 (10% IRA withholding) and AO 43 cannot be enforced against LGUs. |
| Abakada Guro v. Purisima | 166715 | Aug 14, 2008 | RA 9335 §12 (Joint Congressional Oversight Committee approval of IRR) is an unconstitutional legislative veto. |
| Gonzales v. Office of the President | 196231 | Jan 28, 2014 | RA 6770 §8(2), the President's power to remove a Deputy Ombudsman, is unconstitutional. |
| Carpio Morales v. CA (Binay) | 217126-27 | Nov 10, 2015 | The condonation doctrine is abandoned prospectively. The 2nd paragraph of RA 6770 §14 is unconstitutional, and the 1st paragraph is ineffective until adopted by the SC. |
| Republic v. Sereno | 237428 | May 11, 2018 | Quo warranto lies against an impeachable officer for ineligibility (lack of integrity from SALN lapses); Chief Justice ousted. |
| Madera v. COA | 244128 | Sep 8, 2020 | The rules on returning disallowed amounts: liability of approving and certifying officers, and of payees under solutio indebiti. |

## 10. Election Law

| Case | G.R. No. | Date | Doctrine |
|---|---|---|---|
| Bengson III v. HRET | 142840 | May 7, 2001 | Repatriation restores natural-born status. |
| Social Weather Stations v. COMELEC | 147571 | May 5, 2001 | RA 9006 §5.4 (survey blackout before elections) is an unconstitutional prior restraint. |
| Macalintal v. COMELEC | 157013 | Jul 10, 2003 | Overseas Absentee Voting Act mostly valid; JCOC approval of COMELEC rules is void (independence of COMELEC). |
| Tecson v. COMELEC | 161434 | Mar 3, 2004 | FPJ's citizenship by filiation upheld on the evidence; no false material representation. |
| BANAT v. COMELEC | 179271 | Apr 21, 2009 | Party-list formula: the 2% threshold is void as applied to additional seats, and the 20% allocation must be filled. |
| Aldaba v. COMELEC | 188078 | Jan 25, 2010 | RA 9591 (Malolos legislative district) is void; the 250,000 population requirement must be shown by official census or projection. |
| Quinto v. COMELEC | 189698 | Feb 22, 2010 | Upheld deemed-resigned rule for appointive officials who file a COC (reversing the Dec 1, 2009 decision). |
| Ang Ladlad LGBT Party v. COMELEC | 190582 | Apr 8, 2010 | Denying party-list registration on moral or religious grounds violates equal protection and non-establishment. |
| Atong Paglaum v. COMELEC | 203766 | Apr 2, 2013 | New party-list parameters: national and regional parties need not be marginalized-sector based; BANAT's exclusion of major parties abandoned. |
| Maquiling v. COMELEC | 195649 | Apr 16, 2013 | Using a foreign passport after renunciation recants the renunciation; candidate disqualified. |
| GMA Network v. COMELEC | 205357 | Sep 2, 2014 | Aggregate airtime cap (Res. 9615 §9(a)) is void. |
| Diocese of Bacolod v. COMELEC | 205728 | Jan 21, 2015 | COMELEC cannot regulate a non-candidate's speech on private property (the "Team Patay" tarpaulin). |
| 1-UTAK v. COMELEC | 206020 | Apr 14, 2015 | Ban on election posters on PUVs and transport terminals (Res. 9615 §7(g)(5)–(6)) is void. |
| Kabataan Party-List v. COMELEC | 221318 | Dec 16, 2015 | Mandatory biometrics (RA 10367) is a valid registration procedure, not a substantive qualification. |
| Poe-Llamanzares v. COMELEC | 221697 & 221698-700 | Mar 8, 2016 | Foundlings are presumed natural-born; residence counted from animus manendi. |
| David v. Senate Electoral Tribunal | 221538 | Sep 20, 2016 | Foundling presumed natural-born; SET ruling for Poe upheld. |
| Buenafe v. COMELEC | 260374 & 260426 | Jun 28, 2022 (EB) | Petitions to cancel or disqualify Marcos Jr.'s COC dismissed; COMELEC rulings affirmed. |
| Macalintal v. COMELEC (BSKE postponement) | 263590 & 263673 | Jun 27, 2023 (EB) | RA 11935 (postponing the Dec 2022 BSKE) is unconstitutional; operative fact doctrine applied. |
| St. Anthony College of Roxas City v. COMELEC | 258805 | Oct 10, 2023 (EB) | Seizure or destruction of privately owned campaign materials on private property ("Oplan Baklas") is unconstitutional. |
| Smartmatic TIM Corp. v. COMELEC | 270564 | Apr 16, 2024 (EB) | COMELEC's disqualification of Smartmatic from the 2025 procurement reversed; COMELEC must follow RA 9184 and its IRR (prospective). |
| Erice v. COMELEC | 277608 | Jul 8, 2025 (EB) | Disqualification under OEC §261(z)(11) reversed; enforcing it must respect free speech, including criticism of COMELEC. |

## 11. Environmental Law

| Case | G.R. No. | Date | Doctrine |
|---|---|---|---|
| Oposa v. Factoran | 101083 | Jul 30, 1993 | The right to a balanced and healthful ecology is self-executing; intergenerational standing for minors. |
| La Bugal-B'laan Tribal Ass'n v. Ramos | 127882 | Dec 1, 2004 (on MR) | FTAAs with foreign-owned corporations are valid; "technical or financial assistance" can include management. |
| MMDA v. Concerned Residents of Manila Bay | 171947-48 | Dec 18, 2008 | Continuing mandamus to clean up Manila Bay; agencies' duties are ministerial. |
| Boracay Foundation v. Province of Aklan | 196870 | Jun 26, 2012 | Reclamation requires proper environmental impact assessment and LGU consultation; continuing mandamus. |
| Arigo v. Swift (USS Guardian) | 206510 | Sep 16, 2014 | State immunity bars a writ of kalikasan against US officers; liberal standing in environmental suits. |
| Paje v. Casiño | 207257 | Feb 3, 2015 | Elements of the writ of kalikasan: environmental damage of a magnitude affecting two or more cities or provinces; standards on ECC amendments. |
| Resident Marine Mammals of Tañon Strait v. Reyes | 180771 | Apr 21, 2015 | Service Contract 46 is void (no general law, not signed by the President, not reported to Congress); "stewards" standing. |
| West Tower Condominium v. FPIC | 194239 | Jun 16, 2015 | Writ of kalikasan over a pipeline leak; liability and continuing reliefs. |
| ISAAA v. Greenpeace (Bt talong) | 209271 | Dec 8, 2015 → MR Jul 26, 2016 | The 2015 decision halting field trials under the precautionary principle was **set aside on MR** and the petition dismissed as moot. |
| Mosqueda v. Pilipino Banana Growers | 189185 | Aug 16, 2016 | Davao City's aerial-spraying ban (Ord. 0309-07) is void: unreasonable and violates equal protection. |
| Segovia v. Climate Change Commission | 211010 | Mar 7, 2017 | Kalikasan and continuing mandamus to force a "road sharing" policy denied; no clear legal duty violated. |
| Batan v. Mines and Geosciences Bureau (Sibuyan) | 277730 | Nov 4, 2025 (EB) | Kalikasan petition against nickel exploration denied: magnitude (two or more cities/provinces) and a real threat were not shown; forum shopping. |

## 12. Technology, Privacy and Cyber

| Case | G.R. No. | Date | Doctrine |
|---|---|---|---|
| Gaanan v. IAC | L-69809 | Oct 16, 1986 | An extension telephone is not a device covered by the Anti-Wiretapping Law (RA 4200). |
| Ramirez v. CA | 93833 | Sep 28, 1995 | RA 4200 penalizes secretly recording a private conversation even by a party to it. |
| Zulueta v. CA | 107383 | Feb 20, 1996 | Privacy of communication applies between spouses; papers taken by the wife are inadmissible. |
| Ople v. Torres | 127685 | Jul 23, 1998 | AO 308 (national computerized ID) is void: it needs a law and violates privacy. |
| Kilusang Mayo Uno v. Director-General | 167798 | Apr 19, 2006 | EO 420 (unified ID for government agencies) is valid. |
| Pollo v. Constantino-David | 181881 | Oct 18, 2011 | A work-related search of a government employee's office computer is reasonable where policy negates any expectation of privacy. |
| Disini v. Secretary of Justice | 203335 | Feb 11, 2014 (Apr 22, 2014 MR) | Cybercrime Prevention Act largely valid. Struck: §4(c)(3), §12 and §19. Online libel is valid only as to the original author. For other parts struck, see `unconstitutional-and-gaps.md` and `rules-of-court.md`. |
| Vivares v. St. Theresa's College | 202666 | Sep 29, 2014 | Writ of habeas data; the reasonable expectation of privacy on Facebook depends on privacy settings. |
| Lee v. Ilagan | 203254 | Oct 8, 2014 | Habeas data requires a nexus between the privacy violation and the right to life, liberty or security. |
| Cadajas v. People | 247348 | Nov 16, 2021 | Chat messages obtained by a private person are admissible; the exclusionary rule binds only the State. |
| Causing v. People | 258524 | Oct 11, 2023 (3rd Div); Apr 8, 2026 (EB Res.) | Cyber libel (RA 10175 §4(c)(4)) prescribes in **one year from discovery** by the offended party or authorities (RPC Arts. 90 and 91), departing from Tolentino's 15 years. The motion to quash failed because prescription needs evidence. The En Banc denied both MRs with finality in 2026. |
| Abines v. House of Representatives | 278101 | Jul 8, 2025 (EB) | Petition by social-media personalities against the House Tri-Committee's "fake news" inquiry in aid of legislation dismissed. |

---

### Appendix A — Lawphil paths read for 2022–2026 decisions (prefix `https://lawphil.net/judjuris/`)
- juri2022/jun2022/gr_260374_2022.html (Buenafe)
- juri2022/jul2022 (Montierro, from the index)
- juri2022/aug2022/gr_254208_2022.html (Casa)
- juri2023/jan2023/gr_182734_2023.html (JMSU)
- juri2023/jan2023/gr_236118_2023.html (TRAIN)
- juri2023/jun2023/gr_263590_2023.html (BSKE)
- juri2023/jul2023/gr_254753_2023.html (Deduro)
- juri2023/aug2023/gr_247737_2023.html (McDonald's)
- juri2023/oct2023/gr_258805_2023.html (St. Anthony)
- juri2023/oct2023/gr_258524_2023.html (Causing)
- juri2024/feb2024/gr_249238_2024.html (Ng)
- juri2024/apr2024/gr_241494_2024.html (Trillanes)
- juri2024/apr2024/gr_249027_2024.html (Guinto)
- juri2024/apr2024/gr_252739_2024.html (XXX v. People)
- juri2024/apr2024/gr_250763_2024.html (Westfall)
- juri2024/apr2024/gr_270564_2024.html (Smartmatic)
- juri2024/apr2024/gr_229338_2024.html (Manila Peninsula)
- juri2024/sep2024/gr_242255_2024.html and nov2024/gr_242255_2024.html (Sulu)
- juri2024/nov2024/gr_259520_2024.html (Quirit-Figarido)
- juri2025/jan2025/gr_259094_2025.html (Aquino)
- juri2025/jan2025/gr_246027_2025.html (SEC v. 1Accountants)
- juri2025/jan2025/gr_248569_2025.html (Cabutaje)
- juri2025/feb2025/gr_266016_2025.html (Subic Bay)
- juri2025/feb2025/gr_272006_2025.html (Tangarorang)
- juri2025/apr2025/gr_207118_2025.html (Barangay bingo)
- juri2025/jul2025/gr_278353_2025.html (Duterte)
- juri2025/jul2025/gr_278101_2025.html (Abines)
- juri2025/jul2025/gr_277608_2025.html (Erice)
- juri2025/sep2025/gr_02219_2025.html (BARMM districts)
- juri2025/nov2025/gr_277730_2025.html (Batan)
- juri2025/dec2025/gr_274778_2025.html (PhilHealth)
- juri2026/jan2026/pdf/gr_278353_2026.pdf (Duterte MR)
- juri2026/apr2026/gr_258524_2026.html (Causing EB)

### Appendix B — Not found / not verified (do not cite without checking)
- **Maharlika Investment Fund Act (RA 11954) challenge:** no SC decision found on Lawphil; status unverified.
- **Anti-Terrorism Act follow-ups after Calleja:** no ruling on the MRs, or on designation or proscription, was found; status unverified. Calleja itself directed the CA to draft proscription rules.
- **Same-sex unions after Falcis** (e.g., any 2025 ruling on co-ownership by same-sex partners): not found; unverified.
- **Body-worn-camera jurisprudence:** no decision found applying A.M. No. 21-06-08-SC; the rule itself is listed in the companion file.
- **Data Privacy Act (RA 10173) SC decisions:** none verified beyond the habeas data cases above.
- **Other 2026 En Banc rulings:** Lawphil's 2026 coverage is thin (Jan–Apr and Aug only). *Generillo v. Senate* (G.R. No. 278311, Apr 22, 2026) is indexed without text, so its subject is unknown.
- **Montierro v. Rickmers** (labor, said to be an En Banc 2023 ruling on disability claims): not found; only a 2015 decision under G.R. No. 210634 appears.
