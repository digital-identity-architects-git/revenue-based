"""Industry pain-point pages. One dict per industry, rendered by one template."""
from build import render, router, cta_band, faq_html, faq_schema, page_hero, esc, UPDATED, SITE, TODAY
from content_core import INDUSTRY_CARDS

IND = []

IND.append(dict(
    slug="trucking", name="Trucking",
    title="Trucking Funding for Owner-Operators & Fleets",
    desc="Brokers pay in 30–90 days, but fuel, insurance and repairs are due now. Trucking funding for owner-operators and fleets, plus when factoring is better.",
    h1="Trucking Funding for Owner-Operators & Fleets",
    lead="You delivered the load three weeks ago. The broker pays in 30, 60, maybe 90 days. Fuel, insurance, the IRP renewal and the shop bill are due now.",
    pains=[
        ("The broker payment gap", "Brokers and shippers commonly pay carriers on 30 to 90 day terms. Every load you haul is cash you've already spent and haven't collected."),
        ("Breakdowns don't schedule themselves", "A blown turbo or a DPF failure can cost thousands and park the truck. A parked truck earns $0 while the payment still comes due."),
        ("Insurance and annual renewals", "Down payments on commercial auto policies, IRP plates, IFTA and the 2290 tax land in big lumps that don't line up with when loads pay."),
        ("Growth requires cash first", "Adding a truck means a down payment, insurance, a driver and fuel weeks before the first invoice is paid."),
    ],
    stats=[("30–90 days", "Typical broker and shipper payment terms carriers wait on.", "FreightWaves",
            "https://www.freightwaves.com/news/you-delivered-that-load-three-weeks-ago-here-is-why-you-still-do-not-have-the-money-and-what-to-do-about-it")],
    scenario="""<p><strong>The situation:</strong> A 3-truck carrier deposits about $85,000 a month. Truck #2 needs a $14,000 engine repair, and a dedicated lane contract starts in 10 days. Without the truck, they lose about $7,000 a week in gross revenue.</p>
<p><strong>The fix:</strong> A $25,000 revenue-based advance at a 1.28 factor over 7 months. Total payback is $32,000, about $211 per business day, or roughly 5% of average daily deposits.</p>
<p><strong>The math:</strong> $7,000 a week of saved revenue × 7 months is far more than the $7,000 cost of capital. The money makes money.</p>""",
    fits=[("Engine, transmission or DPF repair", "Same-day or next-day revenue-based funding"),
          ("Waiting on many broker invoices, every week", "Freight factoring, which is often cheaper for constant invoice gaps"),
          ("Insurance down payment or IRP renewal", "Small revenue-based advance or line of credit"),
          ("Adding a truck", "Equipment financing for the truck, plus working capital for insurance and the first fuel"),
          ("Fuel cost spikes", "Line of credit or fuel card program")],
    not_for="""<p>If you factor every invoice already, your receivables are pledged to the factor, and many funders won't advance against deposits the factor controls. Tell us up front. Also, if you're losing money per mile because rates are below cost, an advance only delays the problem. Fix the rate per mile first.</p>""",
    qualify="""<ul><li>Active MC/DOT authority, with 6+ months common and 1+ year preferred</li>
<li>Broker and shipper payments flowing into a business checking account</li>
<li>3 months of statements. Funders look past the lumpiness of freight deposits if the monthly average is steady</li>
<li>Disclosure of any factoring agreement and equipment loans</li></ul>""",
    faqs=[("Can owner-operators with one truck get funding?", "Yes, if deposits are steady. Bank Breezy works with businesses depositing $3,000 to $15,000 a month, and larger single-truck operators often deposit $15,000+ and fit David Allen Capital's program."),
          ("Is factoring or an MCA better for trucking?", "For constant invoice gaps on every load, factoring usually costs less. For one-time needs like repairs, insurance down payments or expansion, a revenue-based advance is faster and doesn't tie up your receivables."),
          ("Can I get funding if I already use a factoring company?", "Sometimes. It depends on the factoring agreement and whether your deposits flow through your own account. Disclose it, because hidden factoring agreements kill deals in underwriting."),
          ("How fast can a trucker get funded?", "Small amounts can fund the same day through Bank Breezy. Larger amounts typically fund in 1 to 3 business days after statements are verified.")],
))

