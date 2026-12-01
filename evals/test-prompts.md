# Test prompts for batas-ph

Realistic questions for checking that an agent using this skill researches properly. Each lists what a good answer must contain. Re-run them after big updates.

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
