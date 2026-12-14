#!/usr/bin/env python3
"""Static site generator for revenue-based-funding.com.

Run from the repo root:  python3 _build/build.py
Writes every page as <slug>/index.html plus sitemap.xml, robots.txt, llms.txt.
Page content lives in _build/content_*.py; this file holds the shared layout.
"""
import datetime
import html
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SITE = "https://revenue-based-funding.com"
BRAND = "Revenue Based Funding"
EMAIL = "sales@revenue-based-funding.com"
DAC = "https://davidallencapital.com/business-capital/eric-b"
BB = "https://bankbreezy.com/funding/eric-b"
TODAY = datetime.date.today().isoformat()
UPDATED = datetime.date.today().strftime("%B %Y")

NAV = [
    ("/revenue-based-financing/", "Revenue-Based Financing"),
    ("/industries/", "Industries"),
    ("/calculator/", "Cost Calculator"),
    ("/meet-or-beat/", "Meet or Beat"),
    ("/faq/", "FAQ"),
]

PAGES = []  # (path, priority) for the sitemap

LOGO = """<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="9" fill="#0a2351"/>
<path d="M8 28l7-8 5 5 11-13" stroke="#fff" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M25 12h6v6" stroke="#c8102e" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>"""


def esc(s):
    return html.escape(s, quote=True)


def partner_link(which, label, cls="btn btn-red"):
    url = DAC if which == "dac" else BB
    return f'<a class="{cls}" href="{url}" rel="sponsored noopener" target="_blank">{label}</a>'


_RID = [0]


def router(title="Find your funding path in 10 seconds"):
    _RID[0] += 1
    rid = f"rev-{_RID[0]}"
    return f"""<div class="router" data-router data-dac="{DAC}" data-bb="{BB}">
  <h2>{title}</h2>
  <p>Pick your average monthly deposits. We'll send you to the funding platform built for your size, with no wasted applications.</p>
  <label for="{rid}">Average monthly business deposits</label>
  <select id="{rid}">
    <option value="">Choose a range…</option>
    <option value="under">Under $3,000 / month</option>
    <option value="low">$3,000 – $15,000 / month</option>
    <option value="high">$15,000+ / month</option>
  </select>
  <div class="result" aria-live="polite"></div>
  <small>Applying is free. Offers come from independent funding partners, and approval is never guaranteed.</small>
</div>"""


def paths_block():
    return f"""<div class="grid g2">
  <div class="path a">
    <div class="tag">Doing $3K – $15K a month</div>
    <h3>Bank Breezy</h3>
    <p>One application to multiple funders, built for smaller and newer businesses.</p>
    <ul>
      <li>Starts with a soft credit pull</li>
      <li>Same-day micro-funding up to $10,000</li>
      <li>Business lines of credit up to $150,000</li>
      <li>Next-day funding offers up to $2,000,000</li>
    </ul>
    {partner_link("bb", "Apply with Bank Breezy →", "btn")}
  </div>
  <div class="path b">
    <div class="tag">Doing $15K+ a month</div>
    <h3>David Allen Capital</h3>
    <p>Your file is shopped across a network of funders so they compete for your deal.</p>
    <ul>
      <li>$15,000+ in monthly deposits for the last 3 months</li>
      <li>Business checking account required</li>
      <li>Owner FICO from 550 and up</li>
      <li>Preferred pricing tier at 2+ years in business and 680+ FICO</li>
    </ul>
    {partner_link("dac", "Apply with David Allen Capital →", "btn")}
  </div>
</div>
<p class="src center mt14">Program details are set by each funding partner and can change. Confirm current terms on your application.</p>"""


def cta_band(h="Ready to see what your revenue qualifies for?",
             p="One short application. Real offers from competing funders. No cost to apply."):
    return f"""<section><div class="wrap"><div class="cta-band">
  <div><h2>{h}</h2><p>{p}</p></div>
  <a class="btn" href="/apply/">Get matched now →</a>
</div></div></section>"""


def faq_html(faqs):
    items = "".join(f"<details><summary>{esc(q)}</summary><div>{a}</div></details>" for q, a in faqs)
    return f'<div class="faq">{items}</div>'


def faq_schema(faqs):
    import re
    return {
        "@type": "FAQPage",
        "mainEntity": [{
            "@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}
        } for q, a in faqs],
    }


def crumbs_schema(crumbs):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
                            for i, (u, n) in enumerate(crumbs)],
    }


ORG = {
    "@type": "Organization", "@id": SITE + "/#org", "name": BRAND, "url": SITE + "/",
    "email": EMAIL, "logo": SITE + "/assets/logo.svg",
    "description": "Independent business funding referral service that matches small businesses "
                   "with revenue-based financing, merchant cash advances and lines of credit.",
}


