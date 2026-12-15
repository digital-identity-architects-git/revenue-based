# Alternative Business Funding Benchmarks (US MCA / revenue-based / short-term online lending), researched 2026-12-15

Method note: research done 2026-12-15 via web search. Direct page fetches to nerdwallet.com, credibly.com and forwardfinancing.com were blocked by this session's network allowlist, so many competitor figures come from search-result summaries of third-party review and affiliate sites. Those sources often disagree with each other; conflicts are flagged below. **Confirm every competitor number on the competitor's own site before putting it on a public page.** All APR math below was computed by the researcher in Python (script: /tmp/claude-0/s/951766896719/scratchpad/apr.py) and does not depend on web sources.

## 1. Competitor requirements and terms vs. the offer

### Takeaway
The offer's box (550 FICO, about $15k/month revenue, 3 months of revenue history, 1.15x–1.5x factor, 4–24 months, daily or weekly ACH, next-day funding) sits right in the middle of the MCA and revenue-based market. It is about as easy to qualify for as Credibly, Fora or Forward Financing (500–570 FICO, $10k–$20k/month). It is clearly easier than OnDeck, Bluevine, Kapitus or National Funding (600–660+ FICO, 6–24 months in business, $100k–$250k+/year). It is harder than platform lenders (Square, Shopify, PayPal), which underwrite only on sales through their own platform. The ~3-month revenue history is on the short end; most MCA funders ask for 6–12 months. The only factor that really sets it apart is the 20+ lender marketplace. Lendio advertises 75+ lenders, so "20+" is modest, not unique.

