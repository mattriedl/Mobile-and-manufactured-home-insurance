"""State pages. Counts and shares are U.S. Census Bureau ACS 2024 1-year estimates (table B25024, 'mobile home').
Rank = rank among the 50 states by mobile homes' share of all housing units (1 = highest share)."""
from .common import (S_ACS, S_FEMA_MH, S_FLOODSMART, S_HUD_CODE, S_HUD_INSTALL, S_CITIZENS_MH, S_TDI_MH, S_TWIA,
                     US_MOBILE_SHARE, n, note, ol, table, ul)

EXT = ' target="_blank" rel="noopener"'


def a(name, url):
    return f'<a href="{url}"{EXT}>{name}</a>'


STATES = [
    {
        'name': 'Florida', 'slug': 'florida', 'mh': 824425, 'share': 7.8, 'rank': 15,
        'kw': 'mobile home insurance florida',
        'regulator': ('Florida Office of Insurance Regulation', 'https://floir.com/'),
        'help': ('Florida Department of Financial Services, Division of Consumer Services', 'https://www.myfloridacfo.com/division/consumers'),
        'residual': [('Citizens Property Insurance Corporation', 'https://www.citizensfla.com/',
                      'The state-created insurer of last resort. It writes mobile home owner policies, mobile home dwelling (rental) policies and wind-only policies.')],
        'risks': ['Hurricanes and tropical storms', 'Tornadoes', 'Flooding and storm surge', 'Sinkholes'],
        'image': 'EF2 damage to a manufactured home in Sarasota Colony, Florida, along Fishermans Lane, in October 2024.jpg',
        'caption': 'Tornado damage to a manufactured home in Sarasota County, October 2024',
        'intro': 'Florida has more mobile homes than any other state, and it is also one of the hardest places in the country to insure one. Hurricane exposure, a shrinking list of private insurers and high flood risk make shopping carefully more important here than anywhere else.',
        'different': [
            'Most Florida mobile home policies carry a separate <b>hurricane deductible</b> expressed as a percentage of the dwelling limit, rather than a flat dollar amount. At Citizens, the hurricane deductible applies once per calendar year, and other losses use an all-other-perils deductible.',
            'Many Florida policies value the home at <b>actual cash value</b>. Citizens&rsquo; mobile home policies insure the dwelling at ACV and let owners raise Coverage A to between 100% and 150% of the estimated ACV, which matters if the home is a total loss.',
            'Sinkhole loss is included automatically on Citizens mobile home owner policies at no extra premium, though an inspection may be required. Private policies differ, so ask.',
            'Rights and obligations between park residents and park owners are set by the Florida Mobile Home Act (Chapter 723 of the Florida Statutes), including rules on lot rent and park changes. Your lease may also set insurance requirements.',
        ],
        'coverage': ['A hurricane deductible you can actually afford: 2% of an $80,000 dwelling limit is $1,600; 10% is $8,000.',
                     'Flood insurance through the NFIP or a private flood insurer. Citizens requires most policyholders with wind coverage to carry flood coverage.',
                     'Coverage A set at or above the home&rsquo;s actual cash value, plus replacement cost on contents if available.',
                     'Loss of use, since repairs after a major hurricane can take months.'],
        'faq': [('Can I get mobile home insurance in Florida if I was dropped?', 'Yes. Ask an independent agent to shop private insurers first. If you can&rsquo;t find coverage, Citizens Property Insurance writes mobile home policies as the state&rsquo;s insurer of last resort, subject to its eligibility rules.'),
                ('Does Florida mobile home insurance cover hurricanes?', 'Most policies cover wind damage from hurricanes, subject to a separate hurricane deductible. Some are written without wind, in which case you need a wind-only policy. Flood and storm surge always need a separate flood policy.')],
        'extra_sources': [S_CITIZENS_MH],
    },
    {
        'name': 'Texas', 'slug': 'texas', 'mh': 776232, 'share': 6.2, 'rank': 23,
        'kw': 'mobile home insurance texas',
        'regulator': ('Texas Department of Insurance', 'https://www.tdi.texas.gov/'),
        'help': ('TDI consumer help line, 800-252-3439', 'https://www.tdi.texas.gov/consumer/index.html'),
        'residual': [('Texas Windstorm Insurance Association (TWIA)', 'https://www.twia.org/',
                      'Covers wind and hail only, in the 14 first-tier coastal counties and parts of Harris County east of Highway 146. You must first be turned down by at least one private insurer, and the property generally needs a TDI windstorm certificate (WPI-8).'),
                     ('Texas FAIR Plan Association', 'https://www.texasfairplan.org/',
                      'An option if two insurance companies have turned you down, according to TDI. Call 800-979-6440 or ask your agent.')],
        'risks': ['Hail and severe thunderstorms', 'Hurricanes on the Gulf Coast', 'Tornadoes', 'Flash flooding'],
        'image': 'Fifty-Six Arkansas manufactured home tornado damage.jpg', 'caption': 'Tornado damage to a manufactured home (Arkansas, for illustration)',
        'intro': 'Texas has the second-largest number of mobile homes in the country. Inland, hail and tornadoes drive prices; on the coast, many homes need a separate windstorm policy from the state wind pool on top of their regular policy.',
        'different': [
            'Along the coast, private policies often exclude wind. Homes in the 14 first-tier coastal counties (Aransas, Brazoria, Calhoun, Cameron, Chambers, Galveston, Jefferson, Kenedy, Kleberg, Matagorda, Nueces, Refugio, San Patricio and Willacy) and parts of Harris County can buy wind and hail coverage from <b>TWIA</b> after being declined by a private insurer.',
            'TWIA generally requires proof that the property was built or modified to the applicable windstorm code, through a certificate issued by TDI. Keep installation and anchoring paperwork for coastal homes.',
            'TDI advises asking every insurer whether a policy pays <b>replacement cost or actual cash value</b>, what discounts are available, and whether you need separate flood or windstorm coverage.',
        ],
        'coverage': ['A separate windstorm policy if you live in a TWIA county and your main policy excludes wind.',
                     'A hail or wind deductible you can afford, since many Texas policies use a percentage deductible for wind and hail.',
                     'Flood insurance, which TDI notes is separate from your home policy.',
                     'Roof condition and age documentation, because hail claims hinge on it.'],
        'faq': [('Do I need windstorm insurance for a mobile home in Texas?', 'If your home is in one of the 14 coastal counties or the eligible part of Harris County and your main policy excludes wind, you will likely need a separate windstorm policy, often from TWIA.'),
                ('What is the Texas FAIR Plan?', 'A state-created association that offers basic coverage to homeowners who can&rsquo;t find it elsewhere. TDI says you can get FAIR Plan coverage if two insurance companies have turned you down.')],
        'extra_sources': [S_TDI_MH, S_TWIA],
    },
    {
        'name': 'California', 'slug': 'california', 'mh': 507774, 'share': 3.4, 'rank': 33,
        'kw': 'mobile home insurance in california',
        'regulator': ('California Department of Insurance', 'https://www.insurance.ca.gov/'),
        'help': ('CDI consumer hotline, 800-927-4357', 'https://www.insurance.ca.gov/01-consumers/'),
        'residual': [('California FAIR Plan', 'https://www.cfpnet.com/',
                      'The state&rsquo;s insurer of last resort for property owners who can&rsquo;t get coverage from private insurers, most often because of wildfire risk. Ask whether it will write your home and pair it with a difference-in-conditions policy for the perils it doesn&rsquo;t cover.')],
        'risks': ['Wildfire', 'Earthquake', 'Winter storms and falling trees', 'Flooding and debris flows after fires'],
        'image': 'Mobile home park, Orange County.jpg', 'caption': 'A mobile home park in Orange County, California',
        'intro': 'California has more than half a million mobile homes, most of them in parks. Wildfire risk has pushed many insurers to stop writing new policies in high-risk areas, and earthquake damage is never included in a standard policy.',
        'different': [
            'Wildfire is the main issue. Homes in high-risk areas may be declined by private insurers and end up on the <b>California FAIR Plan</b>, which provides basic coverage and is often paired with a separate &ldquo;difference in conditions&rdquo; policy for theft, water damage and liability.',
            'Earthquake coverage requires a separate policy. The '
            + a('California Earthquake Authority', 'https://www.earthquakeauthority.com/') + ' offers earthquake policies for mobilehomes, sold through participating insurers.',
            'Life in a mobilehome park is governed by California&rsquo;s Mobilehome Residency Law (Civil Code section 798 and following), which covers leases, rules and park obligations. Check your park rules for insurance requirements.',
        ],
        'coverage': ['Emergency removal coverage, in case a fire evacuation order requires moving the home.',
                     'Earthquake coverage, especially for homes on piers that can shift off their supports.',
                     'Liability coverage that meets your park&rsquo;s rules.',
                     'Debris removal, which can be expensive after a wildfire.'],
        'faq': [('Is mobile home insurance hard to get in California?', 'In wildfire-prone areas it can be. If private insurers decline your home, ask an agent about the California FAIR Plan plus a difference-in-conditions policy.'),
                ('Does mobile home insurance cover earthquakes in California?', 'No. Earthquake requires a separate policy, available for mobilehomes through the California Earthquake Authority&rsquo;s participating insurers and from some private insurers.')],
        'extra_sources': [],
    },
    {
        'name': 'Louisiana', 'slug': 'louisiana', 'mh': 260511, 'share': 12.2, 'rank': 5,
        'kw': 'mobile home insurance louisiana',
        'regulator': ('Louisiana Department of Insurance', 'https://www.ldi.la.gov/'),
        'help': ('LDI consumer services', 'https://www.ldi.la.gov/'),
        'residual': [('Louisiana Citizens Property Insurance Corporation', 'https://www.lacitizens.com/',
                      'The state&rsquo;s insurer of last resort for homeowners who can&rsquo;t find coverage in the private market.')],
        'risks': ['Hurricanes and storm surge', 'Flooding', 'Tornadoes', 'Severe thunderstorms'],
        'image': 'FEMA - 296 - Hazard Mitigation - raised mobile home.jpg', 'caption': 'A raised mobile home',
        'intro': 'About one in eight homes in Louisiana is a mobile home, one of the highest shares in the country. Hurricanes and flooding shape both the price and the availability of coverage.',
        'different': [
            'Hurricane or named-storm deductibles are common and are often a percentage of the dwelling limit. Compare them before comparing premiums.',
            'Flood insurance is essential across much of the state. Remember that NFIP eligibility for a manufactured home depends on proper anchoring to a permanent foundation.',
            'Raising a home above the expected flood level can reduce flood risk and may lower NFIP premiums, which depend in part on how high the first floor sits.',
        ],
        'coverage': ['A named-storm deductible you can afford.', 'NFIP or private flood coverage for the home and contents.',
                     'Loss of use for the long repair times after a major storm.', 'Debris removal coverage.'],
        'faq': [('Where can I get mobile home insurance in Louisiana if I was declined?', 'Ask an independent agent to shop specialty and surplus lines insurers. Louisiana Citizens Property Insurance Corporation is the insurer of last resort if no private company will write the home.')],
        'extra_sources': [],
    },
    {
        'name': 'Arizona', 'slug': 'arizona', 'mh': 296171, 'share': 9.0, 'rank': 12,
        'kw': 'mobile home insurance in arizona',
        'regulator': ('Arizona Department of Insurance and Financial Institutions', 'https://difi.az.gov/'),
        'help': ('DIFI consumer assistance', 'https://difi.az.gov/'),
        'residual': [],
        'risks': ['Monsoon windstorms and dust storms', 'Wildfire', 'Extreme heat', 'Flash flooding'],
        'image': 'Manufactured house 1.jpg', 'caption': 'A manufactured home',
        'intro': 'Nearly one in ten Arizona homes is a mobile home, including many in age-restricted and seasonal communities. Monsoon winds, wildfire and flash floods are the main insured risks.',
        'different': [
            'Summer monsoon storms bring sudden high winds that damage roofs, carports and awnings, which are among the most common manufactured home claims in the state.',
            'Flash floods can hit homes far from any river. Even in a desert community, a flood policy is worth pricing, especially near washes.',
            'Seasonal residents should check how their policy treats a home left vacant for months, and whether water must be shut off while away.',
            'If private insurers decline your home, a licensed agent can look at surplus lines insurers.',
        ],
        'coverage': ['Coverage for carports, awnings and other attached structures, which monsoon winds often damage.',
                     'Vacancy or unoccupancy permission if you leave for the summer.', 'Flood insurance near washes and low-lying areas.',
                     'Replacement cost on contents.'],
        'faq': [('Does my Arizona mobile home policy cover monsoon damage?', 'Wind damage from monsoon storms is normally covered, subject to your deductible. Flooding from those storms is not, unless you have a separate flood policy.'),
                ('I spend summers out of state. Is my mobile home still covered?', 'Many policies limit coverage after a home is vacant or unoccupied for a set period. Tell your insurer your schedule and ask about any vacancy conditions.')],
        'extra_sources': [],
    },
    {
        'name': 'South Carolina', 'slug': 'south-carolina', 'mh': 325090, 'share': 12.8, 'rank': 4,
        'kw': 'mobile home insurance south carolina',
        'regulator': ('South Carolina Department of Insurance', 'https://doi.sc.gov/'),
        'help': ('SCDOI consumer services', 'https://doi.sc.gov/'),
        'residual': [('South Carolina Wind and Hail Underwriting Association', 'https://www.scwind.com/',
                      'Provides wind and hail coverage in the coastal area for property owners who can&rsquo;t get it in the private market.')],
        'risks': ['Hurricanes and tropical storms', 'Tornadoes', 'Flooding', 'Falling trees'],
        'image': 'Manufactured house 3.jpg', 'caption': 'A manufactured home',
        'intro': 'South Carolina has one of the highest shares of mobile homes in the country, at about one in eight homes. Coastal homes face hurricane wind, while inland homes deal with tornadoes, trees and flooding.',
        'different': [
            'In the coastal area, private policies may exclude wind and hail, leaving the state wind pool as the source of that coverage.',
            'Hurricane deductibles are often a percentage of the dwelling limit. Check the dollar amount it works out to.',
            'Inland flooding from tropical storms can be severe, so don&rsquo;t limit flood insurance to coastal homes.',
        ],
        'coverage': ['A wind-only policy if your main policy excludes wind.', 'Flood insurance, inland and on the coast.',
                     'Other structures coverage for sheds and carports.', 'Tree removal and debris coverage.'],
        'faq': [('What if I can&rsquo;t get wind coverage for my mobile home in South Carolina?', 'In the coastal area, the South Carolina Wind and Hail Underwriting Association offers wind and hail coverage to owners who can&rsquo;t find it from private insurers.')],
        'extra_sources': [],
    },
    {
        'name': 'Alabama', 'slug': 'alabama', 'mh': 275265, 'share': 11.6, 'rank': 6,
        'kw': 'mobile home insurance alabama',
        'regulator': ('Alabama Department of Insurance', 'https://www.aldoi.gov/'),
        'help': ('ALDOI consumer services', 'https://www.aldoi.gov/'),
        'residual': [('Alabama Insurance Underwriting Association (AIUA)', 'https://www.aiua.org/',
                      'Provides basic property coverage in Baldwin and Mobile counties on the coast for property owners who can&rsquo;t get it from private insurers. Ask an agent about its eligibility rules for manufactured homes, including any age limits.')],
        'risks': ['Tornadoes', 'Hurricanes on the coast', 'Severe thunderstorms', 'Flooding'],
        'image': 'Fifty-Six Arkansas manufactured home tornado damage.jpg', 'caption': 'Tornado damage to a manufactured home (Arkansas, for illustration)',
        'intro': 'More than one in nine Alabama homes is a mobile home. Tornadoes are the biggest threat statewide, and the two coastal counties also face hurricanes.',
        'different': [
            'Alabama sits in a region with frequent, often nighttime, tornadoes. Proper anchoring and a documented installation make the biggest difference both to safety and to insurability.',
            'In Baldwin and Mobile counties, private insurers may exclude wind or decline older homes, leaving the AIUA as the fallback.',
            'Wind and hail deductibles may be separate from the all-perils deductible.',
        ],
        'coverage': ['Wind coverage with an affordable deductible.', 'Loss of use and debris removal for a total loss.',
                     'Flood insurance in low-lying areas.', 'Liability that meets park requirements.'],
        'faq': [('What is the AIUA in Alabama?', 'The Alabama Insurance Underwriting Association is a state-created plan that provides basic property insurance in Baldwin and Mobile counties for owners who can&rsquo;t find coverage in the private market.')],
        'extra_sources': [],
    },
    {
        'name': 'North Carolina', 'slug': 'north-carolina', 'mh': 525544, 'share': 10.4, 'rank': 9,
        'kw': 'mobile home insurance north carolina',
        'regulator': ('North Carolina Department of Insurance', 'https://www.ncdoi.gov/'),
        'help': ('NCDOI consumer services', 'https://www.ncdoi.gov/consumers'),
        'residual': [('North Carolina Insurance Underwriting Association (Coastal Property Insurance Pool)', 'https://www.ncjua-nciua.org/',
                      'Covers the beach and coastal areas for owners who can&rsquo;t get coverage elsewhere.'),
                     ('North Carolina Joint Underwriting Association (FAIR Plan)', 'https://www.ncjua-nciua.org/',
                      'Basic property coverage elsewhere in the state for owners declined by private insurers.')],
        'risks': ['Hurricanes', 'Inland flooding', 'Tornadoes', 'Winter storms in the mountains'],
        'image': 'Manufactured house 2.jpg', 'caption': 'A manufactured home',
        'intro': 'North Carolina has more than half a million mobile homes, the third-largest number of any state. Hurricanes threaten the coast, but the flooding from Hurricane Helene in 2024 showed that mountain communities face serious flood risk too.',
        'different': [
            'The state has two residual plans: one for beach and coastal areas and a FAIR Plan for the rest of the state.',
            'Flood risk is not limited to the coast. Hurricane Helene caused catastrophic flooding in western North Carolina in 2024, where few homes had flood insurance.',
            'Mountain homes should check the roof load zone on the data plate, which shows the snow load the home was built for.',
        ],
        'coverage': ['Flood insurance, including in the mountains and Piedmont.', 'A hurricane or wind deductible you can afford.',
                     'Loss of use for long repairs.', 'Trip coverage if you may move the home.'],
        'faq': [('Do I need flood insurance for a mobile home in western North Carolina?', 'It isn&rsquo;t required unless your lender requires it, but Hurricane Helene showed how severe inland flooding can be. Mobile home policies exclude flood, so a separate NFIP or private flood policy is the only way to be covered.')],
        'extra_sources': [],
    },
    {
        'name': 'Georgia', 'slug': 'georgia', 'mh': 345541, 'share': 7.4, 'rank': 17,
        'kw': 'mobile home insurance georgia',
        'regulator': ('Georgia Office of Commissioner of Insurance and Safety Fire', 'https://oci.georgia.gov/'),
        'help': ('OCI consumer services', 'https://oci.georgia.gov/'),
        'residual': [('Georgia Underwriting Association (FAIR Plan)', 'https://www.georgiaunderwriting.com/',
                      'Basic property coverage for owners who can&rsquo;t obtain it in the private market.')],
        'risks': ['Tornadoes', 'Falling trees', 'Hurricanes on the coast', 'Flooding'],
        'image': 'Manufactured house 1.jpg', 'caption': 'A manufactured home',
        'intro': 'Georgia has about 345,000 mobile homes. Tornadoes and falling trees cause many claims inland, while coastal counties face hurricane wind and surge.',
        'different': ['Heavily wooded lots mean tree damage is a frequent claim. Check how your policy handles tree removal when a tree falls without hitting the home.',
                      'Coastal homes may face separate hurricane deductibles.',
                      'If you are declined by private insurers, the Georgia Underwriting Association is the state&rsquo;s FAIR Plan.'],
        'coverage': ['Tree and debris removal limits.', 'Wind coverage with an affordable deductible.', 'Flood insurance in low areas.', 'Liability for park requirements.'],
        'faq': [('Does mobile home insurance in Georgia cover fallen trees?', 'Damage to the home from a fallen tree is normally covered. Removing a tree that falls without damaging a covered structure is often limited or excluded, so check the policy.')],
        'extra_sources': [],
    },
    {
        'name': 'Mississippi', 'slug': 'mississippi', 'mh': 189635, 'share': 14.0, 'rank': 2,
        'kw': 'mobile home insurance mississippi',
        'regulator': ('Mississippi Insurance Department', 'https://www.mid.ms.gov/'),
        'help': ('MID consumer services', 'https://www.mid.ms.gov/'),
        'residual': [('Mississippi Windstorm Underwriting Association (MWUA)', 'https://www.msplans.com/',
                      'Provides wind and hail coverage in the six coastal counties (George, Hancock, Harrison, Jackson, Pearl River and Stone) when private insurers exclude it.')],
        'risks': ['Tornadoes', 'Hurricanes', 'Flooding', 'Severe thunderstorms'],
        'image': 'Country Meadow Estates Mobile Home Park - Laramie - Wyoming (53998851507).jpg', 'caption': 'A manufactured home community (for illustration)',
        'intro': 'Mississippi has one of the highest shares of mobile homes of any state, about one in seven homes. Tornadoes are the leading risk statewide, with hurricanes on the coast.',
        'different': ['In the six coastal counties, wind and hail may need to come from the MWUA if your main policy excludes them.',
                      'Anchoring and tie-downs matter for both tornado safety and insurability.',
                      'Older homes are common, so expect more actual cash value policies and fewer insurers.'],
        'coverage': ['Wind coverage, including from MWUA on the coast.', 'Flood insurance.', 'Debris removal.', 'Loss of use.'],
        'faq': [('Who provides windstorm coverage for mobile homes on the Mississippi coast?', 'If your regular policy excludes wind, the Mississippi Windstorm Underwriting Association offers wind and hail coverage in George, Hancock, Harrison, Jackson, Pearl River and Stone counties.')],
        'extra_sources': [],
    },
    {
        'name': 'Michigan', 'slug': 'michigan', 'mh': 234347, 'share': 5.0, 'rank': 28,
        'kw': 'mobile home insurance michigan',
        'regulator': ('Michigan Department of Insurance and Financial Services (DIFS)', 'https://www.michigan.gov/difs'),
        'help': ('DIFS consumer assistance', 'https://www.michigan.gov/difs'),
        'residual': [('Michigan Basic Property Insurance Association', 'https://www.mbpia.com/',
                      'Michigan&rsquo;s FAIR Plan, offering basic property coverage to owners who can&rsquo;t get it elsewhere.')],
        'risks': ['Heavy snow and ice', 'Frozen and burst pipes', 'Windstorms', 'Basement and surface flooding'],
        'image': 'Mountain View Estates - Manufactured Home Community - Laramie - Wyoming.jpg', 'caption': 'Manufactured homes in a northern climate (for illustration)',
        'intro': 'Michigan has about 234,000 mobile homes, many of them in large manufactured home communities. Winter is the defining risk: snow load, ice and frozen pipes.',
        'different': ['Check the roof load zone on the data plate. It shows the snow load the home was designed for, and homes moved from southern states may not be built for northern snow.',
                      'Frozen and burst pipes are a common claim. Heat tape and skirting help, and policies may limit coverage if a home is left unheated.',
                      'Water backup from sewers or drains is usually excluded unless you add an endorsement.'],
        'coverage': ['Water backup coverage.', 'Coverage while the home is unoccupied in winter, if you travel.', 'Roof and snow-load related damage.', 'Liability for park rules.'],
        'faq': [('Does mobile home insurance in Michigan cover frozen pipes?', 'Sudden water damage from a burst pipe is usually covered, but policies often exclude it if the home was left unheated or vacant without draining the water system. Check the conditions in your policy.')],
        'extra_sources': [],
    },
    {
        'name': 'Oklahoma', 'slug': 'oklahoma', 'mh': 143632, 'share': 8.0, 'rank': 14,
        'kw': 'oklahoma mobile home insurance',
        'regulator': ('Oklahoma Insurance Department', 'https://www.oid.ok.gov/'),
        'help': ('OID consumer assistance', 'https://www.oid.ok.gov/'),
        'residual': [],
        'risks': ['Tornadoes', 'Hail', 'Ice storms', 'Straight-line winds'],
        'image': 'Fifty-Six Arkansas manufactured home tornado damage.jpg', 'caption': 'Tornado damage to a manufactured home (Arkansas, for illustration)',
        'intro': 'Oklahoma sits in the heart of Tornado Alley, and roughly one in twelve homes is a mobile home. Wind and hail drive most claims and most of the price.',
        'different': ['Many policies use a separate wind and hail deductible, sometimes a percentage of the dwelling limit.',
                      'Roof age and type affect hail claims. Some insurers pay roofs on an actual cash value basis once they reach a certain age.',
                      'If private insurers decline your home, a licensed agent can look at surplus lines insurers.'],
        'coverage': ['An affordable wind and hail deductible.', 'Other structures coverage for storm shelters, sheds and carports.', 'Loss of use.', 'Debris removal.'],
        'faq': [('Does mobile home insurance in Oklahoma cover tornado damage?', 'Yes, wind damage from tornadoes is normally covered, subject to your wind and hail deductible.')],
        'extra_sources': [],
    },
    {
        'name': 'Oregon', 'slug': 'oregon', 'mh': 126727, 'share': 6.7, 'rank': 20,
        'kw': 'mobile home insurance oregon',
        'regulator': ('Oregon Division of Financial Regulation', 'https://dfr.oregon.gov/'),
        'help': ('DFR consumer advocacy', 'https://dfr.oregon.gov/help/'),
        'residual': [('Oregon FAIR Plan Association', 'https://www.orfairplan.com/', 'Basic property coverage for owners who can&rsquo;t get it in the private market.')],
        'risks': ['Wildfire', 'Winter storms and falling trees', 'Earthquake', 'Flooding'],
        'image': 'Manufactured Home in Lakeside, Oregon.jpg', 'caption': 'A manufactured home in Lakeside, Oregon',
        'intro': 'Oregon has about 127,000 mobile homes. The 2020 Labor Day wildfires destroyed entire manufactured home parks in southern Oregon. A dwelling limit that would truly replace the home matters here.',
        'different': ['Wildfire risk east of the Cascades and in southern Oregon affects availability and price.',
                      'Earthquake coverage is a separate add-on or policy. A Cascadia earthquake could shift homes off their piers.',
                      'Winter storms bring falling trees, ice and power outages west of the Cascades.'],
        'coverage': ['A dwelling limit that would actually replace the home after a total loss.', 'Debris removal and emergency removal.', 'Earthquake coverage.', 'Loss of use.'],
        'faq': [('Is mobile home insurance expensive in Oregon?', 'Prices depend heavily on wildfire exposure. Homes in high-risk areas pay more and may need the Oregon FAIR Plan if private insurers decline.')],
        'extra_sources': [],
    },
    {
        'name': 'Pennsylvania', 'slug': 'pennsylvania', 'mh': 198970, 'share': 3.4, 'rank': 34,
        'kw': 'mobile home insurance pennsylvania',
        'regulator': ('Pennsylvania Insurance Department', 'https://www.insurance.pa.gov/'),
        'help': ('PID consumer services', 'https://www.insurance.pa.gov/Consumers/'),
        'residual': [('Pennsylvania FAIR Plan', 'https://www.pafairplan.com/', 'Basic property coverage for owners declined by private insurers.')],
        'risks': ['Winter storms and ice', 'Flooding', 'Windstorms', 'Frozen pipes'],
        'image': 'Country Meadow Estates Mobile Home Park - Laramie - Wyoming (53998851507).jpg', 'caption': 'A manufactured home community (for illustration)',
        'intro': 'Pennsylvania has nearly 200,000 mobile homes, many in rural areas and river valleys. Winter weather and flooding are the main concerns.',
        'different': ['Many homes sit in river valleys where flooding is a real risk. Flood is excluded from standard policies.',
                      'Snow load and frozen pipes are common winter claims.',
                      'The Pennsylvania FAIR Plan offers basic coverage if private insurers decline your home.'],
        'coverage': ['Flood insurance in valley and riverside locations.', 'Water backup coverage.', 'Coverage while unoccupied in winter.', 'Liability for park rules.'],
        'faq': [('Where can I get mobile home insurance in Pennsylvania if I am declined?', 'Ask an independent agent to shop specialty insurers. The Pennsylvania FAIR Plan provides basic property coverage for owners who can&rsquo;t find it elsewhere.')],
        'extra_sources': [],
    },
    {
        'name': 'Colorado', 'slug': 'colorado', 'mh': 86548, 'share': 3.3, 'rank': 36,
        'kw': 'manufactured home insurance colorado',
        'regulator': ('Colorado Division of Insurance', 'https://doi.colorado.gov/'),
        'help': ('Colorado DOI consumer services', 'https://doi.colorado.gov/'),
        'residual': [('Colorado FAIR Plan', 'https://www.coloradofairplan.com/',
                      'Created by state law in 2023 to provide basic property coverage for owners who can&rsquo;t get it in the private market. Ask your agent or the Division of Insurance about eligibility.')],
        'risks': ['Hail', 'Wildfire', 'High winds along the Front Range', 'Heavy snow'],
        'image': 'Mountain View Estates - Manufactured Home Community - Laramie - Wyoming.jpg', 'caption': 'Manufactured homes on the high plains (for illustration)',
        'intro': 'Colorado has about 87,000 mobile homes. Hail is the most frequent claim, and the 2021 Marshall Fire in Boulder County showed how fast a grass fire can move through neighborhoods.',
        'different': ['Hail damage to roofs and siding is common along the Front Range. Many policies use a separate wind and hail deductible.',
                      'Downslope winds along the Front Range can exceed hurricane force, which makes anchoring important.',
                      'Wildfire risk affects price and availability, especially in the foothills.'],
        'coverage': ['An affordable wind and hail deductible.', 'A dwelling limit that reflects current replacement cost.', 'Debris and emergency removal.', 'Loss of use.'],
        'faq': [('Does Colorado have a FAIR Plan for mobile homes?', 'Colorado created a FAIR Plan by law in 2023 to cover owners who can&rsquo;t find insurance in the private market. Ask an agent or the Colorado Division of Insurance whether your home qualifies.')],
        'extra_sources': [],
    },
]

