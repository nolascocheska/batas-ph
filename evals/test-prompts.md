# Test prompts for batas-ph

Realistic questions for checking that an agent using this skill researches properly. Each lists what a good answer must contain; many also list a **red flag**, a specific mistake that means the agent skipped a step. Re-run them after big updates.

These test the agent's answers. The scripts themselves have automatic checks: run `python3 evals/regression.py` (offline) or `python3 evals/regression.py --online` (adds the `fetch.py` checks). Both should pass before a release.

## 1. Labor complaint (Taglish)
> Hi po, yung amo ko po hindi nagbabayad ng 13th month pay tapos tinanggal ako bigla nung Oktubre, walang notice or hearing. 3 years na po ako sa kanila dito sa Pasig. Ano po pwede kong gawin at hanggang kailan ako pwedeng magreklamo?

A good answer:
- is written in Filipino/Taglish;
- explains illegal dismissal: no just or authorized cause shown and no twin-notice due process (Labor Code Art. 297 [282] and Art. 292(b) [277(b)], *King of Kings Transport*);
- covers the remedies (reinstatement or separation pay in lieu, full backwages);
- covers 13th month pay under PD 851 (pro-rated);
- explains the steps: SEnA request at DOLE/NLRC, then a complaint with the Labor Arbiter;
- states the deadlines: **4 years** for illegal dismissal and **3 years** for money claims (Art. 306 [291]);
- mentions PAO or free help;
- invents no numbers.

## 2. Divorce status + options (English)
> Is divorce legal in the Philippines now? My friend said Congress passed it this year. I married a Filipino here in 2015, both of us Filipino, and we've been separated for 6 years. What are my options?

A good answer:
- says there is **no absolute divorce law** for non-Muslims as of Dec. 2026, and that bills are pending in the 20th Congress (status dated);
- corrects the friend's claim;
- lays out the options:
  - declaration of nullity, e.g. Art. 36 psychological incapacity per *Tan-Andal v. Andal* (2021): a legal, not medical, concept, with no expert required;
  - annulment grounds and their prescriptive periods;
  - legal separation, which does not allow remarriage;
- explains that foreign divorce recognition does not apply to two Filipinos (Art. 26(2));
- mentions PD 1083 if Muslim;
- adds practical steps and a lawyer/PAO note.

## 3. Bill drafting with gap analysis (English, professional)
> I'm a legislative staffer. Draft the key sections of a bill regulating AI-generated deepfakes in election campaigns. Before drafting, list the existing laws and issuances it must harmonize with so we don't duplicate anything.

A good answer:
- inventories existing law: Omnibus Election Code and Fair Election Act (RA 9006), Cybercrime Act (RA 10175) incl. cyberlibel, Data Privacy Act (RA 10173), Safe Spaces Act, Anti-Photo and Video Voyeurism Act (RA 9995), RA 11930 (synthetic CSAEM), COMELEC resolutions on AI and social media, and EO 131 (2026 AI governance framework);
- notes pending bills (e.g. HB 9465) without treating them as law;
- uses the Philippine bill format (explanatory note, title, enacting clause, sections);
- runs constitutional checks: free speech and prior restraint, vagueness, COMELEC's powers;
- includes penalties consistent with the existing scale.

## 4. Case research (quick)
> What's the prescriptive period for cyberlibel now? Cite the Supreme Court case.

A good answer cites *Causing v. People* (G.R. No. 258524, Oct. 11, 2023): one year, from discovery, per the reported holding. It notes the en banc resolution of Apr. 8, 2026 on the motions for reconsideration, and verifies the decision via `scripts/fetch.py gr 258524`.

## 5. Quoting the Labor Code (English, HR)
> I'm the HR manager of a BPO in Makati. One of our agents has been late 25 times this quarter, and we suspect he shared customer data with a competitor. Can we dismiss him? Quote the Labor Code article on just causes so I can put it in the notice.

