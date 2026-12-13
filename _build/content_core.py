"""Core pages: home, apply, products, calculator, meet-or-beat, FAQ, about, legal."""
from build import (render, router, paths_block, cta_band, faq_html, faq_schema, page_hero,
                   partner_link, esc, EMAIL, BRAND, UPDATED, SITE, DAC, BB)

INDUSTRY_CARDS = [
    ("trucking", "🚚", "Trucking", "Brokers pay in 30 to 90 days. Fuel and insurance are due this week."),
    ("restaurants", "🍽️", "Restaurants", "One walk-in cooler failure can wipe out a month of margin."),
    ("construction", "🏗️", "Construction", "You buy materials up front and wait on draws and retainage."),
    ("medical-dental", "🩺", "Medical & Dental", "Claims take weeks to pay. Payroll comes every two weeks."),
    ("auto-repair", "🔧", "Auto Repair", "Diagnostic tools, lifts and a bay you can't afford to leave empty."),
    ("retail", "🛍️", "Retail", "Inventory has to be bought months before the season sells it."),
    ("salons-spas", "💇", "Salons & Spas", "Chair rent, product and buildouts. Slow weeks still have rent."),
    ("landscaping", "🌿", "Landscaping", "Twelve months of bills, eight months of income."),
    ("hvac-plumbing", "🔥", "HVAC & Plumbing", "Peak season needs trucks, techs and parts before the calls come."),
    ("ecommerce", "📦", "E-commerce", "Inventory and ad spend go out weeks before payouts come in."),
    ("cleaning-services", "🧽", "Cleaning Services", "Commercial clients pay net-30 to net-60. Your crew is paid weekly."),
    ("gyms-fitness", "🏋️", "Gyms & Fitness", "January surges, summer slumps, and equipment that keeps wearing out."),
]


def industry_grid(limit=None):
    cards = INDUSTRY_CARDS[:limit] if limit else INDUSTRY_CARDS
    return '<div class="grid g4">' + "".join(
        f'<a class="card" href="/industries/{s}/"><div class="icon">{i}</div><h3>{n}</h3>'
        f'<p>{d}</p><span class="more">See the fix →</span></a>' for s, i, n, d in cards) + "</div>"


HOME_FAQ = [
    ("What is revenue-based funding?",
     "Revenue-based funding gives your business a lump sum now. You repay it from future sales, as a fixed percentage of revenue or a fixed daily or weekly debit sized to your deposits. Approval leans on your bank deposits more than your credit score or collateral."),
    ("How fast can I get funded?",
     "Bank Breezy offers same-day micro-funding up to $10,000 and next-day funding on larger offers. Deals through David Allen Capital commonly fund in one to three business days once your documents are verified. Timing depends on the funder and how quickly you send bank statements."),
    ("What credit score do I need?",
     "David Allen Capital's standard program starts at a 550 owner FICO, and Bank Breezy starts with a soft pull that doesn't affect your score. Deposits, time in business and existing balances matter more than the score alone."),
    ("Which application should I use?",
     "If your business deposits $15,000 or more a month, apply through David Allen Capital. If you deposit between $3,000 and $15,000 a month, apply through Bank Breezy. The selector at the top of this page sends you to the right one."),
    ("Is this a loan?",
     "Usually not. Most revenue-based products are purchases of future receivables, not loans, which is why they can approve businesses that banks turn down. Lines of credit and term products offered through the same platforms are loans. Your contract states which one you're signing."),
    ("What does it cost?",
     "Pricing is usually a factor rate, such as 1.15 to 1.45, multiplied by the amount funded. That is more expensive than a bank or SBA loan. Use our <a href=\"/calculator/\">cost calculator</a> to see the total payback, the daily payment and an estimated APR before you sign anything."),
]


