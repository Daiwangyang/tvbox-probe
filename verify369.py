import json

my = json.load(open('my.json', encoding='utf-8'))
prev = json.load(open('bak20261228_1800_my.json', encoding='utf-8'))
st = json.load(open('build_state.json', encoding='utf-8'))
pst = json.load(open('bak20261228_1800_build_state.json', encoding='utf-8'))

print('my top keys:', list(my.keys()))
sites = my.get('sites', [])
print('sites:', len(sites), ' prev:', len(prev.get('sites', [])))

def strict(s):
    api = str(s.get('api', ''))
    return s.get('type') == 0 and api.startswith('http') and 'cf.ddngo.space' not in api

strict_list = [s for s in sites if strict(s)]
print('strict direct:', len(strict_list))
print('type0:', len([s for s in sites if s.get('type') == 0]),
      'type3:', len([s for s in sites if s.get('type') == 3]))
print('--- first 10 ---')
for i, s in enumerate(sites[:10]):
    print(i + 1, s.get('type'), s.get('name'), '|', str(s.get('api', ''))[:60])
t0s = [s for s in sites if s.get('type') == 0]
print('--- last 8 type0 ---')
for s in t0s[-8:]:
    print(' ', s.get('name'), '|', str(s.get('api', ''))[:50])

k_my = {s.get('key'): s for s in sites}
k_pv = {s.get('key'): s for s in prev.get('sites', [])}
print('keys added:', [(k, k_my[k].get('name')) for k in k_my if k not in k_pv])
print('keys removed:', [(k, k_pv[k].get('name')) for k in k_pv if k not in k_my])

print('--- state (new) ---')
print(json.dumps(st, ensure_ascii=False, indent=1)[:4000])
print('--- state (prev) ---')
print(json.dumps(pst, ensure_ascii=False, indent=1)[:4000])
