"""Pillar pages from the 500-page plan (RF-001 to RF-003) plus the /business-funding/ hub.

Rules for every page in this module:
- The exact primary keyword appears in the URL, H1, an H2, an H3, an H6,
  and in the first and last 150 words of the main content.
- A CTA follows every benefit section and every point where a reader is likely frustrated.
- Positioning: funding to grow revenue and scale, not debt for its own sake.
"""
from build import render, router, faq_html, faq_schema, partner_link, esc, UPDATED, SITE, TODAY, BRAND, BB

APPLY = "/apply/"


def hero(eyebrow, h1, lead, crumbs):
    parts = [f'<a href="{u}">{esc(n)}</a>' for u, n in crumbs[:-1]] + [esc(crumbs[-1][1])]
    return f"""<section class="hero page-hero flush"><div class="wrap"><div>
<div class="crumbs">{" › ".join(parts)}</div>
<h6 class="eyebrow">{eyebrow}</h6>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="ctas"><a class="btn btn-red" href="{APPLY}">See what I qualify for →</a>
<a class="btn btn-ghost" href="/calculator/">Run the real cost first</a></div>
<div class="trust"><span>Soft-pull start</span><span>Funding in as little as 24 hours after approval</span><span>$500 Visa Meet-or-Beat</span></div>
</div></div></section>"""


def cta(text, label="Start my free application →", href=APPLY, sponsored=False):
    rel = ' rel="sponsored noopener" target="_blank"' if sponsored else ""
    return f'<div class="cta-inline"><p>{text}</p><a class="btn btn-red"{rel} href="{href}">{label}</a></div>'


def closing_band(kw_sentence):
    return f"""<section><div class="wrap"><div class="cta-band">
  <div><h2>Make your next move a profitable one</h2><p>{kw_sentence}</p></div>
  <a class="btn" href="{APPLY}">Get matched now →</a>
</div></div></section>"""