def home():
    body = f"""
<section class="hero" style="padding:0"><div class="wrap">
  <div>
    <span class="kicker" style="color:#ff8a99">Built for American main street</span>
    <h1>Revenue-based funding for when your bank said no.<br><em>Your revenue says yes.</em></h1>
    <p class="lead">Working capital from $5,000 to $2,000,000 based on what your business actually deposits, not just your credit score or collateral. One application puts competing funders to work for you.</p>
    <div class="ctas">
      <a class="btn btn-red" href="/apply/">See what I qualify for →</a>
      <a class="btn btn-ghost" href="/calculator/">Run the real cost first</a>
    </div>
    <div class="trust"><span>Soft-pull start</span><span>Funding in as little as 24 hours</span><span>$500 Meet-or-Beat guarantee</span></div>
  </div>
  {router()}
</div></section>

<section><div class="wrap">
  <div class="center"><span class="kicker">Two programs, one goal</span>
  <h2>Revenue-based funding matched to the size of your business</h2>
  <p class="sub">Most brokers send every file to the same place. We split by monthly revenue, because a $6,000-a-month food truck and a $90,000-a-month trucking fleet shouldn't fill out the same application.</p></div>
  <div style="margin-top:34px">{paths_block()}</div>
</div></section>

<section class="alt"><div class="wrap">
  <div class="center"><span class="kicker">How it works</span><h2>From application to funded in four steps</h2></div>
  <div class="steps" style="margin-top:40px">
    <div><h3>Pick your path</h3><p>Choose your monthly revenue range. It routes you to the platform that funds businesses your size.</p></div>
    <div><h3>Apply in minutes</h3><p>Basic business info plus 3 months of business bank statements. Bank Breezy starts with a soft pull.</p></div>
    <div><h3>Funders compete</h3><p>Your file goes to multiple funders instead of one. You compare offers on total payback, not just the advance amount.</p></div>
    <div><h3>Get funded</h3><p>Sign the offer that works and money lands in your business checking, often within 24 to 72 hours.</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="center"><span class="kicker">Built for your industry's cash crunch</span>
  <h2>Every industry has its own cash flow trap</h2>
  <p class="sub">Slow-paying freight brokers. Insurance claims stuck in review. Winter with no lawns to mow. We wrote a playbook for each one, including when funding is the wrong move.</p></div>
  <div style="margin-top:34px">{industry_grid(8)}</div>
  <p class="center" style="margin-top:26px"><a class="btn btn-outline" href="/industries/">See all industries</a></p>
</div></section>

<section class="navy"><div class="wrap">
  <div class="grid g3">
    <div><div class="stat" style="color:#ff8a99">60%</div><p>of small employer firms applied for financing in the past year, most often to cover operating expenses.</p><p class="src" style="color:#9fb3da">Source: <a style="color:#9fb3da" href="https://www.fedsmallbusiness.org/2026-report-on-employer-firms">Federal Reserve Small Business Credit Survey, 2026 Report on Employer Firms</a></p></div>
    <div><div class="stat" style="color:#ff8a99">30–90</div><p>days is how long freight brokers and shippers commonly take to pay carriers. Fuel, insurance and payroll don't wait.</p><p class="src" style="color:#9fb3da">Source: <a style="color:#9fb3da" href="https://www.freightwaves.com/news/you-delivered-that-load-three-weeks-ago-here-is-why-you-still-do-not-have-the-money-and-what-to-do-about-it">FreightWaves</a></p></div>
    <div><div class="stat" style="color:#ff8a99">63%</div><p>of construction subcontractors pay for materials before they're paid by their customer.</p><p class="src" style="color:#9fb3da">Source: <a style="color:#9fb3da" href="https://levelset.com/blog/2019-national-construction-payments-report">Levelset National Construction Payment Report</a></p></div>
  </div>
</div></section>

<section><div class="wrap layout">
  <div class="prose">
    <span class="kicker">Straight talk</span>
    <h2>What we tell you that other funding sites won't</h2>
    <p>Revenue-based funding is fast, flexible and approves businesses banks won't touch. It is also more expensive than a bank loan. Both are true, and you deserve to hear both before you sign.</p>
    <h3>Use revenue-based funding when the money makes money</h3>
    <p>Funding a truck that hauls revenue-producing loads next week, inventory that turns in 45 days, or a cooler replacement that keeps the doors open: the return is faster than the cost. That's a good use.</p>
    <h3>Don't use it to cover a loss that isn't ending</h3>
    <p>If sales are falling and the advance just buys a few more weeks, a daily payment will make the hole deeper. Fix the margin first. Our <a href="/blog/get-business-funding-ready/">funding-readiness guide</a> shows how.</p>
    <h3>Never stack blind</h3>
    <p>Taking a second or third advance on top of the first is how good businesses end up in trouble. Tell the funder about every open balance. A consolidation or a longer term is usually the smarter move.</p>
    <h3>Compare total payback, not the advance amount</h3>
    <p>A $50,000 advance at 1.25 costs $12,500. The same $50,000 at 1.45 costs $22,500. Our <a href="/calculator/">calculator</a> shows the real cost and an estimated APR in seconds.</p>
  </div>
  <aside class="side">
    <div class="card red"><h3>Meet or Beat $500</h3><p>Got a funded offer somewhere else? Our partners will meet or beat it. If they can't, they pay you $500.</p><a class="btn btn-red btn-sm" href="/meet-or-beat/">How the guarantee works</a></div>
    <div class="card blue"><h3>Basic requirements</h3><ul><li>U.S. business with a business checking account</li><li>$3,000+ monthly deposits</li><li>3 months of bank statements</li><li>Owner credit from 550 for larger programs</li></ul></div>
  </aside>
</div></section>

<section class="alt"><div class="wrap narrow">
  <div class="center"><span class="kicker">Questions</span><h2>Fast answers</h2></div>
  {faq_html(HOME_FAQ)}
  <p class="center"><a href="/faq/">More questions answered →</a></p>
  <h6 class="kicker center" style="display:block;margin-top:28px">Revenue-based funding from $5,000 to $2,000,000 for U.S. small businesses</h6>
</div></section>
{cta_band(p="One short revenue-based funding application. Real offers from competing funders. No cost to apply.")}
"""
    render("/", "Revenue-Based Funding for Small Business | $5K–$2M Fast",
           "Business funding based on your revenue, not just your credit. One application, competing funders, funding in 24 hours, and a $500 Meet-or-Beat guarantee.",
           body, schema=[faq_schema(HOME_FAQ),
                         {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": BRAND,
                          "publisher": {"@id": SITE + "/#org"}}], priority="1.0")


def apply():
    body = page_hero("Apply for business funding", "Choose your revenue range and we'll send you to the application built for businesses your size. Applying is free and won't obligate you to anything.",
                     [("/", "Home"), ("/apply/", "Apply")]) + f"""
<section><div class="wrap layout">
  <div>
    {router("Which application is right for you?")}
    <div style="margin-top:36px">{paths_block()}</div>
  </div>
  <aside class="side">
    <div class="card blue"><h3>Have these ready</h3><ul>
      <li>Last 3 months of business bank statements (PDFs from your bank)</li>
      <li>Business legal name, EIN and start date</li>
      <li>Owner's name, address, date of birth and SSN for the credit check</li>
      <li>A list of any open advances or loans and their balances</li>
      <li>A driver's license photo for identity verification</li>
    </ul></div>
    <div class="card red"><h3>Already have an offer?</h3><p>Send it in with your application. Partners meet or beat funded offers, or pay you $500.</p><a href="/meet-or-beat/">Guarantee details →</a></div>
  </aside>
</div></section>
<section class="alt"><div class="wrap narrow prose">
  <h2>What happens after you apply</h2>
  <ol>
    <li><strong>Verification.</strong> The funder links or reviews your bank statements and confirms your identity and business.</li>
    <li><strong>Offers.</strong> You get one or more offers showing the amount, factor rate or interest rate, total payback, payment amount and frequency. Several states require funders to give you a written cost disclosure. Read it.</li>
    <li><strong>Questions.</strong> Ask about prepayment discounts, what happens if sales drop (reconciliation), and every fee deducted from the funding amount.</li>
    <li><strong>Funding.</strong> After you e-sign, funds are wired or sent by ACH to your business checking, often the same or next business day.</li>
  </ol>
  <div class="callout"><strong>Questions before you apply?</strong> Email <a href="mailto:{EMAIL}">{EMAIL}</a>. A real person answers.</div>
</div></section>"""
    render("/apply/", "Apply for Business Funding | Free, Soft-Pull Start",
           "Free business funding application. $3K–$15K a month goes to Bank Breezy, $15K+ to David Allen Capital. Competing offers in as little as 24 hours.",
           body, crumbs=[("/", "Home"), ("/apply/", "Apply")], priority="0.9")


RBF_FAQ = [
    ("Is revenue-based financing a loan?",
     "Most revenue-based financing offered to main-street businesses is structured as a purchase of future receivables, not a loan. The funder buys a share of your future sales at a discount. Some products sold under the same name are loans, so check the contract."),
    ("How is revenue-based financing repaid?",
     "Either a fixed percentage of card sales (a split or holdback) or a fixed ACH debit daily or weekly, sized from your average deposits. Fixed debits usually allow a reconciliation if revenue drops. Ask how the funder handles it before you sign."),
    ("What do I need to qualify?",
     "Usually a U.S. business checking account, at least 3 months of deposits, and $3,000 or more in monthly revenue. Larger programs look for $15,000 or more a month and a 550+ owner FICO. Time in business and existing balances also matter."),
    ("How much can I get?",
     "A common rule of thumb is 50% to 150% of one month's revenue, depending on your deposits, history and existing balances. A business depositing $40,000 a month might see offers from $20,000 to $60,000."),
    ("Does it hurt my credit?",
     "Bank Breezy starts with a soft pull, which does not affect your score. A funder may run a hard pull before final approval, and the offer will tell you if so. Most revenue-based funders don't report to consumer credit bureaus while you're paying as agreed."),
    ("Is revenue-based financing the same as SaaS RBF?",
     "Not quite. Venture-style revenue-based financing for software companies is priced off recurring revenue and can run to millions. Main-street revenue-based financing is priced off bank deposits and is built for restaurants, contractors, truckers and shops."),
]


