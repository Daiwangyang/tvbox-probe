# -*- coding: utf-8 -*-
import json
m = json.load(open('my.json', encoding='utf-8'))
b = json.load(open('bak20261229_1500_my.json', encoding='utf-8'))
print("my top keys:", list(m.keys()))
for k in m:
    if k == 'sites':
        continue
    print(k, "EQUAL" if m[k] == b.get(k) else "DIFF", str(m[k])[:80] if not isinstance(m[k], (list, dict)) else type(m[k]).__name__ + str(len(m[k]) if hasattr(m[k], '__len__') else ''))
st = json.load(open('build_state.json', encoding='utf-8'))
print("state entries:", len(st) if isinstance(st, (list, dict)) else "?")
if isinstance(st, dict):
    for k, v in st.items():
        if isinstance(v, dict) and v.get('fail'):
            print("  state fail:", k, v)
        elif isinstance(v, dict) and v.get('fails'):
            print("  state fails:", k, v)
else:
    for v in st:
        if isinstance(v, dict) and (v.get('fail') or v.get('fails')):
            print("  state fail:", v)
