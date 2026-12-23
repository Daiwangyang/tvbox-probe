import json

d = json.load(open('my.json', encoding='utf-8'))
sites = d['sites']
direct = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http')
          and 'cf.ddngo.space' not in s.get('api', '')]
print('total sites:', len(sites))
print('strict direct:', len(direct))
for s in direct:
    print('  ', s['name'], s['api'])
print('type counts:', {t: sum(1 for s in sites if s.get('type') == t) for t in sorted({s.get('type') for s in sites})})
print('first 6:', [s['name'] for s in sites[:6]])
print('tilde:', [s['name'] for s in sites if '~' in s.get('name', '')])
print('non-csp:', [s['name'] for s in sites if not str(s.get('api', '')).startswith('csp_')])

prev = json.load(open('bak20261221_0600_my.json', encoding='utf-8'))
pk = [s.get('key') for s in prev['sites']]
nk = [s.get('key') for s in sites]
print('keys same set:', set(pk) == set(nk), 'only_old:', set(pk) - set(nk), 'only_new:', set(nk) - set(pk))
for k in ['parses', 'flags', 'lives']:
    print(k, 'equal:', prev.get(k) == d.get(k))
print('spider equal:', prev.get('spider') == d.get('spider'))

st = json.load(open('build_state.json', encoding='utf-8'))
print('state entries:', len(st), 'fail>0:', {k: v['fail'] for k, v in st.items() if v.get('fail')})
st0 = json.load(open('bak20261221_0600_build_state.json', encoding='utf-8'))
print('state only_old:', set(st0) - set(st), 'only_new:', set(st) - set(st0))
for k in sorted(st):
    if st.get(k) != st0.get(k):
        print('  diff', st[k]['api'], 'old ms', st0.get(k, {}).get('ms'), 'new ms', st[k]['ms'],
              'raw', st[k].get('raw'), 'fail', st[k].get('fail'))
