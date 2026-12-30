import json, hashlib, sys
new = json.load(open('my.json', encoding='utf-8'))
old = json.load(open('bak20261230_1200_my.json', encoding='utf-8'))
st = json.load(open('build_state.json', encoding='utf-8'))

print('md5 my.json:', hashlib.md5(open('my.json', 'rb').read()).hexdigest()[:8])
print('top keys:', list(new.keys()) if isinstance(new, dict) else 'list')
sites = new.get('sites', new if isinstance(new, list) else [])
old_sites = old.get('sites', old if isinstance(old, list) else [])
print('new sites:', len(sites), '| old sites:', len(old_sites))
print('site keys:', list(sites[0].keys()))

def api(s):
    return str(s.get('api', ''))

def is_direct(s):
    return s.get('type') == 0 and api(s).startswith('http') and 'cf.ddngo.space' not in api(s)

d = [s for s in sites if is_direct(s)]
t0 = [s for s in sites if s.get('type') == 0]
from collections import Counter
print('STRICT DIRECT:', len(d))
print('type0:', len(t0), '| types:', dict(Counter(s.get('type') for s in sites)))
print('cf relay type0:', [s.get('name') for s in t0 if 'cf.ddngo.space' in api(s)])
print('tilde sites:', [s.get('name') for s in sites if '~' in str(s.get('name', ''))])
print('first8:', [s.get('name') for s in sites[:8]])
print('last5:', [s.get('name') for s in sites[-5:]])

if isinstance(st, dict):
    print('state keys:', len(st))
    fails = [(k, v) for k, v in st.items() if isinstance(v, dict) and (v.get('fail') or 0) > 0]
    print('state fail>0:', fails)
else:
    print('state type:', type(st), len(st))

for fn in ['parses', 'flags', 'lives', 'spider', 'rules', 'wallpaper', 'doh', 'ads']:
    a = new.get(fn); b = old.get(fn)
    if a is None and b is None:
        continue
    print(fn, 'EQUAL' if a == b else 'DIFF')

def key(s):
    return s.get('key') or s.get('name')
on = {key(s): s for s in old_sites}
nn = {key(s): s for s in sites}
print('added keys:', [(k, nn[k].get('name')) for k in nn if k not in on])
print('removed keys:', [(k, on[k].get('name')) for k in on if k not in nn])
changed = []
for k in nn:
    if k in on and (nn[k].get('api') != on[k].get('api') or nn[k].get('name') != on[k].get('name')):
        changed.append((on[k].get('name'), '->', nn[k].get('name'), '|', on[k].get('api'), '->', nn[k].get('api')))
print('changed name/api count:', len(changed))
for c in changed:
    print('  ', c)
print('build.py md5:', hashlib.md5(open('build.py', 'rb').read()).hexdigest())
