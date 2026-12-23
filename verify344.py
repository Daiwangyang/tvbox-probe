import json

my = json.load(open('my.json', encoding='utf-8'))
bak = json.load(open('bak20261222_2100_my.json', encoding='utf-8'))
sites = my.get('sites', [])
print('sites total:', len(sites))
d = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
print('strict direct:', len(d))
dall = [s for s in sites if s.get('type') == 0]
print('type0 total:', len(dall))
for s in dall:
    print('  ', s.get('key', '')[:10], s.get('name', ''), '|', s.get('api', '')[:80])
print('top5 names:', [s['name'] for s in sites[:5]])
for k in ['parses', 'flags', 'lives', 'spider', 'rules', 'wallpaper', 'doh', 'ads']:
    print(k, 'EQUAL' if my.get(k) == bak.get(k) else 'DIFF ' + k)
ks_new = [s.get('key') for s in sites]
ks_old = [s.get('key') for s in bak.get('sites', [])]
print('added keys:', set(ks_new) - set(ks_old), 'removed keys:', set(ks_old) - set(ks_new))
print('tilde names:', [s['name'] for s in sites if '~' in s.get('name', '')])
m_old = {s.get('key'): s for s in bak.get('sites', [])}
for s in sites:
    o = m_old.get(s.get('key'))
    if o and o.get('api') != s.get('api'):
        print('API CHG:', o['name'], o.get('api')[:60], '->', s.get('api')[:60])
st = json.load(open('build_state.json', encoding='utf-8'))


def find_fail(o, path=''):
    if isinstance(o, dict):
        if o.get('fail'):
            print('FAIL:', path, o.get('fail'))
        for k, v in o.items():
            find_fail(v, path + '/' + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            find_fail(v, path + '[' + str(i) + ']')


find_fail(st)
print('state top keys:', list(st.keys())[:12] if isinstance(st, dict) else len(st))
