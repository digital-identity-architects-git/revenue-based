"""Comparison pages and guides."""
from build import render, router, cta_band, faq_html, faq_schema, page_hero, UPDATED, SITE, TODAY


def article(path, title, desc, h1, lead, crumbs, inner, faqs, priority="0.7"):
    body = page_hero(h1, lead, crumbs) + f"""
<section><div class="wrap layout">
  <article class="prose"><p class="updated">Updated {UPDATED}</p>{inner}
  <h2>Frequently asked questions</h2>{faq_html(faqs)}</article>
  <aside class="side">{router()}</aside>
</div></section>{cta_band()}"""
    render(path, title, desc, body, crumbs=crumbs, priority=priority,
           schema=[faq_schema(faqs), {"@type": "Article", "headline": h1, "dateModified": TODAY,
                                      "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}}])


def compare_hub():
    crumbs = [("/", "Home"), ("/compare/", "Compare")]
    body = page_hero("Compare Business Funding Options", "Side-by-side, with no spin. Pick the cheapest tool that solves your problem in the time you have.", crumbs) + """
<section><div class="wrap"><div class="grid g3">
<a class="card" href="/compare/mca-vs-business-loan/"><h3>MCA vs. business loan</h3><p>Speed and approval odds against cost. When each one wins.</p><span class="more">Read →</span></a>
<a class="card" href="/compare/revenue-based-financing-vs-sba-loan/"><h3>Revenue-based financing vs. SBA loan</h3><p>The cheapest money in small business against the fastest. How to use both.</p><span class="more">Read →</span></a>
<a class="card" href="/business-funding/business-line-of-credit/"><h3>Line of credit vs. lump sum</h3><p>Why recurring gaps need revolving money.</p><span class="more">Read →</span></a>
</div></div></section>""" + cta_band()
    render("/compare/", "Compare Business Funding: MCA vs. Loan vs. SBA vs. Line of Credit",
           "Honest side-by-side comparisons of merchant cash advances, revenue-based financing, SBA loans, bank loans and lines of credit.",
           body, crumbs=crumbs, priority="0.6")


def mca_vs_loan():
    crumbs = [("/", "Home"), ("/compare/", "Compare"), ("/compare/mca-vs-business-loan/", "MCA vs. Business Loan")]
    inner = """
<h2>The short answer</h2>
<p>If you qualify for a business loan and can wait for it, the loan is cheaper. A merchant cash advance wins when you need money in days, when the bank has said no, or when you want payments that move with your sales.</p>
<div class="table-wrap"><table>
<tr><th></th><th>Merchant cash advance</th><th>Business term loan</th></tr>
<tr><td>What it is</td><td>Purchase of future receivables</td><td>Debt with interest</td></tr>
<tr><td>Typical speed</td><td>24–72 hours</td><td>1–6 weeks (online); weeks to months (bank)</td></tr>
<tr><td>Credit</td><td>550+ common</td><td>600–680+ typical</td></tr>
<tr><td>Time in business</td><td>6 months+</td><td>1–2 years+</td></tr>
<tr><td>Pricing</td><td>Factor rate (1.15–1.50 typical)</td><td>Interest rate (APR)</td></tr>
<tr><td>Payments</td><td>Daily or weekly; some flex with sales</td><td>Fixed monthly or weekly</td></tr>
<tr><td>Early payoff</td><td>Often no savings unless a discount is offered</td><td>Usually saves interest</td></tr>
<tr><td>Collateral</td><td>Usually none; personal guarantee of performance</td><td>Often required</td></tr>
</table></div>
<h2>When the MCA wins</h2>
<ul><li><strong>Speed decides the outcome.</strong> A broken truck, a failed cooler, a contract that starts Monday.</li>
<li><strong>The bank already said no</strong> because of credit, time in business or collateral.</li>
<li><strong>Revenue is seasonal or lumpy</strong>, and a percentage-of-sales payment protects slow months.</li></ul>
<h2>When the loan wins</h2>
<ul><li><strong>You can wait</strong> 2 to 8 weeks.</li>
<li><strong>The use is long-term</strong>: real estate, an acquisition, a major buildout.</li>
<li><strong>You qualify.</strong> Strong credit, 2+ years in business and clean financials mean you shouldn't pay MCA pricing.</li></ul>
<h2>The smart play: use both</h2>
<p>Many owners use a fast advance to grab an opportunity now, then refinance into cheaper debt once the bank or SBA loan closes. Just make sure the advance contract allows it and you understand any early payoff terms.</p>"""
    faqs = [("Is an MCA more expensive than a loan?", "Almost always, when measured as APR. You pay for speed, flexibility and approval odds. Use the <a href=\"/calculator/\">calculator</a> to see an estimated APR."),
            ("Does an MCA show up on my credit report?", "Most MCA funders don't report to personal credit bureaus while you're paying as agreed. Loans more often do, which can help build credit.")]
    article("/compare/mca-vs-business-loan/", "MCA vs. Business Loan: Which Is Right for Your Business?",
            "Merchant cash advance vs. business term loan compared on speed, cost, credit, payments and early payoff, with when each one wins.",
            "Merchant Cash Advance vs. Business Loan", "Speed and approval odds against cost. Here's how to choose.", crumbs, inner, faqs)


def rbf_vs_sba():
    crumbs = [("/", "Home"), ("/compare/", "Compare"), ("/compare/revenue-based-financing-vs-sba-loan/", "RBF vs. SBA")]
    inner = """
<h2>The short answer</h2>
<p>SBA loans are some of the cheapest money a small business can get, but they're slow, paperwork-heavy and hard to qualify for. Revenue-based financing is fast and flexible, and it costs more. If you qualify for SBA and can wait, take the SBA. If you can't wait, or can't qualify, revenue-based financing fills the gap.</p>
<div class="table-wrap"><table>
<tr><th></th><th>Revenue-based financing</th><th>SBA 7(a)</th></tr>
<tr><td>Speed</td><td>24–72 hours</td><td>Often 30–90 days</td></tr>
<tr><td>Documents</td><td>3 months of bank statements</td><td>Tax returns, financials, business plan, debt schedule, and more</td></tr>
<tr><td>Credit</td><td>550+ common</td><td>Strong credit expected</td></tr>
<tr><td>Collateral</td><td>Usually none</td><td>Required when available</td></tr>
<tr><td>Term</td><td>Months</td><td>Up to 10 years (working capital) or 25 years (real estate)</td></tr>
<tr><td>Cost</td><td>Higher</td><td>Lower, with rates capped by SBA rules</td></tr>
</table></div>
<h2>Using revenue-based financing as an SBA bridge</h2>
<p>A common move: a business wins a contract or a once-in-a-decade equipment deal that can't wait 60 days. They take a short revenue-based advance to act now, then fold it into the SBA loan when it closes. Ask your SBA lender up front how it treats existing advances, because some lenders require them paid off at closing.</p>
<h2>Who should skip SBA and go straight to revenue-based financing?</h2>
<ul><li>Businesses under 2 years old without strong collateral</li>
<li>Owners whose credit is still rebuilding</li>
<li>Short-term, fast-return needs where an SBA loan's paperwork outweighs its savings</li></ul>"""
    faqs = [("Can I get an SBA loan if I have an MCA?", "Possibly. SBA lenders review existing debt, and many will want the advance refinanced or paid off at closing. Disclose it early."),
            ("What's the fastest SBA option?", "SBA Express loans have faster lender turnaround, but they still involve full underwriting. Expect weeks, not days.")]
    article("/compare/revenue-based-financing-vs-sba-loan/", "Revenue-Based Financing vs. SBA Loan: Speed vs. Cost",
            "Revenue-based financing vs. SBA 7(a) loans compared: speed, documents, credit, collateral, cost, and how to use revenue-based financing as an SBA bridge.",
            "Revenue-Based Financing vs. SBA Loan", "The cheapest money in small business against the fastest. How to choose, and how to use both.", crumbs, inner, faqs)


def funding_ready():
    crumbs = [("/", "Home"), ("/blog/", "Guides"), ("/blog/get-business-funding-ready/", "Get Funding-Ready")]
    inner = """
<h2>Funders read your bank statements like a report card</h2>
<p>Revenue-based funders make most of their decision from three months of business bank statements. A few weeks of discipline can change your offer, or turn a decline into an approval.</p>
<h2>The 30-day funding-ready checklist</h2>
<ol>
<li><strong>Deposit every dollar into business checking.</strong> Cash kept out of the bank, sales run through a personal account, or Zelle payments to your personal phone don't count toward your revenue.</li>
<li><strong>Eliminate negative days.</strong> Overdrafts and NSF fees are the biggest red flag on a statement. Keep a cushion, even a small one.</li>
<li><strong>Separate personal and business spending.</strong> Clean statements underwrite faster.</li>
<li><strong>Know your average monthly deposits.</strong> Add up the last 3 months of deposits, not counting transfers between your own accounts or loan proceeds, and divide by 3.</li>
<li><strong>List every open advance and loan.</strong> Balance, daily or weekly payment, and funder. Funders find them, so disclosing them first keeps trust.</li>
<li><strong>Get current on taxes</strong>, or get on a payment plan and keep the documentation handy.</li>
<li><strong>Match your names.</strong> Your bank account, EIN letter and state registration should all show the same legal business name.</li>
<li><strong>Know exactly what the money is for</strong>, and how it pays itself back. Funders like a clear plan, and so does your future self.</li>
</ol>
<h2>Under $3,000 a month in deposits?</h2>
<p>Most revenue-based programs start around $3,000 a month in consistent deposits. Below that, focus on growing and documenting revenue first. Run all sales through business checking for 3 straight months, and you'll have the history funders need.</p>
<h2>Which program fits once you're ready</h2>
<p>$3,000 to $15,000 a month: Bank Breezy. $15,000+ a month with 3 months of statements: David Allen Capital. The selector on this page sends you to the right one.</p>"""
    faqs = [("Do transfers between my own accounts count as revenue?", "No. Funders exclude transfers, loan proceeds and owner injections. Only real customer revenue counts."),
            ("How many months of statements do I need?", "Three is standard. Some funders ask for four to six for larger amounts.")]
    article("/blog/get-business-funding-ready/", "Get Business Funding-Ready in 30 Days: A Checklist",
            "What funders look for in your bank statements and a 30-day checklist to improve approval odds and pricing for revenue-based business funding.",
            "Get Funding-Ready in 30 Days", "What funders actually look for in your bank statements, and how to fix it fast.", crumbs, inner, faqs)


def blog_hub():
    crumbs = [("/", "Home"), ("/blog/", "Guides")]
    body = page_hero("Funding Guides", "Practical guides for owners who want the money and the truth.", crumbs) + """
<section><div class="wrap"><div class="grid g3">
<a class="card" href="/blog/get-business-funding-ready/"><h3>Get funding-ready in 30 days</h3><p>The bank statement checklist funders actually use.</p><span class="more">Read →</span></a>
<a class="card" href="/revenue-based-financing/"><h3>Revenue-based financing explained</h3><p>Factor rates, repayment and real costs.</p><span class="more">Read →</span></a>
<a class="card" href="/merchant-cash-advance/"><h3>Merchant cash advance traps</h3><p>Stacking, hidden fees, and how to avoid them.</p><span class="more">Read →</span></a>
</div></div></section>""" + cta_band()
    render("/blog/", "Business Funding Guides | " + "Revenue Based Funding", "Practical guides on revenue-based financing, merchant cash advances and getting funding-ready.",
           body, crumbs=crumbs, priority="0.6")


def build():
    compare_hub(); mca_vs_loan(); rbf_vs_sba(); funding_ready(); blog_hub()
