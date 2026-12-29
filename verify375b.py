import json
a = json.load(open('my.json', encoding='utf-8'))
b = json.load(open('bak20261229_1200_my.json', encoding='utf-8'))
for k in ['parses', 'flags', 'lives', 'spider']:
    print(k, 'EQUAL' if a.get(k) == b.get(k) else 'DIFF')
ks = json.load(open('build_state.json', encoding='utf-8'))
kb = json.load(open('bak20261229_1200_build_state.json', encoding='utf-8'))
print('state keys old/new', len(kb), len(ks), 'same set' if set(ks) == set(kb) else ('added ' + str(set(ks) - set(kb)) + ' removed ' + str(set(kb) - set(ks))))
r = json.load(open('rank.json', encoding='utf-8'))
print('rank type', type(r).__name__, 'len', len(r))
