# -*- coding: utf-8 -*-
import json
from collections import Counter
m = json.load(open('my.json', encoding='utf-8'))
sites = m.get('sites', [])
print("total sites:", len(sites))
print("types:", Counter(s.get('type') for s in sites))
strict = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in str(s.get('api', ''))]
print("strict direct:", len(strict))
t0 = [s for s in sites if s.get('type') == 0]
print("type0 total:", len(t0))
for s in t0:
    print("  type0 |", s.get('name'), "|", s.get('api', '')[:80])
print("--- top 12 names ---")
for s in sites[:12]:
    print("  ", s.get('name'))
print("--- ~ sites ---")
for i, s in enumerate(sites):
    if '~' in s.get('name', ''):
        print(i, s.get('name'), s.get('api', '')[:70])
print("--- last 5 ---")
for s in sites[-5:]:
    print("  ", s.get('name'))
b = json.load(open('bak20261229_1500_my.json', encoding='utf-8'))
bk = [s.get('key') or s.get('name') for s in b['sites']]
nk = [s.get('key') or s.get('name') for s in sites]
print("keys equal:", bk == nk)
sb = {(s.get('key') or s.get('name')): s for s in b['sites']}
sn = {(s.get('key') or s.get('name')): s for s in sites}
print("added:", [k for k in sn if k not in sb])
print("removed:", [k for k in sb if k not in sn])
print("api changed:")
for k in sn:
    if k in sb and sb[k].get('api') != sn[k].get('api'):
        print("  ", k, sb[k].get('name'), '->', sn[k].get('name'), '|', sb[k].get('api'), '->', sn[k].get('api'))
