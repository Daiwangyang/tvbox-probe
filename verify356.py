import json, hashlib
doc = json.load(open('my.json', encoding='utf-8'))
sites = doc['sites']
strict = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
t0 = [s for s in sites if s.get('type') == 0]
cf = [s for s in t0 if 'cf.ddngo.space' in s.get('api', '')]
print("total sites:", len(sites), "type0:", len(t0), "cf:", len(cf), "strict direct:", len(strict))
strict_nosn = [s for s in strict if '~' not in s['name']]
print("strict without ~:", len(strict_nosn))
for s in strict:
    print("  ", s['name'], s['api'])
print("cf sites:")
for s in cf:
    print("  ", s['name'], s['api'])
print("first5:", [s['name'] for s in sites[:5]])
print("first3:", [s['name'] for s in sites[:3]])
print("type0 last3:", [s['name'] for s in t0][-3:])
print("my md5:", hashlib.md5(open('my.json', 'rb').read()).hexdigest()[:8])
prev = json.load(open('bak20261224_1500_my.json', encoding='utf-8'))
for k in ['parses', 'flags', 'lives', 'spider', 'rules', 'wallpaper']:
    if k in doc or k in prev:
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
stp = json.load(open('bak20261224_1500_build_state.json', encoding='utf-8'))
print("prev fails:", {k: v['fail'] for k, v in stp.items() if v.get('fail')})
print("~ sites:", [s['name'] for s in sites if '~' in s.get('name', '') and 'ms' in s.get('name', '')])
