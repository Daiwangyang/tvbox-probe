import json, hashlib
from collections import Counter

my = json.load(open('my.json', encoding='utf-8'))
sites = my.get('sites', [])
print('total sites:', len(sites))
print('type counts:', dict(Counter(s.get('type') for s in sites)))
direct = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
print('STRICT direct count:', len(direct))
print('keys:', list(my.keys()))
for i, s in enumerate(sites[:20]):
    print(i + 1, s.get('key'), s.get('name'), s.get('api', '')[:70])
ms = [s for s in sites if 'ms' in str(s.get('name', ''))]
print('name-with-ms count:', len(ms))
tilde = [s for s in sites if '~' in str(s.get('name', ''))]
print('tilde (~) sites:', [(s.get('name'), s.get('key')) for s in tilde])
print('md5 my.json:', hashlib.md5(open('my.json', 'rb').read()).hexdigest()[:8])

st = json.load(open('build_state.json', encoding='utf-8'))
print('state type:', type(st).__name__, 'len', len(st))
fails = []
def walk(o, path=''):
    if isinstance(o, dict):
        if isinstance(o.get('fail'), int):
            if o.get('fail') > 0:
                fails.append((path, o.get('fail'), o.get('ms'), o.get('api', '')[:50]))
        else:
            for k, v in o.items():
                if isinstance(v, (dict, list)):
                    walk(v, path + '/' + k)
                elif isinstance(v, int) and k == 'fail' and v > 0:
                    fails.append((path, v))
walk(st)
print('state fails:', fails)

bak = json.load(open('bak20261222_0600_my.json', encoding='utf-8'))
for k in ['lives', 'parses', 'flags', 'spider']:
    print(k, 'EQUAL' if my.get(k) == bak.get(k) else 'DIFF')
oldk = [s['key'] for s in bak['sites']]
newk = [s['key'] for s in sites]
print('key order same:', oldk == newk)
print('removed keys:', sorted(set(oldk) - set(newk)))
print('added keys:', sorted(set(newk) - set(oldk)))
print('api changes:')
oldap = {s['key']: s.get('api') for s in bak['sites']}
for s in sites:
    if oldap.get(s['key']) != s.get('api'):
        print('  ', s['key'], s['name'], '|', oldap.get(s['key']), '->', s.get('api'))