IND.append(dict(
    slug="restaurants", name="Restaurant",
    title="Restaurant Funding for Equipment, Payroll & Slow Seasons",
    desc="Restaurant working capital for equipment failures, payroll gaps and slow seasons. The real numbers, a worked example, and when to say no.",
    h1="Restaurant Funding That Moves at Kitchen Speed",
    lead="The walk-in dies on a Friday. January is dead. Food costs went up again. Restaurants run on thin margins, and one surprise can wipe out a month.",
    pains=[
        ("Equipment that breaks at the worst time", "Coolers, fryers, hood systems and dish machines run all day. When one fails, you're throwing out product and turning away covers until it's fixed."),
        ("Payroll on thin margins", "Labor is due every week or two whether the dining room is full or not. A bad stretch of weather or a road closure turns payroll into a scramble."),
        ("Seasonality", "Patio season, holidays and tourist months carry the year. The slow months still have rent, insurance and minimum staffing."),
        ("Growth costs cash up front", "A second location, a remodel, a catering van or a new POS all get paid for before they earn."),
    ],
    stats=[("24%", "of restaurant owners borrowed money just to cover payroll or other operating expenses.", "Clarify Capital 2026 Restaurant Owner Report", "https://clarifycapital.com/restaurant-owner-trends-2026"),
           ("51%", "of restaurant owners went without a paycheck in the past year to make payroll.", "Clarify Capital 2026 Restaurant Owner Report", "https://clarifycapital.com/restaurant-owner-trends-2026"),
           ("$22,500", "median annual spend on equipment maintenance and repair for a typical U.S. operator.", "SilverChef survey via Fast Casual", "https://www.fastcasual.com/articles/survey-restaurant-operators-are-optimistic-but-equipment-costs-squeeze-cash-flow/")],
    scenario="""<p><strong>The situation:</strong> A 90-seat restaurant deposits about $70,000 a month, mostly card sales. The compressor on the walk-in fails, and the replacement plus lost product is about $11,000. Two weeks later, the slow season starts.</p>
<p><strong>The fix:</strong> A $20,000 advance repaid as a 10% split of daily card sales at a 1.25 factor. Total payback is $25,000. On a $2,300 sales day, the payment is about $230. On a slow $1,400 day, it's about $140.</p>
<p><strong>Why the split works here:</strong> payments shrink automatically in the slow season. A fixed daily debit wouldn't.</p>""",
    fits=[("Cooler, hood or fryer replacement", "Revenue-based advance (fast) or equipment financing (cheaper if you can wait)"),
          ("Seasonal slowdown", "Percentage-of-sales advance that flexes with volume"),
          ("Recurring payroll timing gaps", "Business line of credit"),
          ("Remodel or second location", "SBA loan if you qualify and can wait; revenue-based funding to bridge"),
          ("Bulk inventory or liquor discounts", "Small short-term advance if the savings beat the cost")],
    not_for="""<p>If food and labor costs together run over about 70% of sales and the dining room is getting emptier month after month, funding won't fix it. Reprice the menu, trim hours and cut waste first. Never take a second advance to make the first one's payments.</p>""",
    qualify="""<ul><li>Card processing and deposits flowing into business checking</li>
<li>6+ months open, with better terms after a year</li>
<li>3 months of statements. Funders compare them against your processing statements</li>
<li>Current on sales tax, or on a payment plan you can show</li></ul>""",
    faqs=[("Can a new restaurant get funding?", "Funders usually want at least 3 to 6 months of deposits. Before that, you're looking at owner equity, SBA microloans or equipment leasing."),
          ("Does the funder take a cut of my credit card sales?", "With a split-funding advance, yes: a fixed percentage of daily card sales goes to the funder until the payback is met. Other advances use a fixed ACH debit instead."),
          ("Can I fund a second location this way?", "You can, but a build-out is long-term. An SBA loan is far cheaper if you qualify. Revenue-based funding can bridge the gap while the SBA loan processes.")],
))

