import json, time, urllib.request, urllib.parse, urllib.error
UA = "obscurity-research/0.1 (personal research script)"
def api(**params):
    params.update(format="json", formatversion=2)
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(params)
    delay = 5
    for _ in range(200):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            ra = e.headers.get("retry-after")
            time.sleep(max(delay, float(ra) if ra and ra.isdigit() else 0))
            delay = min(delay * 1.3, 45)
        except Exception:
            time.sleep(delay)
    raise RuntimeError("gave up: " + url)
