# -*- coding: utf-8 -*-
import json, hashlib
from collections import Counter

my = json.load(open('my.json', encoding='utf-8'))
sites = my.get('sites', my)
print('top keys:', list(my.keys()) if isinstance(my, dict) else 'list')
print('sites count:', len(sites))
for s in sites[:6]:
    print('  ', s.get('key'), '|', s.get('name'), '|', s.get('type'), '|', s.get('api'))
direct = [s for s in sites if str(s.get('type')) == '0' and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in str(s.get('api', ''))]
print('strict direct count:', len(direct))
print('type counts:', dict(Counter(str(s.get('type')) for s in sites)))
til = [s for s in sites if str(s.get('name', '')).endswith('~')]
print('~ stations:', len(til), [(s['name'], s.get('api')) for s in til])
print('no-ms in top25:', [s['name'] for s in sites[:25] if 'ms' not in str(s.get('name', ''))])
print('md5 my.json:', hashlib.md5(open('my.json', 'rb').read()).hexdigest())

st = json.load(open('build_state.json', encoding='utf-8'))
old = json.load(open('bak20261230_2100_build_state.json', encoding='utf-8'))
print('state type:', type(st).__name__, 'len new:', len(st), 'len old:', len(old))
if isinstance(st, dict):
    ks = set(st.keys()); ko = set(old.keys())
    print('new keys:', sorted(ks - ko))
    print('removed keys:', sorted(ko - ks))
    fails = {k: v for k, v in st.items() if isinstance(v, dict) and v.get('fail', 0) > 0}
    for k, v in fails.items():
        print('  fail:', k, v.get('fail'), v.get('ms'), v.get('name'))
    # key set comparison vs my.json sites
    mykeys = set(s.get('key') for s in sites)
    print('my.json keys not in state:', sorted(mykeys - ks))
else:
    print('state sample:', st[0])

oldmy = json.load(open('bak20261230_2100_my.json', encoding='utf-8'))
oldsites = oldmy.get('sites', oldmy)
ok = set(s.get('key') for s in oldsites)
nk = set(s.get('key') for s in sites)
print('keys added:', sorted(nk - ok))
print('keys removed:', sorted(ok - nk))
oldapi = {s.get('key'): s.get('api') for s in oldsites}
newapi = {s.get('key'): s.get('api') for s in sites}
print('api changes:', [(k, oldapi.get(k), newapi.get(k)) for k in nk & ok if oldapi.get(k) != newapi.get(k)])
print('old count:', len(oldsites))