IND.append(dict(
    slug="construction", name="Construction",
    title="Contractor Funding for Materials, Payroll & Retainage",
    desc="Contractors buy materials up front and wait on draws and retainage. Working capital for general contractors and subs, with the real math.",
    h1="Contractor Funding for Materials, Payroll & Slow Draws",
    lead="You buy the materials, make payroll and pay the subs. Then you wait for the draw, the GC, and the retainage. Construction is a cash flow business disguised as a building business.",
    pains=[
        ("Materials paid before you're paid", "Lumber, wire, pipe and concrete get bought at the start of the job. The money for them comes weeks or months later."),
        ("Slow pay and pay-when-paid", "Subs wait on GCs, and GCs wait on owners and lenders. Each layer adds time."),
        ("Retainage", "5% to 10% held back until the project closes out, which can be months after your work is done. It's often your whole profit margin."),
        ("Saying no to bigger jobs", "Without working capital, you can't take the job that would grow the company, because you can't float it."),
    ],
    stats=[("63%", "of subcontractors pay for materials before they receive payment from their customer.", "Levelset National Construction Payment Report", "https://levelset.com/blog/2019-national-construction-payments-report"),
           ("39%", "of contractors say it takes 30+ days to get paid after an invoice is approved.", "Levelset", "https://www.levelset.com/news/construction-cash-flow-payment-report-2022/"),
           ("61%", "of construction companies say collecting retainage is very important, or the most important factor, in managing cash flow.", "Levelset", "https://www.levelset.com/blog/construction-cash-flow/")],
    scenario="""<p><strong>The situation:</strong> An electrical sub deposits about $120,000 a month. They're offered a $260,000 commercial job but need about $45,000 in materials and two extra electricians before the first draw, 45 days out.</p>
<p><strong>The fix:</strong> A $50,000 advance at a 1.27 factor over 8 months. Total payback is $63,500, or about $366 per business day, roughly 6.6% of daily deposits.</p>
<p><strong>The math:</strong> At a 15% net margin, the job returns about $39,000 against $13,500 in cost of capital, and it builds a GC relationship that brings the next job.</p>""",
    fits=[("Materials for a new job", "Revenue-based advance or line of credit"),
          ("Retainage you're waiting on", "Short-term advance sized to the retainage"),
          ("Payroll between draws", "Business line of credit"),
          ("Excavator, skid steer, truck", "Equipment financing"),
          ("Bonding capacity", "Not this. Talk to a surety broker; strong working capital helps")],
    not_for="""<p>If you're underbidding to win jobs and every job loses a little money, funding makes you lose it faster. Check your job costing first. Also, keep advance payments small relative to the lumpiness of draws, because a fixed daily debit during a 60-day draw gap hurts.</p>""",
    qualify="""<ul><li>Active contractor license where required, plus proof of insurance</li>
<li>Draws and customer payments deposited to business checking</li>
<li>3 months of statements. Lumpy deposits are fine if the 3-month average supports the amount</li>
<li>A contract or purchase order for the job you're funding helps the conversation</li></ul>""",
    faqs=[("Can subcontractors get funding without the GC knowing?", "Yes. Revenue-based funding is based on your own bank deposits. It doesn't notify your customers the way some invoice factoring does."),
          ("My deposits are lumpy. Will that hurt?", "Funders are used to construction deposit patterns. They look at the 3-month average and how often your balance goes negative. Weekly payments can match lumpy cash better than daily ones."),
          ("Can I fund against my retainage?", "Not directly, but a short-term advance sized to what you're owed can bridge until retainage is released.")],
))

IND.append(dict(
    slug="medical-dental", name="Medical & Dental",
    title="Medical & Dental Practice Funding for Claim Delays",
    desc="Working capital for medical and dental practices waiting on insurance reimbursements, onboarding providers or buying equipment. Fast funding with honest costs.",
    h1="Medical & Dental Practice Funding",
    lead="You did the procedure. The claim is filed. Payroll is Friday, and the payer is still \"processing.\" Practices don't run short on patients. They run short on timing.",
    pains=[
        ("Insurance reimbursement lag", "Claims can take weeks to pay when they're clean, and much longer when they're denied, re-coded or appealed. Staff and supplies are paid now."),
        ("Credentialing new providers", "A new hygienist, PA or associate is on payroll before payers credential them to bill. That's months of cost before full revenue."),
        ("Equipment that patients expect", "Digital X-ray, CBCT, lasers and EHR upgrades are expensive, and falling behind means losing patients to the practice down the street."),
        ("Rising patient balances", "High-deductible plans push more of the bill onto patients, who pay slower than insurers."),
    ],
    stats=[("#1", "Delays in insurance reimbursements are among the most common causes of practice cash flow strain, along with rising patient responsibility.", "PNC", "https://www.pnc.com/insights/small-business/manage-business-finances/healthcare-practices-improve-cash-flow.html")],
    scenario="""<p><strong>The situation:</strong> A two-dentist practice deposits about $150,000 a month. They hire an associate dentist, but credentialing with the major PPOs takes about 90 days, which adds roughly $40,000 of payroll before the associate can bill fully.</p>
<p><strong>Best fit:</strong> A business line of credit, drawn month by month as needed and repaid as the associate's production comes in. If they can't qualify for a line, a $40,000 advance at a 1.22 factor over 10 months costs $8,800, about $225 per business day and roughly 3% of deposits.</p>""",
    fits=[("Payroll while claims process", "Business line of credit"),
          ("Credentialing a new provider", "Line of credit, or a short-term advance sized to the gap"),
          ("Imaging or chair equipment", "Equipment financing (lowest cost)"),
          ("Practice acquisition or buildout", "SBA or practice lender. Revenue-based funding only as a bridge"),
          ("Unexpected repair or EHR migration", "Revenue-based advance for speed")],
    not_for="""<p>If denials are high because of coding or billing errors, the fix is your revenue cycle, not capital. Clean up claims first, because better collections cost less than any advance. Practice acquisitions belong with a specialist lender or SBA, not short-term funding.</p>""",
    qualify="""<ul><li>Insurance and patient payments deposited to business checking</li>
<li>6+ months operating, with 1+ year preferred</li>
<li>3 months of statements</li>
<li>Owner license in good standing</li></ul>""",
    faqs=[("Can a practice get funding against insurance receivables?", "Revenue-based funding looks at your deposits, which include insurance payments, rather than buying specific claims. Medical receivables factoring is a separate product for practices with large claim backlogs."),
          ("Is a line of credit or an advance better for a practice?", "For recurring reimbursement gaps, a line of credit is usually cheaper. For one-time needs, or if you can't qualify for a line, a revenue-based advance is faster."),
          ("Do you work with veterinary and chiropractic practices?", "Yes. Any practice with steady deposits into a business account can apply. Med spas, physical therapy, optometry, vet clinics and chiropractors all fit.")],
))

