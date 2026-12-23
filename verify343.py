import json
from collections import Counter

my = json.load(open('my.json', encoding='utf-8'))
sites = my.get('sites', [])
print('total sites:', len(sites))
direct = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in str(s.get('api', ''))]
print('strict direct:', len(direct))
print('type counts:', Counter(s.get('type') for s in sites))
for i, s in enumerate(sites[:16]):
    print(i + 1, s.get('key'), s.get('name'), s.get('api'))
print('--- ~ names ---')
for s in sites:
    if '~' in str(s.get('name', '')):
        print(' ', s.get('key'), s.get('name'), s.get('api'))

old = json.load(open('bak20261222_1800_my.json', encoding='utf-8'))
oldsites = old.get('sites', [])
ok = {s.get('key') for s in oldsites}
nk = {s.get('key') for s in sites}
print('added keys:', [(s.get('key'), s.get('name')) for s in sites if s.get('key') not in ok])
print('removed keys:', [(s.get('key'), s.get('name')) for s in oldsites if s.get('key') not in nk])
om = {s.get('key'): s.get('api') for s in oldsites}
print('api changes:', [(s.get('key'), om.get(s.get('key')), s.get('api')) for s in sites if s.get('key') in om and om[s.get('key')] != s.get('api')])
for f in ('lives', 'parses', 'spider', 'flags', 'rules', 'wallpaper'):
    if f in my or f in old:
        print(f, 'same:', my.get(f) == old.get(f))

st = json.load(open('build_state.json', encoding='utf-8'))
print('state type:', type(st).__name__, 'len:', len(st))
if isinstance(st, dict):
    fails = [(k, v.get('fail')) for k, v in st.items() if isinstance(v, dict) and v.get('fail')]
    print('state fails:', fails)