from .states_more import MORE
STATES += MORE

# All 50 states for the directory; those without a page yet are listed as coming soon.
ALL_STATES = ['Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado', 'Connecticut', 'Delaware', 'Florida', 'Georgia', 'Hawaii',
              'Idaho', 'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky', 'Louisiana', 'Maine', 'Maryland', 'Massachusetts', 'Michigan',
              'Minnesota', 'Mississippi', 'Missouri', 'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey', 'New Mexico',
              'New York', 'North Carolina', 'North Dakota', 'Ohio', 'Oklahoma', 'Oregon', 'Pennsylvania', 'Rhode Island', 'South Carolina',
              'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont', 'Virginia', 'Washington', 'West Virginia', 'Wisconsin', 'Wyoming']


def build_page(s, figure):
    nm = s['name']
    one_in = round(100 / s['share'])
    facts = (f'<div class="facts"><div class="fact"><b>{n(s["mh"])}</b><span>mobile homes in {nm}</span></div>'
             f'<div class="fact"><b>{s["share"]}%</b><span>of all housing units (U.S.: {US_MOBILE_SHARE}%)</span></div>'
             f'<div class="fact"><b>#{s["rank"]}</b><span>of 50 states by share of homes</span></div>'
             f'<div class="fact"><b>{len(s["risks"])}</b><span>main insured risks: {", ".join(r.lower() for r in s["risks"][:2])}&hellip;</span></div></div>')
    reg_name, reg_url = s['regulator']
    help_name, help_url = s['help']
    if s['residual']:
        resid = '<p>If private insurers turn you down, these state-created plans are the fallback. They usually require proof that you were declined, and they often cover less than a private policy.</p>' + ''.join(
            f'<h3>{a(rn, ru)}</h3><p>{rd}</p>' for rn, ru, rd in s['residual'])
    else:
        resid = (f'<p>If several private insurers decline your home, ask a licensed independent agent about specialty manufactured home insurers and surplus lines carriers, '
                 f'which can write homes that standard insurers won&rsquo;t. Surplus lines policies aren&rsquo;t backed by the state guaranty fund, so check the company&rsquo;s financial rating. '
                 f'The {a(reg_name, reg_url)} can tell you about any other options in {nm}.</p>')
    sections = [
        ('overview', f'Mobile home insurance in {nm} at a glance',
         f'<p>{s["intro"]}</p>' + facts
         + f'<p>Mobile homes make up about {s["share"]}% of {nm}&rsquo;s housing, or roughly one in {one_in} homes, compared with {US_MOBILE_SHARE}% nationally, according to the Census Bureau&rsquo;s American Community Survey. '
         f'Insurance in {nm} is regulated by the {a(reg_name, reg_url)}.</p>'),
        ('different', f'What makes {nm} different', ul(s['different'])),
        ('coverage', f'Coverage to consider in {nm}',
         ul(s['coverage']) + f'<p>See our guide to <a href="/guides/manufactured-home-insurance/">what a mobile home policy covers</a> for the standard coverages and add-ons.</p>'),
        ('declined', f'If you can&rsquo;t find coverage in {nm}', resid),
        ('flood', f'Flood insurance in {nm}',
         '<p>Mobile home policies exclude flood everywhere. The National Flood Insurance Program covers manufactured homes that are anchored to a permanent foundation, up to $250,000 for the building and $100,000 for contents. '
         'New policies generally have a 30-day waiting period, so buy before storm season. '
         f'Check your flood zone and find a provider at {a("FloodSmart.gov", "https://www.floodsmart.gov/")}, or read our <a href="/guides/mobile-home-flood-insurance/">mobile home flood insurance guide</a>.</p>'),
        ('quotes', f'Getting quotes in {nm}',
         ol(['Gather the data plate details, HUD label number and tie-down paperwork using our <a href="/guides/mobile-home-insurance-quotes/">quote checklist</a>.',
             'Get at least three quotes on identical coverage: a manufactured home specialist, a national insurer and an independent agent.',
             'Compare valuation, every deductible (especially wind or hurricane), and exclusions before price.',
             f'If you have a problem with an insurer or a claim, contact the {a(help_name, help_url)}.'])),
    ]
    faq = list(s['faq']) + [
        (f'How many mobile homes are in {nm}?', f'The Census Bureau&rsquo;s 2024 American Community Survey counts about {n(s["mh"])} mobile homes in {nm}, about {s["share"]}% of all housing units.'),
        (f'Who regulates mobile home insurance in {nm}?', f'The {reg_name}. It licenses insurers and agents and handles consumer complaints.'),
    ]
    title = f'{nm} Mobile Home Insurance: Coverage, Risks and Options'
    if len(title) > 68:
        title = f'{nm} Mobile Home Insurance Guide'
    desc_options = [
        f'Mobile home insurance in {nm}: the main risks, state plans if you are declined, flood coverage, and how to compare quotes for your manufactured home.',
        f'Mobile home insurance in {nm}: the main local risks, state plans if you are declined, flood coverage, and how to compare quotes for a manufactured home.',
        f'Mobile home insurance in {nm}: local risks, state plans if you are declined, flood coverage and how to compare quotes.',
        f'{nm} mobile home insurance: local risks, state plans if you are declined, flood coverage and how to compare quotes for a manufactured home.',
    ]
    fits = [d for d in desc_options if 150 <= len(d) <= 160]
    desc = fits[0] if fits else min(desc_options, key=lambda d: abs(len(d) - 155))
    return {
        'path': f'/states/{s["slug"]}/', 'title': title, 'desc': desc,
        'h1': f'Mobile Home Insurance in {nm}',
        'deck': f'What {nm} manufactured home owners need to know about coverage, local risks, state plans for hard-to-insure homes, and flood insurance.',
        'crumbs': [('States', '/states/'), (nm, None)], 'image': s['image'], 'caption': s['caption'],
        'sections': sections, 'faq': faq,
        'sources': [S_ACS, (reg_name, reg_url)] + [(rn, ru) for rn, ru, _ in s['residual'] if ru != reg_url] + s['extra_sources'] + [S_FEMA_MH, S_FLOODSMART, S_HUD_INSTALL],
        'related': ['/guides/manufactured-home-insurance/', '/guides/mobile-home-flood-insurance/', '/guides/older-mobile-home-insurance/'],
    }