def rbf():
    crumbs = [("/", "Home"), ("/revenue-based-financing/", "Revenue-Based Financing")]
    body = page_hero("Revenue-Based Financing for Small Business",
                     "Capital sized to what you deposit, repaid as you earn. Here's how it works, what it really costs, and when it's the right call.",
                     crumbs) + f"""
<section><div class="wrap layout">
  <article class="prose">
    <p class="updated">Updated {UPDATED}</p>
    <h2>What revenue-based financing is</h2>
    <p>Revenue-based financing (RBF) gives your business a lump sum of cash today in exchange for a share of future revenue. Instead of judging you mainly on credit score, collateral and two years of tax returns like a bank, the funder looks at what actually hits your business checking account every month.</p>
    <p>That's why a 14-month-old HVAC company, a restaurant with a 600 credit score, or a trucking outfit whose brokers pay in 45 days can get approved when the bank says no.</p>

    <h2>How the math works</h2>
    <p>Most offers use a <strong>factor rate</strong> instead of an interest rate. Multiply the amount funded by the factor rate to get your total payback.</p>
    <div class="table-wrap"><table>
      <tr><th>Amount funded</th><th>Factor rate</th><th>Total payback</th><th>Cost of capital</th><th>Daily payment over 9 months*</th></tr>
      <tr><td>$25,000</td><td>1.20</td><td>$30,000</td><td>$5,000</td><td>≈ $154</td></tr>
      <tr><td>$50,000</td><td>1.30</td><td>$65,000</td><td>$15,000</td><td>≈ $333</td></tr>
      <tr><td>$100,000</td><td>1.35</td><td>$135,000</td><td>$35,000</td><td>≈ $692</td></tr>
    </table></div>
    <p class="src">*About 195 business days in 9 months. Illustrative only, not an offer. Run your own numbers in the <a href="/calculator/">cost calculator</a>.</p>
    <div class="callout red"><strong>The honest part:</strong> a factor rate of 1.30 over 9 months works out to an APR well above 50%. Revenue-based financing costs more than a bank loan because it's faster, needs no collateral, and approves riskier files. Use it where the return is faster than the cost.</div>

    <h2>Two ways you repay</h2>
    <h3>1. Percentage of sales (split or holdback)</h3>
    <p>A fixed percentage, often 8% to 20%, of daily card sales goes to the funder until the payback is complete. Slow day, smaller payment. Busy day, you pay it down faster. Common for restaurants and retail.</p>
    <h3>2. Fixed daily or weekly ACH</h3>
    <p>A set amount is debited from your business checking every business day or every week, sized from your average deposits. It's easier to plan around. Ask about <strong>reconciliation</strong>, which lets you request a lower payment if revenue actually drops.</p>

    <h2>Who it's built for</h2>
    <ul>
      <li><strong>Businesses with steady deposits</strong> of $3,000 a month or more, and ideally $15,000+ for larger amounts</li>
      <li><strong>Seasonal businesses</strong> that need to stock up or staff up before revenue arrives, like <a href="/industries/landscaping/">landscaping</a>, <a href="/industries/hvac-plumbing/">HVAC</a> and <a href="/industries/retail/">retail</a></li>
      <li><strong>Slow-pay industries</strong> waiting 30 to 90 days on invoices, like <a href="/industries/trucking/">trucking</a>, <a href="/industries/construction/">construction</a> and <a href="/industries/medical-dental/">medical</a></li>
      <li><strong>Owners with bruised credit</strong> but strong sales. See <a href="/bad-credit-business-funding/">bad credit business funding</a></li>
    </ul>

    <h2>Revenue-based financing vs. other options</h2>
    <div class="table-wrap"><table>
      <tr><th></th><th>Revenue-based / MCA</th><th>Bank term loan</th><th>SBA 7(a)</th><th>Line of credit</th></tr>
      <tr><td>Speed</td><td>24–72 hours</td><td>2–6 weeks</td><td>30–90 days</td><td>1–14 days</td></tr>
      <tr><td>Credit</td><td>550+ common</td><td>680+ typical</td><td>650–690+ typical</td><td>600+ typical</td></tr>
      <tr><td>Collateral</td><td>Usually none</td><td>Often required</td><td>Required when available</td><td>Sometimes</td></tr>
      <tr><td>Paperwork</td><td>3 months of bank statements</td><td>Tax returns, financials</td><td>Extensive</td><td>Moderate</td></tr>
      <tr><td>Cost</td><td>Highest</td><td>Low</td><td>Lowest</td><td>Moderate</td></tr>
    </table></div>
    <p>Qualify for an SBA loan and can wait two months? Take the SBA loan. Need money this week, or the bank already said no? That's where revenue-based financing earns its keep. Read the full <a href="/compare/revenue-based-financing-vs-sba-loan/">RBF vs. SBA comparison</a>.</p>

    <h2>Questions to ask before you sign any offer</h2>
    <ol>
      <li>What is the total payback amount in dollars?</li>
      <li>What fees come out of my funding (origination, underwriting, ACH)? What lands in my account?</li>
      <li>Is there a discount if I pay it off early?</li>
      <li>How does reconciliation work if my sales drop?</li>
      <li>Is this a loan or a purchase of receivables, and does it include a personal guarantee?</li>
      <li>Does the contract allow additional financing, or does it prohibit "stacking"?</li>
    </ol>

    <h2>Frequently asked questions</h2>
    {faq_html(RBF_FAQ)}
  </article>
  <aside class="side">
    {router("Check your fit")}
    <div class="card blue" style="margin-top:18px"><h3>Related</h3><ul>
      <li><a href="/merchant-cash-advance/">Merchant cash advance</a></li>
      <li><a href="/business-line-of-credit/">Business line of credit</a></li>
      <li><a href="/calculator/">Factor rate calculator</a></li>
      <li><a href="/compare/mca-vs-business-loan/">MCA vs. business loan</a></li>
    </ul></div>
  </aside>
</div></section>
{cta_band()}"""
    render("/revenue-based-financing/", "Revenue-Based Financing: How It Works & Real Costs",
           "How revenue-based financing works: factor rates, repayment options, real cost examples, who qualifies, and how it compares to SBA and bank loans.",
           body, schema=[faq_schema(RBF_FAQ), {"@type": "Article", "headline": "Revenue-Based Financing for Small Business",
                                              "dateModified": __import__("build").TODAY, "author": {"@id": SITE + "/#org"},
                                              "publisher": {"@id": SITE + "/#org"}}], crumbs=crumbs, priority="0.9")


