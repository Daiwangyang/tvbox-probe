import json, hashlib
old = json.load(open('bak20261223_2100_my.bak', encoding='utf-8'))['sites']
new = json.load(open('my.json', encoding='utf-8'))['sites']
print('old', len(old), 'new', len(new))
print('old ~:', [s['name'] for s in old if '~' in s['name']])
print('new ~:', [s['name'] for s in new if '~' in s['name']])
st = json.load(open('build_state.json', encoding='utf-8'))
print('state entries', len(st))
for k, v in st.items():
    print(' ', k[:70], type(v).__name__, (len(v) if hasattr(v, '__len__') else v), (v[-1] if isinstance(v, list) else v) if isinstance(v, list) else v)
r = json.load(open('rank.json', encoding='utf-8'))
okr = [x for x in r if x.get('ok') and x.get('total', 0) > 0 and x.get('search_hits', 0) > 0]
listonly = [x for x in r if x.get('ms', -1) > 0 and not (x.get('search_hits', 0) > 0)]
dead = [x for x in r if x.get('ms', -1) < 0]
print('rank total', len(r), 'ok', len(okr), 'listonly', len(listonly), 'dead', len(dead))
print('direct order:')
for s in new[:26]:
    print(' ', s['name'], s.get('type', 0), s['api'][:60])
print('type3 count', sum(1 for s in new if s.get('type', 0) == 3))
print('hash my.json', hashlib.md5(open('my.json', 'rb').read()).hexdigest()[:8])
