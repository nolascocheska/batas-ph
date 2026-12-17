# Running a Small Business: MSMEs, Food Businesses and Online Sellers

Scope: the legal checklist for a sole proprietor or small company in the Philippines. It covers registering, local permits, taxes, hiring, what customers are owed (discounts, price tags, invoices, data), food-specific rules (sanitary permits, health certificates, FDA licensing, food safety), selling online, and collecting from customers. This guide is a hub: it gives the rule, the citation and where to read more, and leaves the depth to the topic guides it points to. As of December 2026. Statutory figures here were checked against the statutes' text with `scripts/fetch.py` on Dec. 16, 2026. Agency rules marked [verify] were not, so check the agency's current issuance.

## Contents
1. Who regulates what
2. Starting up: registration and permits
3. Taxes for small businesses
4. Hiring: what small employers must give
5. Customers: discounts, price tags, data
6. Food businesses
7. Selling online
8. Getting paid and handling disputes
9. Common traps
10. Commands to check the texts

---

## 1. Who regulates what

| Need | Office | Main law |
|---|---|---|
| Business name of a sole proprietorship | DTI | Act 3883 as amended (Business Name Law) |
| Partnership, corporation, One Person Corporation | SEC | RA 11232 (Revised Corporation Code); see `corporate-commercial-law.md` |
| Cooperative | CDA | RA 9520 |
| Barangay clearance | Barangay, applied for at the city or municipality | LGC Sec. 152(c), as amended by RA 11032 Sec. 11(f) |
| Business (mayor's) permit, zoning, sanitary permit, fire safety inspection | City or municipality's Business One-Stop Shop (BOSS); BFP | RA 9485 as amended by RA 11032; PD 856; RA 9514 |
| Tax registration, invoices, returns | BIR Revenue District Office | NIRC Secs. 236–237 as amended by EOPT (RA 11976); see `tax-law.md` |
| BMBE Certificate of Authority | DTI Negosyo Center | RA 9178; RA 10644 Sec. 5(b) |
| Employer registration and contributions | SSS, PhilHealth, Pag-IBIG | RA 11199, RA 11223, RA 9679; see `labor-law.md` |
| Labor standards (wages, 13th month, leave) | DOLE; wage orders from the regional wage boards | Labor Code; PD 851 |
| Licence to make, import or distribute food; product registration | FDA | RA 3720 as amended by RA 9711 |
| Food safety in restaurants, canteens, catering, street food | City or municipal health office | RA 10611 Sec. 15(c); PD 856 |
| Online selling | DTI (E-Commerce Bureau) | RA 11967 (Internet Transactions Act) |

## 2. Starting up: registration and permits

**Usual order** (each LGU's Citizen's Charter lists its exact steps, fees and processing times):
1. **Register the business.** A sole proprietorship registers its business name with the DTI. Using any name other than your true name on receipts and contracts without registering it is prohibited (Act 3883 Sec. 1). Partnerships and corporations, including One Person Corporations, register with the SEC; cooperatives with the CDA.
2. **Barangay clearance.** No city or municipality may issue a business permit without one (LGC Sec. 152(c)). The barangay must act within 7 working days, or the city or municipality may issue the permit anyway. Under RA 11032 Sec. 11(f), barangay clearances for business are applied for and issued at the city or municipality.
3. **Business permit at the BOSS.** LGUs must use a **single unified application form** covering local taxes, clearances, the building and zoning clearances, the sanitary permit and the BFP fire clearance (RA 9485 Sec. 11(a)–(b), as amended by RA 11032). Sanitary permits and other local clearances are issued together with the business permit (Sec. 11(d)). Business permits are valid for **one year**, renewable in the first month of the year or on the anniversary of issuance (Sec. 11(e)).
4. **BIR registration** "on or before the commencement of business" (NIRC Sec. 236(A)(2), as amended by EOPT). Register once with the Revenue District Office, then issue invoices (section 3).
5. **Employer registration** with SSS, PhilHealth and Pag-IBIG once you hire anyone (section 4).

**Deadlines the government must meet** (RA 9485 as amended by RA 11032):
- Processing time: no longer than **3 working days** for simple transactions, **7** for complex ones, and **20** for highly technical applications or activities posing danger to public health, safety, morals or policy (Sec. 9(b)(1)). It can be extended once, by the same number of days, with written notice before it lapses.
- The receiving office must tell you of any missing requirement at once, and requirements are **limited to those listed in the Citizen's Charter** (Sec. 9(a)(2)).
- **Automatic approval:** if the office fails to act on a complete, fully paid application within the processing time, it is deemed approved. The acknowledgment receipt and the official receipt for the fees then serve as the permit (Sec. 10). Renewals are automatically extended.
- The BFP must issue the Fire Safety Evaluation Clearance and the Fire Safety Inspection Certificate within **7 working days** (Sec. 12(a)).

## 3. Taxes for small businesses

Details, computations and the election rules are in `tax-law.md`. Read the amending laws for current text: Lawphil's page for the NIRC (RA 8424) is the 1997 text.

- **Invoices:** issue a registered sales or commercial invoice for each sale of **₱500 or more**, an amount adjusted every three years (NIRC Sec. 237(A), as amended by EOPT Sec. 35). Under EOPT, invoices replace official receipts for both goods and services (`tax-law.md`).
- **Income tax of an individual owner:**
  - graduated rates, which from 2023 onward start at **0% on the first ₱250,000** of taxable income (Sec. 24(A)(2)(a), as amended by TRAIN); or
  - the **8% option**: 8% of gross sales or receipts and other non-operating income **in excess of ₱250,000**, *in lieu of* the graduated rates **and** the percentage tax. This is open only if gross sales or receipts do not exceed the VAT threshold (Sec. 24(A)(2)(b), as amended by TRAIN). For how to elect it and a worked comparison, see `tax-law.md`.
- **Percentage tax:** non-VAT sellers pay **3% of gross quarterly sales or receipts**; cooperatives are exempt (Sec. 116, as amended by CREATE Sec. 13). The rate was 1% from July 1, 2020 to June 30, 2023.
- **VAT:** registration is required once gross sales for the past 12 months exceeded, or for the next 12 months are expected to exceed, the **₱3,000,000** threshold (Sec. 236(F), as amended by EOPT; threshold in Sec. 109(CC)).
- **Taxpayer size under EOPT:** **micro** means gross sales below ₱3 million, and **small** means ₱3 million to below ₱20 million (Sec. 21(b), as amended by EOPT Sec. 3). Micro and small taxpayers get reduced penalties (`tax-law.md`). Lawphil's text prints these amounts with missing zeros ("P3,000.00"), so cite them in millions.
- **Barangay Micro Business Enterprise (BMBE)** (RA 9178):
  - **who qualifies:** a business in production, processing, manufacturing, trading or services with total assets, including those bought with loans but **excluding the land**, of **not more than ₱3,000,000** (Sec. 3(a)). Licensed professionals' services are excluded.
  - **where to register:** a Certificate of Authority from the DTI through the **Negosyo Center** of the city or municipality (RA 10644 Sec. 5(b)). It is free, valid for 2 years and renewable (RA 9178 Sec. 4).
  - **income tax:** exemption from tax "for income arising from the operations of the enterprise" (Sec. 7). The text covers income tax only. Don't treat a BMBE as exempt from percentage tax, VAT, withholding or invoicing without a BIR ruling [verify current BIR rules].
  - **minimum wage:** exempt from the Minimum Wage Law, but employees keep social security and health care benefits (Sec. 8).
  - **local taxes:** LGUs are only *encouraged* to reduce or waive local taxes and fees (Sec. 7).
- **Local business tax and fees:** set by each city or municipality's revenue code within the LGC's limits (LGC Sec. 143 and following). See `elections-local-government.md` and `tax-law.md`.

## 4. Hiring: what small employers must give

Full rules, with new [old] article numbers, are in `labor-law.md`. Articles 1–129 kept their numbers in the 2015 renumbering, so the articles below are the same in old and new numbering.

| Item | Small-employer rule | Source |
|---|---|---|
| Minimum wage | Regional wage order rates (NWPC and regional wage boards) [check the current order]. Paying less needs either **BMBE registration**, or an exemption that a retail or service business regularly employing **not more than 10 workers** applies for and the Regional Board grants. Neither is automatic | Wage orders; RA 9178 Sec. 8; RA 6727 Sec. 4(c) |
| 13th month pay | Due **not later than Dec. 24** every year. MO 28 (1986) extended it to all rank-and-file employees regardless of salary | PD 851 Sec. 1; `labor-law.md` |
| Holiday pay | **Not required** in retail and service establishments regularly employing **fewer than 10 workers** | Labor Code Art. 94 |
| Service incentive leave | 5 days with pay after 1 year. **Not required** in establishments regularly employing **fewer than 10**, or where at least 5 days of paid vacation leave are already given | Art. 95 |
| Service charges (restaurants, hotels) | **100%** to covered employees other than managerial ones, distributed equally at least twice a month | Art. 96 as amended by RA 11360; `labor-law.md` |
| SSS, PhilHealth, Pag-IBIG | Mandatory whatever the business's size, including for BMBEs | `labor-law.md` |
| Food handlers | Every person employed in a food establishment needs a **health certificate** from the local health authority | PD 856 Sec. 15 |

The automatic small-establishment exemptions (fewer than 10 workers) cover only holiday pay and service incentive leave. A minimum-wage exemption has to be obtained: by BMBE registration, or by a Regional Board's approval of an application from a retail or service business regularly employing not more than 10 workers (RA 6727 Sec. 4(c)). Nothing exempts a small business from the 13th month pay or social security contributions.

## 5. Customers: discounts, price tags, data

- **Senior citizens** (RA 7432 Sec. 4(a), as amended by RA 9994):
  - **20% discount and VAT exemption** on "the utilization of services in hotels and similar lodging establishments, restaurants and recreation centers" (item 7), among other goods and services;
  - only for the senior's own use ("for the exclusive use and enjoyment or availment of the senior citizen");
  - when an item is already on promotional discount, the senior gets the promo or the 20%, **whichever is higher**, not both;
  - the establishment may claim the discount as a **tax deduction** based on the cost of goods sold or services rendered, in the same taxable year.
- **Persons with disability** (RA 7277 Sec. 32, as amended by RA 10754): **at least 20% discount and VAT exemption** on restaurant meals and other listed goods and services, for the PWD's own use. See `human-rights-social-legislation.md` for IDs, other beneficiaries such as solo parents, and the details.
- **Price tags:** no consumer product may be offered for retail sale without a price tag, label or marking showing its price, and it may not be sold above that price (Consumer Act, RA 7394 Art. 81). Arts. 82 and following set how tags are placed.
- **Price freeze:** in an area declared a disaster area, under a state of calamity or under an emergency, prices of **basic necessities** are automatically frozen at prevailing prices, unless the President declares otherwise. The freeze lasts while the condition does, but **not more than 60 days** (Price Act, RA 7581 Sec. 6). Hoarding, profiteering and cartels are separate offenses under the same Act; see `corporate-commercial-law.md`.
- **Customer data** (names, phone numbers, addresses, order history) is personal information under the Data Privacy Act. Processing needs a lawful basis such as consent or the performance of a contract (RA 10173 Sec. 12), and the data must be kept secure. See `technology-privacy-law.md`.

## 6. Food businesses

- **Sanitary permit:** no food establishment may operate for public patronage without a permit from the local health office, and the permit must be posted conspicuously. "Food establishment" means any place where food or drinks are manufactured, processed, stored, sold or served (Code on Sanitation, PD 856 Sec. 14). After a change of owner or occupant, the new occupant must have the permit noted within 14 days (Sec. 14(d)).
- **Health certificates** for everyone employed in a food establishment, issued after medical examinations and immunizations (Sec. 15). Food must come from sources approved by the local health authority (Sec. 16 and following).
- **Food Safety Act (RA 10611):**
  - food business operators must ensure that their food meets the food law and that control systems prevent, eliminate or reduce risks to consumers (Sec. 13), with specific duties in Sec. 14;
  - the **LGUs** are responsible for food safety in slaughterhouses, wet markets, supermarkets, school canteens, **restaurants, catering establishments**, water refilling stations and street food, including ambulant vending (Sec. 15(c)).
- **FDA licensing** (RA 3720 Sec. 11, as amended by RA 9711). Prohibited acts include:
  - the manufacture, importation, exportation, transfer or distribution of food without a **License to Operate** from the FDA (Sec. 11(k));
  - making, selling, distributing or advertising a health product that requires registration but is not registered (Sec. 11(j)). Food is a health product under RA 9711.

  An eatery serving meals is regulated mainly by the LGU (sanitary permit). A business that makes, packs or distributes processed food for others to sell falls under FDA licensing. Which products need a Certificate of Product Registration, and the labeling and nutrition-facts rules for prepackaged food, are set by FDA issuances [verify the current FDA circulars before advising]. Never describe a product as "FDA approved" unless it has an FDA registration for that product.

## 7. Selling online

- **Internet Transactions Act (RA 11967):** covers business-to-business and business-to-consumer internet transactions within the DTI's mandate (Sec. 3), and creates the DTI's E-Commerce Bureau.
  - Before listing a merchant, e-marketplaces must require its name with a government ID (or business registration documents), its address and its contact details, and keep a verified list (Sec. 21(b)–(c)).
  - The DTI keeps an Online Business Database (Sec. 10) and can issue compliance orders, takedown orders and blacklisting (Secs. 14–16).
  - Consumer remedies and online dispute resolution: Secs. 17–20.
- **No separate rulebook for online sellers.** Selling online is still doing business: the same DTI or SEC registration, BIR registration (NIRC Sec. 236 covers "every person subject to any internal revenue tax"), invoicing and, for food, the sanitary and FDA rules above all apply. The local permit is generally where the business is based [check the LGU].
- **Withholding by platforms:** BIR rules require e-marketplace operators and digital financial services providers to withhold creditable tax on remittances to online sellers (RR 16-2023) [verify the current rate, base, thresholds and effectivity with the BIR].
- More on e-commerce, consumer protection online and scams: `technology-privacy-law.md` and `corporate-commercial-law.md`.

## 8. Getting paid and handling disputes

- **Small claims:** money claims up to **₱1,000,000**, excluding interest and costs, go to the first-level courts under the Rules on Expedited Procedures (A.M. No. 08-8-7-SC, effective Apr. 11, 2022). Lawyers aren't needed, and the decision is final and unappealable (`rules-of-court.md` §2D).
- **Barangay conciliation first** when both parties live in the same city or municipality (LGC Secs. 408–412). Skipping it gets the case dismissed (`criminal-law.md`, `legal-system.md`).
- **Bounced checks:** BP 22, and possibly estafa (`criminal-law.md`).
- **Demand letter:** template in `drafting-templates.md`. Send one before suing; it also fixes the date from which interest runs.
- **Disputes with a customer** about defective goods: the Consumer Act's warranty rules and the DTI's consumer complaint process (`corporate-commercial-law.md`).

## 9. Common traps

- **Treating a BMBE as fully tax-free.** The statute exempts income tax on operating income. Percentage tax or VAT, invoicing, and SSS, PhilHealth and Pag-IBIG still apply.
- **Applying the "fewer than 10 workers" exemption to everything.** It covers holiday pay and SIL only, not the 13th month pay or contributions. Paying below the minimum wage needs BMBE registration (RA 9178 Sec. 8) or a Regional Board's approved exemption for a retail or service business with not more than 10 workers (RA 6727 Sec. 4(c)). Note "not more than 10" there versus "fewer than 10" in Arts. 94–95.
- **Quoting tax rates from Lawphil's NIRC page.** That page is the 1997 text. Use TRAIN (RA 10963), CREATE (RA 11534), EOPT (RA 11976) and CREATE MORE (RA 12066) for the current wording.
- **Stacking discounts.** A senior or PWD gets the statutory discount or the store's promo, whichever is higher (RA 9994).
- **Extra permit requirements.** Requirements not listed in the LGU's Citizen's Charter can't be demanded (RA 9485 Sec. 9(a)(2) as amended). A complete, paid application not acted on in time is deemed approved (Sec. 10).
- **Assuming the old ₱25 or ₱100 receipt threshold.** EOPT made it ₱500, with official receipts replaced by invoices.
- **"FDA approved" labels.** FDA licensing applies to the establishment (License to Operate) and registration to the product. Say which one the business actually holds.
- **Wage orders change yearly.** Always check the current regional wage order before stating a minimum wage figure.

## 10. Commands to check the texts

```bash
python3 scripts/fetch.py ra 11032 --section 9,10,11        # EODB: processing times, automatic approval, BOSS
python3 scripts/fetch.py ra 7160 --section 152             # barangay clearance (152(c))
python3 scripts/fetch.py ra 11976 --section 3,34,35        # EOPT: taxpayer size, registration, invoices
python3 scripts/fetch.py ra 10963 --find "eight percent"   # TRAIN: 8% option, rates
python3 scripts/fetch.py ra 11534 --section 13             # CREATE: percentage tax (Sec. 116)
python3 scripts/fetch.py ra 9178 --section 3,4,7,8         # BMBE
python3 scripts/fetch.py ra 10644 --section 5              # Negosyo Centers; BMBE certificate
python3 scripts/fetch.py pd 851 --section 1                # 13th month pay
python3 scripts/fetch.py ra 6727 --section 4               # wage-order exemption for small retail/service firms
python3 scripts/fetch.py pd 442 --article 94,95,96         # holiday pay, SIL, service charges (same numbers old/new)
python3 scripts/fetch.py ra 9994 --section 4               # senior citizen privileges
python3 scripts/fetch.py ra 10754 --section 1              # PWD discount and VAT exemption
python3 scripts/fetch.py ra 7394 --article 81              # price tags
python3 scripts/fetch.py ra 7581 --section 6               # automatic price control
python3 scripts/fetch.py pd 856 --section 14,15            # sanitary permit, health certificates
python3 scripts/fetch.py ra 10611 --section 13,14,15       # Food Safety Act duties
python3 scripts/fetch.py ra 9711 --find "License to Operate" # FDA prohibited acts
python3 scripts/fetch.py ra 11967 --toc                    # Internet Transactions Act
```
