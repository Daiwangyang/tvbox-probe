import json, re
from collections import Counter

my = json.load(open('my.json', encoding='utf-8'))
sites = my.get('sites', [])
print('total', len(sites))
print('types', Counter(s.get('type') for s in sites))
strict = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
print('strict direct', len(strict))
print('strict with ~', sum(1 for s in strict if '~' in s.get('name', '')))
print('strict no ~', sum(1 for s in strict if '~' not in s.get('name', '')))
print('all with ~', [s.get('name') for s in sites if '~' in s.get('name', '')])
print('first 8:')
for s in sites[:8]:
    print('  ', s.get('type'), '|', s.get('name'), '|', s.get('api'))
print('top-level keys', list(my.keys()))

old = json.load(open('bak20261228_0000_my.json', encoding='utf-8'))
oldsites = old.get('sites', [])
print('old total', len(oldsites))
oldkeys = {s.get('key') for s in oldsites}
newkeys = {s.get('key') for s in sites}
print('removed keys', oldkeys - newkeys)
print('added keys', newkeys - oldkeys)
oldapi = {s['key']: s.get('api') for s in oldsites}
for s in sites:
    if s['key'] in oldapi and oldapi[s['key']] != s.get('api'):
        print('API CHANGED', s['key'], oldapi[s['key']], '->', s.get('api'))
oldnames = {s['key']: s.get('name') for s in oldsites}
for s in sites:
    k = s['key']
    if k in oldnames:
        on = re.sub(r'\d+ms~?', '', oldnames[k])
        nn = re.sub(r'\d+ms~?', '', s['name'])
        if on != nn:
            print('NAME DIFF', k, oldnames[k], '->', s['name'])
for k in ['lives', 'parses', 'spider', 'flags', 'rules', 'wallpaper', 'doh', 'ads', 'brand']:
    if k in my or k in old:
        print('FIELD', k, 'EQUAL' if my.get(k) == old.get(k) else 'DIFF')

st = json.load(open('build_state.json', encoding='utf-8'))
vals = list(st.values()) if isinstance(st, dict) else st
for k, v in (st.items() if isinstance(st, dict) else []):
    if isinstance(v, dict) and v.get('fail'):
        print('STATE FAIL', k, v)
print('first 5', [s['name'] for s in sites[:5]])
print('last 5', [(s['name'], s['type']) for s in sites[-5:]])
# fastest/slowest among type 0 direct measured without ~
direct_named = [s for s in strict if '~' not in s.get('name', '')]
def ms(s):
    m = re.search(r'(\d+)ms', s.get('name', ''))
    return int(m.group(1)) if m else -1
ds = sorted([(ms(s), s['name']) for s in direct_named if ms(s) > 0])
print('fastest 3', ds[:3])
print('slowest 3 (all type0 incl ~)', sorted([(ms(s), s['name']) for s in strict if ms(s) > 0], reverse=True)[:5])
print('md5', __import__('hashlib').md5(open('my.json', 'rb').read()).hexdigest())
