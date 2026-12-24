import json, hashlib
doc = json.load(open('my.json', encoding='utf-8'))
sites = doc['sites']
strict = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
t0 = [s for s in sites if s.get('type') == 0]
cf = [s for s in t0 if 'cf.ddngo.space' in s.get('api', '')]
print("total sites:", len(sites), "type0:", len(t0), "cf:", len(cf), "strict direct:", len(strict))
print("strict list:")
for s in strict:
    print("  ", s['name'], s['api'])
print("cf sites:")
for s in cf:
    print("  ", s['name'], s['api'])
print("first5:", [s['name'] for s in sites[:5]])
print("top3:", [s['name'] for s in sites[:3]])
ms = [s for s in sites if s.get('type') == 0 and 'ms' in s.get('name', '')]
print("slowest type0:", [s['name'] for s in ms[-3:]])
print("my md5:", hashlib.md5(open('my.json', 'rb').read()).hexdigest()[:8])
prev = json.load(open('bak20261224_1200_my.json', encoding='utf-8'))
for k in ['parses', 'flags', 'lives', 'spider']:
    print(k, "EQUAL" if doc.get(k) == prev.get(k) else "DIFF")
print("keys prev/now:", len(prev['sites']), len(sites))
pk = {s['key'] for s in prev['sites']}
nk = {s['key'] for s in sites}
print("removed keys:", pk - nk, "added keys:", nk - pk)
papi = {s['key']: s['api'] for s in prev['sites']}
napi = {s['key']: s['api'] for s in sites}
for k in nk & pk:
    if papi[k] != napi[k]:
        print("api changed:", k, papi[k], "->", napi[k])
st = json.load(open('build_state.json', encoding='utf-8'))
print("state entries:", len(st), "fails:", {k: v['fail'] for k, v in st.items() if v.get('fail')})
print("~ sites:", [s['name'] for s in sites if '~' in s.get('name', '') and 'ms' in s.get('name', '')])