IND.append(dict(
    slug="auto-repair", name="Auto Repair",
    title="Auto Repair Shop Funding: Equipment, Parts & Payroll",
    desc="Working capital for auto repair and collision shops: diagnostic equipment, lifts, parts inventory and technician payroll. Fast funding, honest math.",
    h1="Auto Repair & Collision Shop Funding",
    lead="Every empty bay is lost money. Every new model year needs new scan tools. Good techs cost more every year. The shop that can invest wins the cars.",
    pains=[
        ("Equipment keeps getting more expensive", "Late-model vehicles need updated scan tools, ADAS calibration rigs and EV-capable equipment. Without them, you send the job to the dealer."),
        ("A lift down is a bay down", "One failed lift or alignment machine cuts your capacity immediately."),
        ("Insurance and fleet receivables", "Collision shops wait on insurance carriers, and fleet accounts often pay net-30. Parts and techs are paid up front."),
        ("Hiring techs", "Experienced technicians are scarce. Sign-on bonuses and tool allowances cost cash before they produce."),
    ],
    stats=[],
    scenario="""<p><strong>The situation:</strong> A 6-bay shop deposits about $95,000 a month and keeps turning away ADAS calibration work, sending roughly $9,000 a month to the dealer. A calibration system plus training costs about $35,000.</p>
<p><strong>The fix:</strong> Equipment financing is cheapest if the vendor offers it. If not, a $35,000 advance at 1.26 over 9 months costs $9,100, about $226 per business day, roughly 5% of daily deposits. The recovered work alone covers the payment.</p>""",
    fits=[("Scan tools, ADAS, alignment machine", "Equipment financing, or a revenue-based advance if speed matters"),
          ("Lift failure or compressor replacement", "Same-day or next-day advance"),
          ("Parts inventory for fleet contracts", "Line of credit"),
          ("Waiting on insurance claims (collision)", "Line of credit or short-term advance"),
          ("Hiring a master tech", "Small advance sized to 60–90 days of payroll")],
    not_for="""<p>If comebacks are high or bays sit empty because of marketing, not equipment, money for tools won't fill them. Fix car count first.</p>""",
    qualify="""<ul><li>Customer, insurance and fleet payments deposited to business checking</li>
<li>6+ months open</li>
<li>3 months of statements</li>
<li>Garage liability insurance in place</li></ul>""",
    faqs=[("Can I finance used equipment?", "Equipment lenders vary on used gear. A revenue-based advance can fund any purchase, because it's based on your deposits, not the asset."),
          ("Do collision shops qualify?", "Yes. Insurance payments count as deposits. Funders mainly look for consistent monthly volume.")],
))

IND.append(dict(
    slug="retail", name="Retail",
    title="Retail Funding: Buy Inventory Before the Busy Season",
    desc="Retail working capital to buy inventory before peak season, take supplier discounts and cover slow months. Real cost examples and when to skip it.",
    h1="Retail Funding to Stock Up Before the Rush",
    lead="You have to buy holiday inventory in August. Your supplier offers 15% off if you order big. The cash isn't there until the season sells through.",
    pains=[
        ("Inventory before revenue", "Retailers pay for stock weeks or months before it sells. Peak season needs the most cash right when reserves are lowest."),
        ("Missed supplier discounts", "Volume pricing and early-pay discounts go to whoever has cash on hand."),
        ("Slow months still have rent", "After the holiday rush, January and February bring rent, utilities and payroll on thin sales."),
        ("Dead stock", "Cash tied up in inventory that isn't moving can't buy the inventory that is."),
    ],
    stats=[],
    scenario="""<p><strong>The situation:</strong> A gift and home-goods store deposits about $45,000 a month, but $90,000 in November and December. They need $30,000 of holiday inventory by early October.</p>
<p><strong>The fix:</strong> A $30,000 percentage-of-sales advance at a 1.24 factor, with a 12% holdback. Total payback is $37,200. Payments are bigger in the holiday rush and smaller in January.</p>
<p><strong>The math:</strong> At a 50% gross margin, $30,000 of inventory sells for about $60,000, roughly $30,000 in gross profit against $7,200 in cost.</p>""",
    fits=[("Seasonal inventory build", "Percentage-of-sales advance"),
          ("Supplier volume discount", "Short-term advance, if the discount beats the cost"),
          ("Slow-month operating costs", "Line of credit"),
          ("Store buildout or second location", "SBA loan; revenue-based funding to bridge"),
          ("POS or fixtures", "Equipment financing")],
    not_for="""<p>If last season's inventory is still on the shelves, buying more won't help. Clear dead stock first. And don't finance inventory with a margin too thin to cover the factor rate.</p>""",
    qualify="""<ul><li>Card and cash sales deposited to business checking</li>
<li>6+ months open, ideally through at least one peak season</li>
<li>3 months of statements. Funders understand seasonal swings</li></ul>""",
    faqs=[("Can I time the funding to my season?", "Yes. Apply 30 to 60 days before you need to place orders. Funders look at your recent 3 months, so apply while your deposits are strong if you can."),
          ("Is inventory financing different from an MCA?", "Inventory financing uses the inventory as collateral and is often cheaper, but slower and stricter. A revenue-based advance funds any use and is based on deposits.")],
))

