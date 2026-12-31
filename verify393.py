import hashlib
import json
import sys
import urllib.request

URL = "https://cf.ddngo.space/my.json?sig=Q_wVNi5yQy7UK7Gc"
ctx = urllib.request.ProxyHandler({})
opener = urllib.request.build_opener(ctx)
req = urllib.request.Request(URL, headers={"User-Agent": "curl/8.0"})
try:
    with opener.open(req, timeout=30) as resp:
        status = resp.status
        body = resp.read()
except Exception as e:
    print("FETCH_ERROR", repr(e)[:200])
    sys.exit(2)

print("HTTP", status, "bytes", len(body))
local = open("my.json", "rb").read()
print("local md5", hashlib.md5(local).hexdigest()[:8], "live md5", hashlib.md5(body).hexdigest()[:8],
      "MATCH" if hashlib.md5(local).hexdigest() == hashlib.md5(body).hexdigest() else "DIFF")
try:
    data = json.loads(body.decode("utf-8"))
except Exception as e:
    print("JSON_ERROR", e)
    sys.exit(3)
sites = data.get("sites", [])
print("sites", len(sites), ">=100:", len(sites) >= 100)
first5 = [s.get("name", "") for s in sites[:5]]
print("first5", first5)
import re
ok5 = all(re.search(r"\d+ms", n) for n in first5)
print("first5 all have ms:", ok5)
strict = [s for s in sites if s.get("type", 0) == 0 and (s.get("api") or "").startswith("http") and "cf.ddngo.space" not in (s.get("api") or "")]
print("strict direct", len(strict))
print("VERDICT", "PASS" if (status == 200 and len(sites) >= 100 and ok5) else "FAIL")