MCA_FAQ = [
    ("Is a merchant cash advance legal?",
     "Yes. A merchant cash advance is a commercial purchase of future receivables. Several states, including California, New York, Utah, Virginia, Georgia, Florida, Connecticut and Texas, have commercial financing laws that require disclosures or registration. Legitimate funders follow them."),
    ("What is a typical MCA factor rate?",
     "Most fall between 1.15 and 1.50. Strong files, with high steady deposits, longer time in business and few existing balances, get the low end."),
    ("Can I pay a merchant cash advance off early?",
     "That depends on the contract. Many MCAs fix the payback amount no matter when you pay. Some funders offer an early-payoff discount. Ask before you sign, and get it in writing."),
    ("What happens if my sales drop?",
     "With a true percentage-of-sales advance, payments drop automatically. With a fixed-debit advance, a reconciliation clause lets you request a lower payment based on actual deposits. Ask how the funder handles it before you sign."),
    ("What is MCA stacking?",
     "Stacking means taking a second or third advance while the first is still open. Each one adds a daily debit, and that's how businesses end up with payments larger than their margin. Disclose every open position. A consolidation is usually smarter."),
]


def mca():
    crumbs = [("/", "Home"), ("/merchant-cash-advance/", "Merchant Cash Advance")]
    body = page_hero("Merchant Cash Advance, Without the Games",
                     "Fast capital against your future sales. Learn how MCAs work, what they cost, the traps to avoid, and how to get funders competing for your deal.",
                     crumbs) + f"""
<section><div class="wrap layout">
  <article class="prose">
    <p class="updated">Updated {UPDATED}</p>
    <h2>How a merchant cash advance works</h2>
    <p>A merchant cash advance (MCA) is a lump sum paid to your business in exchange for a share of future sales. It isn't a loan. The funder buys a fixed dollar amount of your future receivables at a discount, and you deliver those receivables through daily or weekly debits or a split of card sales.</p>
    <p>Because the funder takes the risk that your sales slow down, MCAs can approve businesses with lower credit, short histories or no collateral, often in 24 to 72 hours.</p>

    <h2>Real cost example</h2>
    <p>A restaurant depositing $60,000 a month takes a <strong>$40,000</strong> advance at a <strong>1.32 factor rate</strong>:</p>
    <ul>
      <li>Total payback: $40,000 × 1.32 = <strong>$52,800</strong></li>
      <li>Cost of capital: <strong>$12,800</strong></li>
      <li>Over 8 months (about 173 business days): about <strong>$305 per business day</strong></li>
      <li>That's about 11% of average daily deposits, which is manageable if margins are healthy</li>
    </ul>
    <p>Plug your own numbers into the <a href="/calculator/">MCA calculator</a> to see the daily payment and estimated APR.</p>

    <h2>The 5 traps that sink businesses</h2>
    <h3>1. Stacking</h3>
    <p>A second advance to cover the first one's payments. Then a third. Each adds a daily debit. If your total daily debits pass 15% to 20% of daily deposits, stop and talk about consolidation.</p>
    <h3>2. Judging by the advance amount</h3>
    <p>A bigger number with a higher factor rate and a shorter term can wreck cash flow. Compare <em>total payback</em> and <em>daily payment as a percentage of deposits</em>.</p>
    <h3>3. Hidden fees</h3>
    <p>Origination and underwriting fees come out of the funding amount. A "$50,000 advance" can land as $47,500. Ask for the net funded amount.</p>
    <h3>4. No reconciliation</h3>
    <p>If your contract has fixed debits and no realistic way to adjust them when sales drop, a slow month becomes a crisis.</p>
    <h3>5. Brokers who shop your file everywhere</h3>
    <p>Your bank statements sent to 20 funders without your knowledge means 20 phone calls and possible hard pulls. Our partners work within their own funder networks and present the offers to you.</p>

    <h2>When an MCA is the right tool</h2>
    <ul>
      <li>A short-term opportunity with a clear return: bulk inventory discounts, a new contract, a seasonal ramp-up</li>
      <li>An emergency that would otherwise close you down: equipment failure, a tax lien, a key repair</li>
      <li>Bridging a known receivable: an insurance payout, a construction draw, freight invoices</li>
    </ul>
    <h2>When it isn't</h2>
    <ul>
      <li>Covering a monthly loss that's ongoing, not temporary</li>
      <li>Long-term projects like a building purchase, where SBA or bank debt is far cheaper</li>
      <li>When you'd qualify for a <a href="/business-line-of-credit/">line of credit</a> at a lower cost</li>
    </ul>

    <h2>Frequently asked questions</h2>
    {faq_html(MCA_FAQ)}
  </article>
  <aside class="side">
    {router("Get MCA offers")}
    <div class="card red" style="margin-top:18px"><h3>Already holding an offer?</h3><p>Our partners meet or beat funded offers, or pay you $500.</p><a href="/meet-or-beat/">See the guarantee →</a></div>
  </aside>
</div></section>
{cta_band()}"""
    render("/merchant-cash-advance/", "Merchant Cash Advance: Real Costs & Traps to Avoid",
           "Merchant cash advances explained honestly: factor rates, real cost examples, stacking traps, when an MCA makes sense, and how to get competing offers.",
           body, schema=[faq_schema(MCA_FAQ)], crumbs=crumbs, priority="0.9")


LOC_FAQ = [
    ("How much can I get on a business line of credit?",
     "Bank Breezy lists business lines of credit up to $150,000. Your limit depends on deposits, time in business and credit."),
    ("Do I pay interest on the full line?",
     "No. On most lines of credit you pay only on what you draw. Some lines charge a draw fee or a monthly maintenance fee, so read the offer."),
    ("Line of credit or merchant cash advance?",
     "If you qualify for a line, it's usually cheaper and more flexible for recurring gaps like payroll timing. An MCA fits one-time needs when you can't qualify for a line, or when speed matters most."),
]


