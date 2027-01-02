"""Submit changed URLs on this site to IndexNow (Bing, Yandex and the other IndexNow engines).

Uses the site's own key from build.py (served at https://<site>/<key>.txt). Send only new or
changed pages, never the whole site.

    python3 tools/indexnow.py https://example.com/blog/new-post/ https://example.com/blog/
"""
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'build.py')).read()
KEY = re.search(r"INDEXNOW_KEY = '([0-9a-f]+)'", src).group(1)
HOST = urllib.parse.urlparse(re.search(r"BASE_URL = '([^']+)'", src).group(1)).netloc
UA = {'User-Agent': 'Mozilla/5.0 (compatible; MattSites-IndexNow/1.0)'}

urls = [u for u in sys.argv[1:] if u.startswith('http')]
if not urls:
    sys.exit(__doc__)
wrong = [u for u in urls if urllib.parse.urlparse(u).netloc != HOST]
if wrong:
    sys.exit(f'URLs must be on {HOST}: {wrong}')
body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': urls}).encode()
for ep in ('https://api.indexnow.org/indexnow', 'https://www.bing.com/indexnow'):
    try:
        req = urllib.request.Request(ep, data=body, headers={'Content-Type': 'application/json; charset=utf-8', **UA})
        with urllib.request.urlopen(req, timeout=60) as r:
            print(f'IndexNow: HTTP {r.status} via {ep.split("/")[2]} for {len(urls)} URL(s)')
        break
    except urllib.error.HTTPError as e:
        print(f'IndexNow: HTTP {e.code} via {ep.split("/")[2]}: {e.read()[:200]!r}')
        if e.code not in (403, 429, 500, 503):
            sys.exit(1)