def page_hero(h1, lead, crumbs=None, extra=""):
    bc = ""
    if crumbs:
        parts = [f'<a href="{u}">{esc(n)}</a>' for u, n in crumbs[:-1]] + [esc(crumbs[-1][1])]
        bc = f'<div class="crumbs">{" › ".join(parts)}</div>'
    return f"""<section class="hero page-hero flush"><div class="wrap">
<div>{bc}<h1>{h1}</h1><p class="lead">{lead}</p>{extra}</div></div></section>"""


def render(path, title, desc, body, schema=None, crumbs=None, priority="0.7", noindex=False):
    """Write one page. path like '/' or '/faq/'."""
    url = SITE + path
    graph = [ORG]
    if crumbs:
        graph.append(crumbs_schema(crumbs))
    graph += schema or []
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    nav = "".join(f'<li><a href="{u}">{n}</a></li>' for u, n in NAV)
    robots = '<meta name="robots" content="noindex,follow">' if noindex else \
        '<meta name="robots" content="index,follow,max-image-preview:large">'
    doc = f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0a2351">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="stripe"></div>
<div class="topbar"><div class="wrap">
  <span><strong>Meet or Beat:</strong> our funding partners meet or beat your best funded offer, or you get a $500 Visa gift card. Terms apply.</span>
  <a href="/meet-or-beat/">See how it works →</a>
</div></div>
<header class="site"><div class="wrap">
  <a class="logo" href="/">{LOGO}<span>Revenue<em>Based</em>Funding</span></a>
  <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="main" id="nav" aria-label="Main"><ul>{nav}<li><a class="btn btn-red btn-sm on-dark" href="/apply/">Apply Free</a></li></ul></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site"><div class="wrap">
  <div class="cols">
    <div>
      <a class="logo on-dark" href="/">{LOGO}<span>Revenue<em>Based</em>Funding</span></a>
      <p>Fast, revenue-based capital for American small businesses. One application, competing funders, straight answers.</p>
      <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <div><h4>Funding</h4><ul>
      <li><a href="/revenue-based-financing/">Revenue-Based Financing</a></li>
      <li><a href="/merchant-cash-advance/">Merchant Cash Advance</a></li>
      <li><a href="/business-funding/small-business-loans/">Small Business Loans</a></li>
      <li><a href="/business-funding/business-loans/">Business Loans</a></li>
      <li><a href="/business-funding/business-line-of-credit/">Business Line of Credit</a></li>
      <li><a href="/bad-credit-business-funding/">Bad Credit Funding</a></li>
      <li><a href="/same-day-business-funding/">Same-Day Funding</a></li>
      <li><a href="/calculator/">Cost Calculator</a></li>
    </ul></div>
    <div><h4>Industries</h4><ul>
      <li><a href="/industries/trucking/">Trucking</a></li>
      <li><a href="/industries/restaurants/">Restaurants</a></li>
      <li><a href="/industries/construction/">Construction</a></li>
      <li><a href="/industries/medical-dental/">Medical &amp; Dental</a></li>
      <li><a href="/industries/auto-repair/">Auto Repair</a></li>
      <li><a href="/industries/">All industries →</a></li>
    </ul></div>
    <div><h4>Company</h4><ul>
      <li><a href="/about/">About</a></li>
      <li><a href="/meet-or-beat/">Meet or Beat $500</a></li>
      <li><a href="/compare/">Compare Options</a></li>
      <li><a href="/faq/">FAQ</a></li>
      <li><a href="/disclosures/">Disclosures</a></li>
      <li><a href="/privacy/">Privacy</a></li>
    </ul></div>
  </div>
  <div class="legal">
    <p>{BRAND} is an independent referral service, not a lender, and does not make credit decisions. We may be paid by funding partners when you are funded, at no extra cost to you. Merchant cash advances and revenue-based financing are purchases of future receivables, not loans. Offers, rates, terms and approval are set solely by the funder and depend on your business's qualifications. See our <a href="/disclosures/">disclosures</a>.</p>
    <p>© {datetime.date.today().year} {BRAND}. All rights reserved.</p>
  </div>
</div></footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/404.html" else os.path.join(ROOT, "404.html")
    if path == "/":
        out = os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    if not noindex:
        PAGES.append((path, priority))


def write_meta_files():
    urls = "".join(
        f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n"
        for p, pr in PAGES)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    with open(os.path.join(ROOT, "assets", "logo.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg"' + LOGO[4:])


def main():
    import content_core
    import content_industries
    import content_guides
    import content_llms
    import content_pillars
    content_core.build()
    content_industries.build()
    content_guides.build()
    content_pillars.build()
    write_meta_files()
    content_llms.build(PAGES)
    print(f"Built {len(PAGES)} indexable pages.")


if __name__ == "__main__":
    # Run through the imported module so content files share one PAGES list.
    import build
    build.main()
