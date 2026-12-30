import json, hashlib

def load(p):
    return json.load(open(p, encoding='utf-8'))

my = load('my.json')
old = load('bak20261230_0900_my.json')
st = load('build_state.json')
oldst = load('bak20261230_0900_build_state.json')
rank = load('rank.json')

def sites(m):
    return m.get('sites', m if isinstance(m, list) else [])

S = sites(my)
O = sites(old)
print('top keys:', list(my.keys()) if isinstance(my, dict) else 'list')
print('total sites:', len(S))
direct = [s for s in S if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in str(s.get('api', ''))]
print('type counts:', {t: sum(1 for s in S if s.get('type') == t) for t in sorted(set(str(s.get('type')) for s in S))})
print('STRICT direct (type0+http+non-cf):', len(direct))
print('cf relay type0:', [(s.get('name'), s.get('api')) for s in S if s.get('type') == 0 and 'cf.ddngo.space' in str(s.get('api', ''))])
print()
print('FIRST 8:')
for s in S[:8]:
    print('  ', s.get('name'), '|', s.get('type'), '|', s.get('api'))
print('LAST 5:')
for s in S[-5:]:
    print('  ', s.get('name'), '|', s.get('type'))
print()
print('with ~ :', [s.get('name') for s in S if '~' in str(s.get('name'))])
ka = lambda s: s.get('key') or s.get('api')
keys = {ka(s) for s in S}
oldkeys = {ka(s) for s in O}
print('added:', keys - oldkeys)
print('removed:', oldkeys - keys)
print('state type:', type(st).__name__, 'len', len(st))
if isinstance(st, dict):
    fails = {kk: v for kk, v in st.items() if isinstance(v, dict) and (v.get('fail') or 0) > 0}
    print('state fail>0:', fails)
for field in ('lives', 'parses', 'spider', 'flags', 'rules', 'wallpaper', 'doh', 'ads', 'BRAND', 'FIXED'):
    if field in my:
        print(field, 'EQUAL' if my.get(field) == old.get(field) else 'DIFF')
print('build.py md5:', hashlib.md5(open('build.py', 'rb').read()).hexdigest())
print('my.json md5:', hashlib.md5(open('my.json', 'rb').read()).hexdigest())
print('my.json bytes:', len(open('my.json', 'rb').read()))