IND.append(dict(
    slug="salons-spas", name="Salon & Spa",
    title="Salon & Spa Funding: Buildouts, Equipment, Cash Flow",
    desc="Working capital for salons, barbershops, med spas and day spas: buildouts, equipment, product inventory and staffing. Fast funding based on your deposits.",
    h1="Salon, Barbershop & Spa Funding",
    lead="Chairs, stations, a new laser, a remodel that brings in higher-ticket clients. Growth in beauty and wellness costs cash before it books.",
    pains=[
        ("Buildouts and remodels", "Stations, shampoo bowls, plumbing and lighting are what justify premium prices, and they're paid for up front."),
        ("High-ticket equipment", "Lasers, body contouring and other med spa devices cost tens of thousands before the first appointment."),
        ("Retail product inventory", "Back-bar and retail product orders tie up cash until they sell."),
        ("Slow weeks still have rent", "Holiday weeks and summer slumps happen. Lease and payroll don't pause."),
    ],
    stats=[],
    scenario="""<p><strong>The situation:</strong> A salon with 8 chairs deposits about $38,000 a month and wants to add 3 stations and a color bar to recruit booth renters, which would bring about $4,500 a month in added rent. The buildout costs about $22,000.</p>
<p><strong>The fix:</strong> Because deposits are over $15,000 a month, the David Allen Capital path fits. A $22,000 advance at 1.25 over 8 months costs $5,500, about $159 per business day, roughly 9% of daily deposits. The added rent covers it within months.</p>""",
    fits=[("Buildout or remodel", "Revenue-based advance or SBA (for larger projects)"),
          ("Laser or med spa device", "Equipment financing first; advance if speed matters"),
          ("Product inventory", "Small advance or line of credit"),
          ("Slow-season payroll", "Line of credit")],
    not_for="""<p>If chairs sit empty because of staffing turnover, spend on retention first. Don't buy expensive devices without a booking plan and pricing that pays for them in under a year.</p>""",
    qualify="""<ul><li>Card sales and booth rent deposited to business checking</li>
<li>Booth-rent-only shops qualify if rent is deposited consistently</li>
<li>3 months of statements; 6+ months open</li></ul>""",
    faqs=[("Can a booth renter or solo stylist get funding?", "Yes, if deposits run through a business account. Smaller amounts through Bank Breezy start at low monthly revenue, and side-gig funding runs from $500 to $5,000."),
          ("Do med spas qualify?", "Yes. Med spas often deposit $15,000+ a month and fit the David Allen Capital program. Device purchases may be cheaper through equipment financing.")],
))

