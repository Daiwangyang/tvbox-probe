import json, hashlib

my = json.load(open('my.json', encoding='utf-8'))
b = json.load(open('bak20261225_0000_my.json', encoding='utf-8'))
st = json.load(open('build_state.json', encoding='utf-8'))
rank = json.load(open('rank.json', encoding='utf-8'))

print('top keys:', list(my.keys()))
sites = my['sites']
print('sites:', len(sites))
type0 = [s for s in sites if s.get('type') == 0]
direct = [s for s in type0 if str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in str(s.get('api', ''))]
print('type0:', len(type0), 'strict direct:', len(direct))
print('--- type0 all ---')
for s in type0:
    api = str(s.get('api', ''))
    print('  ', s.get('name'), '| type', s.get('type'), '|', api[:75], '| CF' if 'cf.ddngo.space' in api else '')
print('--- type3 count ---', sum(1 for s in sites if s.get('type') == 3))

for k in ['parses', 'flags', 'lives', 'spider', 'rules', 'wallpaper', 'doh', 'ads']:
    if k in my or k in b:
        print('PRESERVE', k, 'EQUAL' if my.get(k) == b.get(k) else 'DIFF', 'present' if k in my else 'absent')

print('--- state ---')
print('type', type(st).__name__, 'len', len(st))
if isinstance(st, dict):
    ks = list(st.keys())
    print('keys sample', ks[:3])
    fails = {k: v for k, v in st.items() if isinstance(v, dict) and v.get('fail')}
    print('fail entries:', len(fails))
    for k, v in fails.items():
        print('  FAIL', k, str(v)[:220])
    print('sample entry:', json.dumps(st[ks[0]], ensure_ascii=False)[:300])

def keyof(s):
    return (s.get('key') or s.get('api') or s.get('name'))

ks_my = set(keyof(s) for s in sites)
ks_b = set(keyof(s) for s in b['sites'])
print('keys removed:', len(ks_b - ks_my))
for x in sorted(ks_b - ks_my): print('  -', str(x)[:120])
print('keys added:', len(ks_my - ks_b))
for x in sorted(ks_my - ks_b): print('  +', str(x)[:120])
print('prev type0:', len([s for s in b['sites'] if s.get('type') == 0]))
# api diffs for type0
bmap = {keyof(s): s for s in b['sites']}
amap = {keyof(s): s for s in sites}
print('--- name/api changed among common keys ---')
for k in sorted(ks_my & ks_b):
    if amap[k].get('api') != bmap[k].get('api') or amap[k].get('name') != bmap[k].get('name'):
        print('  ', bmap[k].get('name'), '->', amap[k].get('name'), '|', str(bmap[k].get('api'))[:60], '=>', str(amap[k].get('api'))[:60])

print('--- rank stats ---')
ok = [r for r in rank if r.get('ok')]
print('rank total', len(rank), 'ok', len(ok))
full_fail = [r for r in rank if not r.get('ok') and r.get('ms', -1) < 0]
list_only = [r for r in rank if r.get('ok') and not r.get('search_hits')]
print('full fail:', len(full_fail), 'list_only(search=0):', len(list_only))
print('my md5', hashlib.md5(open('my.json', 'rb').read()).hexdigest())
