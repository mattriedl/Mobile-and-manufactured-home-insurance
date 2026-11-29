"""Topic guides. Each dict becomes one article page."""
from .common import (MHS_PRICE, MHS_PRICE_MONTH, S_ACS, S_AMBEST, S_CITIZENS_MH, S_FEMA_MH, S_FLOODSMART, S_HUD, S_HUD_CODE,
                     S_HUD_INSTALL, S_MHS, S_NAIC, S_TDI_MH, S_TWIA, US_MOBILE_HOMES, US_MOBILE_SHARE, n, note, ol, table, ul)

G = '/guides/'

GUIDES = [
    # ------------------------------------------------------------------ what it covers
    {
        'path': '/guides/manufactured-home-insurance/',
        'nav': 'What manufactured home insurance covers',
        'card': 'The six parts of a policy, how claims are valued and the add-ons worth knowing.',
        'kw': 'manufactured mobile home insurance',
        'title': 'Manufactured Home Insurance: What It Covers and What It Costs',
        'desc': 'How manufactured and mobile home insurance works: the six coverages in a policy, actual cash value vs replacement cost, add-ons and what a policy leaves out.',
        'h1': 'Manufactured Home Insurance: What a Policy Covers',
        'deck': 'A mobile or manufactured home policy looks a lot like regular homeowners insurance, but a few differences decide how much a claim actually pays. Here is how the pieces fit together.',
        'crumbs': [('Guides', G), ('What it covers', None)],
        'image': 'Manufactured house 2.jpg', 'caption': 'A multi-section manufactured home',
        'sections': [
            ('basics', 'Why manufactured homes need their own policy',
             '<p>Manufactured homes are built in a factory on a permanent steel chassis and shipped to the site. Homes built in the United States after June 15, 1976 '
             'must meet the federal <a href="https://hud.gov/program_offices/housing/mhs/csp/mfsheet" target="_blank" rel="noopener">HUD construction and safety standards</a> and carry a certification label on every transportable section. '
             'Homes built before that date are, strictly speaking, &ldquo;mobile homes,&rdquo; though most insurers use both terms.</p>'
             '<p>Because the home sits on piers instead of a poured foundation, can in principle be moved, and is often financed with a personal-property loan rather than a mortgage, '
             'many standard homeowners insurers either won&rsquo;t write it or write it on a special form. Specialty carriers fill the gap with policies built for how manufactured homes are actually damaged: '
             'wind, falling trees, water under the home, and fire.</p>'
             + note(f'<p><b>By the numbers:</b> the Census Bureau counts about {n(US_MOBILE_HOMES)} mobile homes in the United States, roughly {US_MOBILE_SHARE}% of all housing units. '
                    f'A new manufactured home sold for an average of {MHS_PRICE} in {MHS_PRICE_MONTH}, according to the Census Bureau&rsquo;s Manufactured Housing Survey.</p>')),
            ('coverages', 'The six standard coverages',
             '<p>Most mobile home policies are organized the same way as a homeowners policy, with lettered coverage parts:</p>'
             + table(['Coverage', 'What it pays for', 'Typical setting'], [
                 ['A &ndash; Dwelling', 'The home itself, including attached decks, carports and built-in appliances', 'Set to the home&rsquo;s value; the other limits are usually a percentage of this'],
                 ['B &ndash; Other structures', 'Detached sheds, garages, fences', 'Often 10% of Coverage A'],
                 ['C &ndash; Personal property', 'Furniture, clothing, electronics, tools', 'Often 25&ndash;50% of Coverage A'],
                 ['D &ndash; Loss of use', 'Hotel, meals and extra costs while the home can&rsquo;t be lived in', 'A percentage of A or a set dollar amount'],
                 ['E &ndash; Personal liability', 'Injuries and property damage you cause to others, plus legal defense', '$100,000 to $300,000 is common'],
                 ['F &ndash; Medical payments', 'Small medical bills for guests hurt on your property, regardless of fault', '$1,000 to $5,000'],
             ])
             + '<p>Florida&rsquo;s Citizens Property Insurance, for example, sets other structures at 10% of the dwelling limit and personal property at 25% by default on its mobile home policies, '
             'and lets owners raise both. Private insurers use similar defaults, so check the declarations page rather than assuming.</p>'),
            ('valuation', 'Actual cash value, replacement cost and agreed value',
             '<p>How a claim is valued matters more on a manufactured home than on almost any other house, because the home depreciates and the gap between &ldquo;what it&rsquo;s worth&rdquo; and &ldquo;what it costs to replace&rdquo; can be large.</p>'
             + ul(['<b>Actual cash value (ACV)</b> pays replacement cost minus depreciation. An older home may be insured for far less than a comparable new one would cost. Citizens in Florida, for instance, values the dwelling at ACV.',
                   '<b>Replacement cost</b> pays to repair or replace with new materials of like kind and quality, without subtracting depreciation. Many insurers offer it only on newer homes.',
                   '<b>Agreed or stated value</b> fixes the payout for a total loss in advance. It avoids arguments about value after a loss but you won&rsquo;t collect more than the stated amount.'])
             + '<p>Personal property follows the same logic: replacement cost on contents is usually an optional upgrade, and it is worth pricing because used furniture and electronics are worth very little at ACV.</p>'),
            ('addons', 'Add-ons worth asking about',
             ul(['<b>Trip or transit coverage</b> for damage while the home is being moved to a new site.',
                 '<b>Emergency removal</b> to pay for moving the home out of the path of a fire or flood.',
                 '<b>Debris removal</b> beyond the basic limit, since hauling away a destroyed single-wide is expensive.',
                 '<b>Water backup</b> for sewer or drain backups, which are excluded from most base policies.',
                 '<b>Replacement cost on contents</b> instead of depreciated value.',
                 '<b>Higher liability limits</b>, especially if you have a dog, pool or trampoline, or the park requires a minimum.',
                 '<b>Earthquake</b> in western states, which is never included in the base policy.']))
             ,
            ('exclusions', 'What a mobile home policy usually leaves out',
             '<p>Read the exclusions page of any quote. The common ones are:</p>'
             + ul(['<b>Flood</b>, including storm surge and rising water. Flood needs a separate policy, usually from the <a href="/guides/mobile-home-flood-insurance/">National Flood Insurance Program</a>.',
                   '<b>Earthquake and earth movement</b>, except as an add-on.',
                   '<b>Wear and tear, rot, rust and pests</b>, including the slow plumbing leaks that are common under manufactured homes.',
                   '<b>Wind or hail in some coastal areas</b>, where a separate windstorm policy from a state plan is required instead.',
                   '<b>Business activity</b> run from the home, and rental use if you rent the home out.'])),
            ('requirements', 'What insurers check before they write a policy',
             '<p>Underwriting for manufactured homes focuses on a handful of features. Having these details ready speeds up every quote:</p>'
             + ul(['Year, make, model and size, all printed on the <b>data plate</b> inside the home.',
                   'The <b>HUD certification label</b> (for homes built after June 15, 1976).',
                   'How the home is <b>anchored</b>: tie-downs, straps and anchors installed to the manufacturer&rsquo;s instructions or the federal <a href="https://www.ecfr.gov/current/title-24/subtitle-B/chapter-XX/part-3285" target="_blank" rel="noopener">installation standards</a>.',
                   'Skirting, roof type and age, and any roof-over or added rooms.',
                   'Heating type (wood stoves are a common underwriting issue).',
                   'Whether the home is in a park, on rented land or on land you own.'])
             + '<p>Our <a href="/guides/mobile-home-insurance-quotes/">quote checklist</a> lists everything in one place.</p>'),
        ],
        'faq': [
            ('Is mobile home insurance the same as homeowners insurance?', 'It covers the same categories (the home, other structures, belongings, living expenses and liability), but it is written on a mobile home form, often by a specialty insurer, and is more likely to pay actual cash value instead of replacement cost.'),
            ('Is mobile home insurance required?', 'No state law requires it, but nearly every lender requires it on a financed home, and many manufactured home communities require residents to carry liability coverage.'),
            ('Does mobile home insurance cover flood?', 'No. Flood damage is excluded from standard mobile home policies. Anchored manufactured homes can be covered by a separate National Flood Insurance Program policy, up to $250,000 for the building and $100,000 for contents.'),
            ('What is the difference between a mobile home and a manufactured home?', 'Homes built before June 15, 1976 are mobile homes. Homes built after that date to the federal HUD Code are manufactured homes. Insurers use both names, but the build date can affect eligibility and price.'),
        ],
        'sources': [S_HUD, S_HUD_INSTALL, S_CITIZENS_MH, S_FEMA_MH, S_ACS, S_MHS],
        'related': ['/guides/older-mobile-home-insurance/', '/costs/how-much-is-mobile-home-insurance/', '/guides/mobile-home-insurance-quotes/'],
    },
    # ------------------------------------------------------------------ older homes
    {
        'path': '/guides/older-mobile-home-insurance/',
        'nav': 'Insuring an older mobile home',
        'card': 'Why pre-1976 and 30-year-old homes get turned down, and where to look instead.',
        'kw': 'older mobile home insurance',
        'title': 'Older Mobile Home Insurance: How to Insure an Aging Home',
        'desc': 'Why insurers turn down older mobile homes, what upgrades help you qualify, and where to find coverage for pre-HUD Code and decades-old manufactured homes.',
        'h1': 'Insuring an Older Mobile Home',
        'deck': 'Homes built before the 1976 HUD Code, and many built in the 1980s and 1990s, are the hardest manufactured homes to insure. Coverage is still possible, but you will need to shop differently.',
        'crumbs': [('Guides', G), ('Older mobile homes', None)],
        'image': 'Mountain View Estates - Manufactured Home Community - Laramie - Wyoming.jpg', 'caption': 'Older single-section homes in a Wyoming community',
        'sections': [
            ('why', 'Why age matters so much',
             '<p>For a site-built house, age is one factor among many. For a manufactured home, it is often the first question an insurer asks, for three reasons:</p>'
             + ul(['<b>Building standards changed.</b> Homes built after June 15, 1976 must meet the federal HUD Code. Pre-1976 mobile homes were built to a patchwork of voluntary or state standards, and insurers price that uncertainty in.',
                   '<b>Wind standards changed again later.</b> HUD strengthened its wind standards in the 1990s, and the data plate on a newer home shows a wind zone rating. Older homes generally have no such rating.',
                   '<b>Value falls while repair costs rise.</b> An older home may be worth $20,000 at actual cash value while a roof or water claim costs nearly as much, which makes the home unattractive to insure.'])
             + '<p>Many insurers set a cutoff by age, and some state residual plans have their own age rules, so a 25- or 30-year-old home can be refused by one company and accepted by the next.</p>'),
            ('where', 'Where to find coverage',
             ol(['<b>Specialty manufactured home insurers</b>, which write older homes more often than general home insurers do. An independent agent can quote several at once.',
                 '<b>Your state&rsquo;s residual market plan</b> (often called a FAIR Plan or, on the coast, a wind pool) if private insurers turn you down. Most require proof of one or more declines. See your <a href="/states/">state page</a> for the plan&rsquo;s name.',
                 '<b>Surplus lines insurers</b>, reached through an agent, which can write risks that admitted insurers decline. They are not backed by state guaranty funds, so check the company&rsquo;s financial rating.',
                 '<b>A dwelling fire policy</b> covering named perils such as fire and lightning, if a full package policy isn&rsquo;t available. It costs less and covers less.',
                 '<b>Liability-only coverage</b>, if the home&rsquo;s value is low and your main need is meeting a park&rsquo;s liability requirement.'])),
            ('upgrades', 'Upgrades that help you qualify',
             '<p>Insurers decide on age, but they also look at condition. These changes improve your chances and can lower the price:</p>'
             + ul(['Tie-downs and anchors installed or re-tensioned to the manufacturer&rsquo;s instructions or the <a href="https://www.ecfr.gov/current/title-24/subtitle-B/chapter-XX/part-3285" target="_blank" rel="noopener">federal installation standards</a>, with an invoice or inspection report.',
                   'A newer roof, especially a pitched roof-over with documented installation.',
                   'Updated electrical service and replacement of any aluminum branch wiring.',
                   'Replaced water heater and supply lines, and a skirting that keeps animals and moisture out.',
                   'Smoke detectors, a fire extinguisher and removal of space heaters or unlisted wood stoves.'])
             + '<p>Keep photos and receipts. An agent can send them to the underwriter, which is often what moves an older home from &ldquo;declined&rdquo; to &ldquo;approved.&rdquo;</p>'),
            ('value', 'Setting the right coverage amount',
             '<p>Older homes are usually insured at actual cash value, so the dwelling limit should reflect what the home is really worth, not its original price. '
             'Valuation guides used by lenders and dealers, a recent appraisal, or sale prices of similar homes in your park are reasonable starting points. '
             'Over-insuring an ACV home just raises the premium without raising the payout.</p>'
             + note('<p><b>Don&rsquo;t forget liability.</b> Even if the home itself is worth little, liability coverage protects your savings if a visitor is hurt. It is also the part a park is most likely to require.</p>')),
        ],
        'faq': [
            ('Can you get insurance on a mobile home built before 1976?', 'Yes, but fewer insurers will write it. Specialty manufactured home insurers, surplus lines carriers and state residual plans are the usual options, often on an actual cash value or named-peril basis.'),
            ('How old is too old for mobile home insurance?', 'There is no single rule. Each insurer sets its own age limits, and some state plans have age-based eligibility rules too, so a home refused by one company may be accepted by another.'),
            ('Does a roof-over help get an older mobile home insured?', 'It can. A professionally installed pitched roof-over reduces leak risk, and insurers weigh roof condition heavily. Keep the invoice to show the underwriter.'),
            ('Is it worth insuring an old mobile home?', 'If the home is paid off and worth little, a full policy may cost more than it is worth, but liability and personal property coverage still protect you. Compare a full policy with dwelling fire or liability-only options.'),
        ],
        'sources': [S_HUD, S_HUD_CODE, S_HUD_INSTALL, S_NAIC],
        'related': ['/guides/manufactured-home-insurance/', '/guides/cheap-mobile-home-insurance/', '/guides/mobile-home-park-insurance/'],
    },
    # ------------------------------------------------------------------ companies
    {
        'path': '/guides/best-mobile-home-insurance-companies/',
        'nav': 'Mobile home insurance companies',
        'card': 'Who actually writes manufactured home policies, and how to compare them fairly.',
        'kw': 'best mobile home insurance companies',
        'title': 'Best Mobile Home Insurance Companies and How to Compare Them',
        'desc': 'Which companies write mobile and manufactured home insurance, how specialty insurers differ from big brands, and a checklist for comparing quotes side by side.',
        'h1': 'Mobile Home Insurance Companies: Who Writes Policies and How to Compare',
        'deck': 'There is no single best insurer for every manufactured home. The right company depends on your home&rsquo;s age, where it sits and how you want claims valued. Here is how the market works and what to compare.',
        'crumbs': [('Guides', G), ('Insurance companies', None)],
        'image': 'Manufactured house 3.jpg', 'caption': 'A newer manufactured home',
        'sections': [
            ('market', 'How the mobile home insurance market works',
             '<p>Manufactured home policies come from three kinds of companies:</p>'
             + ul(['<b>Specialty insurers</b> that focus on manufactured housing. They write the widest range of homes, including older ones and homes in parks.',
                   '<b>Large national home and auto insurers</b>, some of which write manufactured homes on their own paper in some states, while others sell a partner company&rsquo;s policy through their in-house agency.',
                   '<b>Regional insurers and state residual plans</b>, which matter most in hurricane states and for homes that private insurers decline.'])
             + '<p>Because a big brand may simply be reselling a specialty insurer&rsquo;s policy, the name on the advertisement isn&rsquo;t always the company that handles your claim. The declarations page names the actual insurer.</p>'),
            ('names', 'Companies you will see',
             '<p>These insurers commonly appear on manufactured home quotes. We list them for reference, not as an endorsement, and we don&rsquo;t receive payment from any of them.</p>'
             + table(['Company', 'What to know'], [
                 ['Foremost Insurance', 'A long-time manufactured home specialist and part of Farmers Insurance Group. Sold through independent agents and through other brands&rsquo; agencies.'],
                 ['American Modern Insurance Group', 'A specialty insurer for manufactured homes and other niche property, owned by Munich Re. Often sold through dealers, lenders and independent agents.'],
                 ['Assurant', 'Writes manufactured home coverage, frequently arranged through home dealers, communities and lenders.'],
                 ['State Farm, Allstate and other national carriers', 'Write manufactured home policies in many states through their own agents. Availability and age limits vary by state.'],
                 ['Progressive, GEICO and other direct brands', 'Typically offer mobile home coverage through their insurance agencies, with policies often underwritten by partner insurers.'],
                 ['State residual plans', 'Insurers of last resort, such as Citizens in Florida or the Texas FAIR Plan, for homes the private market won&rsquo;t take. See your <a href="/states/">state page</a>.'],
             ])),
            ('compare', 'How to compare quotes',
             '<p>Line quotes up on these points before looking at price:</p>'
             + ol(['<b>Valuation:</b> actual cash value or replacement cost on the dwelling and on contents.',
                   '<b>Deductibles:</b> the all-perils deductible plus any separate wind, hail or hurricane deductible, which may be a percentage of the dwelling limit.',
                   '<b>Limits:</b> dwelling, other structures, personal property, loss of use and liability.',
                   '<b>Add-ons included:</b> trip coverage, emergency removal, debris removal, water backup.',
                   '<b>Exclusions:</b> especially wind in coastal areas, and any age-based limits on roof claims.',
                   '<b>Financial strength:</b> check the insurer&rsquo;s rating with <a href="https://web.ambest.com/" target="_blank" rel="noopener">AM Best</a> or a similar agency.',
                   '<b>Complaint history:</b> the <a href="https://content.naic.org/consumer" target="_blank" rel="noopener">NAIC</a> and your state insurance department publish complaint data.'])),
            ('agent', 'Independent agent or direct?',
             '<p>An independent agent can quote several specialty insurers at once, which matters for manufactured homes because acceptance varies so much by company. '
             'Buying direct can be faster if your home is newer and your situation is simple. For an older home, a home in a coastal county or a home that has already been declined, an agent who regularly writes manufactured homes usually saves time.</p>'),
        ],
        'faq': [
            ('What is the best mobile home insurance company?', 'It depends on the home. Specialty manufactured home insurers tend to accept the widest range of homes, while national carriers can be competitive on newer homes, especially with an auto policy bundle. Compare at least three quotes on the same coverage.'),
            ('Do big insurers like State Farm insure mobile homes?', 'Many national insurers write manufactured home policies in at least some states, while others sell a partner company&rsquo;s policy. Ask which company is the actual insurer on the policy.'),
            ('How do I check if a mobile home insurer is reliable?', 'Look up its financial strength rating with AM Best or a similar agency, check complaint data through the NAIC or your state insurance department, and confirm it is licensed in your state.'),
        ],
        'sources': [S_AMBEST, S_NAIC, S_CITIZENS_MH, S_TDI_MH],
        'related': ['/guides/mobile-home-insurance-quotes/', '/guides/cheap-mobile-home-insurance/', '/costs/how-much-is-mobile-home-insurance/'],
    },
    # ------------------------------------------------------------------ cheap
    {
        'path': '/guides/cheap-mobile-home-insurance/',
        'nav': 'Cheaper mobile home insurance',
        'card': 'Eleven practical ways to lower the premium without gutting your coverage.',
        'kw': 'cheapest mobile home insurance',
        'title': 'Cheap Mobile Home Insurance: 11 Ways to Lower Your Premium',
        'desc': 'Practical ways to find cheaper mobile home insurance: deductibles, tie-downs, bundling, discounts and coverage choices that cut cost without leaving gaps.',
        'h1': 'How to Find Cheaper Mobile Home Insurance',
        'deck': 'The cheapest policy is rarely the best value, but most manufactured home owners can lower their premium with a few changes to the home and the policy.',
        'crumbs': [('Guides', G), ('Cheaper insurance', None)],
        'image': 'Country Meadow Estates Mobile Home Park - Laramie - Wyoming (53998851507).jpg', 'caption': 'A manufactured home community',
        'sections': [
            ('policy', 'Changes to the policy',
             ol(['<b>Raise the deductible.</b> Moving from a $500 to a $1,000 or $2,500 deductible usually lowers the premium. Keep the deductible in savings.',
                 '<b>Match the dwelling limit to the home&rsquo;s real value.</b> On an actual cash value policy, insuring above value raises cost without raising the payout.',
                 '<b>Bundle with auto.</b> Many insurers discount both policies when you buy them together.',
                 '<b>Pay in full and enroll in autopay or paperless.</b> Small discounts add up.',
                 '<b>Drop coverage you don&rsquo;t need</b>, such as a high other-structures limit if you have no shed or carport. Don&rsquo;t cut liability to save a few dollars.'])),
            ('home', 'Changes to the home',
             ol(['<b>Document your tie-downs.</b> Proper anchoring is an eligibility requirement for many insurers and the main factor in wind losses.',
                 '<b>Install protective devices.</b> Smoke detectors, deadbolts, a monitored alarm and fire extinguishers commonly earn discounts.',
                 '<b>Update the roof and plumbing.</b> Roof age and water leaks drive many manufactured home claims.',
                 '<b>Remove high-risk items</b> such as unlisted wood stoves or space heaters, or ask whether they affect the price.'])),
            ('shop', 'Shop the right way',
             ol(['<b>Get three or more quotes on identical coverage</b>, including at least one from a manufactured home specialist and one through an independent agent.',
                 '<b>Ask about discounts by name:</b> new home, retiree or age 50+, claims-free, park or community, multi-policy, and protective device discounts are all common.'])
             + note('<p><b>Watch the wind deductible.</b> In hurricane states a low base price can hide a hurricane deductible of 2% to 10% of the dwelling limit. On an $80,000 home, a 5% deductible means you pay the first $4,000 of a hurricane claim.</p>')),
            ('avoid', 'Cuts that usually backfire',
             ul(['Choosing actual cash value on contents when replacement cost is only a small extra charge.',
                 'Skipping flood insurance in a flood zone or low-lying park because &ldquo;it hasn&rsquo;t flooded before.&rdquo; Almost one-third of NFIP claims from 2014 to 2024 came from low- to moderate-risk zones, according to FEMA.',
                 'Lowering liability below what your park requires, which can violate your lease.',
                 'Letting coverage lapse between policies, which can raise future premiums and violate a loan agreement.'])),
        ],
        'faq': [
            ('Who has the cheapest mobile home insurance?', 'It varies by state, home age and location, so no company is cheapest for everyone. Getting quotes from a manufactured home specialist, a national carrier and an independent agent is the most reliable way to find the lowest price for your home.'),
            ('Does tying down a mobile home lower insurance?', 'Proper anchoring is often required for coverage at all, and documented tie-downs installed to the manufacturer&rsquo;s or federal standards can improve eligibility and price, especially in high-wind areas.'),
            ('Is liability-only mobile home insurance cheaper?', 'Yes. Liability-only coverage costs far less than a full policy, but it pays nothing for damage to your home or belongings. It can make sense for a low-value, paid-off home.'),
        ],
        'sources': [S_FEMA_MH, S_HUD_INSTALL, S_NAIC],
        'related': ['/costs/how-much-is-mobile-home-insurance/', '/guides/best-mobile-home-insurance-companies/', '/guides/mobile-home-insurance-quotes/'],
    },
    # ------------------------------------------------------------------ quotes
    {
        'path': '/guides/mobile-home-insurance-quotes/',
        'nav': 'Getting mobile home insurance quotes',
        'card': 'The details every insurer asks for, where to find them, and how to compare.',
        'kw': 'manufactured home insurance quotes',
        'title': 'Mobile Home Insurance Quotes: What You Need Before You Call',
        'desc': 'A checklist for mobile home insurance quotes: the data plate, HUD label, tie-down details and photos insurers ask for, plus how to compare offers fairly.',
        'h1': 'Getting Mobile and Manufactured Home Insurance Quotes',
        'deck': 'Manufactured home underwriters ask specific questions about how the home was built and installed. Gather these details once and every quote goes faster.',
        'crumbs': [('Guides', G), ('Getting quotes', None)],
        'image': 'Manufactured Home Ready For Shippment To Your Site.jpg', 'caption': 'A manufactured home section ready to ship from the factory',
        'sections': [
            ('labels', 'Find the HUD label and data plate',
             '<p>Two items identify a manufactured home built after June 15, 1976:</p>'
             + ul(['<b>The HUD certification label</b>, a small metal plate fixed to the outside of each transportable section, usually at the rear. It shows the label number that certifies the section was built to the HUD Code.',
                   '<b>The data plate</b>, a paper sheet inside the home, often in a kitchen cabinet, a bedroom closet or near the electrical panel. It lists the manufacturer, serial number, model, date of manufacture, and the home&rsquo;s wind zone, roof load zone and thermal zone.'])
             + '<p>Take photos of both. If the data plate is missing, the manufacturer or your state&rsquo;s manufactured housing agency can often supply the information from the serial number.</p>'),
            ('checklist', 'Quote checklist',
             table(['Detail', 'Where to find it'], [
                 ['Year, make, model, serial number', 'Data plate, title, or bill of sale'],
                 ['Size (single-, double- or triple-section; square footage)', 'Data plate or title'],
                 ['Wind zone and roof load zone', 'Data plate'],
                 ['Tie-down and anchor details', 'Installer paperwork, inspection report, or photos'],
                 ['Roof type and age; any roof-over', 'Receipts or contractor invoice'],
                 ['Heating system and water heater age', 'Equipment labels'],
                 ['Additions: porches, carports, added rooms', 'Photos and permits'],
                 ['Location type: park, leased lot or owned land', 'Lease or deed'],
                 ['Lender or lienholder name', 'Loan documents'],
                 ['Prior claims and current insurer', 'Your current declarations page'],
             ])),
            ('ask', 'Questions to ask every company',
             ol(['Is the dwelling covered at actual cash value or replacement cost?',
                 'What are the all-perils deductible and any separate wind, hail or hurricane deductible?',
                 'Is trip or transit coverage included if the home is moved?',
                 'Are there age limits on roof claims or the home itself?',
                 'Which company is the actual insurer, and what is its financial strength rating?',
                 'What discounts apply, and what would make the price change at renewal?'])),
            ('compare', 'Compare like with like',
             '<p>Ask every company to quote the same limits and deductibles. A quote that looks $200 cheaper may be using actual cash value instead of replacement cost, or a hurricane deductible of 5% instead of 2%. '
             'Our <a href="/guides/best-mobile-home-insurance-companies/">company comparison guide</a> walks through each point.</p>'),
        ],
        'faq': [
            ('What information do I need for a mobile home insurance quote?', 'The year, make, model and serial number from the data plate, the size, how and where the home is anchored, roof and heating details, whether it is in a park or on owned land, and any lender information.'),
            ('Where is the data plate on a manufactured home?', 'Usually inside a kitchen cabinet, a bedroom closet or near the main electrical panel. It lists the manufacturer, serial number, date of manufacture and the home&rsquo;s wind, roof load and thermal zones.'),
            ('Can I get a mobile home insurance quote online?', 'Many insurers and agencies offer online quotes for newer manufactured homes. Older homes, homes with additions and homes in coastal counties often need an agent or underwriter review.'),
        ],
        'sources': [S_HUD, S_HUD_CODE, S_HUD_INSTALL, S_TDI_MH],
        'related': ['/guides/best-mobile-home-insurance-companies/', '/guides/manufactured-home-insurance/', '/guides/cheap-mobile-home-insurance/'],
    },
    # ------------------------------------------------------------------ flood
    {
        'path': '/guides/mobile-home-flood-insurance/',
        'nav': 'Mobile home flood insurance',
        'card': 'How NFIP coverage works for manufactured homes, limits and anchoring rules.',
        'kw': 'mobile home flood insurance',
        'title': 'Mobile Home Flood Insurance: NFIP Rules, Limits and Costs',
        'desc': 'How flood insurance works for mobile and manufactured homes: NFIP eligibility, anchoring rules, the $250,000 building limit, waiting periods and what it covers.',
        'h1': 'Flood Insurance for Mobile and Manufactured Homes',
        'deck': 'Standard mobile home policies exclude flood. A separate policy, usually from the National Flood Insurance Program, fills the gap, but only if the home meets FEMA&rsquo;s rules.',
        'crumbs': [('Guides', G), ('Flood insurance', None)],
        'image': 'FEMA - 296 - Hazard Mitigation - raised mobile home.jpg', 'caption': 'A mobile home raised above flood level',
        'sections': [
            ('why', 'Why you need a separate flood policy',
             '<p>Flood, storm surge and rising water are excluded from mobile home policies, just as they are from regular homeowners insurance. '
             'Manufactured homes are especially exposed: they sit close to the ground on piers, and water that reaches the floor system can damage ductwork, insulation and the chassis even before it enters the living space.</p>'
             '<p>FEMA reports that from 2014 to 2024, almost one-third of NFIP flood claims came from low- to moderate-risk flood zones, so a home outside a mapped flood zone is not immune.</p>'),
            ('eligibility', 'NFIP eligibility for manufactured homes',
             '<p>According to FEMA&rsquo;s fact sheet on manufactured homes, the NFIP covers a manufactured (mobile) home or travel trailer without wheels if it is:</p>'
             + ul(['Built on a permanent frame and movable in one or more sections, and',
                   'Attached to a permanent foundation and <b>anchored</b> with over-the-top or frame ties to ground anchors, meeting the manufacturer&rsquo;s standards or local floodplain requirements.'])
             + '<p>Anchoring is an eligibility requirement, not just a recommendation. Recreational vehicles don&rsquo;t qualify because they don&rsquo;t meet the policy&rsquo;s definition of a building.</p>'),
            ('limits', 'Coverage limits and what is covered',
             table(['', 'NFIP maximum', 'Notes'], [
                 ['Building', '$250,000', 'The home, its foundation, anchors and built-in appliances'],
                 ['Contents', '$100,000', 'Bought separately from building coverage'],
             ])
             + '<p>The NFIP pays only for losses caused directly by flooding. It also covers reasonable costs to move insured property out of the way of an imminent flood. It does <b>not</b> cover wind; that belongs on your mobile home or windstorm policy.</p>'
             + note('<p><b>Waiting period:</b> new NFIP policies generally take effect 30 days after purchase, with limited exceptions such as a policy bought at the same time as a loan. Don&rsquo;t wait until a storm is forecast.</p>', 'blue')),
            ('price', 'What affects the price',
             '<p>NFIP premiums are based on the property&rsquo;s characteristics, including where and how it was built and the amount of coverage. '
             'One factor is the height of the first floor above the ground. An elevation certificate is optional, but it may lower the premium, and for insurance purposes a shortened version can be completed.</p>'
             '<p>Private flood insurers also write manufactured homes in some areas and sometimes offer higher limits. Compare both if your agent can quote them.</p>'),
            ('buy', 'How to buy flood coverage',
             ol(['Ask the agent who handles your mobile home policy. Most can write NFIP policies.',
                 'Or use the provider search on <a href="https://www.floodsmart.gov/" target="_blank" rel="noopener">FloodSmart.gov</a>.',
                 'Have your anchoring details, the home&rsquo;s year and size, and any elevation information ready.'])),
        ],
        'faq': [
            ('Does mobile home insurance cover flooding?', 'No. Standard mobile home policies exclude flood. You need a separate flood policy, usually through the National Flood Insurance Program.'),
            ('Can you get flood insurance on a mobile home?', 'Yes, if it is on a permanent foundation and anchored with ties to ground anchors. The NFIP covers up to $250,000 for the building and $100,000 for contents.'),
            ('Is flood insurance required for a mobile home?', 'Federally backed lenders require flood insurance on homes in high-risk flood zones. Elsewhere it is optional but worth considering, since many claims come from lower-risk zones.'),
        ],
        'sources': [S_FEMA_MH, S_FLOODSMART, S_HUD_INSTALL],
        'related': ['/guides/manufactured-home-insurance/', '/states/florida/', '/states/louisiana/'],
    },
    # ------------------------------------------------------------------ landlord
    {
        'path': '/guides/mobile-home-landlord-insurance/',
        'nav': 'Insuring a mobile home you rent out',
        'card': 'Why your regular policy stops working when tenants move in, and what replaces it.',
        'kw': 'rental mobile home insurance',
        'title': 'Rental Mobile Home Insurance: Coverage for Landlords',
        'desc': 'How to insure a mobile home you rent out: dwelling fire and landlord policies, loss of rent, liability, and why an owner-occupied policy may not pay a claim.',
        'h1': 'Insuring a Mobile Home You Rent Out',
        'deck': 'An owner-occupied mobile home policy is written for people who live in the home. Once a tenant moves in, you need a landlord or dwelling policy instead.',
        'crumbs': [('Guides', G), ('Rental mobile homes', None)],
        'image': 'Manufactured Home in Lakeside, Oregon.jpg', 'caption': 'A single-section manufactured home in Oregon',
        'sections': [
            ('why', 'Why your regular policy may not pay',
             '<p>Owner-occupied policies assume you live in the home. Renting it out changes the risk: tenants may not report small leaks, the home may sit vacant between tenants, and your liability exposure grows. '
             'Most mobile home policies exclude or limit coverage for business use and rental activity, so a claim on a rented home can be denied or reduced if the insurer wasn&rsquo;t told.</p>'),
            ('policy', 'What a mobile home landlord policy covers',
             ul(['<b>The dwelling</b> and other structures you own.',
                 '<b>Fair rental value</b>, which replaces lost rent while the home is being repaired after a covered loss.',
                 '<b>Landlord liability</b> for injuries on the property that you are legally responsible for.',
                 '<b>Your property left for tenants</b>, such as appliances, at a limited amount.'])
             + '<p>Florida&rsquo;s Citizens Property Insurance, for example, writes mobile home dwelling policies for this purpose, where loss of use covers fair rental value only. '
             'Private insurers use similar &ldquo;dwelling fire&rdquo; or landlord forms, which may cover a list of named perils rather than all risks.</p>'),
            ('tenant', 'What it doesn&rsquo;t cover',
             '<p>Your tenant&rsquo;s belongings and their own liability are not covered by your policy. Many landlords require tenants to carry <a href="/guides/mobile-home-renters-insurance/">renters insurance</a> and list it in the lease.</p>'),
            ('vacancy', 'Vacancy rules',
             '<p>Many property policies restrict coverage for vandalism, glass breakage and water damage if the home has been vacant for more than a set period, commonly 30 or 60 days. '
             'If the home will sit empty between tenants, ask about a vacancy permit or endorsement.</p>'),
        ],
        'faq': [
            ('Can I rent out my mobile home with regular insurance?', 'Usually not. Owner-occupied policies typically exclude or limit rental use. Tell your insurer and switch to a landlord or dwelling policy before tenants move in.'),
            ('What is a dwelling fire policy for a mobile home?', 'A property policy for homes that the owner doesn&rsquo;t live in, often covering named perils such as fire, wind and vandalism, with options for lost rent and landlord liability.'),
            ('Should my tenant have renters insurance?', 'Yes. Your policy doesn&rsquo;t cover a tenant&rsquo;s belongings or liability, and many landlords make renters insurance a lease requirement.'),
        ],
        'sources': [S_CITIZENS_MH, S_NAIC],
        'related': ['/guides/mobile-home-renters-insurance/', '/guides/manufactured-home-insurance/', '/guides/mobile-home-park-insurance/'],
    },
    # ------------------------------------------------------------------ renters
    {
        'path': '/guides/mobile-home-renters-insurance/',
        'nav': 'Renters insurance for a mobile home',
        'card': 'Coverage for tenants: your belongings, liability and a place to stay.',
        'kw': 'mobile home renters insurance',
        'title': 'Mobile Home Renters Insurance: What Tenants Need to Know',
        'desc': 'Renting a mobile or manufactured home? Here is what renters insurance covers, why the landlord’s policy won’t protect you, and how to choose coverage limits.',
        'h1': 'Renters Insurance for a Mobile or Manufactured Home',
        'deck': 'If you rent a mobile home, the owner&rsquo;s policy covers the structure, not you. A renters policy protects your belongings and covers your liability, usually for a modest monthly cost.',
        'crumbs': [('Guides', G), ('Renters insurance', None)],
        'image': 'At the Trailer Park - C 308, Miami FL 2022.jpg', 'caption': 'A mobile home park in Miami',
        'sections': [
            ('what', 'What renters insurance covers',
             ul(['<b>Personal property:</b> furniture, clothing, electronics and other belongings, from covered causes such as fire, theft, wind and burst pipes.',
                 '<b>Personal liability:</b> if you accidentally injure someone or damage someone else&rsquo;s property, including the landlord&rsquo;s.',
                 '<b>Loss of use:</b> extra living costs if a covered loss makes the home unlivable.',
                 '<b>Medical payments</b> for guests with minor injuries.'])),
            ('landlord', 'Why the landlord&rsquo;s policy isn&rsquo;t enough',
             '<p>The owner&rsquo;s landlord or dwelling policy covers the home itself and the owner&rsquo;s liability. It does not pay to replace your belongings, and it doesn&rsquo;t defend you if a guest sues you. '
             'Some leases and parks require tenants to carry renters insurance with a minimum liability limit.</p>'),
            ('limits', 'Choosing limits',
             ol(['Walk through the home and estimate what it would cost to replace your belongings. Many people underestimate this.',
                 'Choose replacement cost coverage on contents rather than actual cash value if it is offered.',
                 'Pick a liability limit of at least $100,000, or whatever your lease requires.',
                 'Choose a deductible you could pay tomorrow.'])
             + note('<p><b>Flood is still excluded.</b> Renters can buy NFIP contents-only coverage if the home is in a participating community. See our <a href="/guides/mobile-home-flood-insurance/">flood insurance guide</a>.</p>')),
        ],
        'faq': [
            ('Do I need renters insurance in a mobile home?', 'It isn&rsquo;t legally required, but the landlord&rsquo;s policy won&rsquo;t cover your belongings or liability, and many leases and parks require it.'),
            ('Is renters insurance different for a mobile home?', 'Usually not much. Standard renters policies generally cover tenants in mobile and manufactured homes, though some insurers ask about the home&rsquo;s age and location.'),
            ('Does renters insurance cover the mobile home itself?', 'No. Renters insurance covers your belongings and liability. The structure is covered by the owner&rsquo;s policy.'),
        ],
        'sources': [S_NAIC, S_FEMA_MH],
        'related': ['/guides/mobile-home-landlord-insurance/', '/guides/mobile-home-park-insurance/', '/guides/mobile-home-flood-insurance/'],
    },
    # ------------------------------------------------------------------ park
    {
        'path': '/guides/mobile-home-park-insurance/',
        'nav': 'Insurance when you live in a park',
        'card': 'Liability requirements, shared risks and what the park&rsquo;s own policy covers.',
        'kw': 'mobile home park insurance',
        'title': 'Mobile Home Park Insurance: What Residents and Owners Need',
        'desc': 'Living in a mobile home park? What your own policy must cover, what the park’s insurance pays for, typical liability requirements, and what park owners need.',
        'h1': 'Insurance for Mobile Home Park Residents (and Owners)',
        'deck': 'In a park, many risks are shared: trees, roads, utilities and neighbors close by. Knowing whose policy pays for what avoids surprises after a loss.',
        'crumbs': [('Guides', G), ('Park insurance', None)],
        'image': 'Mobile home park, Orange County.jpg', 'caption': 'A mobile home park in Orange County, California',
        'sections': [
            ('resident', 'What residents need',
             '<p>If you own your home and rent the lot, you need your own mobile home policy covering the home, your belongings and your liability. The park&rsquo;s insurance covers the park&rsquo;s property and the owner&rsquo;s liability, not your home.</p>'
             + ul(['<b>Liability coverage</b> is the part parks most often require, sometimes with the park listed as an additional interest so it is notified if your policy lapses.',
                   '<b>Other structures coverage</b> for your shed, carport or deck.',
                   '<b>Emergency removal</b>, useful in wildfire areas where parks may order homes moved or evacuated.',
                   '<b>Loss of use</b>, because a damaged home in a park may take months to repair or replace.'])),
            ('shared', 'Who pays when the damage is shared',
             table(['Situation', 'Usually paid by'], [
                 ['A tree on park common ground falls on your home', 'Your policy first; your insurer may pursue the park if the park was negligent'],
                 ['A fire spreads from a neighbor&rsquo;s home to yours', 'Your policy; your insurer may pursue the neighbor&rsquo;s liability coverage'],
                 ['A guest slips on your steps', 'Your liability coverage'],
                 ['A guest slips on a park road or in the clubhouse', 'The park&rsquo;s liability coverage'],
                 ['A park water line breaks under your home', 'Often your policy for sudden damage, with possible recovery from the park'],
             ])
             + '<p>Rules vary by policy and by state, so treat this as a guide to the questions to ask, not a promise of coverage.</p>'),
            ('rules', 'Park rules that affect insurance',
             ul(['Required minimum liability limits.',
                 'Skirting, tie-down and roof standards, which also affect your insurance eligibility.',
                 'Rules on additions, carports and sheds, which should be listed on your policy.',
                 'Requirements to remove a damaged home within a set time, which makes debris removal coverage valuable.'])),
            ('owners', 'If you own the park',
             '<p>Park owners need a commercial package rather than a homeowners policy: commercial general liability, property coverage for the clubhouse, office and utilities, and often coverage for park-owned rental homes. '
             'This is commercial insurance and should be handled by an agent who writes manufactured housing communities.</p>'),
        ],
        'faq': [
            ('Do mobile home parks require insurance?', 'Many do, especially liability coverage. Check your lease or park rules for the required limit and whether the park must be listed on your policy.'),
            ('Does the mobile home park&rsquo;s insurance cover my home?', 'No. The park&rsquo;s policy covers the park&rsquo;s property and liability. Your home and belongings need your own policy.'),
            ('What insurance does a mobile home park owner need?', 'A commercial package with general liability and property coverage for common buildings and utilities, plus coverage for any park-owned homes.'),
        ],
        'sources': [S_HUD_INSTALL, S_NAIC],
        'related': ['/guides/manufactured-home-insurance/', '/guides/older-mobile-home-insurance/', '/guides/mobile-home-renters-insurance/'],
    },
]

