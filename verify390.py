import json
from collections import Counter

my = json.load(open('my.json', encoding='utf-8'))
old = json.load(open('bak20261231_1500_my.json', encoding='utf-8'))
st = json.load(open('build_state.json', encoding='utf-8'))
oldst = json.load(open('bak20261231_1500_build_state.json', encoding='utf-8'))

sites = my.get('sites', [])
print('total sites', len(sites))
t0 = [s for s in sites if s.get('type') == 0]
direct = [s for s in t0 if str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in str(s.get('api', ''))]
print('type0', len(t0), 'direct', len(direct))
print('types', Counter(s.get('type') for s in sites))

names = [s.get('name', '') for s in sites]
print('first5', names[:5])
print('with ~', [n for n in names if n.endswith('~')])
print('last 5', names[-5:])

oldkeys = [s.get('name', '').rstrip('~') for s in old['sites']]
print('eliminated', [k for k in oldkeys if k not in [n.rstrip('~') for n in names]])
print('added', [n for n in names if n.rstrip('~') not in oldkeys])
old_api = {s.get('api') for s in old['sites']}
new_api = {s.get('api') for s in sites}
print('api added', new_api - old_api)
print('api removed', old_api - new_api)
print('order keys same before strip?', [s.get('api') for s in old['sites']] == [s.get('api') for s in sites])

for f in ['parses', 'flags', 'lives', 'spider', 'rules', 'wallpaper', 'doh', 'ads']:
    if f in my or f in old:
        print(f, my.get(f) == old.get(f))

print('state len', len(st), len(oldst))
if isinstance(st, dict):
    for k in st:
        if k not in oldst:
            print('new state key', k, st[k])
        elif st[k] != oldst[k]:
            print('state diff', k, 'old=', oldst[k], 'new=', st[k])
    for k in oldst:
        if k not in st:
            print('state removed', k)
print('direct sites list:')
for s in t0:
    print('  ', s.get('name'), s.get('api'))