def loc():
    crumbs = [("/", "Home"), ("/business-line-of-credit/", "Business Line of Credit")]
    body = page_hero("Business Line of Credit up to $150,000",
                     "Draw what you need, when you need it, and pay only for what you use. The best tool for recurring cash gaps.",
                     crumbs) + f"""
<section><div class="wrap layout">
  <article class="prose">
    <p class="updated">Updated {UPDATED}</p>
    <h2>Why a line of credit beats a lump sum for most cash gaps</h2>
    <p>Most small-business cash problems aren't one-time events. They're timing gaps that repeat: payroll lands before the big invoice clears, inventory is due before the season sells it, insurance claims pay in 30 days but rent is due on the 1st.</p>
    <p>A business line of credit is built for that. You get an approved limit, draw only what the gap requires, repay it when the money comes in, and draw again next time. You don't pay for capital you aren't using.</p>
    <h2>How it compares</h2>
    <div class="table-wrap"><table>
      <tr><th></th><th>Line of credit</th><th>Merchant cash advance</th></tr>
      <tr><td>Best for</td><td>Recurring, predictable gaps</td><td>One-time needs, urgent situations</td></tr>
      <tr><td>Cost</td><td>Interest on what you draw</td><td>Fixed factor rate on the full amount</td></tr>
      <tr><td>Reuse</td><td>Yes, as you repay</td><td>No, a new advance is needed</td></tr>
      <tr><td>Qualifying</td><td>Somewhat stricter</td><td>Most flexible</td></tr>
    </table></div>
    <h2>Who qualifies</h2>
    <p>Lines of credit through Bank Breezy go up to $150,000. Funders look at consistent deposits, time in business, owner credit, and how much debt you already carry. If you're turned down for a line, a smaller revenue-based advance paid on time can build the history to qualify next time.</p>
    <h2>Smart ways businesses use a line</h2>
    <ul>
      <li><strong>Medical and dental practices:</strong> covering payroll while insurance reimbursements process. <a href="/industries/medical-dental/">See the playbook</a></li>
      <li><strong>Cleaning and janitorial companies:</strong> paying crews weekly while commercial clients pay net-45. <a href="/industries/cleaning-services/">See the playbook</a></li>
      <li><strong>Contractors:</strong> buying materials for the next job while waiting on the last draw. <a href="/industries/construction/">See the playbook</a></li>
    </ul>
    <h2>Frequently asked questions</h2>
    {faq_html(LOC_FAQ)}
  </article>
  <aside class="side">
    <div class="card red"><h3>Apply for a line of credit</h3><p>Lines up to $150,000 through Bank Breezy, starting with a soft credit pull.</p>{partner_link("bb", "Check my line →", "btn btn-red btn-sm")}</div>
    {router("Not sure? Check your fit")}
  </aside>
</div></section>
{cta_band()}"""
    render("/business-line-of-credit/", "Business Line of Credit up to $150K | Soft-Pull Application",
           "Revolving business line of credit up to $150,000. Draw what you need, pay only on what you use. Soft-pull application, fast decisions.",
           body, schema=[faq_schema(LOC_FAQ)], crumbs=crumbs, priority="0.8")


BAD_FAQ = [
    ("What's the minimum credit score for business funding?",
     "David Allen Capital's standard program starts at a 550 owner FICO. Some revenue-based funders go lower when deposits are strong. Below 500, options get thin and expensive."),
    ("Will applying hurt my credit?",
     "Bank Breezy starts with a soft pull, which doesn't affect your score. Ask any funder whether a hard pull happens before you accept an offer."),
    ("Can I get funding with a tax lien or past bankruptcy?",
     "Sometimes. Open tax liens with a payment plan in good standing, and discharged bankruptcies, don't automatically disqualify you with every funder. Disclose them up front, because surprises found in underwriting kill deals."),
]


def bad_credit():
    crumbs = [("/", "Home"), ("/bad-credit-business-funding/", "Bad Credit Business Funding")]
    body = page_hero("Bad Credit Business Funding",
                     "Your credit score tells a story about the past. Your deposits tell a story about right now. Revenue-based funders listen to both.",
                     crumbs) + f"""
<section><div class="wrap layout">
  <article class="prose">
    <p class="updated">Updated {UPDATED}</p>
    <h2>Why banks say no, and revenue-based funders say yes</h2>
    <p>Banks lean heavily on personal credit, collateral and tax returns. In the Federal Reserve's Small Business Credit Survey, low credit scores and insufficient collateral are among the most common reasons applicants are turned down. (Source: <a href="https://www.fedsmallbusiness.org/2026-report-on-employer-firms">Fed Small Business Credit Survey</a>.)</p>
    <p>Revenue-based funders underwrite mainly on <strong>bank deposits</strong>. If money comes in consistently, a 560 credit score from a medical bill or a divorce three years ago doesn't have to be the end of the conversation.</p>
    <h2>What funders look at instead</h2>
    <ul>
      <li><strong>Average monthly deposits</strong> over the last 3 months, and whether they're steady or erratic</li>
      <li><strong>Negative days and NSFs</strong>: how often your balance goes below zero. Fewer is better</li>
      <li><strong>Existing advances and loans</strong> showing as daily or weekly debits</li>
      <li><strong>Time in business</strong>: 6 months is a common floor, and 1 to 2 years unlocks better pricing</li>
      <li><strong>Industry</strong>: some industries carry higher risk ratings</li>
    </ul>
    <h2>Where to apply with lower credit</h2>
    <p><strong>Under $15,000 a month in deposits:</strong> start with <strong>Bank Breezy</strong>, which begins with a soft pull and offers micro-funding from small amounts. {partner_link("bb", "Apply with Bank Breezy →", "btn btn-navy btn-sm")}</p>
    <p><strong>$15,000+ a month:</strong> <strong>David Allen Capital's</strong> standard program starts at a 550 FICO with 3 months of statements. {partner_link("dac", "Apply with DAC →", "btn btn-red btn-sm")}</p>
    <h2>5 ways to improve your approval odds this month</h2>
    <ol>
      <li><strong>Run every dollar through business checking.</strong> Cash you don't deposit doesn't count.</li>
      <li><strong>Stop the negative days.</strong> Even 30 days without an overdraft improves how your statements read.</li>
      <li><strong>Don't apply everywhere.</strong> Multiple hard pulls and stacked applications look desperate. Apply through one channel that shops for you.</li>
      <li><strong>Disclose everything.</strong> Liens, open advances and defaults always come out in underwriting. Saying it first keeps the deal alive.</li>
      <li><strong>Ask for less.</strong> A smaller first advance paid on time leads to better renewal pricing.</li>
    </ol>
    <div class="callout red"><strong>Be careful:</strong> lower credit usually means a higher factor rate. Use the <a href="/calculator/">calculator</a> and make sure the daily payment stays under about 10% to 15% of your average daily deposits.</div>
    <h2>Frequently asked questions</h2>
    {faq_html(BAD_FAQ)}
  </article>
  <aside class="side">{router("Check your options")}</aside>
</div></section>
{cta_band()}"""
    render("/bad-credit-business-funding/", "Bad Credit Business Funding Based on Revenue (550+)",
           "Business funding with bad credit, based on your bank deposits. Soft-pull start, 550+ FICO programs, and 5 ways to improve approval odds this month.",
           body, schema=[faq_schema(BAD_FAQ)], crumbs=crumbs, priority="0.8")


