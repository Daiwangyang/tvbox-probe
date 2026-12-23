import json, sys
from collections import Counter
new = json.load(open('my.json', encoding='utf-8'))
old = json.load(open('bak20261221_1200_my.json', encoding='utf-8'))
print('top keys:', list(new.keys()))
sites = new['sites']
print('sites count:', len(sites))
direct = [s for s in sites if str(s.get('type')) == '0' and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
print('direct(strict):', len(direct))
for s in direct:
    print('  ', s.get('name'), '|', s.get('api'), '| type', s.get('type'))
print('type counts:', Counter(str(s.get('type')) for s in sites))
cf = [s for s in sites if 'cf.ddngo.space' in str(s.get('api', ''))]
print('cf-transit:', [(s['name'], s['api'], s.get('type')) for s in cf])
print('--- first 16 sites ---')
for s in sites[:16]:
    extra = {k: v for k, v in s.items() if k not in ('name', 'api', 'type')}
    print('  ', s.get('name'), '|', s.get('type'), '|', s.get('api')[:70], '|', extra)
for k in new:
    if k == 'sites':
        continue
    print('section', k, 'equal:', new.get(k) == old.get(k))
nk = [(s.get('name'), s.get('api'), s.get('type')) for s in sites]
ok = [(s.get('name'), s.get('api'), s.get('type')) for s in old['sites']]
print('same set of (name,api,type):', set(nk) == set(ok))
print('added:', set(nk) - set(ok))
print('removed:', set(ok) - set(nk))
print('~ retained:', [s['name'] for s in sites if '~' in s.get('name', '')])
print('first5:', [s['name'] for s in sites[:5]])
st = json.load(open('build_state.json', encoding='utf-8'))
if isinstance(st, dict):
    print('state keys:', list(st.keys())[:5])
    for k, v in st.items():
        if isinstance(v, dict) and any(isinstance(x, dict) and x.get('fail') for x in v.values() if isinstance(x, dict)):
            print('state fail entries under', k, [x for x in v.values() if isinstance(x, dict) and x.get('fail')])
        elif isinstance(v, dict):
            fails = {kk: vv for kk, vv in v.items() if isinstance(vv, dict) and vv.get('fail')}
            if fails:
                print('state fail', k, fails)
