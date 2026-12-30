import json, hashlib, sys
from collections import Counter

cur = json.load(open('my.json', encoding='utf-8'))
bak = json.load(open('bak20261231_0001_my.json', encoding='utf-8'))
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
print('type0 tail:')
for s in t0[-5:]:
    print('  ', s.get('name'), '|', (s.get('api') or '')[:100])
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
