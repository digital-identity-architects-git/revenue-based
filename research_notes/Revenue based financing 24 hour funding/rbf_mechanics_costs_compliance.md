# Revenue-Based Financing (RBF) with 24-Hour Funding: Mechanics, Costs, Qualification, Vetting, and Speed-Claim Compliance (US, researched 2026-12-15)

> Research notes, not legal advice. **[ATTORNEY REVIEW]** marks items that need counsel sign-off.
> These notes build on two earlier files and do not repeat their work: `../Business loan requirements page/alternative_funding_benchmarks.md` (factor-to-APR tables, competitor terms, SMART Box, early payoff) and `../Business loan requirements page/marketing_compliance.md` (state CFD laws CA/NY/TX/VA/UT/GA/CT/KS/MO/LA/FL, FTC MCA cases RCG/Yellowstone/Richmond/Seek, NY AG Yellowstone $1.065B, TCPA, 1071). Cite those files for those topics.
> **Method limits:** in this session, direct fetches failed for ftc.gov, investopedia.com, bankrate.com, dfpi.ca.gov, npr.org and lightercapital.com because those hosts are not on the session's network allowlist. Findings below come from search-result summaries of those pages. Confirm the quoted text on the primary page before publishing. All APR and term math is the researcher's own, done in Python (`/tmp/claude-0/s/951766896719/scratchpad/rbf.py`), and needs no web source.

## 1. Definitions: true RBF vs. merchant cash advance vs. short-term loan; typical revenue share and caps

### Takeaway
True RBF advances a lump sum. The business repays a fixed **percentage of revenue**, typically **2–10% of monthly revenue** (some sources say up to 15%), until it has paid a **repayment cap**, typically **1.3x–2.0x** the amount funded (some sources say up to 3x). Payments are usually monthly, and the term floats with sales. In an MCA, the funder buys future receivables at a factor rate (about 1.1–1.5), usually collected by **daily or weekly** debit or a holdback of card sales. A short-term loan has a fixed principal, a fixed schedule and an APR. In practice, many MCA providers market their product as "revenue-based financing," so the label alone tells a borrower very little.