def page(path, title, desc, crumbs, hero_html, article_html, faqs, closing, side_title):
    body = hero_html + f"""
<section><div class="wrap layout">
  <article class="prose">
    <p class="updated">Updated {UPDATED} · Reviewed against our funding partners' published program terms</p>
    {article_html}
    <h2>Frequently asked questions</h2>
    {faq_html(faqs)}
    {closing}
  </article>
  <aside class="side">
    {router(side_title)}
    <div class="card blue mt18"><h3>Keep reading</h3><ul>
      <li><a href="/business-funding/small-business-loans/">Small business loans</a></li>
      <li><a href="/business-funding/business-loans/">Business loans</a></li>
      <li><a href="/business-funding/business-line-of-credit/">Business line of credit</a></li>
      <li><a href="/revenue-based-financing/">Revenue-based financing</a></li>
      <li><a href="/calculator/">Cost calculator</a></li>
    </ul></div>
  </aside>
</div></section>"""
    render(path, title, desc, body, crumbs=crumbs, priority="0.95",
           schema=[faq_schema(faqs), {"@type": "Article", "headline": title, "dateModified": TODAY,
                                      "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}}])


FACTS = """<ul class="check">
<li>Funding from <strong>$10,000 to $2,000,000</strong>, depending on your deposits and history</li>
<li>One quick application reviewed across a marketplace of <strong>20+ funders</strong></li>
<li>Funding in as little as <strong>24 hours after approval</strong> and document verification</li>
<li>Stated screening starts at a <strong>550 credit score</strong> and <strong>4 months in business</strong></li>
<li><strong>No collateral</strong> required on revenue-based options</li>
<li>Lines of credit available for recurring needs</li>
</ul>
<p class="src">These are the partners' stated program parameters, not a promise of approval. Final amounts, costs and terms are set by the funder.</p>"""

UNDERWRITING = """<p>Funders review your last <strong>3 months of business bank statements</strong>. They're reading four things:</p>
<ol>
<li><strong>Deposits:</strong> how much real customer revenue comes in, and how steady it is.</li>
<li><strong>Payment history:</strong> whether existing obligations are paid on time.</li>
<li><strong>NSFs and returned payments:</strong> how often payments bounce.</li>
<li><strong>Daily balances:</strong> whether the account keeps a cushion or regularly runs near zero.</li>
</ol>"""


# --------------------------------------------------------------------------- RF-001
def small_business_loans():
    kw = "small business loans"
    crumbs = [("/", "Home"), ("/business-funding/", "Business Funding"), ("/business-funding/small-business-loans/", "Small Business Loans")]
    lead = ("Small business loans should make your business more money than they cost. We match growing owners with "
            "funders who look at what you actually deposit, so you can take the contract, hire the crew, or stock the shelves, "
            "without waiting months on a bank that already said no.")
    art = f"""
<div class="toc"><strong>On this page</strong><ol>
<li><a href="#growth">Small business loans built for growth</a></li>
<li><a href="#options">Your small business loans options</a></li>
<li><a href="#qualify">Who qualifies</a></li>
<li><a href="#cost">What small business loans really cost</a></li>
<li><a href="#apply">How to apply</a></li>
<li><a href="#compare">Compared with bank and SBA loans</a></li>
<li><a href="#wrong">When to wait</a></li>
</ol></div>

<p>Most owners who search for small business loans aren't looking to take on debt. They're looking at an opportunity that's bigger than their bank balance: a new contract, a second truck, a busy season they can finally staff for. This guide shows you how to fund that opportunity so it pays for itself, which options fit which goals, and what it really costs.</p>

<h2 id="growth">Small business loans built for growth, not just debt</h2>
<p>We have one rule: funding should buy revenue, not just time. Before we send you to an application, we want you to be able to finish this sentence: <em>"This money will bring in more than it costs, because…"</em></p>
<div class="growth">
<div><b>Win bigger work</b>Cover materials and payroll on a contract you couldn't float alone.</div>
<div><b>Add capacity</b>A truck, a bay, a crew or a location that earns from the first month.</div>
<div><b>Buy smarter</b>Bulk inventory and supplier discounts that cash-strapped competitors can't take.</div>
</div>
<h3>Use small business loans to buy revenue, not time</h3>
<p>A $40,000 advance that lets a contractor accept a $260,000 job is growth capital. The same $40,000 used to cover a loss that keeps repeating only postpones the problem, at a price. We'll tell you which one you're looking at, even when the honest answer is "not yet."</p>
{cta("<strong>Have a growth move ready?</strong> See what your revenue qualifies for in minutes. Checking is free and starts with a soft pull.")}

<h2 id="options">What small business loans are available through our partners</h2>
<p>"Small business loans" is what most people search for, but fast funding comes in a few forms. Some are loans. Others, like revenue-based funding, are purchases of future receivables. Each one fits a different goal:</p>
<div class="table-wrap"><table>
<tr><th>Option</th><th>Best for</th><th>How you repay</th><th>Speed</th></tr>
<tr><td><a href="/revenue-based-financing/">Revenue-based funding</a></td><td>One-time growth moves: equipment, inventory, a new contract</td><td>Fixed daily or weekly debit, or a share of sales</td><td>As fast as 24 hours after approval</td></tr>
<tr><td><a href="/business-funding/business-line-of-credit/">Business line of credit</a></td><td>Recurring gaps: payroll timing, seasonal stock</td><td>Interest or fees only on what you draw</td><td>Days</td></tr>
<tr><td><a href="/merchant-cash-advance/">Merchant cash advance</a></td><td>Card-heavy businesses that want payments that flex with sales</td><td>A percentage of daily card sales</td><td>As fast as 24 hours after approval</td></tr>
<tr><td>Term-style funding</td><td>Larger, planned investments</td><td>Fixed scheduled payments</td><td>Days to weeks</td></tr>
</table></div>
<h3>Which small business loans fit your goal?</h3>
<p>Match the shape of the money to the shape of the need. A one-time purchase that pays back in months fits a lump sum. A gap that comes back every month fits a line of credit. A business whose sales swing with the seasons does best with payments that move with revenue.</p>
{FACTS}
{cta("<strong>Not sure which option fits?</strong> One application gets your file in front of funders who compete for it. You choose the offer, or none at all.")}

<h2 id="qualify">Who qualifies for small business loans through our marketplace</h2>
<p>Banks lean on collateral, tax returns and years of history. Our funding partners lean on what your business does every day.</p>
<h3>Stated minimums for small business loans</h3>
<ul>
<li>A U.S. business with a <strong>business checking account</strong></li>
<li>At least <strong>4 months in business</strong></li>
<li>Steady deposits, typically <strong>$3,000+ a month</strong>. Businesses at $15,000+ a month qualify for larger programs</li>
<li>Owner credit score from <strong>550</strong></li>
<li>Your last <strong>3 months of business bank statements</strong></li>
</ul>
<h3>What funders read in your bank statements</h3>
{UNDERWRITING}
<div class="callout red"><strong>Turned down by your bank?</strong> You're far from alone. In the Federal Reserve's Small Business Credit Survey, about 60% of employer firms sought financing in the past year, and many came up short with traditional lenders. (Source: <a href="https://www.fedsmallbusiness.org/2026-report-on-employer-firms" rel="nofollow noopener" target="_blank">Fed Small Business Credit Survey</a>.) A "no" from the bank is often a "no" to your collateral, not to your business.</div>
{cta("<strong>Tired of hearing no?</strong> Let funders who underwrite on revenue take a look. Applying doesn't obligate you to anything.")}

<h2 id="cost">How much small business loans really cost</h2>
<p>Fast, flexible funding costs more than a bank loan. We'd rather you see that here than discover it on day 40. Most revenue-based offers use a <strong>factor rate</strong>: multiply the amount funded by the rate to get your total payback.</p>
<div class="table-wrap"><table>
<tr><th>Amount funded</th><th>Factor rate</th><th>Total payback</th><th>Cost</th><th>Daily payment (9 months)*</th></tr>
<tr><td>$25,000</td><td>1.20</td><td>$30,000</td><td>$5,000</td><td>≈ $154</td></tr>
<tr><td>$75,000</td><td>1.28</td><td>$96,000</td><td>$21,000</td><td>≈ $492</td></tr>
<tr><td>$150,000</td><td>1.32</td><td>$198,000</td><td>$48,000</td><td>≈ $1,015</td></tr>
</table></div>
<p class="src">*About 195 business days. Illustrative examples, not offers.</p>
<h3>Four numbers to check on every small business loans offer</h3>
<ol>
<li><strong>Net proceeds:</strong> what actually lands in your account after fees.</li>
<li><strong>Total payback:</strong> every dollar you'll repay.</li>
<li><strong>Payment and frequency:</strong> daily, weekly or monthly.</li>
<li><strong>Payment as a share of deposits:</strong> under about 10% is comfortable, and over 15% is risky.</li>
</ol>
{cta("<strong>Want the math before you commit?</strong> Our calculator converts any factor rate into an estimated APR and a daily payment.", "Open the cost calculator →", "/calculator/")}

<h2 id="apply">How to apply for small business loans in 4 steps</h2>
<ol>
<li><strong>Pick your revenue range</strong> at the top of this page. It sends you to the platform built for businesses your size.</li>
<li><strong>Complete the quick application</strong> and share 3 months of business bank statements.</li>
<li><strong>Compare offers</strong> on net proceeds, total payback and payment size, not just the headline amount.</li>
<li><strong>Accept the offer that pays for itself.</strong> Funds can arrive in as little as 24 hours after approval.</li>
</ol>
<p>Already holding an offer? Our partners will meet or beat a funded competing offer, or send you a <a href="/meet-or-beat/">$500 Visa gift card</a> (terms apply).</p>
{cta("<strong>Ready in 10 minutes.</strong> Have your statements handy and you could be comparing offers today.")}

<h2 id="compare">Small business loans vs. bank and SBA loans</h2>
<div class="table-wrap"><table>
<tr><th></th><th>Our marketplace</th><th>Bank loan</th><th>SBA 7(a)</th></tr>
<tr><td>Decision speed</td><td>Hours to days</td><td>Weeks</td><td>Often 30–90 days</td></tr>
<tr><td>Main factor</td><td>Bank deposits</td><td>Credit, collateral, financials</td><td>Credit, collateral, full documentation</td></tr>
<tr><td>Time in business</td><td>4+ months stated</td><td>Often 2+ years</td><td>Often 2+ years</td></tr>
<tr><td>Collateral</td><td>Not required on revenue-based options</td><td>Often</td><td>Required when available</td></tr>
<tr><td>Cost</td><td>Higher</td><td>Lower</td><td>Lowest</td></tr>
</table></div>
<p>If you qualify for an SBA loan and the opportunity can wait, take the SBA loan, because it's cheaper money. If the opportunity won't wait, or the bank has said no, our marketplace is built for exactly that. Read the full <a href="/compare/revenue-based-financing-vs-sba-loan/">revenue-based vs. SBA comparison</a>.</p>

<h2 id="wrong">When small business loans are the wrong move</h2>
<p>We'd rather lose an application than fund a mistake.</p>
<ul>
<li><strong>Sales are falling and the cause isn't fixed.</strong> Funding a shrinking business makes the hole deeper.</li>
<li><strong>You're covering a previous advance's payments.</strong> That's stacking. Ask about consolidation instead.</li>
<li><strong>The return is slower than the payback.</strong> Long-term projects like real estate belong with cheaper, longer financing.</li>
</ul>
<p>Not ready yet? Our <a href="/blog/get-business-funding-ready/">30-day funding-ready checklist</a> shows how to get there.</p>
"""
    faqs = [
        ("How fast can I get small business loans through your partners?",
         "Funding can arrive in as little as 24 hours after you're approved and your documents are verified. Applying early on a business day with your statements ready is the fastest path."),
        ("Do small business loans through your marketplace require collateral?",
         "Revenue-based options don't require collateral. Funders look at your deposits instead. Many agreements include a personal guarantee of performance, so read the contract."),
        ("What credit score do I need for small business loans?",
         "Stated screening starts at a 550 credit score. Funders weigh it alongside deposits, payment history, NSFs and daily balances, so the score alone doesn't decide the outcome."),
        ("How much can I get?",
         "Funding ranges from $10,000 to $2,000,000. Most first offers fall between 50% and 150% of one month's deposits."),
        ("Are you a lender?",
         BRAND + " is an independent referral partner, not a lender. Offers and terms come from the funders, and we may be paid when you're funded, at no added cost to you."),
    ]
    closing = f"""<h2>Put small business loans to work for growth</h2>
<p>The best small business loans are the ones you can point to a year later and say "that paid for itself." Start with a clear plan for the money, compare offers on total payback, and keep payments well inside your deposits. When you're ready, one application puts competing funders to work for you.</p>
{cta("<strong>Your next growth move starts here.</strong> Check your options for small business loans now, with no obligation.")}"""
    page("/business-funding/small-business-loans/",
         "Small Business Loans: Fast Funding to Grow, $10K–$2M",
         "Small business loans from $10K to $2M through 20+ funders. 550+ credit, 4+ months in business, funding in as little as 24 hours after approval.",
         crumbs, hero("Small business loans for owners who want to grow", "Small Business Loans That Pay for Themselves", lead, crumbs),
         art, faqs, closing, "Find small business loans for your size")
    return kw


# --------------------------------------------------------------------------- RF-002
def business_loans():
    crumbs = [("/", "Home"), ("/business-funding/", "Business Funding"), ("/business-funding/business-loans/", "Business Loans")]
    lead = ("Business loans are a tool, and the right one depends on what you're building. Whether it's a new crew, a second "
            "location or a supplier deal too good to pass up, we match you with funders who compete for your file, so the money "
            "you take earns more than it costs.")
    art = f"""
<div class="toc"><strong>On this page</strong><ol>
<li><a href="#test">The 3-question business loans test</a></li>
<li><a href="#goals">Business loans by goal</a></li>
<li><a href="#qualify">Requirements</a></li>
<li><a href="#cost">Cost and payments</a></li>
<li><a href="#compete">How funders compete for you</a></li>
<li><a href="#mistakes">Mistakes to avoid</a></li>
</ol></div>

<p>Most business loans content is a list of lenders and rates. This page is about the decision behind them: whether the funding will grow your business, which kind of business loans fit what you're doing, and how to get funders competing so you keep more of the return.</p>

<h2 id="test">The 3-question business loans test</h2>
<p>Run every funding decision through these three questions. If you can answer all three, you're borrowing to grow. If you can't, wait.</p>
<h3>1. What will business loans let you do that you can't do today?</h3>
<p>Name the specific move: "take the Henderson contract," "add a third install crew before July," "buy 2,000 units at the volume discount." Vague goals like "more cushion" are how owners end up paying for money they never put to work.</p>
<h3>2. How fast does that move pay back?</h3>
<p>If the move returns its cost within the funding term, the math works. A crew that bills $40,000 a month easily covers a $25,000 advance. A remodel that pays back over three years needs longer, cheaper money.</p>
<h3>3. Can your deposits carry the payment through a slow month?</h3>
<p>Keep total payments under about 10% to 15% of average deposits. That's the line between funding that fuels growth and funding that strains it.</p>
{cta("<strong>Passed the test?</strong> Then let funders compete for your deal. One application, a soft-pull start, and you're in control.")}

<h2 id="goals">Business loans by goal</h2>
<div class="table-wrap"><table>
<tr><th>Your growth goal</th><th>Best-fit funding</th><th>Why</th></tr>
<tr><td>Take on a bigger contract</td><td><a href="/revenue-based-financing/">Revenue-based funding</a></td><td>Fast lump sum for materials and labor before the first invoice pays</td></tr>
<tr><td>Hire ahead of demand</td><td>Revenue-based funding or a <a href="/business-funding/business-line-of-credit/">line of credit</a></td><td>Covers 60–90 days of payroll until new staff produce</td></tr>
<tr><td>Stock up for peak season</td><td>Percentage-of-sales funding</td><td>Payments rise and fall with your season</td></tr>
<tr><td>Recurring cash gaps</td><td>Business line of credit</td><td>Draw, repay, draw again, and pay only on what you use</td></tr>
<tr><td>Equipment that earns immediately</td><td>Revenue-based funding (speed) or equipment financing (cost)</td><td>Choose by how fast the equipment pays you back</td></tr>
<tr><td>Real estate or an acquisition</td><td>Bank or SBA loan</td><td>Long-term assets need long-term, lower-cost money</td></tr>
</table></div>
<h3>Industry playbooks for business loans</h3>
<p>Cash flow traps differ by trade. See how owners in your industry put business loans to work: <a href="/industries/trucking/">trucking</a>, <a href="/industries/construction/">construction</a>, <a href="/industries/restaurants/">restaurants</a>, <a href="/industries/medical-dental/">medical and dental</a>, <a href="/industries/hvac-plumbing/">HVAC</a> and <a href="/industries/">more</a>.</p>
{cta("<strong>Know your goal?</strong> Pick your revenue range and we'll route you to the platform built for businesses your size.")}

<h2 id="qualify">Business loans requirements, in plain English</h2>
<h3>Stated screening for business loans</h3>
<ul>
<li><strong>4+ months in business</strong>, with a U.S. business checking account</li>
<li><strong>$3,000+ in monthly deposits.</strong> $15,000+ a month opens larger programs</li>
<li><strong>550+ owner credit score</strong></li>
<li>Your <strong>last 3 months of bank statements</strong></li>
<li><strong>No collateral</strong> on revenue-based options</li>
</ul>
<h3>How business loans decisions really get made</h3>
{UNDERWRITING}
<p>Strong, steady deposits can outweigh a bruised credit score. A clean account with no NSFs can earn better pricing than a higher score with an overdrawn balance.</p>
<div class="callout red"><strong>Weeks of paperwork, and still no answer from the bank?</strong> Bank underwriting rewards collateral and long history. Revenue-based underwriting rewards what you're doing right now.</div>
{cta("<strong>Skip the six-week wait.</strong> Get a decision based on your deposits, often within a day.")}

<h2 id="cost">What business loans cost, and how payments work</h2>
<p>Revenue-based business loans are priced with a factor rate, typically between 1.15 and 1.50. A $50,000 advance at 1.25 means $62,500 in total payback. Payments come out daily or weekly, or as a share of card sales.</p>
<h3>Compare business loans offers the right way</h3>
<ul>
<li><strong>Net proceeds</strong> after any fees deducted from funding</li>
<li><strong>Total payback</strong> in dollars, not just the rate</li>
<li><strong>Payment size versus your deposits</strong></li>
<li><strong>Early payoff terms</strong>: is there a discount if you finish early?</li>
<li><strong>Reconciliation</strong>: can payments adjust if revenue drops?</li>
</ul>
{cta("<strong>Stop guessing at the real price.</strong> See total payback, the daily payment and an estimated APR in seconds.", "Run my numbers →", "/calculator/")}

<h2 id="compete">How our funders compete for your business loans</h2>
<p>A single lender gives you a single answer. Our partners put your file in front of a marketplace of <strong>20+ funders</strong>, so offers compete on amount, cost and term. Businesses depositing $3,000 to $15,000 a month go through <strong>Bank Breezy</strong>. Businesses depositing $15,000+ a month go through <strong>David Allen Capital</strong>.</p>
<p>Already holding a funded offer? Our partners will meet or beat it, or send you a <a href="/meet-or-beat/">$500 Visa gift card</a> (terms apply).</p>
{cta("<strong>Make them compete.</strong> One application, multiple funders, and a $500 Visa guarantee behind it.")}

<h2 id="mistakes">Business loans mistakes that cost owners the most</h2>
<ol>
<li><strong>Taking the biggest offer.</strong> Borrow what the plan needs, not what you're approved for.</li>
<li><strong>Stacking advances.</strong> A second advance to cover the first one's payments is a spiral. Ask about consolidation.</li>
<li><strong>Ignoring the payment-to-deposit ratio.</strong> That ratio, not the factor rate, is what squeezes cash flow.</li>
<li><strong>Short money for long projects.</strong> Fund real estate and acquisitions with long-term debt.</li>
<li><strong>Not disclosing open balances.</strong> Underwriting finds them, and hiding them kills deals.</li>
</ol>
"""
    faqs = [
        ("What are the easiest business loans to get?",
         "Revenue-based options typically have the most flexible requirements: 4+ months in business, a 550+ credit score and steady deposits. They cost more than bank loans, so use them for moves with a fast return."),
        ("Can I get business loans with bad credit?",
         "Often, yes. Stated screening starts at 550, and funders weigh deposits, payment history and daily balances heavily. See our <a href=\"/bad-credit-business-funding/\">bad credit funding guide</a>."),
        ("How long do business loans take?",
         "Funding can arrive in as little as 24 hours after approval through our partners. Bank loans often take weeks, and SBA loans often take 30 to 90 days."),
        ("Do business loans hurt my credit?",
         "The Bank Breezy application starts with a soft pull, which doesn't affect your score. Some funders run a hard pull before final approval, and your offer will say so."),
    ]
    closing = f"""<h2>Choose business loans that grow the business</h2>
<p>Good business loans have a job to do, a payback timeline and a payment your deposits can carry. Pass the three-question test, compare offers on total cost, and let competing funders sharpen the terms. When the numbers say grow, we're ready to help you find the business loans that make it happen.</p>
{cta("<strong>Ready to grow?</strong> Compare business loans offers from competing funders. It's free to check.")}"""
    page("/business-funding/business-loans/",
         "Business Loans to Scale: Compare 20+ Funders, $10K–$2M",
         "Business loans that pay for themselves. Use the 3-question growth test, match funding to your goal, and get 20+ funders competing for your deal.",
         crumbs, hero("Business loans for owners who want to scale", "Business Loans Built to Grow Revenue", lead, crumbs),
         art, faqs, closing, "Compare business loans")


# --------------------------------------------------------------------------- RF-003
def line_of_credit():
    crumbs = [("/", "Home"), ("/business-funding/", "Business Funding"), ("/business-funding/business-line-of-credit/", "Business Line of Credit")]
    lead = ("A business line of credit gives you a standing pool of capital to draw on when growth calls. Pay only on what you "
            "use, repay as revenue comes in, and draw again. Lines up to $150,000 start with a soft credit pull.")
    art = f"""
<div class="toc"><strong>On this page</strong><ol>
<li><a href="#how">How a business line of credit works</a></li>
<li><a href="#growth">Growth uses</a></li>
<li><a href="#vs">Line of credit vs. lump-sum funding</a></li>
<li><a href="#qualify">Requirements</a></li>
<li><a href="#costs">Costs to watch</a></li>
<li><a href="#manage">Using your line well</a></li>
</ol></div>

<p>A business line of credit is the most flexible money a growing business can have. Instead of taking one lump sum and paying on all of it, you get an approved limit and draw only what each opportunity needs. Repay it, and that credit is available again for the next one.</p>

<h2 id="how">How a business line of credit works</h2>
<h3>Draw, repay, repeat: the business line of credit cycle</h3>
<ol>
<li><strong>Get approved for a limit.</strong> Lines through Bank Breezy go up to $150,000.</li>
<li><strong>Draw what you need.</strong> Use $8,000 for inventory this week and nothing next month.</li>
<li><strong>Pay only on your balance.</strong> Interest or fees apply to what you've drawn, not the full limit. On a $50,000 line with $10,000 drawn, you pay on $10,000.</li>
<li><strong>Repay and reuse.</strong> As you pay it down, the available credit comes back.</li>
</ol>
<p class="src">How revolving business credit works is explained by <a href="https://stripe.com/en-gi/resources/more/business-line-of-credit" rel="nofollow noopener" target="_blank">Stripe</a> and <a href="https://www.capitalone.com/learn-grow/business-resources/what-is-a-business-line-of-credit/" rel="nofollow noopener" target="_blank">Capital One</a>. Your terms are set by your funder.</p>
<p>Many lines have a <strong>draw period</strong>, often one to five years depending on the lender. When it ends, the line may renew, convert to a term payment schedule, or come due.</p>
{cta("<strong>Want capital on standby?</strong> Check your business line of credit with a soft pull. Your score isn't affected.", "Check my line →", BB, sponsored=True)}

<h2 id="growth">Growth uses for a business line of credit</h2>
<div class="growth">
<div><b>Take the contract</b>Cover the first payrolls on new work while the client pays net-30 or net-45.</div>
<div><b>Stock up early</b>Buy seasonal inventory ahead of the rush, and repay as it sells.</div>
<div><b>Grab the discount</b>Pay suppliers early for 2% to 5% off when the savings beat your cost.</div>
</div>
<h3>Where a business line of credit pays for itself</h3>
<ul>
<li><strong>Medical and dental practices</strong> covering payroll while insurance claims process. <a href="/industries/medical-dental/">See the playbook</a></li>
<li><strong>Cleaning and janitorial companies</strong> paying crews weekly while commercial clients pay net-45. <a href="/industries/cleaning-services/">See the playbook</a></li>
<li><strong>Contractors</strong> buying materials for the next job while waiting on the last draw. <a href="/industries/construction/">See the playbook</a></li>
<li><strong>Retailers and e-commerce sellers</strong> reordering top sellers before they stock out. <a href="/industries/ecommerce/">See the playbook</a></li>
</ul>
{cta("<strong>Stop turning down work because the timing's off.</strong> A line of credit bridges the gap between doing the work and getting paid.")}

<h2 id="vs">Business line of credit vs. lump-sum funding</h2>
<div class="table-wrap"><table>
<tr><th></th><th>Business line of credit</th><th>Revenue-based lump sum</th></tr>
<tr><td>Best for</td><td>Recurring, predictable gaps</td><td>One-time growth moves</td></tr>
<tr><td>What you pay on</td><td>Only the amount drawn</td><td>The full amount funded</td></tr>
<tr><td>Reusable</td><td>Yes, as you repay</td><td>No. You'd need new funding</td></tr>
<tr><td>Qualifying</td><td>Somewhat stricter</td><td>Most flexible</td></tr>
<tr><td>Typical size</td><td>Up to $150,000 through Bank Breezy</td><td>$10,000 to $2,000,000</td></tr>
</table></div>
<h3>When to choose a business line of credit instead</h3>
<p>If the same cash gap comes back every month, choose the line. If you need one larger amount for a single move, like a truck, a buildout or a big inventory order, a <a href="/revenue-based-financing/">revenue-based lump sum</a> is usually the better fit. Many growing businesses use both.</p>

<h2 id="qualify">Business line of credit requirements</h2>
<ul>
<li><strong>4+ months in business</strong> and a U.S. business checking account</li>
<li><strong>Steady monthly deposits</strong>, with the last 3 months of statements</li>
<li><strong>550+ owner credit score</strong> as stated screening. Stronger credit tends to unlock larger limits</li>
<li><strong>No collateral</strong> on most unsecured lines</li>
</ul>
<h6 class="eyebrow">Business line of credit underwriting</h6>
{UNDERWRITING}
<div class="callout red"><strong>Declined for a line before?</strong> A smaller revenue-based advance, paid on time, builds the track record many funders want before they extend a revolving line.</div>
{cta("<strong>Declined elsewhere?</strong> Let our marketplace look at your deposits instead of just your score.")}

<h2 id="costs">Business line of credit costs to watch</h2>
<ul>
<li><strong>Interest or fee on each draw.</strong> Rates are often variable and tied to a benchmark like Prime.</li>
<li><strong>Draw fees</strong> charged each time you pull funds, on some lines.</li>
<li><strong>Maintenance or inactivity fees</strong> for keeping the line open, on some lines.</li>
<li><strong>Payment schedule:</strong> weekly or monthly, and whether early payments are interest-only.</li>
</ul>
<p class="src">Common fee structures are described by <a href="https://www.xero.com/us/guides/business-line-of-credit/" rel="nofollow noopener" target="_blank">Xero</a>. Your offer lists the exact costs.</p>
{cta("<strong>Compare the real cost before you draw.</strong> Run any offer through our free calculator.", "Open the calculator →", "/calculator/")}

<h2 id="manage">How to use your business line of credit well</h2>
<ol>
<li><strong>Draw for a reason.</strong> Every draw should tie to revenue: a contract, an order, a season.</li>
<li><strong>Repay from the money that draw creates.</strong> When the client pays, pay down the line.</li>
<li><strong>Keep usage moderate.</strong> Staying well below your limit keeps the line available and healthy.</li>
<li><strong>Open it before you need it.</strong> The best time to set up a line is when your statements are strong.</li>
</ol>
"""
    faqs = [
        ("How much can I get with a business line of credit?",
         "Lines through Bank Breezy go up to $150,000. Your limit depends on your deposits, time in business, credit and existing balances."),
        ("Does a business line of credit require collateral?",
         "Most lines offered through our partners are unsecured, so no collateral is required. A personal guarantee may be required. Check your offer."),
        ("Will applying for a business line of credit hurt my credit?",
         "The Bank Breezy application starts with a soft pull, which doesn't affect your score. A hard pull may happen before final approval, and you'll be told first."),
        ("Do I pay interest on the full line?",
         "No. You pay on what you draw. Some lines add draw or maintenance fees, which are listed in your offer."),
        ("Can a new business get a line of credit?",
         "Stated screening starts at 4 months in business. Newer businesses often start with a smaller revenue-based advance and qualify for a line later."),
    ]
    closing = f"""<h2>Open a business line of credit before the next opportunity</h2>
<p>Growth rarely arrives on schedule. A business line of credit means that when the big order, the new client or the early-pay discount shows up, you can say yes. Set it up while your statements are strong, draw with purpose, and repay from the revenue each draw creates. Check your business line of credit today.</p>
{cta("<strong>Get capital on standby.</strong> Check your business line of credit with a soft pull, up to $150,000.", "Check my line →", BB, sponsored=True)}"""
    page("/business-funding/business-line-of-credit/",
         "Business Line of Credit up to $150K | Soft-Pull Check",
         "A business line of credit up to $150K for growth. Draw what you need, pay only on what you use, and reuse it. Soft-pull start, 4+ months in business.",
         crumbs, hero("Business line of credit for growing companies", "Business Line of Credit: Capital on Standby for Growth", lead, crumbs),
         art, faqs, closing, "Business line of credit or lump sum?")


def hub():
    from build import page_hero, cta_band
    crumbs = [("/", "Home"), ("/business-funding/", "Business Funding")]
    body = page_hero("Business Funding Options", "Every way we help growing businesses get funded, matched to what you're building.", crumbs) + """
<section><div class="wrap"><div class="grid g3">
<a class="card" href="/business-funding/small-business-loans/"><h3>Small business loans</h3><p>Fast funding from $10K to $2M for owners ready to grow.</p><span class="more">Explore →</span></a>
<a class="card" href="/business-funding/business-loans/"><h3>Business loans</h3><p>Match funding to your growth goal with the 3-question test.</p><span class="more">Explore →</span></a>
<a class="card" href="/business-funding/business-line-of-credit/"><h3>Business line of credit</h3><p>Up to $150K on standby. Pay only on what you draw.</p><span class="more">Explore →</span></a>
<a class="card" href="/revenue-based-financing/"><h3>Revenue-based financing</h3><p>Capital sized to your deposits, repaid as you earn.</p><span class="more">Explore →</span></a>
<a class="card" href="/merchant-cash-advance/"><h3>Merchant cash advance</h3><p>Payments that flex with your card sales.</p><span class="more">Explore →</span></a>
<a class="card" href="/same-day-business-funding/"><h3>Same-day funding</h3><p>Micro-funding up to $10K when it can't wait.</p><span class="more">Explore →</span></a>
</div></div></section>""" + cta_band()
    render("/business-funding/", "Business Funding Options for Growing Companies | " + BRAND,
           "Small business loans, business loans, lines of credit, revenue-based financing and more, matched to your growth goal.",
           body, crumbs=crumbs, priority="0.8")


def build():
    small_business_loans()
    business_loans()
    line_of_credit()
    hub()
