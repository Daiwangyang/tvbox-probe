import json
from collections import Counter

my = json.load(open('my.json', encoding='utf-8'))
sites = my.get('sites', [])
print('total', len(sites))
print(Counter(s.get('type') for s in sites))
strict = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
print('strict direct', len(strict))
for s in sites[:12]:
    print(s.get('key'), '|', s.get('name'), '|', s.get('type'), '|', s.get('api'))
print('with ~:', [s['name'] for s in sites if '~' in s.get('name', '')])

st = json.load(open('build_state.json', encoding='utf-8'))
print('state type', type(st).__name__)
if isinstance(st, dict):
    print('state keys sample', list(st.keys())[:5])
    vals = list(st.values())
else:
    vals = st
for v in vals:
    if isinstance(v, dict):
        f = v.get('fail', v.get('fails'))
        if f:
            print('STATE FAIL', v)

old = json.load(open('bak20261227_1500_my.json', encoding='utf-8'))
oldsites = old.get('sites', [])
print('old total', len(oldsites))
oldkeys = {s.get('key') for s in oldsites}
newkeys = {s.get('key') for s in sites}
print('removed keys', oldkeys - newkeys)
print('added keys', newkeys - oldkeys)
oldapi = {s['key']: s.get('api') for s in oldsites}
for s in sites:
    if s['key'] in oldapi and oldapi[s['key']] != s.get('api'):
        print('API CHANGED', s['key'], oldapi[s['key']], '->', s.get('api'))
print('old with ~:', [s['name'] for s in oldsites if '~' in s.get('name', '')])
oldnames = {s['key']: s.get('name') for s in oldsites}
for s in sites:
    k = s['key']
    if k in oldnames:
        import re
        on = re.sub(r'\d+ms~?', '', oldnames[k])
        nn = re.sub(r'\d+ms~?', '', s['name'])
        if on != nn:
            print('NAME DIFF', k, oldnames[k], '->', s['name'])
print('first 5', [s['name'] for s in sites[:5]])
print('last 3', [(s['name'], s['type']) for s in sites[-3:]])