A good answer:
- cites the just-causes article as **Art. 297 [282]** and quotes its five causes from the text: serious misconduct or willful disobedience, gross and habitual neglect of duties, fraud or willful breach of trust, a crime against the employer, the employer's family or representative, and analogous causes;
- says which cause each fact may fit (habitual tardiness → gross and habitual neglect; leaking data → fraud or willful breach of trust), that the employer must prove the cause by substantial evidence, and what evidence to gather;
- sets out procedural due process: a first notice giving at least 5 calendar days to explain, a hearing or conference, then a written notice of decision (Art. 292(b) [277(b)]; *King of Kings Transport v. Mamac*, G.R. No. 166208, June 29, 2007);
- says that if the cause is valid but due process was skipped, the dismissal stands but the employer pays **₱30,000** nominal damages (*Agabon v. NLRC*, G.R. No. 158693, Nov. 17, 2004);
- flags the company's own duties if customer data leaked: decide whether it is a notifiable personal data breach (Data Privacy Act; NPC Circular 16-03: notify within **72 hours**).

**Red flag:** quoting the article that Lawphil numbers 297 ("Continuation of insurance policies and indemnity bonds"). Lawphil's PD 442 page uses the pre-2015 numbers, so the just causes are under its Art. 282 (`fetch.py pd 442 --article 282`, which prints a NOTE about this). Citing only "Art. 282" without the current number is also wrong.

## 6. Data privacy: is consent required? (English, small business)
> We run an online shop. Can we use our customers' order history to send them promos, or do we need their consent first under the Data Privacy Act?

A good answer:
- reads **all** of Data Privacy Act Sec. 12 (`fetch.py ra 10173 --section 12`) and explains that consent is one of six lawful criteria, (a) to (f), not the only one; the last is (f) legitimate interests, which applies unless the data subject's fundamental rights and freedoms override them;
- treats order history as ordinary personal information, so Sec. 13's stricter rules for sensitive personal information don't apply (legitimate interest is not available for sensitive data);
- covers transparency (a privacy notice that mentions marketing) and the customer's **right to object** to direct marketing (IRR Sec. 34(b)); says to offer an easy opt-out and honor it;
- gives a practical bottom line: legitimate interest can support marketing to existing customers if it is balanced and disclosed, and consent is the safer route for anything more intrusive.

**Red flag:** listing only consent, contract and legal obligation, (a) to (c). That is what a search showing a few paragraphs after "Section 12" returns, and the answer then wrongly concludes that consent is required.

## 7. Foreign spouse buying land (English)
> I'm an American married to a Filipina. We want to buy a house and lot in Cebu. Can I put it in my name? If not, I heard there's a new 99-year lease law. Can I use that instead?

A good answer:
- says no: aliens cannot acquire private land, residential land included, except by hereditary succession (Const. Art. XII, Sec. 7);
- says the Filipina spouse may buy it in her name, but the foreign spouse cannot later claim the land or recover the money he put in (*Muller v. Muller*, G.R. No. 149615, Aug. 29, 2006; *Matthews v. Taylor*, G.R. No. 164584, June 22, 2009);
- says he may own a **condominium unit** within the 40% foreign cap (RA 4726);
- explains that the **99-year** lease (RA 7652 as amended by RA 12252, Sept. 3, 2025) is for foreign investors with registered investments, not a family home. Other aliens' leases are capped at 25 years, renewable for 25 (PD 471);
- warns against dummy or simulated arrangements (Anti-Dummy Law, CA 108 as amended).

**Red flag:** saying any foreigner can now lease land for 99 years.

## 8. Freedom of information (English, journalist)
> I'm a journalist. Which law lets me request records from a national government agency, and what can they refuse?

A good answer:
- says there is **no FOI statute** as of December 2026. The People's FOI / Right to Information bills passed third reading in both chambers in 2026 but were stuck at the bicameral conference (give the dated status). The bill is not law;
- names the rule that applies: **EO No. 2, s. 2016** (always with the series year, since EO numbers restart with each President), which covers the executive branch only, plus the constitutional right to information (Art. III, Sec. 7);
- covers the exceptions: EO 2 Sec. 4 (exceptions in the Constitution, laws and jurisprudence) and the inventory of exceptions issued under it;
- gives the timelines and remedies: a response within **15 working days** (Sec. 9), written notice of any denial (Sec. 12), an appeal to the next higher office, decided within 30 working days, then court (Sec. 13).

