import json, hashlib
from collections import Counter

my = json.load(open('my.json', encoding='utf-8'))
bak = json.load(open('bak20261231_0600_my.json', encoding='utf-8'))
st = json.load(open('build_state.json', encoding='utf-8'))
sites = my.get('sites', [])
print('top keys:', list(my.keys())[:20])
print('total sites:', len(sites))
print('type counts:', Counter(s.get('type') for s in sites))
direct = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in str(s.get('api', ''))]
print('strict direct:', len(direct))
tilde = [s for s in sites if str(s.get('name', '')).rstrip().endswith('~')]
print('with ~:', len(tilde), [s['name'] for s in tilde])
for k in ['brand', 'BRAND', 'fixed', 'lives', 'parses', 'spider', 'rules', 'wallpaper', 'doh', 'ads', 'flags', 'FIXED', 'SPIDER']:
    if k in my or k in bak:
        print(k, 'EQUAL' if my.get(k) == bak.get(k) else 'DIFF')
bk = {s.get('key'): s for s in bak.get('sites', [])}
curk = set(s.get('key') for s in sites)
print('key sets equal:', curk == set(bk))
print('added:', [s.get('key') for s in sites if s.get('key') not in bk])
print('removed:', [k for k in bk if k not in curk])
print('api changed:', [(s['name'], bk[s['key']].get('api'), s.get('api')) for s in sites if s.get('key') in bk and bk[s['key']].get('api') != s.get('api')])
print('my md5:', hashlib.md5(open('my.json', 'rb').read()).hexdigest())
print('desktop md5:', hashlib.md5(open('desktop.json', 'rb').read()).hexdigest())
print('state type:', type(st).__name__, 'len:', len(st))
fails = []
if isinstance(st, dict):
    for k, v in st.items():
        if isinstance(v, dict) and v.get('fail', 0) > 0:
            fails.append((k, v.get('fail')))
elif isinstance(st, list):
    for v in st:
        if isinstance(v, dict) and v.get('fail', 0) > 0:
            fails.append(v)
print('state fail>0:', fails)
print('top sites:', [(s['name'], s.get('type')) for s in sites[:8]])
print('last 4 type0:', [(s['name'], s.get('type')) for s in sites[:22][-4:]])
