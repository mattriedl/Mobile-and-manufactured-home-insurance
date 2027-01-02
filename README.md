# mobile-and-manufactured-home-insurance

Static site for **Mobile Home Insurance Guide** (live at https://mobilehomeinsuranceguide.com): plain-English guides to insuring mobile and manufactured homes, a page per state, and situation guides. Built to earn AdSense revenue once established. See `SITE_PLAN.md` for the keyword map.

## Build
```
python3 build.py          # writes every page, 404.html, sitemap.xml and robots.txt into public/
python3 tools/check.py    # links, anchors, title <70 chars, description 150-160 chars, one H1, no years in titles, TOC + FAQ present
```
Content lives in `content/` as Python dicts:
- `content/common.py` - every statistic and source link used on the site, defined once
- `content/guides.py` - topic guides (and the cost page under /costs/)
- `content/states.py` - state data and the state page template; `ALL_STATES` drives the directory ("coming soon" until a state has a page)
- `content/pages.py` - home, directories, about, editorial policy, disclaimer, contact, privacy

Blog: metadata in `data/blog_articles.json`, bodies in `data/blog_content/<slug>.html`, rules in `docs/blog/WRITING-GUIDE.md`, topic backlog in `docs/blog/topics.md`. Check an article with `python3 tools/blog_check.py <slug>`; add photos with `python3 tools/commons_images.py search|add`. A scheduled task publishes a new article every other day.

Each page keeps its last-modified date (sitemap and "Updated" line) until its content changes; dates are stored in `data/lastmod.json`.

Photos are from Wikimedia Commons, self-hosted as WebP in `public/assets/img/`; credits and licenses are in `data/commons_images.json` and printed under every photo.

## Preview / deploy
`wrangler.jsonc` publishes `public/` as static files on Cloudflare Workers (same setup as washington-information). The repo is connected to Cloudflare Workers Builds (worker `mobile-home-insurance-guide`), so every push to `main` runs `npx wrangler deploy` and updates the live site in a minute or two.

## Before launch
- Register the domain and update `BASE_URL` / `CONTACT_EMAIL` in `build.py` and `EMAIL` in `content/pages.py` if it changes.
- Set `GTM_ID` / `ANALYTICS_ID` in `build.py`.
- After AdSense approval, set `ADSENSE_CLIENT` in `build.py` (ad slots already sit after the TOC, mid-article and at the end of each article) and add `public/ads.txt`.
- Consider adding a named author with a real bio to strengthen trust signals on these insurance (YMYL) pages.