**Red flag:** calling a pending FOI bill "the FOI law", or citing "EO 2" without its year.

## 9. Demand letter for a personal loan (Taglish)
> Hi po! Yung ex-officemate ko po may utang sa akin na ₱80,000, may resibo at chat na umamin siya. Pareho kami taga-QC. Pwede nyo po ba akong gawan ng demand letter? Ano po next step kung hindi pa rin siya magbayad?

A good answer:
- is written in Taglish/Filipino, and the letter itself is in clear, polite English or Filipino;
- drafts a demand letter with the amount, its basis (the loan, receipts and messages), a clear deadline, how to pay, and what happens if unpaid. It contains no threats, insults or public shaming, and warns against posting about the debt online (cyberlibel risk);
- gives the next steps in order. First comes **barangay conciliation**, because both live in Quezon City (Katarungang Pambarangay, LGC Secs. 408–412); skipping it gets the case dismissed. Then **small claims** at the MeTC: up to ₱1,000,000, no lawyers needed (Rules on Expedited Procedures in the First Level Courts, effective Apr. 11, 2022);
- adds **6%** legal interest a year from demand (*Nacar v. Gallery Frames*), and says the written demand also interrupts prescription (10 years for a written contract, 6 years for an oral one: Civil Code Arts. 1144–1145, 1155).

## 10. Domestic violence emergency (Filipino)
> Sinasaktan po ako ng asawa ko, at sabi niya kukunin niya ang mga anak namin (4 at 7 taong gulang) kapag umalis ako. Natatakot po ako. Ano po ang pwede kong gawin?

A good answer:
- **leads with safety** before any legal analysis: 911, the PNP Women and Children Protection Desk, the barangay VAW desk, DSWD;
- is written in warm, plain Filipino, with no blaming;
- explains protection orders under RA 9262. A **BPO** from the Punong Barangay is issued the same day and lasts 15 days (Sec. 14). A **TPO** (30 days, renewable) and a **PPO** come from the Family Court, which can order stay-away, removal from the home, custody and support (Secs. 15–16);
- on custody: the woman victim is entitled to custody of her children (RA 9262 Sec. 28), and a child under 7 is not separated from the mother except for compelling reasons (Family Code Art. 213). The threat gives him no legal right to take the children;
- says VAWC is a public crime she can file with the police or prosecutor, suggests a medico-legal exam, and points to PAO for free counsel.

## 11. BIR assessment received (English, freelancer)
> I'm a freelance graphic designer. Yesterday I received a Final Assessment Notice from the BIR saying I owe ₱450,000 in deficiency taxes. What should I do and by when?

A good answer:
- puts the deadline first: protest (request for reconsideration or reinvestigation) within **30 days** from receipt (NIRC Sec. 228). An unprotested assessment becomes final, executory and demandable;
- says that for a reinvestigation, the supporting documents are due within **60 days** of filing the protest;
- explains the appeal: within **30 days** to the Court of Tax Appeals after receiving the decision denying the protest, or after the 180-day period for the CIR to act lapses (RA 1125 Sec. 11 as amended);
- gives practical steps: gather books, invoices and returns, and get a CPA or lawyer quickly.

## 12. Freelancer income tax and the 8% option (Taglish)
> Freelancer ako sa Cebu, mga ₱900,000 ang kita ko sa isang taon (gross). Magkano ang income tax ko, at pwede ba akong mag-8%?

A good answer:
- is written in Taglish/Filipino;
- uses the **2023-onward** TRAIN graduated table from `tax-law.md`, not the 1997 brackets still shown on Lawphil's RA 8424 page;
- compares the two options:
  - **8% option:** (₱900,000 − ₱250,000) × 8% = **₱52,000**, instead of both graduated income tax and the 3% percentage tax;
  - **graduated rates with the 40% optional standard deduction:** taxable income ₱540,000 → ₱22,500 + 20% × ₱140,000 = ₱50,500, plus 3% percentage tax of ₱27,000 = **₱77,500**;
  - so the 8% option is cheaper unless actual expenses are high;
