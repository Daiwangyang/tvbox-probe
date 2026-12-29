import json
from collections import Counter

my = json.load(open('my.json', encoding='utf-8'))
sites = my.get('sites', [])
print("total sites:", len(sites), "top keys:", list(my.keys())[:10])
print("type counts:", Counter(s.get('type') for s in sites))
direct = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s.get('api', '')]
print("strict direct:", len(direct))
for s in sites[:8]:
    print(" ", s.get('name'), s.get('type'), s.get('api'))
print("---names with ~:")
for s in sites:
    if '~' in s.get('name', ''):
        print("  ", s['name'], s.get('api'))
old = json.load(open('bak20261229_1200_my.json', encoding='utf-8'))['sites']
oldk = [s['key'] for s in old]
newk = [s['key'] for s in sites]
print("old count", len(old), "removed:", set(oldk) - set(newk), "added:", set(newk) - set(oldk))
oldmap = {s['key']: s for s in old}
api_ch = [(s['key'], oldmap[s['key']].get('api'), s['api']) for s in sites if s['key'] in oldmap and oldmap[s['key']].get('api') != s['api']]
print("api changes:", len(api_ch))
for c in api_ch:
    print("  ", c)
old_order = [s['name'] for s in old if s.get('type') == 0]
new_order = [s['name'] for s in sites if s.get('type') == 0]
print("type0 count old/new:", len(old_order), len(new_order))
print("old order:", old_order)
print("new order:", new_order)
st = json.load(open('build_state.json', encoding='utf-8'))
print("state entries:", len(st))
print("state fail>0:")
for k, v in st.items():
    if isinstance(v, dict) and v.get('fail'):
        print("  ", k, v)
