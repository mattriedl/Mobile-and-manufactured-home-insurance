# Mobile & Manufactured Home Insurance — Site Plan

Niche site helping mobile and manufactured home owners find and understand coverage: a national hub, one page per state, and guides for hard-to-insure situations (older homes, park homes, rentals, flood). Monetized with AdSense once established. Built on the same state-page pattern as oregoninformation / washingtoninformation / nevadainformation.

- **OpenSEO project:** Mobile & Manufactured Home Insurance (`cadad014-26ca-48be-b14a-4ecace970147`), US / English
- **Hosting:** design and stage in this repo, preview and serve from Cloudflare
- **Domain candidates (available as of Nov 29, 2026, not yet purchased):** `mobilehomeinsuranceguide.com` (first pick), `mobilehomeinsurancebystate.com`, `mobilehomeinsurancehub.com`, `mobilehomepolicyguide.com`, `manufacturedhomecover.com`

## Why this niche

CPCs of $25–$70 (some states over $100) with KD mostly 0–15. Situation queries like "older mobile home insurance" are answered by Reddit and Facebook threads in the top results. Head terms show Progressive, GEICO and Allstate, so the hub supports them while state and situation pages bring the traffic.

## Site structure

```
/                                  Hub: mobile & manufactured home insurance explained
/states/                           State directory (map + list)
/states/<state>/                   One page per state (50)
/guides/<topic>/                   Situation guides
/companies/                        Insurer overviews (Foremost, American Modern, Assurant, etc. — factual, no fake reviews)
/costs/                            Cost / rate guides
/about/  /editorial-policy/  /disclaimer/  /contact/  /privacy/
```

## Launch pages (phase 1)

Volume = monthly US searches, KD = keyword difficulty, CPC = advertiser cost per click (USD). Source: OpenSEO, Nov 2026. Note "mobile home insurance" close variants share one 18,100 volume bucket.

### Hub and guides
| Page | Target keyword | Vol | KD | CPC |
|---|---|---|---|---|
| Hub | mobile home insurance / manufactured home insurance | 18,100 | 10–17 | 48.67 |
| Manufactured home owner insurance | manufactured mobile home insurance | 1,300 | 13 | 66.48 |
| Older mobile home insurance | older mobile home insurance | 880 | 3 | 25.74 |
| Best mobile home insurance companies | best mobile home insurance companies | 880 | 7 | 25.44 |
| Cheapest mobile home insurance | cheapest mobile home insurance | 480 | 12 | 42.86 |
| How much is mobile home insurance | how much is insurance for a mobile home | 390 | 4 | 15.35 |
| Mobile home rental / landlord insurance | rental mobile home insurance | 590 | 10 | 38.15 |
| Mobile home renters insurance | mobile home renters insurance | 590 | 11 | 38.15 |
| Mobile home flood insurance | mobile home flood insurance | 260 | 5 | 21.58 |
| Mobile home park insurance | mobile home park insurance | 110 | 0 | 14.29 |
| Getting a quote / what affects rates | manufactured home insurance quotes | 2,900 | 11 | 57.23 |

### State pages (first 15 by value)
| State page | Target keyword | Vol | KD | CPC |
|---|---|---|---|---|
| Florida | mobile home insurance florida | 1,900 | 7 | 30.08 |
| Texas | mobile home insurance texas | 880 | 15 | 57.93 |
| California | mobile home insurance in california | 720 | 14 | 21.84 |
| Louisiana | mobile home insurance louisiana | 480 | 7 | 34.50 |
| Arizona | mobile home insurance in arizona | 320 | 12 | 65.13 |
| South Carolina | mobile home insurance south carolina | 320 | 0 | 33.37 |
| Alabama | mobile home insurance alabama | 260 | 1 | 53.64 |
| North Carolina | mobile home insurance north carolina | 260 | 2 | 29.24 |
| Georgia | mobile home insurance georgia | 210 | 12 | 44.89 |
| Mississippi | mobile home insurance mississippi | 210 | 0 | 35.09 |
| Michigan | mobile home insurance michigan | 210 | 7 | 48.46 |
| Oklahoma | oklahoma mobile home insurance | 140 | 12 | 53.92 |
| Oregon | mobile home insurance oregon | 110 | 9 | 66.96 |
| Pennsylvania | mobile home insurance pennsylvania | 110 | 0 | 37.25 |
| Colorado | manufactured home insurance colorado | 90 | 13 | 133.07 |

Then the remaining states (Ohio $62.58, Missouri $54.53, Kentucky $50.59, Virginia $69.60, Montana $48.72, etc.) to complete all 50.

## Content standards
- Evergreen: no years in titles, H1s, descriptions or keywords
- `seo_title` under 70 characters; meta description 150–160 characters
- Real, sourced statistics (state insurance departments, FEMA/NFIP, HUD manufactured housing data, Census) with citations; keywords researched in OpenSEO
- Wikimedia photos with credits
- Every article: table of contents, FAQ section, internal links (state ↔ hub ↔ situation guides)
- Each state page carries state-specific facts (hurricane/wind pools such as AIUA in Alabama, Citizens in Florida, TWIA in Texas; titling and tie-down rules; state insurance department link) so pages aren't templated duplicates
- Insurance is YMYL: named author bio, editorial policy, sources section, and a clear "not a licensed insurance agent; information only" disclaimer
- Ad layout: AdSense slots after TOC, mid-article and sidebar on desktop; apply after ~25–30 indexed pages