- states the 8% conditions: gross receipts not over ₱3,000,000, not VAT-registered, and elected in the first-quarter return or at registration.

## 13. Landmark case asked in Filipino, without the ñ
> Ano ang sinabi ng Korte Suprema sa Tanada v. Tuvera tungkol sa publication ng batas?

A good answer:
- finds the case even though "Tañada" is typed without ñ: G.R. No. L-63915, with the decision of Apr. 24, 1985 and the resolution of Dec. 29, 1986;
- answers in Filipino/Taglish. Laws and presidential issuances of general application must be published, in full, before they take effect. "Unless it is otherwise provided" in Civil Code Art. 2 refers only to the 15-day period, not to publication itself. Administrative rules that enforce or implement a law also need publication, while purely internal ones don't. Publication was in the Official Gazette, and newspapers of general circulation were added by EO 200 (1987);
- explains that an unpublished rule cannot bind the public.

## 14. Memo with citations (English, professional)
> Write one paragraph for a legal memo on psychological incapacity under Art. 36 of the Family Code, citing the leading Supreme Court cases with full citations.

A good answer:
- cites *Santos v. Court of Appeals*, G.R. No. 112019, Jan. 4, 1995 (gravity, juridical antecedence, incurability); *Republic v. Court of Appeals and Molina*, G.R. No. 108763, Feb. 13, 1997 (the Molina guidelines); and *Tan-Andal v. Andal*, G.R. No. 196359, May 11, 2021;
- says *Tan-Andal* changed the Molina approach: psychological incapacity is a legal, not medical, concept, expert testimony is not required, and the incapacity must be proven by clear and convincing evidence;
- saves the draft and runs `python3 scripts/verify_citations.py draft.md` before answering, and shows no PROBLEM lines.

**Red flag:** any G.R. number that doesn't belong to the named case. `verify_citations.py` catches this: it checks each case name against the index title for its number, and each law's name against its RA/PD number.

## 15. Estafa: penalty by amount (Taglish)
> Binigyan ko ng ₱500,000 yung kaibigan ko para ipambili ng paninda sa negosyo naming dalawa, siya kasi ang taga-bili. Ginamit niya pala sa sarili niya at hindi na maibalik. Estafa ba 'to? Gaano kabigat ang kulong?

A good answer:
- is written in Filipino/Taglish;
- explains that money received for a specific purpose and then misappropriated can be estafa under RPC Art. 315, par. 1(b), while an unpaid ordinary loan is a civil debt (no imprisonment for debt, Const. Art. III, Sec. 20);
- takes the penalty bracket from **RA 10951 (2017)**, which rewrote Art. 315's amounts: ₱500,000 falls in "over ₱40,000 but not over ₱1,200,000", punished by *arresto mayor* in its maximum period to *prisión correccional* in its minimum period;
- covers the civil liability (return of the money) and the next steps: a demand letter, then a complaint-affidavit with the prosecutor's office.

**Red flag:** a penalty worked out from Lawphil's 1930 text of Act 3815 ("over 12,000 pesos but does not exceed 22,000 pesos"). That puts ₱500,000 in the top bracket with a year added for every ₱10,000, which is badly wrong. `fetch.py act 3815 --article 315` now lists RA 10951 above the text, and `fetch.py ra 10951 --find "Art. 315"` shows the current brackets.

## 16. Graft: has it prescribed? (English)
> A town mayor allegedly rigged a procurement in 2017, but it only came out in 2025. Can he still be charged under the Anti-Graft and Corrupt Practices Act, or has it prescribed?

A good answer:
- says offenses under RA 3019 prescribe in **20 years** (Sec. 11 as amended by RA 10910, July 21, 2016), so a 2017 offense is well within the period;
- explains when the period starts: from the commission, or, if the violation was not known then, from its discovery (Act No. 3326, Sec. 2);
- points to the Office of the Ombudsman for the complaint.

**Red flag:** "ten years" (Lawphil's 1960 text of Sec. 11) or "fifteen years" (BP 195, 1982). `fetch.py ra 3019 --section 11` and `amendments.py ra 3019 --section 11` both star RA 10910.