IND.append(dict(
    slug="landscaping", name="Landscaping",
    title="Landscaping Funding: Survive Winter, Gear Up for Spring",
    desc="Working capital for landscaping and lawn care companies: winter cash gaps, spring equipment, crews and materials. Seasonal funding that fits.",
    h1="Landscaping & Lawn Care Funding",
    lead="Eight months of income, twelve months of bills. Then spring hits and you need mowers, trailers, crews and mulch before the first invoice is paid.",
    pains=[
        ("The winter gap", "Equipment payments, insurance, shop rent and the owner's paycheck continue while revenue drops or disappears."),
        ("Spring ramp-up", "Crews hired, trained and paid; mowers serviced or replaced; mulch, stone and plants bought, all before the first spring invoices are paid."),
        ("Commercial accounts pay slow", "HOAs and commercial property managers often pay net-30 to net-60."),
        ("Equipment wears out mid-season", "A zero-turn down in June means a crew falls behind on the whole route."),
    ],
    stats=[],
    scenario="""<p><strong>The situation:</strong> A landscaping company deposits about $60,000 a month from April to October and about $12,000 from November to March. In March they need $28,000 for two mowers, a crew's first payroll, and spring materials.</p>
<p><strong>The fix:</strong> Apply in early spring or late fall, while the 3-month average still shows strong deposits. Ask for <strong>weekly</strong> payments, or a percentage-of-deposits structure, so payments track the season.</p>
<p><strong>Smart move:</strong> Line up a line of credit in the fall, while your statements are strong, so it's ready before winter.</p>""",
    fits=[("Spring equipment and crew ramp-up", "Revenue-based advance with weekly payments"),
          ("Winter fixed costs", "Line of credit (secure it in the fall)"),
          ("Mowers, trailers, trucks", "Equipment financing"),
          ("Big commercial or hardscape job", "Short-term advance sized to the job")],
    not_for="""<p>Don't take a fixed daily debit in November that runs through February. Time your funding and the payment structure to your season. If winter is a loss every year, consider snow removal or holiday lighting to keep deposits flowing.</p>""",
    qualify="""<ul><li>Customer payments deposited to business checking</li>
<li>At least one full season of history is a big plus</li>
<li>3 months of statements, so timing your application matters</li></ul>""",
    faqs=[("When should a landscaper apply for funding?", "Apply while your last 3 months of deposits are strong: late summer or fall for winter needs, or as soon as spring deposits pick up. Applying in February, with three slow months of statements, limits your options."),
          ("Can payments be lower in winter?", "Ask for weekly payments, a percentage-of-deposits structure, or a term that ends before your slow season. Reconciliation clauses can also adjust payments when deposits drop.")],
))

IND.append(dict(
    slug="hvac-plumbing", name="HVAC & Plumbing",
    title="HVAC & Plumbing Funding: Trucks, Techs & Inventory",
    desc="Working capital for HVAC, plumbing and electrical service companies: peak-season inventory, service vans, technician hiring and slow-pay commercial jobs.",
    h1="HVAC, Plumbing & Home Service Funding",
    lead="The first heat wave or hard freeze brings more calls than you can answer. Capacity is trucks, techs and parts on the shelf, and all of it costs money before the phone rings.",
    pains=[
        ("Peak demand you can't serve", "Every call you can't run in July or January goes to a competitor. Often that customer, and their maintenance plan, never comes back."),
        ("Equipment and parts inventory", "Condensers, furnaces and water heaters are expensive to stock, and supply chain delays punish shops that don't stock ahead."),
        ("Service vans", "Each new tech needs a stocked truck before they bring in a dollar."),
        ("Commercial and new-construction pay terms", "Builders and property managers pay on 30 to 60 day terms, while residential cash calls pay same-day."),
    ],
    stats=[],
    scenario="""<p><strong>The situation:</strong> A residential HVAC company deposits about $110,000 a month and is booking 7 to 10 days out in July. A third install crew would add about $40,000 a month in revenue, and needs a van, tools and stock totaling about $55,000.</p>
<p><strong>The fix:</strong> Equipment financing for the van, plus a $25,000 revenue-based advance for tools, stock and the first payroll. At 1.25 over 9 months, that's about $160 per business day, roughly 3% of deposits.</p>""",
    fits=[("Service van", "Equipment or vehicle financing"),
          ("Pre-season equipment stock", "Revenue-based advance or line of credit"),
          ("Hiring a tech or install crew", "Short-term advance sized to 60–90 days of payroll"),
          ("Commercial job materials", "Line of credit"),
          ("Offering customer financing", "A consumer financing program (a separate product)")],
    not_for="""<p>If your close rate or average ticket is low, more trucks just means more cost. Fix sales first. Don't finance long-term vehicles with short-term money if equipment financing is available.</p>""",
    qualify="""<ul><li>Trade license and insurance current</li>
<li>Deposits to business checking. Consumer financing payouts count</li>
<li>3 months of statements; apply before peak season if you can</li></ul>""",
    faqs=[("When should HVAC companies apply?", "Before peak season. Spring for summer, and early fall for winter. That gives you time to stock up and hire before demand spikes."),
          ("Can electricians and roofers apply too?", "Yes. Any trade service business with steady deposits into a business account can apply. See also our <a href=\"/industries/construction/\">construction playbook</a>.")],
))

