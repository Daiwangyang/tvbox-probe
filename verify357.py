import json, hashlib, sys

my = json.load(open('my.json', encoding='utf-8'))
bak = json.load(open(sys.argv[1], encoding='utf-8'))
sites = my.get('sites', [])
print('total sites', len(sites), 'md5', hashlib.md5(open('my.json', 'rb').read()).hexdigest())
t0 = [s for s in sites if s.get('type') == 0]
strict = [s for s in t0 if str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
print('type0', len(t0), 'strict', len(strict))
print('type counts', {t: sum(1 for s in sites if s.get('type') == t) for t in set(s.get('type') for s in sites)})
print('--- first 8:')
for s in t0[:8]:
    print('  ', s.get('name'), '|', str(s.get('api'))[:60])
print('--- strict names:')
for s in strict:
    print('  ', s.get('name'), '|', str(s.get('api'))[:65])
print('type3 count', sum(1 for s in sites if s.get('type') == 3), [s.get('name') for s in sites if s.get('type') == 3][:3])
print('ms-tag in top5:', all('ms' in str(s.get('name', '')) for s in sites[:5]))
print('--- tilde:', [s.get('name') for s in sites if str(s.get('name', '')).endswith('~')])
print('top-level keys same as bak:', set(my.keys()) == set(bak.keys()), sorted(my.keys()))
for k in my:
    if k == 'sites':
        continue
    same = json.dumps(my[k], sort_keys=True, ensure_ascii=False) == json.dumps(bak[k], sort_keys=True, ensure_ascii=False)
    print('  field', k, 'same' if same else 'DIFF')
keys_now = [(s.get('name'), s.get('api'), s.get('type')) for s in sites]
keys_bak = [(s.get('name'), s.get('api'), s.get('type')) for s in bak.get('sites', [])]
print('api set same:', set(a for _, a, _ in keys_now) == set(a for _, a, _ in keys_bak))
print('new keys:', [k for k in keys_now if k[1] not in {b[1] for b in keys_bak}])
print('gone keys:', [k for k in keys_bak if k[1] not in {a[1] for a in keys_now}])
print('order change count:', sum(1 for i, (a, b) in enumerate(zip(keys_now, keys_bak)) if a[1] != b[1]))
