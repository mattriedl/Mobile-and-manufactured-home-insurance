"""Shared facts and source links. Every figure used on the site is defined here once, with its source."""

# U.S. Census Bureau, American Community Survey 2024 1-year estimates, table B25024 (units in structure: "mobile home").
ACS_URL = 'https://data.census.gov/table/ACSDT1Y2024.B25024'
US_MOBILE_HOMES = 7_939_191
US_MOBILE_SHARE = 5.4

# U.S. Census Bureau, Manufactured Housing Survey, average sales price of a new manufactured home (all sizes), June 2026.
MHS_PRICE = '$129,400'
MHS_PRICE_MONTH = 'June 2026'
MHS_URL = 'https://fred.stlouisfed.org/series/SPTNSAUS'

S_HUD = ('HUD Office of Manufactured Housing Programs: fact sheet', 'https://hud.gov/program_offices/housing/mhs/csp/mfsheet')
S_HUD_CODE = ('Manufactured Home Construction and Safety Standards, 24 CFR Part 3280', 'https://www.ecfr.gov/current/title-24/subtitle-B/chapter-XX/part-3280')
S_HUD_INSTALL = ('Model Manufactured Home Installation Standards, 24 CFR Part 3285', 'https://www.ecfr.gov/current/title-24/subtitle-B/chapter-XX/part-3285')
S_FEMA_MH = ('FEMA: Manufactured homes and NFIP coverage fact sheet (August 2025)', 'https://agents.floodsmart.gov/sites/default/files/media/document/2025-09/fema-manufactured-homes-nfip-coverage-factsheet-08-2025.pdf')
S_FLOODSMART = ('FloodSmart.gov, the official site of the National Flood Insurance Program', 'https://www.floodsmart.gov/')
S_ACS = ('U.S. Census Bureau, American Community Survey 2024 1-year estimates, table B25024', ACS_URL)
S_MHS = ('U.S. Census Bureau Manufactured Housing Survey, average sales price of new manufactured homes (via FRED)', MHS_URL)
S_NAIC = ('National Association of Insurance Commissioners: consumer resources', 'https://content.naic.org/consumer')
S_AMBEST = ('AM Best: insurer financial strength ratings', 'https://web.ambest.com/')
S_CITIZENS_MH = ('Citizens Property Insurance Corporation: mobile home policy coverage types', 'https://www.citizensfla.com/documents/20702/31376/Mobile+Home+Policies+Coverage+Types/e61c3b40-50aa-4789-8508-51ad26ac3450')
S_TDI_MH = ('Texas Department of Insurance: how to get insurance for a manufactured home', 'https://www.tdi.texas.gov/tips/how-to-get-insurance-for-a-manufactured-home.html')
S_TWIA = ('Texas Windstorm Insurance Association: frequently asked questions', 'https://www.twia.org/faqs/')


def n(x):
    return f'{x:,}'


def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def ol(items):
    return '<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'


def table(head, rows):
    h = ''.join(f'<th scope="col">{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tablewrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def note(html, cls=''):
    return f'<div class="note {cls}">{html}</div>'