SAME_FAQ = [
    ("Can I really get business funding the same day?",
     "For smaller amounts, yes. Bank Breezy lists same-day micro-funding up to $10,000 and same-day side-gig funding from $500 to $5,000. Larger amounts typically fund the next business day after documents are verified."),
    ("What slows funding down?",
     "Missing bank statements, mismatched business names, undisclosed open advances, and applying late on a Friday. Have your documents ready before you apply."),
]


def same_day():
    crumbs = [("/", "Home"), ("/same-day-business-funding/", "Same-Day Business Funding")]
    body = page_hero("Same-Day & Next-Day Business Funding",
                     "When the truck breaks down or payroll is Friday, waiting six weeks on a bank isn't an option.",
                     crumbs) + f"""
<section><div class="wrap layout">
  <article class="prose">
    <p class="updated">Updated {UPDATED}</p>
    <h2>Funding timelines, honestly</h2>
    <div class="table-wrap"><table>
      <tr><th>Program</th><th>Amount</th><th>Typical speed</th></tr>
      <tr><td>Bank Breezy same-day micro-funding</td><td>Up to $10,000</td><td>Same day</td></tr>
      <tr><td>Bank Breezy side-gig funding</td><td>$500 – $5,000</td><td>Same day</td></tr>
      <tr><td>Bank Breezy business funding</td><td>Up to $2,000,000</td><td>Next day</td></tr>
      <tr><td>David Allen Capital funder network</td><td>Based on deposits</td><td>Commonly 1–3 business days</td></tr>
    </table></div>
    <p class="src">Amounts and speeds as published by the funding partners. Actual timing depends on verification and the funder.</p>
    <h2>How to get funded fastest</h2>
    <ol>
      <li><strong>Apply before noon on a business day.</strong> Wires and ACH cut-offs are real.</li>
      <li><strong>Have 3 months of bank statements as PDFs</strong>, downloaded from your bank and not edited, or be ready to connect your bank securely.</li>
      <li><strong>Make sure your business name matches</strong> across your bank account, EIN letter and application.</li>
      <li><strong>Disclose open advances</strong> so underwriting doesn't stall when it finds them.</li>
      <li><strong>Answer the phone.</strong> Verification calls are the most common delay.</li>
    </ol>
    <h2>Emergencies we see every week</h2>
    <ul>
      <li>A truck down with a load committed. <a href="/industries/trucking/">Trucking funding</a></li>
      <li>A walk-in cooler or hood system failure. <a href="/industries/restaurants/">Restaurant funding</a></li>
      <li>Materials needed to start a job before the deposit clears. <a href="/industries/construction/">Construction funding</a></li>
      <li>A lift or diagnostic machine failure. <a href="/industries/auto-repair/">Auto repair funding</a></li>
    </ul>
    <h2>Frequently asked questions</h2>
    {faq_html(SAME_FAQ)}
  </article>
  <aside class="side"><div class="card red"><h3>Need it today?</h3><p>Same-day micro-funding up to $10,000.</p>{partner_link("bb", "Start now →", "btn btn-red btn-sm")}</div>{router("Larger amount?")}</aside>
</div></section>
{cta_band()}"""
    render("/same-day-business-funding/", "Same-Day Business Funding up to $10K | Next-Day up to $2M",
           "Same-day business funding up to $10,000 and next-day offers up to $2M. What really affects timing, and how to get funded fastest.",
           body, schema=[faq_schema(SAME_FAQ)], crumbs=crumbs, priority="0.8")


def meet_or_beat():
    crumbs = [("/", "Home"), ("/meet-or-beat/", "Meet or Beat Guarantee")]
    faqs = [
        ("What counts as a competing offer?",
         "A funding contract from another alternative lender showing successful funding. A quote or verbal offer isn't enough. The partner needs to validate the contract."),
        ("How do I claim the $500?",
         "Submit your application through our partner link and include the competing funding contract. If the partner can't meet or beat it, the $500 is paid after the contract is validated, under the partner's current program terms."),
        ("Who runs the guarantee?",
         "The guarantee is offered by our funding partners (Bank Breezy, created by David Allen Capital), not by " + BRAND + ". Their current terms control."),
    ]
    body = page_hero("Meet or Beat, or They Pay You $500",
                     "Already got a funded offer somewhere else? Make our partners compete for it.", crumbs) + f"""
<section><div class="wrap layout">
  <article class="prose">
    <h2>How the guarantee works</h2>
    <p>Our funding partner states it plainly: if their funding platform can't meet or beat your best funding offer, they pay you <strong>$500</strong>.</p>
    <ol>
      <li><strong>Get your best offer elsewhere</strong> and accept it, so you have a funding contract.</li>
      <li><strong>Apply through our partner link</strong> and send a copy of that funding contract.</li>
      <li><strong>The partner validates it</strong> and tries to meet or beat the terms.</li>
      <li><strong>If they can't,</strong> they pay you $500 once the contract is validated.</li>
    </ol>
    <div class="callout"><strong>Fine print, in plain English:</strong> the program requires a copy of a funding contract from an alternative lender showing successful funding. Quotes, pre-approvals and verbal offers don't qualify. The guarantee is run by our funding partners under their current terms, which can change. Confirm the details when you apply.</div>
    <h2>Why this matters to you</h2>
    <p>Most funding shops make money by getting you to sign fast. A meet-or-beat guarantee does the opposite: it rewards you for shopping. Either you get better terms, or you get paid for your time.</p>
    <h2>What "better" means</h2>
    <p>Compare offers on <strong>total payback</strong>, <strong>daily or weekly payment</strong>, <strong>term length</strong>, <strong>fees taken from funding</strong> and <strong>early payoff terms</strong>, not just the advance amount. Run both offers through our <a href="/calculator/">calculator</a> side by side.</p>
    <h2>Frequently asked questions</h2>
    {faq_html(faqs)}
  </article>
  <aside class="side">
    <div class="card red"><h3>Put them to the test</h3>{partner_link("bb", "Submit my offer →", "btn btn-red btn-sm")}<p style="margin-top:12px;font-size:14px">$15K+ a month? <a href="{DAC}" rel="sponsored noopener" target="_blank">Use the David Allen Capital application</a>.</p></div>
  </aside>
</div></section>
{cta_band("Make them compete for your business")}"""
    render("/meet-or-beat/", "Meet or Beat Your Best Funding Offer, or Get $500",
           "Got a funded offer elsewhere? Our partners will meet or beat it, or pay you $500. Here's how the guarantee works and what qualifies.",
           body, schema=[faq_schema(faqs)], crumbs=crumbs, priority="0.8")


