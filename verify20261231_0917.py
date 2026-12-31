import json, hashlib
from collections import Counter

cur = json.load(open('my.json', encoding='utf-8'))
bak = json.load(open('bak20261231_0917_my.json', encoding='utf-8'))
print('top keys:', list(cur.keys()))
sites = cur.get('sites') or cur.get('urls') or []
print('total sites:', len(sites))


def is_direct(s):
    t = s.get('type', 0)
    api = s.get('api', '') or ''
    return (t == 0) and api.startswith('http') and ('cf.ddngo.space' not in api)


direct = [s for s in sites if is_direct(s)]
print('strict direct count:', len(direct))
print('type counts:', dict(Counter(s.get('type', 0) for s in sites)))
print('first 8:')
for s in sites[:8]:
    print('  ', s.get('name'), '|', s.get('type'), '|', (s.get('api') or '')[:90])
print('direct sites:')
for s in direct:
    print('  ', s.get('name'), '|', (s.get('api') or '')[:100])
t0 = [s for s in sites if s.get('type', 0) == 0]
print('type0 all (%d):' % len(t0))
for s in t0:
    print('  ', s.get('name'), '|', s.get('api') or '')
for k in ['parses', 'flags', 'lives', 'spider', 'rules', 'wallpaper', 'doh', 'ads']:
    if k in cur or k in bak:
        print(k, 'EQUAL' if cur.get(k) == bak.get(k) else 'DIFF')
baksites = bak.get('sites') or bak.get('urls') or []
kc = set(s.get('key') for s in sites)
kb = set(s.get('key') for s in baksites)
print('keys added:', kc - kb)
print('keys removed:', kb - kc)
apic = set(s.get('api') for s in sites)
apib = set(s.get('api') for s in baksites)
print('api added:', list(apic - apib))
print('api removed:', list(apib - apic))
print('tilde now:', [s.get('name') for s in sites if '~' in (s.get('name') or '')])
print('tilde bak:', [s.get('name') for s in baksites if '~' in (s.get('name') or '')])
raw = open('my.json', 'rb').read()
print('my.json md5:', hashlib.md5(raw).hexdigest(), 'size:', len(raw))
st = json.load(open('build_state.json', encoding='utf-8'))
print('state entries:', len(st))
bad = {k: v for k, v in (st.items() if isinstance(st, dict) else []) if isinstance(v, dict) and v.get('fail')}
print('state fail>0:', json.dumps(bad, ensure_ascii=False)[:1500])