# Cost page lives under /costs/ but is rendered as a guide.
GUIDES.insert(3, {
    'path': '/costs/how-much-is-mobile-home-insurance/',
    'nav': 'How much mobile home insurance costs',
    'card': 'What drives the price, and how to estimate your own premium before you shop.',
    'kw': 'how much is insurance for a mobile home',
    'title': 'How Much Is Mobile Home Insurance? Cost Factors Explained',
    'desc': 'What decides the price of mobile and manufactured home insurance: location, wind exposure, the home’s age and value, deductibles and coverage choices.',
    'h1': 'How Much Does Mobile Home Insurance Cost?',
    'deck': 'Premiums for the same home can differ by thousands of dollars from one state, or even one county, to the next. Here is what drives the price and how to estimate yours.',
    'crumbs': [('Costs', None)],
    'image': 'EF2 damage to a manufactured home in Sarasota Colony, Florida, along Fishermans Lane, in October 2024.jpg', 'caption': 'Tornado damage to a manufactured home in Sarasota County, Florida, October 2024',
    'sections': [
        ('honest', 'Why we don&rsquo;t quote one national average',
         '<p>No government agency publishes an average premium for mobile home insurance nationally, and the averages quoted online are usually built from a handful of sample quotes. '
         'Location dominates the price so heavily that a single national number is close to meaningless: a newer home inland in the Midwest and an older home in a coastal Florida county are priced as entirely different risks.</p>'
         '<p>Instead, use the factors below to understand your own quotes, and get at least three of them.</p>'),
        ('factors', 'What decides your premium',
         table(['Factor', 'Why it matters'], [
             ['State and county', 'Hurricane, tornado, hail and wildfire exposure; state rules and residual-market rates'],
             ['Distance to the coast', 'Coastal counties may need a separate windstorm policy with its own deductible'],
             ['Age of the home', 'Pre-1976 and older homes have fewer insurers and higher rates'],
             ['Wind zone on the data plate', 'Homes built to higher HUD wind zones are better suited to high-wind areas'],
             ['Tie-downs and installation', 'Anchoring is often an eligibility requirement and affects wind losses'],
             ['Dwelling value and valuation', 'Replacement cost costs more than actual cash value'],
             ['Deductibles', 'Higher deductibles lower the premium; percentage wind deductibles shift risk to you'],
             ['Claims history and credit-based insurance score', 'Used by many insurers where state law allows'],
             ['Park, leased lot or owned land', 'Fire protection and distance to a hydrant or station matter'],
         ])),
        ('estimate', 'How to estimate your own cost',
         ol(['Decide the dwelling amount: what it would cost to replace the home on a replacement cost policy, or what it is worth on an actual cash value policy. '
             f'For reference, a new manufactured home sold for an average of {MHS_PRICE} in {MHS_PRICE_MONTH}, according to the Census Bureau, before land and site costs.',
             'Choose your deductibles, including any separate wind or hurricane deductible.',
             'Add the coverages you need: personal property, liability and any add-ons.',
             'Get quotes from a specialty manufactured home insurer, a national carrier and an independent agent using the same numbers.',
             'In coastal states, price the windstorm policy and flood policy separately and add them to the total.'])),
        ('extra', 'Costs people forget',
         ul(['<b>Separate windstorm coverage</b> in coastal areas served by a state wind pool, such as the <a href="/states/texas/">Texas Windstorm Insurance Association</a>.',
             '<b>Flood insurance</b>, which is never part of the base policy.',
             '<b>Earthquake coverage</b> in western states.',
             '<b>Lender-placed insurance</b>, which a lender can buy and bill to you if your coverage lapses, usually at a much higher price.'])
         + '<p>See <a href="/guides/cheap-mobile-home-insurance/">11 ways to lower your premium</a> once you have quotes in hand.</p>'),
    ],
    'faq': [
        ('How much is mobile home insurance per month?', 'It depends mainly on the state, distance to the coast, the home&rsquo;s age and value and the deductibles. Coastal hurricane states are far more expensive than inland areas. Quotes on identical coverage are the only reliable way to know your price.'),
        ('Why is mobile home insurance so expensive?', 'Manufactured homes are more vulnerable to wind than many site-built homes, losses are often total, and fewer insurers compete for older homes. Location and age drive most of the cost.'),
        ('Is mobile home insurance cheaper than homeowners insurance?', 'The premium is often lower in dollars because the home is worth less, but it can be higher per $1,000 of coverage, especially in high-wind areas.'),
    ],
    'sources': [S_MHS, S_HUD_CODE, S_HUD_INSTALL, S_TWIA, S_FEMA_MH],
    'related': ['/guides/cheap-mobile-home-insurance/', '/guides/mobile-home-insurance-quotes/', '/guides/manufactured-home-insurance/'],
})