### Cited Findings
**Market-wide norms (MCA)**
- Typical MCA minimum credit score is 500–550, and some funders have no stated minimum. Typical minimum monthly revenue is $10k–$15k (another source says $10k–$20k). Factor rates are about 1.1–1.5: 1.10–1.20 for strong revenue and 2+ years in business, 1.45–1.60+ for poor credit, startups or high-risk industries. Effective APRs are quoted at 40%–350%. — [Crestmont Capital, MCA requirements (2026)](https://www.crestmontcapital.com/blog/merchant-cash-advance-requirements); [Crestmont, MCA rates (2026)](https://www.crestmontcapital.com/blog/merchant-cash-advance-rates); [StartupOwl MCA guide (2026)](https://startupowl.com/fund/merchant-cash-advance); [Aspire 2026 MCA guide](https://aspireapp.com/en-us/blog/merchant-cash-advance) (vendor and affiliate content, indicative only)
- NerdWallet: factor rates typically 1.1–1.5; including origination and closing fees, MCA APRs "can reach triple digits." — [NerdWallet factor rate guide](https://www.nerdwallet.com/business/loans/learn/factor-rate); [NerdWallet MCA calculator](https://www.nerdwallet.com/business/loans/calculators/merchant-cash-advance-mca) (seen via search summary only; the page fetch was blocked)

**Lender-by-lender (verify each on the lender's site)**

| Provider | Min credit | Min revenue | Time in business | Cost / terms | Speed / notes | Source(s) |
|---|---|---|---|---|---|---|
| **The offer** | 550 | ~$15k/mo (3 mo history) | ~3 mo of revenue | 1.15–1.5x, 4–24 mo, daily/weekly ACH | 1 day; 20+ lenders; partner option $3k–$15k/mo | Business owner |
| Credibly | 500–550 (sources vary) | $15k/mo (one ranking) vs. $20k/mo avg (reported from Credibly's own page) | 6 mo (one source) | Factor 1.15–1.49, 10–25% holdback | Approval ~2 hrs, funding ~4–24 hrs (sources vary) | [bestmerchantcashadvancecompanies.com](https://bestmerchantcashadvancecompanies.com/); [byzfunder 2026](https://byzfunder.com/resources/merchant-cash-advance-companies); [Delta Capital](https://deltacapitalgroup.com/ondeck-vs-credibly-vs-rapid-finance/) |
| Forward Financing | 500 | $10k/mo | 1 yr | Not found | Same-day if approved before 3pm ET | [byzfunder 2026](https://byzfunder.com/resources/merchant-cash-advance-companies); [Indymae 2026](https://indymae.com/articles/best-mca-lenders-2026-top-merchant-cash-advances-reviewed) |
| Fora Financial | Conflicting: 500 / 570 / "not published" | $12k/mo or $240k/yr | 6 mo | Not found | Not found | [Fora vs OnDeck (Fora blog)](https://www.forafinancial.com/blog/working-capital/fora-financial-vs-ondeck/); [fundbizpro](https://fundbizpro.com/guides/ondeck-vs-fora-financial) |
| Rapid Finance | Not published | ~$10k/mo (MCA) | 6 mo (one source says ~3 yrs) | Some products funded by partner lenders | ~24 hrs | [Delta Capital](https://deltacapitalgroup.com/ondeck-vs-credibly-vs-rapid-finance/); [byzfunder](https://byzfunder.com/resources/merchant-cash-advance-companies) |
| Libertas Funding | ~600–650 | $50k/mo to $150k/mo (sources conflict) | 1–2 yrs | Larger-deal funder | Not published | [byzfunder](https://byzfunder.com/resources/merchant-cash-advance-companies); [fseb2b](https://www.fseb2b.com/blog/business-lender-alternatives) |
| OnDeck (term loan / LOC) | 625 | $100k/yr | 1 yr | $5k–$250k, up to 24 mo; sample $75k/12-mo loan shown at 61.34% APR | Same day possible; discloses APR | [NerdWallet OnDeck review](https://www.nerdwallet.com/business/loans/reviews/ondeck); [Fora blog](https://www.forafinancial.com/blog/working-capital/ondeck-alternatives/); [business.com review](https://www.business.com/reviews/ondeck/) |
| National Funding | 600 (one source says ~660) | $250k/yr (LendingTree) vs. $25k+/mo (BestMoney) | 6 mo | 7% discount on remaining balance if paid off within 100 days (working capital); 6% on equipment | Fast | [LendingTree](https://www.lendingtree.com/business/reviews/national-funding); [Bankrate](https://www.bankrate.com/loans/small-business/reviews/national-funding/); [BestMoney](https://www.bestmoney.com/business-loans/reviews/national-funding) |
| Kapitus | 625–650 | ~$250k/yr | 2 yrs typical (one source says 1) | Multiple products | — | [fundbizpro / platformfunding](https://platformfunding.com/best-alternative-business-lenders/) |
| Bluevine (LOC) | 625 | $10k/mo | 12 mo; must be a corp/LLC with linked checking | Revolving LOC | — | [Bluevine help center (official)](https://www.bluevine.com/help-center/getting-started/how-to-apply-line-of-credit); stricter figures (640 / $40k/mo / 2 yrs) at [CNBC](https://www.cnbc.com/select/best-business-lines-of-credit/) |
| Fundbox (LOC) | 600 | $30k/yr (LendingTree) vs. $100k/yr (CNBC) | 3–6 mo | — | Fast | [LendingTree](https://www.lendingtree.com/business/reviews/fundbox/); [business.org](https://www.business.org/finance/loans/fundbox-review/) |
| Lendio (marketplace) | ~520–600 floor (varies by lender) | ~$8k/mo (some products ~$50k/yr) | ~6 mo | 75+ lenders; soft pull to inquire | — | [business.org](https://www.business.org/finance/loans/lendio-review/); [StartupOwl](https://startupowl.com/reviews/lendio); [Bankrate](https://www.bankrate.com/loans/small-business/reviews/lendio/) |
| Square Loans | No credit-score box; based on Square processing volume, account history, payment frequency | — | — | Flat fee, no ongoing interest; fixed % of daily card sales; at least 1/18 of balance every 60 days; 18-mo max | Fee "set in stone" once you apply | [Square US Loans (official)](https://squareup.com/us/en/loans); [Square help](https://squareup.com/help/us/en/article/6453) |
| Shopify Capital | ML model on Shopify sales, disputes, engagement | — | — | Fixed fee (example: 13% on $100k = $13k) or monthly-fee option; daily % of sales; 18-mo max | — | [Shopify Capital US help (official)](https://help.shopify.com/en/manual/finance/shopify-capital/united-states); [Shopify blog](https://www.shopify.com/blog/merchant-financing) |
| PayPal Working Capital | No credit check; PayPal business account for 90+ days | Based on PayPal sales | — | Single fixed fee (~5–10% per a third party); repaid as % of PayPal sales; at least 5% or 10% of the total every 90 days; no prepayment fee | — | [PayPal Working Capital (official)](https://paypal.com/us/business/financial-services/working-capital); [Wise review](https://wise.com/us/blog/paypal-working-capital-review) |

### Inferences
- The truthful positioning is "qualify with 550 credit and about $15k/month, with no collateral and no business plan." That is competitive with the easiest MCA funders. It is not "easier than everyone." Forward Financing and some Credibly listings go down to 500.
- The 3-month revenue minimum and the $3k–$15k/month partner option are the strongest real differentiators against direct funders, which typically want 6–12 months and $10k+/month. Only platform lenders like Square, Shopify and PayPal reliably serve smaller sellers, and only their own merchants.
- Because the offer is a broker/marketplace, the factor, term and speed actually received depend on which funder approves the deal. The page should say "terms vary by funder" so the ranges are not presented as guarantees.

### Gaps
- No primary-source check was possible for Credibly, Forward Financing, Fora, Rapid Finance, Libertas, Kapitus or National Funding minimums; the figures are from third-party reviews and conflict.
- Maximum amounts for most MCA funders were not captured reliably.
- Factor ranges published directly by Forward Financing, Fora, Rapid and Libertas were not found.

## 2. Factor rate to APR conversion and the worked-example math

### Takeaway
The example ($20,000 advance, $27,000 payback, $150 per business day) has a 1.35 factor and a $7,000 cost of capital. Over 180 business-day payments (about 36 weeks, about 8.6 months) that works out to an **effective APR of about 88%**. The internal-rate-of-return method (the method Reg Z and state disclosure laws use) gives 88.3% with 252 business days per year, and about 91% with 260. Across the offer's stated ranges, APR runs from about **14% (1.15x over 24 months) to about 260% (1.5x over 4 months)**. $150/day is consistent with the 4–24 month range, but only for an ~8.6-month term.

### Cited Findings (researcher's calculations; assumptions stated)
Assumptions: equal payments every business day; 21 business days per month and 252 per year; no fees beyond the factor unless noted; APR = per-period IRR × periods per year (the nominal "Reg Z style" figure); EAR = compounded effective annual rate, shown for context.

**Worked example: $20,000 funded, $27,000 payback, $150/business day**
- Factor = 27,000 / 20,000 = **1.35**. Cost of capital = **$7,000**.
- Number of payments = 27,000 / 150 = **180 business days** = 36 weeks ≈ **8.57 months** (at 21/month) ≈ 0.714 years.
- Simple (non-amortizing) annualized rate = 35% / 0.714 = **49%**. This understates the true cost because the balance shrinks every day.
- **IRR-based APR = 88.3%** (252 business days/yr); **91.1%** with 260 days/yr; EAR ≈ 141%.
- Weekly equivalent ($750/week × 36 weeks): APR ≈ **89.5%**.
- If debits ran 7 days a week (180 calendar days), APR would be about 128%. That case does not apply if debits are business days only, but the page should state "business days."
- With an origination or broker fee deducted from funding: 2.5% fee (net $19,500) → APR ≈ **96%**; 5% fee (net $19,000) → APR ≈ **105%**. Any fee must be disclosed.

**Range endpoints and other points ($20,000 advance, daily business-day payments)**

| Factor | Term | # payments | Daily payment | Total cost | Simple annualized | APR (IRR) |
|---|---|---|---|---|---|---|
| 1.15 | 24 mo | 504 | $45.63 | $3,000 | 7.5% | **14.3%** |
| 1.15 | 12 mo | 252 | $91.27 | $3,000 | 15% | **28.5%** |
| 1.15 | 4 mo | 84 | $273.81 | $3,000 | 45% | 85.0% |
| 1.35 | 24 mo | 504 | $53.57 | $7,000 | 17.5% | 31.6% |
| 1.35 | ~8.6 mo (example) | 180 | $150.00 | $7,000 | 49% | **88.3%** |
| 1.35 | 4 mo | 84 | $321.43 | $7,000 | 105% | 188% |
| 1.5 | 24 mo | 504 | $59.52 | $10,000 | 25% | 43.6% |
| 1.5 | 12 mo | 252 | $119.05 | $10,000 | 50% | 87.2% |
| 1.5 | 4 mo | 84 | $357.14 | $10,000 | 150% | **260%** |

**Payment consistency check for $27,000 payback**: 4 mo → $321/day ($1,558/wk); 6 mo → $214/day; 8.57 mo → $150/day; 12 mo → $107/day; 24 mo → $54/day. **$150/day only matches about 8.6 months.** If the page pairs this example with "6 months" or "12 months," it is internally inconsistent.

- Third-party cross-check on the method: a $50,000 advance at a 1.3 factor repaid over about 7 months is cited at about 90.9% APR, in the same zone as the example. — [Loans Canada MCA calculator](https://loanscanada.ca/business/merchant-cash-advance-calculator/)
- NerdWallet advises converting the factor rate to an annualized rate to compare offers; the factor rate itself excludes fees. — [NerdWallet factor rate](https://www.nerdwallet.com/business/loans/learn/factor-rate); Nav also offers an MCA APR calculator — [Nav](https://www.nav.com/business-loan-calculators/merchant-cash-advance-apr-calculator/)
- For comparison, OnDeck's sample term loan ($75k, 12 months) is quoted at 61.34% APR. — [business.com OnDeck review](https://www.business.com/reviews/ondeck/) (third-party citation of OnDeck's disclosure)

### Inferences
- Short terms at high factors produce triple-digit APRs even when the factor "looks small." The page should never present "1.35" or "35%" as if it were an interest rate.
- A true MCA with a variable holdback has an *estimated* term, so its APR is an estimate. Fixed daily or weekly ACH payments make the product behave like a term loan, so the APR calculation above is accurate for that structure.

### Gaps
- Actual origination, broker, ACH or UCC fees for the offer are unknown. APR rises roughly 8 points per 2.5% of fees in the example.

## 3. Cost transparency practices (APR, total cost of capital, early payoff)

### Takeaway
Bank-like online lenders (OnDeck) and platform lenders (Square, Shopify, PayPal) disclose a fixed dollar fee or APR up front. Classic MCA funders usually quote only a factor rate. California and New York now *require* an estimated APR and total cost disclosure on most MCA and sales-based financing offers. Early payoff discounts exist (National Funding 7% within 100 days), but they are not standard for MCAs because the factor cost is fixed.

### Cited Findings
- The SMART Box model disclosure (Innovative Lending Platform Association, used by OnDeck) shows total cost of capital (all interest and fees, including fixed fees on non-interest products), APR, and whether prepaying triggers fees or reduces cost. — [ILPA SMART Box](https://innovativelending.org/smart-box-model-disclosure-depth/); [CA DFPI OnDeck filing](https://dfpi.ca.gov/wp-content/uploads/sites/337/2019/04/PRO-01-18-OnDeck.pdf)
- California SB 1235 and DFPI regulations (effective Dec 9, 2022) require an estimated APR on commercial financing offers of $500,000 or less, including sales-based financing. SB 362 (effective Jan 1, 2026) requires that whenever a provider states a rate, price metric or amount after making a specific offer, it also state the APR. — [mcaguide.ai comparison](https://mcaguide.ai/blog/state-mca-disclosure-laws-compared/); [trulli.ai tracker](https://trulli.ai/blog/commercial-financing-disclosure-laws-by-state) (secondary; verify with CA DFPI)
- New York's Commercial Finance Disclosure Law (FSL Art. 8, 23 NYCRR Part 600) covers financing up to $2.5M. For sales-based financing it requires disclosure of the funded amount, disbursement amount, finance charge, estimated APR, total repayment, estimated term, payment amount and frequency, fees, prepayment terms and collateral. Sources conflict on the effective and enforcement dates (2022 vs. Aug 2023). — [mcaguide.ai](https://mcaguide.ai/blog/state-mca-disclosure-laws-compared/); [silverbackcapital tracker](https://silverbackcapital.fund/commercial-financing-disclosure-laws) (secondary)
- Other states (FL HB 1353, plus Utah, Virginia, Georgia, etc.) have disclosure laws, many without an APR requirement. A Vermont APR requirement from 2027 is reported but unconfirmed. — [mcaguide.ai](https://mcaguide.ai/blog/state-mca-disclosure-laws-compared/); [Ferrylend](https://ferrylend.com/guides/commercial-financing-disclosure-laws)
- Square: flat fee, no ongoing interest, fee "set in stone" once you apply. Shopify: fixed fee, e.g., $13k on $100k "no matter how long it takes." PayPal: single fixed fee known before signing; no early repayment fee. — [Square](https://squareup.com/us/en/loans); [Shopify help](https://help.shopify.com/en/manual/finance/shopify-capital/united-states); [PayPal](https://paypal.com/us/business/financial-services/working-capital)
- National Funding: 7% discount on the remaining balance if paid in full within 100 days (working capital), 6% for equipment; must be current and in good standing. — [Bankrate](https://www.bankrate.com/loans/small-business/reviews/national-funding/); [LendingTree](https://www.lendingtree.com/business/reviews/national-funding)
- MCA early payoff discounts "are not standard and are often negotiated case by case." Borrowers are advised to get any discount in writing. — [businesscapital.com](https://www.businesscapital.com/blog/how-to-get-out-of-a-merchant-cash-advance); [Rho](https://www.rho.co/blog/merchant-cash-advances-mca) (commercial blogs)

### Inferences
- A trust-building page could show, for the worked example, the amount funded, total payback, dollar cost, payment amount and frequency, number of payments, estimated term and estimated APR (~88%). That is the same set of items NY and CA require, and few MCA brokers show it.
- The page should state plainly whether early payoff reduces the cost. By default with a factor rate it does not, unless the funder offers a discount.

### Gaps
- Whether Credibly, Fora, Forward or Libertas publish early payoff discounts was not verified. Fora has historically advertised a prepayment discount, but this was not confirmed in this session.
- Official statutory text (CA DFPI, NYDFS) was not fetched.

## 4. Pros, cons and risks commonly cited

### Takeaway
The pros are speed, a low credit bar, no collateral and minimal paperwork. The cited risks are high effective APR, daily or weekly debits straining cash flow, stacking multiple advances, confessions of judgment, and no cost benefit from paying early. Online-lender satisfaction in the Fed survey is far below banks'.

### Cited Findings
- Stacking (taking a second advance while the first is open) means multiple debits hit the same revenue stream. It is described as "the fastest route to default." — [businesscapital.com on stacking](https://www.businesscapital.com/blog/loan-stacking-why-it-happens-and-what-it-costs); [Crestmont on stacking](https://www.crestmontcapital.com/blog/the-risks-of-stacking-multiple-merchant-cash-advances-what-every-small-business-owner-should-know?hs_amp=true)
- Confessions of judgment let a funder obtain a judgment without trial. An FTC case against MCA operator Jonathan Braun resulted in a reported $20.3M judgment. New York bans COJs against out-of-state merchants. — reported secondhand by [crediblelaw.com](https://crediblelaw.com/merchant-cash-advance-news/) and [businesscapital.com](https://www.businesscapital.com/blog/how-to-get-out-of-a-merchant-cash-advance) (primary FTC release not fetched)
- If Square minimums are not met, the repayment rate can increase and Square may debit the linked bank account. Platform products carry their own enforcement mechanics. — [Square help](https://squareup.com/help/us/en/article/6453)
- Fed Small Business Credit Survey 2025 (6,525 employer firms, Sep–Nov 2025): the share of firms applying at online lenders rose for the fifth consecutive year. — [Fed SBCS 2026 Report on Employer Firms](https://www.fedsmallbusiness.org/2026-report-on-employer-firms); [Fed Communities key insights](https://fedcommunities.org/2025-small-business-credit-survey-key-insights/)
- Satisfaction: a secondary analysis of the Fed data reports 35% of employers approved by online lenders were satisfied, vs. 64% at large banks and 65% at small banks. Not verified against the Fed appendix. — [Lonely Entrepreneur analysis](https://lonelyentrepreneur.com/founder-trust-gap-lender-satisfaction-by-type/). Older Fed data: net satisfaction 33% at online lenders vs. 73% at small banks, with the biggest divide between loan products and MCAs. — [PYMNTS (2020)](https://www.pymnts.com/loans/2020/fed-says-small-businesses-dissatisfied-with-online-lenders/)

### Inferences
- Objections the page could address honestly: (1) "What does it really cost?" Show dollars and APR. (2) "Can I afford the daily debit?" Show the payment as a % of the $15k/month minimum. $150/day × 21 = $3,150/month, about 21% of $15k gross revenue, which is a heavy draw for a business at the minimum. (3) "What if sales drop?" State whether reconciliation or adjustment is available. (4) "Will I get stuck stacking?" Commit not to push additional positions. (5) "Is there a confession of judgment?" State the policy.
- Low satisfaction with online lenders means transparency is a real competitive differentiator, not just compliance.

### Gaps
- No primary FTC or CFPB document fetched. No 2025 SBCS MCA-specific satisfaction figure found.

## 5. Typical uses; who it suits vs. when SBA or bank loans are better

### Takeaway
MCA and short-term revenue-based funding fits urgent, short-payback needs: inventory, payroll gaps, repairs, or seasonal stock with a clear return. It suits businesses with steady deposits that cannot meet bank or SBA criteria or timelines. For large, long-term or low-margin uses, and for owners who qualify, SBA, bank or even OnDeck/Bluevine-type products are far cheaper.

### Cited Findings
- Better-credit products have higher boxes: OnDeck at 625 FICO / 1 yr / $100k per yr; Bluevine at 625 / 12 mo / $10k per mo; National Funding at 600 / 6 mo. — sources in Section 1
- Factor rates are lowest (1.10–1.20) for strong revenue and 2+ years in business, and highest (1.45–1.60+) for startups, poor credit or high-risk industries. — [Crestmont rates](https://www.crestmontcapital.com/blog/merchant-cash-advance-rates)
- SBA 7(a)/504 lending requires IRS tax transcript verification (Form 4506-C or 8821), a sign of the heavier documentation and time involved. — [Tax Guard](https://tax-guard.com/blog/what-do-sba-lenders-need-to-know-about-the-irs-form-8821/); [Starfield & Smith](https://starfieldsmith.com/2024/03/best-practice-sba-requirements-for-irs-tax-transcripts/)

### Inferences
- A useful rule of thumb for the page: use this when the money earns back more than the cost within the term, such as inventory you will sell in 60–90 days. Don't use it to refinance other debt or cover ongoing losses. If you have 2+ years in business, 650+ credit and time to wait weeks, compare SBA or bank options first.
- Current SBA 7(a) rate caps (prime plus spread, typically low double digits) were not pulled in this session. The report writer should cite SBA.gov if a numeric comparison is wanted.

### Gaps
- No current SBA rate cap or timeline figures retrieved. No independent data on common MCA uses.

## 6. Tax return / IRS debt verification practices

### Takeaway
Funders and lenders check for IRS debt through IRS Form 8821 (Tax Information Authorization), which lets a designee get transcripts showing balances due, and Form 4506-C (transcript request via IVES), plus separate public-record lien and judgment searches. Asking for 3 years of returns only above $150k/year is a plausible tiered practice. Returns alone don't prove the absence of IRS debt or liens; transcripts and lien searches do.

### Cited Findings
- Form 8821 authorizes a designee to receive tax information but does not itself order a transcript. Form 4506-C requests transcripts through the IRS Income Verification Express Service. — [MLO Tax on Form 8821](https://mlotax.com/resources/irs-forms/form-8821); [beancount.io on 4506-C](https://beancount.io/blog/2026/05/15/form-4506-t-4506-c-tax-transcripts-mortgage-sba-lending-ives-borrowers-lenders-clear-income-verification-guide)
- With the borrower's signature, Form 8821 gives insight into unpaid federal tax debt. A tax balance is different from a recorded lien, and 8821 is not a substitute for a lien or judgment search. — [Tax Guard](https://tax-guard.com/blog/what-do-sba-lenders-need-to-know-about-the-irs-form-8821/); [irstaxrecords.com](https://www.irstaxrecords.com/news/form-8821-for-lenders/)
- SBA permits Form 8821 as an alternative to 4506-C for 7(a)/504 because of IVES delays. — [Starfield & Smith](https://starfieldsmith.com/2024/03/best-practice-sba-requirements-for-irs-tax-transcripts/)
- A transcript vendor claims loans with IRS debt identified before approval are 37% more likely to charge off. This is vendor marketing and unverified. — [Tax Guard](https://tax-guard.com/blog/what-do-sba-lenders-need-to-know-about-the-irs-form-8821/)

### Inferences
- The page should describe this accurately. For example: "For businesses with more than $150k in annual revenue, we may ask for recent tax returns and/or an IRS tax information authorization to confirm there are no unresolved federal tax liens or balances." A federal tax lien takes priority over a funder's claim on receivables, which is why funders check. Saying returns "confirm no IRS debt" overstates what a return shows.
- Whether an IRS installment agreement disqualifies an applicant varies by funder.

### Gaps
- No MCA-funder-specific policy on IRS payment plans or liens was found in this session.
