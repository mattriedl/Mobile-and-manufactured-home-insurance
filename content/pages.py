"""Home page, directories and trust pages."""
from .common import MHS_PRICE, MHS_PRICE_MONTH, S_ACS, S_FEMA_MH, S_HUD, S_MHS, US_MOBILE_HOMES, US_MOBILE_SHARE, n, ul

SITE = 'Mobile Home Insurance Guide'
BLOG = []   # set by build.py before simple_pages() runs
EMAIL = 'contact@mobilehomeinsuranceguide.com'


def _cards(items):
    return '<div class="cards">' + ''.join(
        f'<a class="card" href="{p}"><h3>{t}</h3><p>{d}</p><span class="go">Read more &rarr;</span></a>' for p, t, d in items) + '</div>'


def _state_grid(states):
    have = {s['name']: s['slug'] for s in states.STATES}
    out = ''
    for nm in states.ALL_STATES:
        out += f'<a href="/states/{have[nm]}/">{nm}</a>' if nm in have else f'<span title="Guide coming soon">{nm}</span>'
    return f'<div class="states">{out}</div>'


def simple_pages(states, guides, figure):
    import json
    gcards = [(g['path'], g['nav'], g['card']) for g in guides.GUIDES]
    pages = []

    # ------------------------------------------------------------ home (raw layout)
    faq = [('What is mobile home insurance?', 'Insurance for a mobile or manufactured home that covers the structure, your belongings, extra living costs after a covered loss and your personal liability. It works like homeowners insurance but is written on a mobile home form, often by a specialty insurer.'),
           ('Is manufactured home insurance the same as mobile home insurance?', 'Yes, in practice. Homes built before June 15, 1976 are mobile homes and homes built after that date to the federal HUD Code are manufactured homes, but insurers use the terms interchangeably.'),
           ('Does mobile home insurance cover hurricanes and floods?', 'Wind damage from hurricanes is usually covered, sometimes with a separate deductible or through a state wind pool on the coast. Flood is never covered and needs a separate policy.'),
           ('How do I get mobile home insurance if I have been turned down?', 'Try a specialty manufactured home insurer and an independent agent, then your state&rsquo;s residual market plan. Our state pages list the plan for each state.')]
    faq_html = '<section class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</section>'
    faq_ld = ('<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q.replace('&rsquo;', '’'), 'acceptedAnswer': {'@type': 'Answer', 'text': a.replace('&rsquo;', '’')}} for q, a in faq]}) + '</script>')
    site_ld = ('<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'WebSite', 'name': SITE,
                                                                    'url': 'https://mobilehomeinsuranceguide.com/'}) + '</script>')
    hero_fig = figure('Manufactured house 1.jpg', 'A manufactured home', eager=True)
    home_html = (
        '<main id="main"><section class="hero"><div class="wrap grid"><div>'
        '<p class="eyebrow">Independent &middot; Plain English &middot; State by state</p>'
        '<h1>Mobile Home Insurance, Explained for Every State</h1>'
        '<p class="lead">How to insure a mobile or manufactured home: what a policy covers, what drives the price, where to turn if you&rsquo;re declined, and the rules that differ from state to state.</p>'
        '<div class="btns"><a class="btn" href="/states/">Find your state</a><a class="btn ghost" href="/guides/manufactured-home-insurance/">How coverage works</a></div>'
        f'</div>{hero_fig}</div></section>'
        '<section class="band"><div class="wrap"><h2>Start with the basics</h2>'
        f'<p class="sub">About {n(US_MOBILE_HOMES)} American homes are mobile homes, roughly {US_MOBILE_SHARE}% of all housing, yet many standard insurers won&rsquo;t write them. These guides cover the questions owners ask most.</p>'
        + _cards(gcards[:6]) + '</div></section>'
        '<section class="band alt"><div class="wrap"><h2>Mobile home insurance by state</h2>'
        '<p class="sub">Hurricanes on the Gulf Coast, hail on the plains, wildfire in the West: risks, rules and last-resort insurance plans are different in every state.</p>'
        + _state_grid(states) + '<p><a href="/states/">See the full state directory &rarr;</a></p></div></section>'
        '<section class="band"><div class="wrap split"><div><h2>Before you buy a policy</h2>'
        '<p class="sub">Five questions that change what you&rsquo;ll actually be paid after a claim.</p>'
        '<ul class="checks">'
        '<li>Is the home covered at <a href="/guides/manufactured-home-insurance/#valuation">actual cash value or replacement cost</a>?</li>'
        '<li>What is the separate wind, hail or hurricane deductible in dollars?</li>'
        '<li>Are the tie-downs documented to the manufacturer&rsquo;s or federal standards?</li>'
        '<li>Is <a href="/guides/mobile-home-flood-insurance/">flood insurance</a> needed, and is the home anchored so it qualifies?</li>'
        '<li>Does liability meet your park&rsquo;s or lender&rsquo;s requirement?</li></ul></div>'
        '<div><h2>Common questions</h2>' + faq_html + '</div></div></section>'
        '<section class="band alt"><div class="wrap"><h2>More guides</h2>' + _cards(gcards[6:]) + '</div></section>'
        + (('<section class="band"><div class="wrap"><h2>Latest from the blog</h2>'
            + _cards([(b['path'], b['display_title'], b['excerpt']) for b in BLOG[:3]])
            + '<p><a href="/blog/">All articles &rarr;</a></p></div></section>') if BLOG else '') + '</main>')
    pages.append({'path': '/', 'raw': True, 'title': 'Mobile Home Insurance Guide: Coverage, Costs and Every State',
                  'desc': 'Plain-English guides to mobile and manufactured home insurance: what it covers, what it costs, where to turn if declined, and the rules in your state.',
                  'html': home_html, 'extra': site_ld + faq_ld})

    # ------------------------------------------------------------ directories
    rows = ''.join(f'<tr><td><a href="/states/{s["slug"]}/">{s["name"]}</a></td><td>{n(s["mh"])}</td><td>{s["share"]}%</td></tr>'
                   for s in sorted(states.STATES, key=lambda s: -s['mh']))
    pages.append({'path': '/states/', 'crumbs': [('States', None)],
                  'title': 'Mobile Home Insurance by State: Rules, Risks and State Plans',
                  'desc': 'Find mobile home insurance information for your state: local weather risks, the state insurance department, last-resort plans and flood coverage rules.',
                  'h1': 'Mobile Home Insurance by State',
                  'deck': 'Choose your state for its main risks, the regulator, the residual-market plan for homes that private insurers decline, and flood insurance basics.',
                  'html': _state_grid(states)
                  + '<h2 style="font-family:var(--serif);color:var(--navy2);margin:30px 0 8px">States with the most mobile homes</h2>'
                  + '<div class="tablewrap"><table><thead><tr><th>State</th><th>Mobile homes</th><th>Share of housing</th></tr></thead><tbody>' + rows + '</tbody></table></div>'
                  + f'<p style="font-size:.9rem;color:var(--mu)">Source: <a href="{S_ACS[1]}" target="_blank" rel="noopener">{S_ACS[0]}</a>. States without a link yet are coming soon.</p>'})
    pages.append({'path': '/guides/', 'crumbs': [('Guides', None)],
                  'title': 'Mobile Home Insurance Guides: Coverage, Costs and Claims',
                  'desc': 'Every mobile home insurance guide on the site: what policies cover, costs, older homes, flood, parks, rentals, renters insurance and getting good quotes.',
                  'h1': 'Mobile Home Insurance Guides',
                  'deck': 'Practical, sourced guides for owners and renters of mobile and manufactured homes.',
                  'html': _cards(gcards)})

    # ------------------------------------------------------------ trust pages
    pages.append({'path': '/about/', 'crumbs': [('About', None)],
                  'title': f'About {SITE}', 'desc': f'Who runs {SITE}, why we built it, how the site is funded, and how we keep our guides to mobile and manufactured home insurance accurate.',
                  'h1': f'About {SITE}',
                  'deck': 'An independent, reader-first resource for the millions of Americans who own or rent mobile and manufactured homes.',
                  'html': '<p>Manufactured homes are one of the most affordable kinds of housing in the country, but insuring one is confusing. Many standard insurers won&rsquo;t write them, policies are often valued differently, and the rules change from state to state. '
                          'We built this site to explain all of that in plain English, with links to the government and insurer sources behind every fact.</p>'
                          '<h2>Who we are</h2><p>The site is written and maintained by a small independent editorial team. We are not an insurance company, agency or broker, and we are not licensed to sell insurance. We don&rsquo;t take commissions from insurers or let them review our content.</p>'
                          '<h2>How the site is funded</h2><p>The site may display advertising. Advertisers have no say in what we write, and ads are clearly separated from our content.</p>'
                          '<h2>Accuracy</h2><p>Every guide follows our <a href="/editorial-policy/">editorial policy</a>. If you spot an error, please <a href="/contact/">tell us</a>; we correct mistakes promptly.</p>'})
    pages.append({'path': '/editorial-policy/', 'crumbs': [('Editorial policy', None)],
                  'title': f'Editorial Policy | {SITE}', 'desc': 'How we research, source, fact-check and update our mobile home insurance guides, how we handle corrections, and why we never accept payment for coverage.',
                  'h1': 'Editorial Policy',
                  'deck': 'How we research and maintain the guides on this site.',
                  'html': '<h2>Sources</h2>' + ul([
                      'Statistics come from government sources such as the U.S. Census Bureau, HUD and FEMA, and we link to each source on the page where it is used.',
                      'Rules about state residual-market plans come from the plans themselves or from state insurance departments.',
                      'We don&rsquo;t publish average premiums unless a credible source publishes them, because averages built from a few sample quotes mislead readers.'])
                  + '<h2>Independence</h2><p>We don&rsquo;t accept payment from insurers to be mentioned, ranked or reviewed. Company names appear only so readers can recognize them on quotes.</p>'
                  + '<h2>Updates and corrections</h2><p>We review pages when laws, plans or data change and show the date of the last update on every guide. Corrections can be sent through our <a href="/contact/">contact page</a>.</p>'
                  + '<h2>Not advice</h2><p>Our guides are educational. They are not insurance, legal or financial advice. Read our full <a href="/disclaimer/">disclaimer</a>.</p>'})
    pages.append({'path': '/disclaimer/', 'crumbs': [('Disclaimer', None)],
                  'title': f'Disclaimer | {SITE}', 'desc': 'The information on this site is general and educational, not insurance, legal or financial advice. We are not an insurer or agency and do not sell policies.',
                  'h1': 'Disclaimer', 'deck': 'Please read this before relying on anything on the site.',
                  'html': '<p>The content on this website is for general information and education only. It is not insurance, legal, tax or financial advice, and it does not create any professional relationship.</p>'
                          '<p>We are not an insurance company, agent or broker, and we do not sell, quote or bind insurance. Coverage, eligibility, prices and rules vary by insurer, by policy and by state, and they change over time. '
                          'Always read your policy and confirm details with a licensed insurance professional or your state insurance department before making decisions.</p>'
                          '<p>Mentions of companies, plans or products are for reference and are not endorsements. Links to other websites are provided for convenience; we are not responsible for their content.</p>'})
    pages.append({'path': '/contact/', 'crumbs': [('Contact', None)],
                  'title': f'Contact {SITE}', 'desc': 'Contact the Mobile Home Insurance Guide editorial team with corrections, questions about our guides, or suggestions for the topics we should cover next.',
                  'h1': 'Contact Us', 'deck': 'Corrections, questions and topic suggestions are welcome.',
                  'html': f'<p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>'
                          '<p>We can&rsquo;t give advice about individual policies or claims, provide quotes, or contact insurers on your behalf. For help with a claim or an insurer, contact your <a href="/states/">state insurance department</a>.</p>'})
    pages.append({'path': '/privacy/', 'crumbs': [('Privacy policy', None)],
                  'title': f'Privacy Policy | {SITE}', 'desc': 'How Mobile Home Insurance Guide handles visitor data, including analytics, advertising cookies, third-party services and the choices available to you.',
                  'h1': 'Privacy Policy', 'deck': 'What we collect and how we use it.',
                  'html': '<h2>Information we collect</h2><p>We don&rsquo;t ask you to create an account or submit personal information to read the site. If you email us, we receive your email address and message and use them only to reply.</p>'
                          '<h2>Analytics</h2><p>We may use Google Analytics to understand how visitors use the site. It collects information such as pages viewed, approximate location and device type using cookies.</p>'
                          '<h2>Advertising</h2><p>We may show ads from Google AdSense. Google and its partners use cookies to serve ads based on prior visits to this and other websites. '
                          'You can opt out of personalized advertising at <a href="https://adssettings.google.com/" target="_blank" rel="noopener">Google Ads Settings</a> or <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener">aboutads.info</a>.</p>'
                          '<h2>Third-party content</h2><p>Images are loaded from Wikimedia Commons and fonts from Google Fonts, which may receive your IP address when your browser requests them.</p>'
                          f'<h2>Contact</h2><p>Questions about privacy: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'})
    return pages
