import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
my = json.load(open('my.json', encoding='utf-8'))
old = json.load(open('bak20261229_0300_my.json', encoding='utf-8'))
st = json.load(open('build_state.json', encoding='utf-8'))
sites = my.get('sites', [])
print('sites total:', len(sites))
strict = [s for s in sites if s.get('type', 0) == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
print('strict direct count:', len(strict))
print('type counts:', {t: sum(1 for s in sites if s.get('type', 0) == t) for t in sorted(set(s.get('type', 0) for s in sites))})
print('first 8:')
for s in sites[:8]:
    print('  ', s.get('type'), s.get('name'), '|', (s.get('api') or '')[:70])
print('degraded(~):', [(s.get('name'), (s.get('api') or '')[:60]) for s in sites if '~' in (s.get('name') or '')])
oldkeys = {s.get('key') for s in old.get('sites', [])}
newkeys = {s.get('key') for s in sites}
print('old count', len(old.get('sites', [])), 'removed keys:', oldkeys - newkeys)
print('added keys:', newkeys - oldkeys)
oldapi = {(s.get('api') or '') for s in old['sites']}
newapi = {(s.get('api') or '') for s in sites}
print('api removed:', oldapi - newapi)
print('api added:', newapi - oldapi)
for field in ('lives', 'parses', 'flags', 'spider', 'rules', 'wallpaper', 'doh', 'ads'):
    print(field, 'EQUAL' if my.get(field) == old.get(field) else 'DIFF')
print('state entries:', len(st))
for k, v in (st.items() if isinstance(st, dict) else []):
    if isinstance(v, dict) and v.get('fail'):
        print('  state fail:', k[:70], json.dumps(v, ensure_ascii=False))
