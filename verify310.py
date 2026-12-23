import json
my = json.load(open('my.json', encoding='utf-8'))
bak = json.load(open('bak20261218_1500_my.json', encoding='utf-8'))
st = json.load(open('build_state.json', encoding='utf-8'))
stprev = json.load(open('bak20261218_1500_build_state.json', encoding='utf-8'))
sites = my['sites']
strict = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
type0 = [s for s in sites if s.get('type') == 0]
print('total sites', len(sites), 'type0', len(type0), 'strict_direct', len(strict))
print('stale(~):', [s['name'] for s in sites if '~' in s['name']])
print('first5:', [(s['name'], s['api']) for s in sites[:5]])
print('strict names:', [s['name'] for s in strict])
oldk = {s['key']: s for s in bak['sites']}
newk = {s['key']: s for s in sites}
print('keys old/new', len(oldk), len(newk),
      'added', [newk[k]['name'] for k in newk if k not in oldk],
      'removed', [oldk[k]['name'] for k in oldk if k not in newk])
sw = []
for k in newk:
    if k in oldk and oldk[k]['api'] != newk[k]['api']:
        sw.append((newk[k]['name'], oldk[k]['api'], '->', newk[k]['api']))
print('api changed:', sw)
for f in ['flags', 'lives', 'parses', 'spider']:
    print(f, 'EQUAL' if my.get(f) == bak.get(f) else 'DIFF', len(my.get(f) or []))
print('state entries', len(st), 'prev', len(stprev))
print('state fail>0:', {k: v['fail'] for k, v in st.items() if v.get('fail', 0) > 0})
print('state added', set(st) - set(stprev), 'removed', set(stprev) - set(st))
print('doc keys', list(my.keys()))
