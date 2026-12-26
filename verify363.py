import json, re

old = json.load(open('bak20261227_0000_my.json', encoding='utf-8'))
new = json.load(open('my.json', encoding='utf-8'))
for k in ('lives', 'parses', 'spider', 'flags', 'rules', 'wallpaper', 'doh', 'ads'):
    if k in old or k in new:
        print(k, 'EQUAL' if old.get(k) == new.get(k) else 'DIFF')

def base(n):
    n = re.sub(r'~?\d+ms~?$', '', n)
    return n

on = [s.get('name') for s in old['sites']]
nn = [s.get('name') for s in new['sites']]
print('old n', len(on), 'new n', len(nn))
obs = [base(x) for x in on]
nbs = [base(x) for x in nn]
print('removed:', [x for x in obs if x not in nbs])
print('added:', [x for x in nbs if x not in obs])

st = json.load(open('build_state.json', encoding='utf-8'))
olds = json.load(open('bak20261227_0000_build_state.json', encoding='utf-8'))
print('old state n', len(olds), 'new state n', len(st))
for k, v in st.items():
    if isinstance(v, dict):
        if v.get('fail'):
            print('FAIL', k, v.get('fail'))
print('state keys removed:', [k for k in olds if k not in st])
print('state keys added:', [k for k in st if k not in olds])

oa = {base(s['name']): s['api'] for s in old['sites'] if s.get('type') == 0}
na = {base(s['name']): s['api'] for s in new['sites'] if s.get('type') == 0}
for k in na:
    if k in oa and oa[k] != na[k]:
        print('API CHG', k, oa[k], '->', na[k])
