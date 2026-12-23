import json, re
new = json.load(open('my.json', encoding='utf-8'))
old = json.load(open('bak20261221_1200_my.json', encoding='utf-8'))
def norm(s):
    return (re.sub(r'·\d+ms~?$', '', s.get('name', '')), s.get('api'), s.get('type'), s.get('key'))
ns = [norm(s) for s in new['sites']]
os_ = [norm(s) for s in old['sites']]
print('same stations (name-stripped, api, type, key):', set(ns) == set(os_), len(ns), len(os_))
print('added:', [x for x in ns if x not in os_])
print('removed:', [x for x in os_ if x not in ns])

st = json.load(open('build_state.json', encoding='utf-8'))
print('state type:', type(st), 'len:', len(st))
for k, v in st.items():
    if isinstance(v, dict):
        print(' ', k, v)
    else:
        print(' ', k, v)
