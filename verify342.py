import json
from collections import Counter

my = json.load(open('my.json', encoding='utf-8'))
old = json.load(open('bak20261222_1500_my.json', encoding='utf-8'))
print('top keys:', list(my.keys()))
print('sites total:', len(my['sites']))
strict = [s for s in my['sites'] if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
print('STRICT count:', len(strict))
print('type counts:', Counter(s.get('type') for s in my['sites']))
oldkeys = [(s.get('name'), s.get('api')) for s in old['sites']]
newkeys = [(s.get('name'), s.get('api')) for s in my['sites']]
print('old total:', len(old['sites']))
print('removed:', [k for k in oldkeys if k not in newkeys])
print('added:', [k for k in newkeys if k not in oldkeys])
print('--- first 16 sites ---')
for i, s in enumerate(my['sites'][:16]):
    print(i, s.get('name'), '| type', s.get('type'), '| api', s.get('api'))
print('--- tilde names ---')
print([s['name'] for s in my['sites'] if '~' in s.get('name', '')])
st = json.load(open('build_state.json', encoding='utf-8'))
print('state keys:', list(st.keys())[:12])


def walk(o):
    if isinstance(o, dict):
        if isinstance(o.get('fail'), (int, float)) and o.get('fail', 0) > 0:
            print('FAIL>0:', o)
        for v in o.values():
            if isinstance(v, (dict, list)):
                walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)


walk(st)
print('--- other components vs backup ---')
for k in my:
    if k != 'sites':
        print(k, 'EQUAL' if my.get(k) == old.get(k) else 'DIFF')
print('--- site extra keys ---')
print({k: v for k, v in my['sites'][0].items() if k != 'api'})
print('--- BRAND/FIXED relevant ---')
src = open('build.py', encoding='utf-8').read()
for token in ['BRAND', 'FIXED', 'lives', 'parses', 'spider']:
    print(token, 'present' if token in src else 'MISSING')
