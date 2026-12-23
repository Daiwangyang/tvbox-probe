import json
my = json.load(open('my.json', encoding='utf-8'))
prev = json.load(open('bak20261223_0000_my.json', encoding='utf-8'))
old_desk = json.load(open('bak20261223_0000_desktop.json', encoding='utf-8'))
rank = json.load(open('rank.json', encoding='utf-8'))
st = json.load(open('build_state.json', encoding='utf-8'))
sites = my['sites']
direct = [s for s in sites if s.get('type') == 0
          and str(s.get('api', '')).startswith('http')
          and 'cf.ddngo.space' not in s.get('api', '')]
print('total sites', len(sites))
print('strict direct', len(direct))
print('by type', {t: sum(1 for s in sites if s.get('type') == t)
                  for t in sorted({s.get('type') for s in sites})})
print('first 5:', [s['name'] for s in sites[:5]])
print('direct names:', [s['name'] for s in direct])
print('tilde:', [s['name'] for s in sites if '~' in s['name']])
print('state entries', len(st),
      'fails:', {k: v['fail'] for k, v in st.items() if v.get('fail')})
ok = [r for r in rank if r.get('ok')]
reach = [r for r in rank if r.get('ms', -1) > 0]
print('rank seeds', len(rank), 'ok', len(ok), 'reach(ms>0)', len(reach),
      'all-fail', sum(1 for r in rank if r.get('ms', -1) < 0),
      'list-only', sum(1 for r in rank if r.get('ms', -1) > 0 and not r.get('ok')))
print('fake-search rows:', [(r['api'], r.get('search_hits'), r.get('total'))
                            for r in ok if r.get('search_hits', 0) >= 0.9 * r.get('total', 1)])
pk = {s['key'] for s in prev['sites']}
nk = {s['key'] for s in sites}
print('key added', nk - pk, 'removed', pk - nk)
for f in ['parses', 'flags', 'lives', 'spider']:
    print(f, 'EQUAL' if my.get(f) == prev.get(f) else 'DIFF')
po = {s['key']: s['api'] for s in prev['sites']}
print('api changes', [(s['key'], po.get(s['key']), '->', s['api'])
                      for s in sites if s['key'] in po and po[s['key']] != s['api']])
print('desktop sites', len(old_desk['sites']), '->', len(json.load(open('desktop.json', encoding='utf-8'))['sites']))
json.load(open('my.json', encoding='utf-8'))
print('json ok')