### Cited Findings
- RBF terms: "revenue share" is the % of monthly revenue paid to the funder, typically 2%–10%. The "repayment cap" is a multiple of the advance, often 1.3x–3x (another source says 1.3–2.5x). Payments stop when the cap is reached. Some agreements add a maturity date, when the unpaid cap balance can come due. — [Shopify blog, Revenue-based financing](https://www.shopify.com/blog/revenue-based-financing); [Wefunder, revenue share agreements](https://wefunder.com/articles/how-does-a-revenue-share-agreement-work); [NerdWallet RBF explainer](https://www.nerdwallet.com/business/loans/learn/revenue-based-financing) (all via search summary, 2026-12-15)
- Illustration from the sources: $100,000 at a 1.4x cap and 5% share means $140,000 owed in total. At $80k of monthly revenue the payment is $4,000. If revenue drops to $40k, the payment is $2,000. A 1.4x cap "does not mean a 40% annual percentage rate." — [Shopify blog](https://www.shopify.com/blog/revenue-based-financing) / [DigitalOcean RBF article](https://www.digitalocean.com/resources/articles/revenue-based-financing) (via search summary)
- The contract's **definition of revenue** matters. Whether one-time sales, usage fees or FX effects count changes what the business pays. — same search summary (Shopify/Finder/re-cap)
- Lighter Capital, a SaaS-focused RBF lender, reportedly takes **2%–8%** of revenue until the cap is reached. Its FAQ reportedly puts the cap at **1.3x–1.5x** depending on business health and stage. An older TechCrunch example: about 1.35x for a 3-year deal and about 1.8x for a 5-year deal. — [Capchase review of Lighter](https://capchase.com/blog/lighter-capital-review); [Founderpath comparison](https://founderpath.com/compare/founderpath-vs-lighter-capital); [TechCrunch 2016](https://techcrunch.com/2016/07/20/lighter-capital-takes-a-different-approach-to-startup-financing/amp/) (competitor and secondary sources; Lighter's glossary page [lightercapital.com/glossary/repayment-cap](https://lightercapital.com/glossary/repayment-cap) could not be fetched)
- A general market description: RBF is "typically 2-8% until they hit a repayment cap (1.35x-2.0x principal)." — [Angel Investors Network 2026](https://angelinvestorsnetwork.com/alternative-investments/revenue-based-financing-accredited-investors-explained-2026)
- RBF is usually **monthly**, while an MCA is typically **daily or weekly**. One vendor comparison puts effective APRs at **15%–40% for RBF** and **70%–150%+ for MCAs**. That is one vendor's claim, not a market statistic. Sources also note that lenders use "RBF," "MCA" and "AR financing" interchangeably. — [Onramp Funds, RBF vs MCA](https://www.onrampfunds.com/resources/revenue-based-financing-vs-merchant-cash-advance); [Altline/Sobanco](https://altline.sobanco.com/mca-vs-revenue-based-financing/); [Crestmont, RBF vs MCA](https://www.crestmontcapital.com/blog/revenue-based-financing-vs-merchant-cash-advance) (vendor content)
- MCAs are generally structured as purchases of future receivables, not loans, so most lending laws and licensing do not apply. — [NPR, Feb 9 2026](https://www.npr.org/2026/02/09/nx-s1-5628425/shark-tank-tariffs-loans-cash-advance) (via search summary); see also NY recharacterization factors (reconciliation, finite term, recourse) in `marketing_compliance.md` §1
- Platform "RBF-like" products: Square, Shopify Capital and PayPal Working Capital charge a single fixed fee repaid as a % of platform sales, with minimum-payment rules (for example, Square requires at least 1/18 of the balance every 60 days, with an 18-month max). — see `alternative_funding_benchmarks.md` §1, which cites official Square/Shopify/PayPal pages
- Regulators use product-neutral terms: "sales-based financing" (TX, VA, NY, CA) and "revenue-based financing transaction" (LA). — `marketing_compliance.md` §1–2
- CFPB status, May 2026: the amended Section 1071 rule (effective June 30, 2026; compliance Jan 1, 2028) **excludes MCAs**. The CFPB withdrew its 2023 position that all MCAs are "credit" under ECOA but did not resolve the question, saying some MCAs "involve debt... and are loans." — [Goodwin, May 2026](https://www.goodwinlaw.com/en/insights/publications/2026/05/alerts-finance-fs-cfpb-retracts-position-cash-advances); [Mayer Brown, May 2026](https://www.mayerbrown.com/en/insights/publications/2026/05/cfpb-issues-final-section-1071-rule-on-small-business-lending-data-collection); [GT Law](https://www.gtlaw.com/en/insights/2026/5/cfpb-final-rule-narrows-small-business-lending-data-collection-requirements)

### Inferences
- A suggested definitions table for the page:

| | True RBF | Merchant cash advance | Short-term loan |
|---|---|---|---|
| What it is | Advance repaid from a % of revenue | Purchase of future receivables | Loan of principal |
| Cost quoted as | Repayment cap (≈1.3–2.0x) | Factor rate (≈1.1–1.5) | APR / interest + fees |
| Payment | % of monthly revenue (≈2–10%), varies with sales | Daily/weekly holdback or fixed ACH (may be reconciled) | Fixed daily/weekly/monthly |
| Term | Floats with revenue | Estimated | Fixed |
| Typical users | Recurring-revenue / e-commerce / SaaS | Card-heavy or deposit-heavy SMBs, lower credit | Businesses with credit and time in business |

- **Honesty point for a "24-hour RBF" page:** most products that fund within 24 hours are MCA-style. They use a factor rate with fixed daily or weekly debits and a cost of about 1.15–1.5x, not a monthly 2–8% revenue share. The page should not describe fixed-daily-debit MCAs as "true RBF." If the offer is the earlier "$150/day" product, it is MCA or sales-based financing in structure. **[ATTORNEY REVIEW]** for product naming (recharacterization and UDAP).

### Gaps
- No primary regulator definition of "true RBF" exists. Industry ranges come from vendor and secondary sources and disagree (2–10% vs. 5–15% share; 1.3–2.0x vs. up to 3x cap).
- Lighter Capital's current FAQ terms could not be fetched directly.

## 2. Worked cost examples (fixed-payment factor example verified; %-of-revenue RBF with variable term)

### Takeaway
The brief's example checks out: **$20,000 funded, $27,000 payback, $150 per business day = 180 payments ≈ 36 weeks ≈ 8.6 months, factor 1.35, $7,000 cost, estimated APR ≈ 88%** (IRR method, 252 business days/year). For true %-of-revenue RBF, the same 1.35x cap costs **less APR when sales are slow** and **more APR when sales are strong**, because the fixed dollar cost is paid back faster. This is the opposite of what many borrowers expect.

### Cited Findings (researcher's calculations unless linked)
**A. Fixed daily-payment (MCA-style) example (verified)**
- 27,000 / 20,000 = 1.35 factor. 27,000 / 150 = **180 payments**. At 5 per week that is 36 weeks, or about 8.57 months at 21 business days per month.
- IRR-based APR = **88.3%** (×252), **91.1%** (×260). Effective annual rate is about 141%. Simple annualized cost (35% / 0.714 years) is only 49%, which understates the true cost.
- If the funder deducts fees from the advance, APR rises: about 96% with a 2.5% fee and about 105% with a 5% fee. — matches `alternative_funding_benchmarks.md` §2
- Third-party plausibility check: $50k at a 1.3 factor over about 7 months ≈ 90.9% APR. — [Loans Canada MCA calculator](https://loanscanada.ca/business/merchant-cash-advance-calculator/)
- Full grid (1.15x–1.5x, 4–24 months, roughly 14%–260% APR) is in `alternative_funding_benchmarks.md` §2.

**B. %-of-revenue RBF with a variable term (new): $20,000 advance, 1.35x cap ($27,000), 8% of monthly revenue, monthly remittance**

| Revenue scenario | First payment | Months to repay cap | Est. APR (IRR ×12) |
|---|---|---|---|
| Strong: $45,000/mo | $3,600 | 8 | **≈91%** |
| Growing: $30k/mo, +3%/mo | $2,400 | 10 | ≈68% |
| Flat: $30,000/mo | $2,400 | 12 (11 full + partial) | **≈63%** |
| Down 25%: $22,500/mo | $1,800 | 15 | ≈48% |

**C. Cap sensitivity: $20,000 advance, 5% of $40,000/month = $2,000/month**
- 1.15x cap ($23,000): about 12 months, APR ≈ **28%**.
- 1.5x cap ($30,000): 15 months, APR ≈ **67%**.

- These sources support the method of converting a factor or cap to an annualized rate to compare offers. — [NerdWallet factor rate](https://www.nerdwallet.com/business/loans/learn/factor-rate); [Nav MCA APR calculator](https://www.nav.com/business-loan-calculators/merchant-cash-advance-apr-calculator/)
- California DFPI and NY regulations already require an **estimated APR** for sales-based financing offers. NY allows a "historical" or "opt-in" projected-sales method. — `marketing_compliance.md` §2

### Inferences
- Page copy: "With revenue-based financing, your total dollar cost is fixed by the cap. Paying faster raises the effective APR and paying slower lowers it. Compare offers on total dollars repaid, on estimated APR, and on what happens if sales drop."
- Label every example "Illustrative only." State the assumptions: business-day debits, no fees, and the revenue path used. Show amount funded, net proceeds, total repayment, dollar cost, payment amount and frequency, number of payments or estimated term, and estimated APR.
- Affordability check worth showing: $150/day × 21 business days = $3,150/month, about 21% of $15k gross monthly revenue. A typical true-RBF share of 2–10% would be much lighter. (Calculation)

### Gaps
- No public dataset of realized APRs across RBF or MCA providers. California's AB 2116 broker APR posting (from 2028) may eventually provide one.

## 3. Pros/cons, who qualifies, and the pre-funding checklist (how to get funded in 24 hours; why funding gets delayed)

### Takeaway
Same-day or next-day funding usually depends on three things: a **complete, machine-readable document package on day one**, an **underwriting decision early in the business day**, and **bank rails**. On rails: a standard ACH credit is available the next banking day, Same Day ACH requires meeting the earlier Fed/ODFI windows, and a wire is same-day if sent before the bank's cutoff. Lender blogs say most delays come from incomplete or stale documents rather than credit problems. That claim is plausible but comes from interested sources.

### Cited Findings
**Who qualifies (MCA-style fast funding)**
- Typical boxes: 500–550+ FICO; $10k–$20k monthly revenue; 3–12 months in business. Platform products (Square, Shopify, PayPal) underwrite on platform sales instead of FICO. — `alternative_funding_benchmarks.md` §1
- True RBF lenders (SaaS-focused) generally want recurring revenue and growth. Lighter Capital and others are described as serving businesses with established recurring revenue; no specific minimum was verified this session. — [Capchase on Lighter](https://capchase.com/blog/lighter-capital-review) (secondary)

**Document checklist (lender and broker sources; consistent across them)**
- Government photo ID (driver's license or state ID) for each owner.
- **3–6 months of business bank statements** as original PDFs downloaded from the bank. Screenshots or images "require manual review, which can add hours or a full day."
- **Voided check** (or a bank letter confirming account and routing number) for the **same account** that appears on the statements. That account receives the funds and is the one debited.
- Proof of business ownership or entity (articles, EIN letter); sometimes a P&L. Tax returns are typically requested only for larger advances.
- — [Crestmont, documents that speed up same-day funding](https://www.crestmontcapital.com/blog/what-documents-speed-up-same-day-funding); [United Capital Source checklist 2026](https://www.unitedcapitalsource.com/blog/working-capital-loan-checklist/); [UCS, how to apply for an MCA 2026](https://www.unitedcapitalsource.com/blog/apply-merchant-cash-advance/); [Lendio, documents needed](https://www.lendio.com/blog/documents-needed-small-business-financing) (all vendor content)
- Tax-lien and IRS-debt checks: funders use IRS Form 8821 and 4506-C transcripts plus lien and judgment searches. A federal tax lien can take priority over a funder's claim on receivables. — `alternative_funding_benchmarks.md` §6

**Why fast funding gets delayed (vendor-reported)**
- Missing pages or an incomplete application (called the top cause). One lender blog claims "73%" of delays come from missing documents. That figure is **unverified**, from a single interested source. — [Crestmont](https://www.crestmontcapital.com/blog/what-documents-speed-up-same-day-funding)
- Screenshot or non-PDF statements; documents sent piecemeal (underwriting restarts or waits); stale statements; a voided check that doesn't match the statement account. — same sources as above
- Additional common causes, inferred from the checklist logic and the lien-check practice above: name or EIN mismatch, existing MCA positions (stacking review), open tax liens or judgments, and a contract signed after the funder's daily cutoff.

**Bank-rail timing (why "24 hours" depends on the clock)**
- Same Day ACH settles in three Fed windows per business day (about 1:00, 5:00 and 6:00 p.m. ET). Fed file deadlines are about 10:30 a.m., 2:45 p.m. and 4:45 p.m. ET, and banks set earlier cutoffs. — [Corpay, Same Day ACH](https://www.corpay.com/resources/blog/same-day-ach) (vendor; verify against Nacha/Fed schedule)
- Nacha rule: RDFIs must make funds from non-Same-Day ACH credits available by **9:00 a.m. local time on the settlement date**. Search results give the effective date as **Sept 18, 2026**; verify on Nacha. The Same Day ACH per-payment limit is $1M, rising to **$10M effective Sept 17, 2027**. — [Nacha, funds availability for non-same-day credits](https://www.nacha.org/rules/funds-availability-requirements-non-same-day-credit-entries); [Nacha, $10M Same Day ACH limit](https://www.nacha.org/rules/increasing-same-day-ach-dollar-limit-10-million-0) (via search summary)
- ACH does not settle on weekends or federal holidays. A contract signed Friday afternoon typically funds Monday or Tuesday. (Inference from ACH business-day settlement; confirm with the funder's funding cutoff.)

**Pros and cons (summary; detail in `alternative_funding_benchmarks.md` §4–5)**
- Pros: speed; low credit bar; no real-estate collateral; minimal paperwork. True RBF payments flex down with revenue, and there is no equity dilution.
- Cons: high effective APR (roughly 28%–260% in the examples above); daily or weekly debits strain cash flow; no savings from early payoff when the cost is a fixed factor or cap; UCC liens and personal guaranties are common; stacking risk.

### Inferences: "Get funded in 24 hours" checklist (draft page copy)
1. Apply early on a business day, ideally before about 11 a.m. local time.
2. Upload the last 3–6 months of business bank statements as **original PDFs**: every page, from the bank's portal.
3. Upload a voided check or bank letter for the **same** account.
4. Upload a government photo ID for each owner with 20%+ ownership. This threshold is common but varies by funder; confirm with partners.
5. Have the EIN and entity documents ready, with the legal name matching the bank account.
6. Disclose any open advances or loans up front, since undisclosed positions surface in bank statements and stall underwriting.
7. Know about any tax liens or payment plans and have the documentation ready.
8. If revenue is above the funder's threshold (e.g., $150k/yr in the earlier offer notes), have recent tax returns ready.
9. Be reachable by phone for verification, and e-sign the contract the same day.
10. Ask whether the funder sends by wire or Same Day ACH, and ask for its daily funding cutoff.

### Gaps
- No independent (non-lender) data on the share of applications that actually fund within 24 hours, or on causes of delay.
- Exact current Fed Same Day ACH windows and the effective date of the Nacha 9 a.m. rule need confirmation on nacha.org or frbservices.org.

## 4. How to vet a fast-funding provider: red flags and complaint/enforcement data

### Takeaway
The FTC's core warning applies directly: **no legitimate lender guarantees approval, and paying a fee does not guarantee financing.** Upfront "processing," "insurance" or "release" fees before funding, guaranteed approval, pressure tactics, confession-of-judgment clauses, undisclosed deductions from funding, and pushes to stack advances are the major red flags. Enforcement history (FTC: RCG, Yellowstone, Richmond Capital, Seek Capital; NY AG: Yellowstone $1.065B, Richmond $77M+) is in `marketing_compliance.md` §1 and §3. Aggregate BBB or CFPB complaint data for MCA/RBF does **not** exist in a usable form.

### Cited Findings
- FTC: "nobody legit will tell you that paying a fee guarantees that you'll get a loan." Honest businesses "will never guarantee" a loan or grant. — [FTC, What to know about advance-fee loans](https://consumer.ftc.gov/articles/what-know-about-advance-fee-loans); [FTC credit & loan scams](https://ftc.gov/scams/credit-loan-offers) (via search summary)
- FTC small-business financing guidance (2020) advises comparing options at SBA.gov and reporting dishonest practices at ReportFraud.ftc.gov. The FTC states its § 5 authority covers "lenders, marketers, and independent sales organizations." — [FTC, Looking for small business financing? Read this first](https://www.ftc.gov/business-guidance/blog/2020/06/looking-small-business-financing-read-first); [FTC business blog, Aug 2020](https://ftc.gov/news-events/blogs/business-blog/2020/08/protecting-small-businesses-seeking-financing-during)
- In the Richmond Capital matter, the FTC alleged the ads promised **no personal guaranty and no up-front costs** and that both promises were false. — [FTC (via search summary)](https://ftc.gov/scams/credit-loan-offers); NY AG Richmond judgment in `marketing_compliance.md` §1
- Unsolicited "you're already approved, pay a fee to release funds" pitches are the clearest scam signal. A legitimate lender may charge a disclosed application fee, but paying it doesn't guarantee approval. — [ConsumerAffairs](https://www.consumeraffairs.com/news/heres-another-possible-scam-targeting-small-business-owners-120326.html)
- A confession of judgment (COJ) lets a funder obtain a court judgment without notice or a chance to contest. NY has barred COJs against out-of-state merchants since 2019 (not re-verified here). The FTC's Credit Practices Rule (1985) bans COJs in **consumer** credit, not business financing. — [beancount.io, Jul 2026](https://beancount.io/blog/2026/07/22/merchant-cash-advance-confession-of-judgment-stacking-guide.md); [Overdrive, MCA contracts](https://www.overdriveonline.com/borrowers-unknowingly-sign-away-assets-mca-contracts/) (secondary; the FTC rule's consumer-only scope is the researcher's background knowledge and should be verified)
- Stacking means taking a second advance before the first is paid off. It adds another daily debit, and many contracts treat an unapproved second advance as a **default**. — [beancount.io](https://beancount.io/blog/2026/07/22/merchant-cash-advance-confession-of-judgment-stacking-guide.md); [Crestmont, predatory loan signs](https://www.crestmontcapital.com/blog/what-makes-a-loan-offer-predatory-key-signs-to-watch-for)
- Guaranteed approval is called "a hallmark of high-risk lenders" who compensate with high rates, daily payments or "confiscatory fees." — [Crestmont](https://www.crestmontcapital.com/blog/what-makes-a-loan-offer-predatory-key-signs-to-watch-for) (lender blog)
- NY AG Yellowstone (Jan 2025): $1.065B judgment; about $534M in merchant debts cancelled; products alleged to be "illegal high-interest loans disguised as merchant cash advances." — [NY AG 2025](https://ag.ny.gov/press-release/2025/attorney-general-james-announces-1-billion-settlement-predatory-lender); [NY AG Yellowstone settlement page](https://ag.ny.gov/credit-lending/yellowstone-settlement)
- FTC Yellowstone (2020): alleged undisclosed up-front fees deducted from funding and withdrawals that continued after balances were paid; $9.8M+ paid. — `marketing_compliance.md` §3
- Complaint data: no aggregate BBB or CFPB MCA complaint statistics were found. The CFPB complaint database is consumer-focused, so business-funding complaints mostly go to the BBB, state AGs and state regulators. CA DFPI has issued an advisory urging small businesses to "speak up" about MCA practices. Bloomberg Law reports bankruptcy cases listing MCA debts surged from 2023, with **230+ filings** at the peak. — [CA DFPI advisory](https://dfpi.ca.gov/alert/advisory-to-small-businesses-speak-up-about-merchant-cash-advances/) (not fetched); [Bloomberg Law](https://news.bgov.com/bankruptcy-law/merchant-cash-advances-piling-up-in-small-business-bankruptcies) (via search summary; the "peak year" is ambiguous in the summary)
- Satisfaction gap: about 35% of online-lender borrowers were satisfied, vs. about 64–65% at banks (secondary analysis of Fed SBCS). — `alternative_funding_benchmarks.md` §4

### Inferences: vetting checklist (draft page copy)
**Green flags:**
- Written offer showing amount funded, **net proceeds after all fees**, total repayment, payment amount and frequency, estimated term, and **estimated APR**. In CA and NY this is required.
- The funder is registered where required: Texas OCCC (registration due Dec 31, 2026), Virginia SCC, Utah DFI, Missouri, Connecticut. See `marketing_compliance.md` §2.
- A reconciliation clause, so payments adjust if sales drop.
- Clear prepayment terms.
- A physical address and real company identity, checkable on the BBB, state AG records and court dockets (search the funder's name with "judgment").

**Red flags:**
1. Any fee demanded **before** funding: "processing," "insurance," "release," or "first payment."
2. "Guaranteed approval" or "no credit check, everyone approved."
3. A confession of judgment in the contract.
4. Pressure to sign within minutes, or blank or incomplete contract pages.
5. A broker pushing a second or third position (stacking) while you have an open advance.
6. A factor rate or "1.35" quoted with no dollar total or APR.
7. "No personal guarantee / no collateral" claims contradicted by a guaranty or UCC lien in the contract.
8. Unsolicited "pre-approved" offers.
9. Funding amount that differs from the offer because of undisclosed deductions.
10. Refusal to put early-payoff terms in writing.

### Gaps
- No usable aggregate complaint statistics (BBB, FTC Sentinel or CFPB) specific to MCA or RBF. FTC Consumer Sentinel does not break out business-funding complaints publicly, as far as found.
- The CA DFPI advisory text and date could not be fetched.

## 5. Speed-claim wording ("funds in one day" / "within 24 hours"): FTC precedent, substantiation, and required disclaimers

### Takeaway
A speed claim is an **objective claim that must be substantiated before it runs**. The FTC's Cleo AI case (March 2025, $17M) is the clearest recent precedent. Cleo allegedly advertised cash "today"/"instantly," but same-day delivery required a paid **express fee** disclosed in fine print, and money could still arrive the next day. Lessons: do not put conditions in footnotes that contradict the headline; disclose any fee for faster funding; and make sure "within 24 hours" reflects what typical approved applicants actually experience.

### Cited Findings
- **Cleo AI (FTC v. Cleo AI, S.D.N.Y., filed and settled March 27, 2025):**
  - The FTC alleged Cleo advertised cash "today" or "instantly," but charged an **"express fee"** (e.g., $3.99) for same-day delivery that was sometimes disclosed only in a footnote, and funds could still arrive the next day.
  - It also alleged that ads promising "hundreds of dollars" were rarely matched. Counts were brought under FTC Act § 5 and ROSCA.
  - Cleo paid **$17M**. The FTC later announced **$15.8M+** in refunds to about **2.12M** consumers (Oct 2026 release).
  - — [FTC press release, Mar 2025](https://www.ftc.gov/news-events/news/press-releases/2025/03/cash-advance-company-cleo-ai-agrees-pay-17-million-result-ftc-lawsuit-charging-it-deceives-consumers); [Cleo complaint (PDF)](https://www.ftc.gov/system/files/ftc_gov/pdf/cleo_ai_redacted_complaint_2025.03.27.pdf); [FTC refunds, Oct 2026](https://ftc.gov/news-events/news/press-releases/2026/10/ftc-returns-more-158-million-consumers-misled-cash-advance-app-company-cleo-ai); [PYMNTS](https://pymnts.com/legal/2025/cleo-ai-settles-17-million-ftc-fast-money-case/); [NatLaw Review](https://natlawreview.com/article/ftc-alleges-fintech-cleo-ai-deceived-consumers) (FTC pages via search summary; fetch was blocked)
- Brigit (consumer cash-advance app) refunded $17M for false "instant" advance promises. — `marketing_compliance.md` §3
- Biz2Credit ($33M) and Womply ($26M) PPP orders bar deceptive or unsubstantiated claims about financial products, including processing and speed claims. — `marketing_compliance.md` §3
- FTC substantiation principles:
  - Advertisers must have a **reasonable basis before dissemination**, and must hold the level of substantiation the ad *implies*.
  - "No disclosure can cure a false claim." Fine print that contradicts the claim will not work.
  - The "results not typical" safe harbor for testimonials is gone. If an endorsed experience is atypical, the ad must disclose what is generally expected (16 CFR Part 255).
  - — [FTC Advertising Substantiation policy / FTC guidance (search summary)](https://www.ftc.gov/business-guidance/resources/dietary-supplements-advertising-guide-industry); [Frankfurt Kurnit, FTC on "up to" claims](https://advertisinglaw.fkks.com/post/102jcia/the-ftc-weighs-in-again-on-up-to-claims)
- The FTC's position on "up to" claims: consumers read them as what they are likely to get, so a maximum must be achievable by a meaningful share of people. "As soon as 24 hours" works the same way. — [Frankfurt Kurnit](https://advertisinglaw.fkks.com/post/102jcia/the-ftc-weighs-in-again-on-up-to-claims) (law-firm commentary)
- State APR and disclosure laws (CA SB 1235/DFPI, SB 362; NY CFDL; TX HB 700 registration and auto-debit restriction; AB 2116 broker website APR posting from 2028) are covered in `marketing_compliance.md` §2. Most attach at the specific offer, not the ad, but **California requires an APR whenever a rate or amount is quoted during the application**, and AB 2116 brings **website APR posting** for brokers. **[ATTORNEY REVIEW]**

### Inferences: do's and don'ts for speed copy
**Do** (each needs internal data such as median and percentile time from approval or contract to funding):
- "Funding as soon as the same or next business day **after approval and signed contract**."
- "Many approved applicants receive funds within 24 hours." Use this only if true; keep the percentage on file, e.g., "X% of funded deals in [period]."
- Define the clock: "24 hours is measured from contract signing to funds sent; your bank may take longer to post."
- "Weekends and bank holidays excluded."
- Name the method: "funds sent by wire or Same Day ACH."
- If faster funding costs extra, put the fee **next to the claim**, not in a footnote (the Cleo lesson).
- Pair speed with a cost statement of similar prominence: "Fast funding typically costs more than bank financing. Example estimated APR: ~88% (see example)."

**Don't:**
- "Guaranteed funding in 24 hours."
- "Instant approval" / "Instant funding." Avoid unless funding is actually instant for typical applicants.
- "Funds today" with a footnote reading "subject to underwriting."
- "No paperwork."
- Testimonials featuring outlier speed without disclosing typical times.
- "Funding within 24 hours" in the headline if the median is 2–3 business days.
- Speed claims for products or partners that don't fund that fast; in a marketplace the speed depends on the funder.

**Disclaimer block (draft, for counsel):**
"Funding times are estimates and are not guaranteed. Time to funding is measured from final approval and signed agreement to funds sent, and excludes weekends and bank holidays. Receipt depends on your bank. Not all applicants qualify. All financing is subject to underwriting and approval by the funding provider. Terms, costs and funding times vary by provider and product. Revenue-based financing and merchant cash advances may not be loans; see your agreement. An estimated APR is provided for comparison and depends on assumptions about your revenue and payment timing. [Company] is a [broker/marketplace] and may receive compensation from funding providers. [State registration numbers, e.g., TX OCCC, VA SCC.]" **[ATTORNEY REVIEW]**

**Substantiation file to keep:** per funder, the distribution of approval-to-funding times for the past 90–180 days; definitions of the clock; and dated screenshots of every speed claim. **[ATTORNEY REVIEW]**

### Gaps
- No FTC action was found that targets "24-hour funding" claims by a **business** MCA or RBF provider specifically. Cleo and Brigit are consumer cases, and Biz2Credit and Womply are PPP cases. The § 5 theory carries over, but there is no on-point business precedent.
- No statute was found that prescribes specific wording for speed claims in commercial financing ads.
- The Texas HB 700 auto-debit first-priority-lien restriction may make some "fast daily-debit" structures unavailable to Texas merchants. Confirm with counsel before advertising Texas-wide 24-hour MCA funding. **[ATTORNEY REVIEW]**