CALC_JS = """<script>
(function(){
  function $(id){return document.getElementById(id)}
  function money(n){return '$'+Math.round(n).toLocaleString('en-US')}
  function calc(){
    var A=+$('amt').value||0,f=+$('factor').value||0,m=+$('months').value||0,freq=$('freq').value,fee=+$('fee').value||0,dep=+$('dep').value||0;
    if(A<=0||f<=1||m<=0){return}
    var pay=A*f, n=freq==='daily'?Math.round(m*21.67):Math.round(m*4.33), per=pay/n, net=A*(1-fee/100);
    // Periodic IRR by bisection: net = sum(per/(1+r)^k)
    var lo=0,hi=1,r=0;for(var i=0;i<200;i++){r=(lo+hi)/2;var pv=per*(1-Math.pow(1+r,-n))/r;if(pv>net){lo=r}else{hi=r}}
    var ppy=freq==='daily'?252:52, apr=r*ppy*100;
    $('o-pay').textContent=money(pay);$('o-cost').textContent=money(pay-net);
    $('o-per').textContent=money(per)+(freq==='daily'?' / business day':' / week');
    $('o-net').textContent=money(net);$('o-apr').textContent=apr.toFixed(0)+'%';
    var share='';if(dep>0){var pctD=freq==='daily'?per/(dep/21.67)*100:per/(dep/4.33)*100;share=pctD.toFixed(1)+'% of deposits';
      $('o-share').style.color=pctD>15?'#ff8a99':'#9ff0b5'}
    $('o-share').textContent=share||'Enter deposits';
  }
  document.querySelectorAll('.calc input,.calc select').forEach(function(e){e.addEventListener('input',calc)});calc();
})();
</script>"""


def calculator():
    crumbs = [("/", "Home"), ("/calculator/", "Cost Calculator")]
    faqs = [
        ("How do I convert a factor rate to an APR?",
         "APR depends on the term and payment frequency, not just the factor rate. A 1.30 factor repaid daily over 6 months is a much higher APR than the same 1.30 over 18 months. This calculator estimates it by solving for the interest rate that matches your payment schedule."),
        ("What's a safe daily payment?",
         "A common rule of thumb is to keep total daily debits under 10% to 15% of average daily deposits. The calculator flags anything over 15% in red."),
        ("Is the estimated APR exact?",
         "No. It's an estimate based on the inputs. Your funder's written disclosure, required in several states, shows the official figures."),
    ]
    body = page_hero("MCA & Revenue-Based Financing Cost Calculator",
                     "See total payback, your daily or weekly payment, the share of your deposits it eats, and an estimated APR before you sign.",
                     crumbs) + f"""
<section><div class="wrap">
  <div class="calc card">
    <div>
      <label for="amt">Amount funded ($)</label><input id="amt" type="number" value="50000" min="1000" step="1000">
      <label for="factor">Factor rate</label><input id="factor" type="number" value="1.30" min="1.01" max="2" step="0.01">
      <label for="months">Term (months)</label><input id="months" type="number" value="9" min="1" max="36">
      <label for="freq">Payment frequency</label><select id="freq"><option value="daily">Daily (business days)</option><option value="weekly">Weekly</option></select>
      <label for="fee">Fees taken from funding (%)</label><input id="fee" type="number" value="3" min="0" max="15" step="0.5">
      <label for="dep">Your average monthly deposits ($)</label><input id="dep" type="number" value="60000" min="0" step="1000">
    </div>
    <div class="res" aria-live="polite">
      <div><span>Total payback</span><strong id="o-pay">–</strong></div>
      <div><span>Cash you actually receive</span><strong id="o-net">–</strong></div>
      <div><span>Total cost of capital</span><strong id="o-cost">–</strong></div>
      <div><span>Payment</span><strong id="o-per">–</strong></div>
      <div><span>Payment as % of deposits</span><strong id="o-share">–</strong></div>
      <div><span>Estimated APR</span><strong class="big" id="o-apr">–</strong></div>
      <p style="font-size:13px;color:#c9d7f5;margin:14px 0 0">Estimates only, not an offer. Assumes 21.67 business days or 4.33 weeks per month. Your funder's disclosure is the official source.</p>
    </div>
  </div>
</div></section>
<section class="alt"><div class="wrap narrow prose">
  <h2>How to read your results</h2>
  <p><strong>Cash you actually receive</strong> is what matters for your plans. Fees are usually deducted before funding.</p>
  <p><strong>Payment as a percentage of deposits</strong> is the number that keeps businesses safe. Under 10% is comfortable. Between 10% and 15%, watch closely. Over 15%, a slow month will hurt. If you already have another advance, add its payment in your head.</p>
  <p><strong>Estimated APR</strong> lets you compare against a line of credit or bank loan. Revenue-based financing will almost always be higher. The question is whether what you do with the money returns more than it costs.</p>
  <h2>Frequently asked questions</h2>
  {faq_html(faqs)}
</div></section>
{cta_band("Numbers look workable?", "Get real offers to plug in. Applying is free.")}
{CALC_JS}"""
    render("/calculator/", "MCA Calculator: Factor Rate to APR & Daily Payment",
           "Free MCA and revenue-based financing calculator. Convert factor rate to APR and see daily payment, total payback and payment as a share of deposits.",
           body, schema=[faq_schema(faqs), {"@type": "WebApplication", "name": "MCA Cost Calculator",
                                            "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
                                            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}],
           crumbs=crumbs, priority="0.9")


ALL_FAQ = HOME_FAQ + RBF_FAQ[2:5] + MCA_FAQ[1:5] + [
    ("Do you charge me a fee?",
     BRAND + " doesn't charge you to apply. We may be paid by funding partners when you're funded. Funders may deduct origination or underwriting fees from the funding amount, and those appear in your offer."),
    ("What states do you serve?",
     "Businesses across the United States can apply. Some funders don't operate in every state or industry, and several states require cost disclosures for commercial financing. Your offer will reflect the rules where your business is located."),
    ("What industries can't get funded?",
     "Restrictions vary by funder. Industries often limited or excluded include adult entertainment, firearms dealers, cannabis, gambling, and some financial services. Ask before you apply."),
    ("I have an open advance. Can I still apply?",
     "Yes, but disclose it. Depending on the balance and your deposits, options include a second position, a renewal, or a consolidation that lowers your daily payment."),
]


