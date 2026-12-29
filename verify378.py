# -*- coding: utf-8 -*-
import json, hashlib, sys

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

my = load("my.json")
bak_my = load("bak20261229_2100_my.json")
st = load("build_state.json")
bak_st = load("bak20261229_2100_build_state.json")

sites = my.get("sites", [])
print("my.json keys:", list(my.keys()))
print("total sites:", len(sites))

# type distribution
from collections import Counter
print("type dist:", Counter(s.get("type") for s in sites))

# strict direct: type==0 and api startswith http and 'cf.ddngo.space' not in api
strict = [s for s in sites if s.get("type") == 0 and str(s.get("api", "")).startswith("http") and "cf.ddngo.space" not in s.get("api", "")]
print("strict direct count:", len(strict))
cf = [s for s in sites if "cf.ddngo.space" in str(s.get("api", ""))]
print("cf relay count:", len(cf), [s.get("name") for s in cf])
print("strict direct names:")
for s in strict:
    print("   ", s.get("name"), "|", s.get("api")[:70])

print("--- tilde (~) degraded sites in my.json:")
for s in sites:
    if "~" in s.get("name", "") or "～" in s.get("name", ""):
        print("   ", s.get("name"), "|", s.get("api")[:70])

# top/bottom with ms
withm = [s for s in sites if "ms" in s.get("name", "")]
print("sites with ms in name:", len(withm))
print("first 8:", [s.get("name") for s in sites[:8]])
print("last 5:", [s.get("name") for s in sites[-5:]])

# state analysis
print("--- state entries:", len(st))
if isinstance(st, dict):
    items = list(st.items())
else:
    items = [(str(i), v) for i, v in enumerate(st)]
# inspect shape
print("state sample:", json.dumps(items[0], ensure_ascii=False)[:300] if items else None)
