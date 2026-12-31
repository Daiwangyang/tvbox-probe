import json, sys
my = json.load(open('my.json', encoding='utf-8'))
sites = my.get('sites', my if isinstance(my, list) else [])
print('total sites:', len(sites))
type0 = [s for s in sites if s.get('type') == 0]
direct = [s for s in type0 if str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in str(s.get('api', ''))]
print('type0:', len(type0), 'strict direct:', len(direct))
for s in type0:
    print(' ', s.get('key'), '|', s.get('name'), '|', s.get('type'), '|', str(s.get('api'))[:70])
print('with ~:', [s.get('name') for s in sites if '~' in str(s.get('name', ''))])
st = json.load(open('build_state.json', encoding='utf-8'))
print('state keys:', len(st), 'fail>0:', [(k, v.get('fail')) for k, v in st.items() if v.get('fail')])
print('top5 names:', [s.get('name') for s in sites[:5]])
print('type counts:', {t: sum(1 for s in sites if s.get('type') == t) for t in set(s.get('type') for s in sites)})
old = json.load(open('bak20261231_1800_my.json', encoding='utf-8'))
osites = old.get('sites', old if isinstance(old, list) else [])
ok = {s.get('key') for s in osites}
nk = {s.get('key') for s in sites}
print('old total:', len(osites), 'added keys:', nk - ok, 'removed keys:', ok - nk)
ore = {s.get('key'): s.get('api') for s in osites}
for s in sites:
    k = s.get('key')
    if k in ore and ore[k] != s.get('api'):
        print('API change:', k, ore[k], '->', s.get('api'))
# non-type0 top-level fields equal check
for k in old:
    if k != 'sites' and k in my and old[k] != my[k]:
        print('top field changed:', k, type(old[k]))
