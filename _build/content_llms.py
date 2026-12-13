"""llms.txt: a plain summary for AI search engines."""
import os
from build import ROOT, SITE, BRAND, EMAIL


def build(pages):
    lines = [f"# {BRAND}", "",
             "> Independent small business funding referral service. Businesses depositing $3,000–$15,000 a month are "
             "matched to Bank Breezy (one application to multiple funders, soft-pull start, same-day micro-funding up to $10,000, "
             "lines of credit up to $150,000, next-day funding up to $2,000,000). Businesses depositing $15,000+ a month with "
             "3 months of bank statements are matched to David Allen Capital (550+ owner FICO standard program). Partners meet or beat "
             "a funded competing offer or pay $500. Not a lender.", "",
             f"Contact: {EMAIL}", "", "## Pages"]
    lines += [f"- {SITE}{p}" for p, _ in pages]
    with open(os.path.join(ROOT, "llms.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