def faq():
    crumbs = [("/", "Home"), ("/faq/", "FAQ")]
    body = page_hero("Business Funding FAQ", "Straight answers about revenue-based financing, merchant cash advances, costs, credit and timing.", crumbs) + f"""
<section><div class="wrap narrow">{faq_html(ALL_FAQ)}</div></section>{cta_band()}"""
    render("/faq/", "Business Funding FAQ: Revenue-Based Financing & MCAs",
           "Answers to common questions about revenue-based financing and merchant cash advances: costs, credit scores, speed, early payoff, stacking and eligibility.",
           body, schema=[faq_schema(ALL_FAQ)], crumbs=crumbs, priority="0.7")


def about():
    crumbs = [("/", "Home"), ("/about/", "About")]
    body = page_hero("About " + BRAND, "Main-street funding, explained straight.", crumbs) + f"""
<section><div class="wrap narrow prose">
  <h2>Why we exist</h2>
  <p>Small businesses are the backbone of this country, and they get the worst deal in finance. Banks want collateral and two years of tax returns. Too many funding shops want a signature before the owner understands the payment.</p>
  <p>{BRAND} sits in the middle. We route business owners to funding platforms built for their size, we publish the real math, and we tell you when funding is the wrong answer.</p>
  <h2>How we work</h2>
  <ul>
    <li><strong>Two partners, matched by size.</strong> Businesses depositing $3,000 to $15,000 a month go to Bank Breezy. $15,000+ goes to David Allen Capital. Each one shops your file across its own funder network.</li>
    <li><strong>Industry-specific guidance.</strong> A trucker's cash problem isn't a dentist's. Our <a href="/industries/">industry playbooks</a> start from the real pain point.</li>
    <li><strong>Transparency first.</strong> Our <a href="/calculator/">calculator</a> shows the estimated APR that the industry often leaves out.</li>
  </ul>
  <h2>How we're paid</h2>
  <p>We're an independent referral partner, not a lender. When a business we refer gets funded, the funding partner may pay us. That costs you nothing extra. Read our full <a href="/disclosures/">disclosures</a>.</p>
  <h2>Contact</h2>
  <p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>{cta_band()}"""
    render("/about/", "About " + BRAND,
           "We match American small businesses with revenue-based funding platforms sized to their revenue, and publish the real costs. Independent referral partner.",
           body, crumbs=crumbs, priority="0.5")


def disclosures():
    crumbs = [("/", "Home"), ("/disclosures/", "Disclosures")]
    body = page_hero("Disclosures", "How we work, how we're paid, and what we're not.", crumbs) + f"""
<section><div class="wrap narrow prose">
  <h2>Not a lender</h2>
  <p>{BRAND} is an independent referral service. We are not a lender, funder, or bank, and we do not make credit decisions, issue offers, or set rates or terms. All funding decisions are made solely by third-party funders.</p>
  <h2>Referral relationships and compensation</h2>
  <p>We refer businesses to Bank Breezy and David Allen Capital, Inc. through referral links. We may receive compensation when a business we refer is funded. This does not increase the cost to you. These companies are independent of {BRAND}, and their names and trademarks belong to their owners.</p>
  <h2>Nature of products</h2>
  <p>Merchant cash advances and many revenue-based financing products are purchases of future receivables, not loans, and are not subject to usury limits that apply to loans. Lines of credit and term products are loans. Your contract states which you are receiving. Products may require a personal guarantee of performance.</p>
  <h2>No guarantee of approval or terms</h2>
  <p>Amounts, speeds, credit thresholds and programs described on this site come from the funding partners' published materials. They can change without notice and are not offers. Approval, amount, cost and term depend on the funder's review of your business.</p>
  <h2>Meet-or-Beat guarantee</h2>
  <p>The $500 meet-or-beat program is offered and administered by our funding partner under its terms, which require a copy of a funding contract from an alternative lender showing successful funding. {BRAND} does not pay the guarantee.</p>
  <h2>State disclosure laws</h2>
  <p>Several states, including California, New York, Utah, Virginia, Georgia, Florida, Connecticut, Kansas, Missouri and Texas, have laws requiring commercial financing providers to disclose costs or register. Funders provide the disclosures required for your business's location.</p>
  <h2>Educational content</h2>
  <p>Articles, calculators and industry guides are general education, not financial, legal or tax advice. Talk to your accountant or attorney about your situation.</p>
</div></section>"""
    render("/disclosures/", "Disclosures | " + BRAND, "Referral relationships, compensation, product nature and limitations of " + BRAND + ".",
           body, crumbs=crumbs, priority="0.3")


def privacy():
    crumbs = [("/", "Home"), ("/privacy/", "Privacy Policy")]
    body = page_hero("Privacy Policy", f"Last updated {UPDATED}.", crumbs) + f"""
<section><div class="wrap narrow prose">
  <h2>What this site collects</h2>
  <p>This website doesn't host a funding application form. Applications are completed on our funding partners' websites, and the information you enter there is governed by their privacy policies.</p>
  <p>Our web host may log standard technical data such as IP address, browser type, pages visited and timestamps for security and performance. If you email us, we receive your email address and whatever you include in the message.</p>
  <h2>How we use it</h2>
  <p>To respond to inquiries, operate and secure the site, and understand which pages are useful. We don't sell personal information.</p>
  <h2>Referral links</h2>
  <p>Links to our funding partners contain a referral code so the partner knows you came from us. When you click them, you leave this site and the partner's privacy policy applies.</p>
  <h2>Your choices</h2>
  <p>To ask about or delete information you've sent us, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>"""
    render("/privacy/", "Privacy Policy | " + BRAND, "Privacy policy for " + BRAND + ".", body, crumbs=crumbs, priority="0.2")


def not_found():
    body = page_hero("Page not found", "That page moved or never existed. Here's where to go next.") + f"""
<section><div class="wrap center"><p><a class="btn btn-red" href="/">Home</a> <a class="btn btn-outline" href="/industries/">Industries</a> <a class="btn btn-outline" href="/calculator/">Calculator</a></p></div></section>"""
    render("/404.html", "Page Not Found | " + BRAND, "Page not found.", body, noindex=True)


def industries_hub():
    crumbs = [("/", "Home"), ("/industries/", "Industries")]
    body = page_hero("Funding by Industry", "Every industry has a different cash flow trap. Find yours, see the numbers, and see how businesses like yours fix it.", crumbs) + f"""
<section><div class="wrap">{industry_grid()}</div></section>{cta_band()}"""
    render("/industries/", "Business Funding by Industry | Cash Flow Playbooks",
           "Funding playbooks for trucking, restaurants, construction, medical, auto repair, retail, salons, landscaping, HVAC, e-commerce, cleaning and gyms.",
           body, crumbs=crumbs, priority="0.8")


def build():
    for fn in (home, apply, rbf, mca, loc, bad_credit, same_day, meet_or_beat, calculator,
               faq, about, disclosures, privacy, not_found, industries_hub):
        fn()