IND.append(dict(
    slug="ecommerce", name="E-commerce",
    title="E-commerce Funding: Inventory & Ad Spend Before Payout",
    desc="Revenue-based funding for e-commerce and Amazon sellers: inventory reorders, ad spend and the gap between selling and getting paid.",
    h1="E-commerce & Online Seller Funding",
    lead="Your best seller is about to stock out. The reorder has a 60-day lead time. Marketplace payouts lag and ad spend is due now. Running out of stock kills your ranking.",
    pains=[
        ("Inventory lead times", "Overseas orders are paid weeks or months before the goods land and sell."),
        ("Stockouts kill momentum", "On marketplaces, running out of stock can cost you search rank that takes months to win back."),
        ("Ad spend comes before revenue", "Paid social and marketplace ads are charged daily. The sales they drive pay out later."),
        ("Payout timing", "Marketplace and payment processor payouts often lag sales by days to weeks, and reserves can be held."),
    ],
    stats=[],
    scenario="""<p><strong>The situation:</strong> A Shopify and Amazon seller deposits about $55,000 a month. Their top SKU, about 40% of revenue, will stock out in 6 weeks. The reorder costs $32,000 with a 45-day lead time.</p>
<p><strong>The fix:</strong> A $32,000 revenue-based advance at a 1.22 factor over 8 months. The cost of capital is $7,040, much less than the revenue and ranking lost to a 3-week stockout.</p>""",
    fits=[("Inventory reorder", "Revenue-based advance"),
          ("Scaling ad spend that's proven profitable", "Short-term advance; scale only with proven ROAS"),
          ("Payout lag", "Line of credit"),
          ("New product launch", "Owner capital first. Untested products are risky to finance")],
    not_for="""<p>Don't finance ad spend you haven't proven is profitable, or inventory for an untested product. Revenue-based funding works best behind products that already sell.</p>""",
    qualify="""<ul><li>Marketplace and processor payouts deposited to business checking</li>
<li>6+ months of sales history</li>
<li>3 months of statements; some funders will also review marketplace reports</li></ul>""",
    faqs=[("Do Amazon sellers qualify?", "Yes, as long as payouts go to a business bank account. Funders look at consistent payout deposits."),
          ("Is this the same as Shopify Capital or Amazon Lending?", "Similar idea, different source. Platform programs are invitation-only and tied to that platform. A revenue-based advance through our partners looks at all your deposits across channels.")],
))

IND.append(dict(
    slug="cleaning-services", name="Cleaning Services",
    title="Cleaning Business Funding: Payroll While Clients Pay Late",
    desc="Working capital for commercial cleaning and janitorial companies: weekly payroll while commercial clients pay net-30 to net-60, equipment and new contracts.",
    h1="Cleaning & Janitorial Business Funding",
    lead="You win a new office contract. The crew is paid weekly. The client pays net-45. The bigger you grow, the bigger the gap.",
    pains=[
        ("Payroll before payment", "Cleaning is labor-heavy. Crews are paid every week, while commercial clients often pay on 30 to 60 day terms."),
        ("Growth widens the gap", "Every new contract adds weeks of unpaid payroll before its first invoice is paid."),
        ("Supplies and equipment", "Floor machines, carpet extractors, vans and chemical supplies for new sites."),
        ("Bonding and insurance", "Bigger commercial contracts require higher insurance limits and bonds, paid up front."),
    ],
    stats=[],
    scenario="""<p><strong>The situation:</strong> A janitorial company deposits about $48,000 a month and wins a medical office park contract worth $14,000 a month. It needs 5 more cleaners, about $13,000 a month in payroll, and the first payment arrives in about 50 days.</p>
<p><strong>The fix:</strong> A line of credit is ideal, drawn for two payroll cycles and repaid when the client pays. If a line isn't available, a $25,000 advance at 1.24 over 8 months costs $6,000, about $179 per business day.</p>""",
    fits=[("Payroll for a new contract", "Business line of credit"),
          ("Floor machines and vans", "Equipment financing"),
          ("Recurring net-30/45 gaps", "Line of credit or invoice factoring"),
          ("Insurance or bond deposit", "Small advance")],
    not_for="""<p>If a contract's margin after labor is under about 20%, financing its payroll gap may wipe out the profit. Price the contract to cover your cost of capital.</p>""",
    qualify="""<ul><li>Client payments deposited to business checking</li>
<li>6+ months operating; contracts in hand help</li>
<li>3 months of statements</li></ul>""",
    faqs=[("Can a residential cleaning company get funding?", "Yes. Residential cleaners often have steadier weekly deposits, which funders like. Smaller companies start with Bank Breezy."),
          ("Factoring or a line of credit for janitorial?", "Factoring works if you have many commercial invoices and don't mind the factor contacting clients. A line of credit is more private and flexible.")],
))

