import json
from collections import Counter

my = json.load(open('my.json', encoding='utf-8'))
bak = json.load(open('bak20261219_0300_my.json', encoding='utf-8'))
st = json.load(open('build_state.json', encoding='utf-8'))
stb = json.load(open('bak20261219_0300_build_state.json', encoding='utf-8'))
rk = json.load(open('rank.json', encoding='utf-8'))
strict = [s for s in my['sites'] if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s['api']]
print('strict direct count:', len(strict))
for s in strict:
    print('  ', s['name'], s['api'])
allsites = my['sites']
print('total sites:', len(allsites))
print('type dist:', dict(Counter(s.get('type') for s in allsites)))
tilde = [s['name'] for s in allsites if '~' in s['name']]
print('tilde sites:', len(tilde), tilde)
print('state entries:', len(st), 'new keys:', len(set(st) - set(stb)), 'removed keys:', len(set(stb) - set(st)))
for k in set(stb) - set(st):
    print('  removed', k, stb[k])
for k, v in st.items():
    if v.get('fail', 0) > 0:
        print('  fail', v.get('fail'), k)
print('state fails>0:', sum(1 for v in st.values() if v.get('fail', 0) > 0))
for k in sorted(set(st) & set(stb)):
    a, b = stb[k], st[k]
    if a.get('api') != b.get('api') or a.get('ms') != b.get('ms'):
        print('  diff state', k, 'old', a.get('ms'), a.get('api'), '-> new', b.get('ms'), b.get('api'))
oldk = {s['key']: s for s in bak['sites']}
newk = {s['key']: s for s in allsites}
print('keys old/new:', len(oldk), len(newk), 'added', len(set(newk) - set(oldk)), 'removed', len(set(oldk) - set(newk)))
for k in set(newk) & set(oldk):
    if newk[k].get('api') != oldk[k].get('api'):
        print('  api changed:', newk[k]['name'], '|', oldk[k].get('api'), '->', newk[k].get('api'))
for f in ('parses', 'flags', 'lives', 'spider'):
    print(f, 'equal:', my.get(f) == bak.get(f), type(my.get(f)).__name__)
names = [s['name'] for s in allsites]
print('first 5:', names[:5])
print('last 5:', names[-5:])
ok = [r for r in rk if r.get('ok')]
allfail = [r for r in rk if not r.get('ok') and r.get('ms', -1) < 0]
listonly = [r for r in rk if not r.get('ok') and r.get('ms', -1) > 0]
print('rank rows:', len(rk), 'ok:', len(ok), 'allfail:', len(allfail), 'listonly:', len(listonly))
for r in listonly:
    print('  listonly', r['ms'], r['total'], r.get('search_hits'), r['api'])
