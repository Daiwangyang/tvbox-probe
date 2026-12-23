import json, hashlib
from collections import Counter

my = json.load(open('my.json', encoding='utf-8'))
old = json.load(open('bak20261223_0300_my.json', encoding='utf-8'))
st = json.load(open('build_state.json', encoding='utf-8'))
st0 = json.load(open('bak20261223_0300_build_state.json', encoding='utf-8'))
rk = json.load(open('rank.json', encoding='utf-8'))

print('md5 my', hashlib.md5(open('my.json', 'rb').read()).hexdigest()[:8])
print('top keys', list(my.keys()))
sites = my.get('sites', [])
print('total sites', len(sites))
print('types', dict(Counter(s.get('type') for s in sites)))
direct = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
print('strict direct', len(direct))
for s in direct:
    print('  D', s.get('key'), s.get('name'), s.get('api'))
tilde = [s for s in sites if '~' in str(s.get('name', ''))]
print('tilde sites', len(tilde), [s.get('name') for s in tilde])
print('first8', [(s.get('name'), s.get('type')) for s in sites[:8]])

print('state type', type(st).__name__)
if isinstance(st, dict):
    for k in list(st.keys())[:5]:
        print('  st key', k, str(st[k])[:100])
items = st.get('sites', st) if isinstance(st, dict) else st
if isinstance(items, dict):
    fails = [(k, v) for k, v in items.items() if isinstance(v, dict) and v.get('fail', 0)]
    print('state entries', len(items), 'fail>0', [(k, v.get('fail')) for k, v in fails])

for k in ['lives', 'parses', 'spider', 'flags', 'rules', 'wallpaper', 'doh', 'ads']:
    if k in my or k in old:
        print(k, 'EQUAL' if my.get(k) == old.get(k) else 'DIFF')

ok = [s.get('key') for s in old.get('sites', [])]
nk = [s.get('key') for s in sites]
print('removed', sorted(set(ok) - set(nk)), 'added', sorted(set(nk) - set(ok)))
oapi = {s['key']: s.get('api') for s in old['sites']}
for s in sites:
    if oapi.get(s['key']) and oapi[s['key']] != s.get('api'):
        print('API CHG', s['key'], oapi[s['key']], '->', s.get('api'))

if isinstance(rk, dict):
    print('rank keys', list(rk.keys())[:10])
elif isinstance(rk, list):
    print('rank list len', len(rk), str(rk[0])[:200])