IND.append(dict(
    slug="gyms-fitness", name="Gym & Fitness",
    title="Gym & Fitness Studio Funding: Equipment & Buildouts",
    desc="Working capital for gyms, CrossFit boxes, yoga and fitness studios: equipment, buildouts, marketing for January and the summer slump.",
    h1="Gym & Fitness Studio Funding",
    lead="January brings the sign-ups, and summer brings the cancellations. Equipment wears out, members expect upgrades, and the lease never takes a month off.",
    pains=[
        ("Equipment wear and upgrades", "Treadmills, racks and rowers take a beating, and members notice when equipment is broken or dated."),
        ("Seasonal membership swings", "The New Year surge and summer slump make monthly cash flow uneven."),
        ("Buildouts and expansions", "Turf, rubber flooring, locker rooms and HVAC for a new space are big up-front costs."),
        ("Marketing ahead of peak", "Winning January means spending in November and December."),
    ],
    stats=[],
    scenario="""<p><strong>The situation:</strong> A boutique studio deposits about $32,000 a month in recurring memberships and wants to add a recovery room (sauna and cold plunge) priced as a $40-a-month add-on. The buildout costs about $18,000.</p>
<p><strong>The fix:</strong> An $18,000 advance at 1.24 over 8 months costs $4,320, about $129 per business day. It pays back once about 40 members add the upgrade.</p>""",
    fits=[("Equipment replacement", "Equipment financing or revenue-based advance"),
          ("Buildout or new amenity", "Revenue-based advance; SBA for large expansions"),
          ("Pre-January marketing push", "Small short-term advance"),
          ("Summer slump", "Line of credit")],
    not_for="""<p>If membership is shrinking because of retention problems, not equipment, fix the member experience first. Recurring revenue makes funding easy to get, and that's exactly why it's easy to overdo.</p>""",
    qualify="""<ul><li>Membership payments deposited to business checking</li>
<li>6+ months open</li>
<li>3 months of statements; recurring billing helps</li></ul>""",
    faqs=[("Do franchise gyms qualify?", "Yes. Franchisees apply as their own business, using their own deposits."),
          ("Can a personal trainer get funding?", "If income runs through a business account, Bank Breezy's smaller programs and side-gig funding can fit.")],
))


def page(d):
    crumbs = [("/", "Home"), ("/industries/", "Industries"), (f"/industries/{d['slug']}/", d["name"])]
    pains = "".join(f'<div class="card red"><h3>{esc(t)}</h3><p>{esc(x)}</p></div>' for t, x in d["pains"])
    stats = ""
    if d["stats"]:
        cols = "g3" if len(d["stats"]) >= 3 else ("g2" if len(d["stats"]) == 2 else "g2")
        stats = '<h2>By the numbers</h2><div class="grid ' + cols + '">' + "".join(
            f'<div class="card stat-card"><div class="stat">{esc(n)}</div><p>{esc(t)}</p>'
            f'<p class="src">Source: <a href="{u}" rel="nofollow noopener" target="_blank">{esc(s)}</a></p></div>'
            for n, t, s, u in d["stats"]) + "</div>"
    fits = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>" for a, b in d["fits"])
    others = [c for c in INDUSTRY_CARDS if c[0] != d["slug"]][:4]
    related = "".join(f'<li><a href="/industries/{s}/">{n} funding</a></li>' for s, _, n, _ in others)
    body = page_hero(d["h1"], d["lead"], crumbs) + f"""
<section><div class="wrap layout">
  <article class="prose">
    <p class="updated">Updated {UPDATED}</p>
    <h2>The {d['name'].lower()} cash flow trap</h2>
    <div class="grid g2">{pains}</div>
    {stats}
    <h2>A real-world example</h2>
    <div class="callout">{d['scenario']}<p class="src" style="margin:0">Illustrative example, not an offer. Run your own numbers in the <a href="/calculator/">calculator</a>.</p></div>
    <h2>Match the funding to the problem</h2>
    <div class="table-wrap"><table><tr><th>If you need…</th><th>Best tool</th></tr>{fits}</table></div>
    <h2>When funding is the wrong move</h2>
    <div class="callout red">{d['not_for']}</div>
    <h2>What funders look for in {d['name'].lower()} businesses</h2>
    {d['qualify']}
    <h2>Two paths, matched to your size</h2>
    <p><strong>Depositing $3,000 to $15,000 a month?</strong> Bank Breezy sends one application to multiple funders and starts with a soft credit pull. <strong>Depositing $15,000+ a month with 3 months of statements?</strong> David Allen Capital shops your file across its funder network. Either way, partners will meet or beat a funded competing offer, or pay you $500.</p>
    <h2>Frequently asked questions</h2>
    {faq_html(d['faqs'])}
  </article>
  <aside class="side">
    {router(d['name'] + " funding: find your path")}
    <div class="card blue" style="margin-top:18px"><h3>Other industries</h3><ul>{related}<li><a href="/industries/">All industries</a></li></ul></div>
  </aside>
</div></section>
{cta_band(f"Fund your {d['name'].lower()} business the smart way")}"""
    render(f"/industries/{d['slug']}/", d["title"], d["desc"], body,
           schema=[faq_schema(d["faqs"]), {"@type": "Article", "headline": d["h1"], "dateModified": TODAY,
                                           "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}}],
           crumbs=crumbs, priority="0.8")


def build():
    for d in IND:
        page(d)
