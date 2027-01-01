# -*- coding: utf-8 -*-
import json, sys, os, hashlib
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
base = r'C:\Users\Administrator\WorkBuddy\2026-10-31-11-40-37\tvbox-probe'
os.chdir(base)
my = json.load(open('my.json', encoding='utf-8'))
bak = json.load(open('bak20270101_0918_my.json', encoding='utf-8'))
st = json.load(open('build_state.json', encoding='utf-8'))
stb = json.load(open('bak20270101_0918_build_state.json', encoding='utf-8'))

sites = my['sites'] if isinstance(my, dict) and 'sites' in my else my
print('top keys:', list(my.keys()) if isinstance(my, dict) else 'list')
for k in my:
    if k != 'sites':
        print('  other key:', k, 'same as bak:', my[k] == bak.get(k))

def is_strict(s):
    return s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in str(s.get('api', ''))

strict = [s for s in sites if is_strict(s)]
print('total sites:', len(sites))
print('strict direct (type0+http+non-cf):', len(strict))
print('types:', Counter(s.get('type') for s in sites))
print('--- strict direct list ---')
for s in strict:
    print('  ', s.get('name'), '|', s.get('api'))
print('--- first 8 sites ---')
for s in sites[:8]:
    print('  ', s.get('name'), '| type', s.get('type'), '|', s.get('api', '')[:70])
print('--- last 5 type0 sites ---')
t0 = [s for s in sites if s.get('type') == 0]
for s in t0[-5:]:
    print('  ', s.get('name'), '|', s.get('api', '')[:70])
print('--- ~ sites ---')
for s in sites:
    if '~' in s.get('name', ''):
        print('  ', s.get('name'), '| type', s.get('type'))
print('--- fastest/slowest with ms ---')
withm = [s for s in sites if 'ms' in s.get('name', '')]
print('name has ms count:', len(withm))
for s in withm[:3]:
    print('  FAST', s.get('name'))
for s in withm[-6:]:
    print('  SLOW/END', s.get('name'))

print('--- state keys', len(st), 'vs bak', len(stb))
newk = set(st) - set(stb)
gonek = set(stb) - set(st)
print('new keys:', newk, 'gone keys:', gonek)
elim = [k for k in st if st[k].get('fail', 0) >= 3]
print('eliminated (fail>=3):', elim)
print('fail>0:', {k: st[k].get('fail') for k in st if st[k].get('fail', 0) > 0})
print('state sample:', json.dumps(list(st.items())[0], ensure_ascii=False)[:500])

def g(d, label):
    if isinstance(d, dict) and label in d:
        return d[label]
    return None
for label in ['lives', 'parses', 'spider', 'flags', 'wallpaper', 'doh', 'ads', 'rules']:
    a = g(my, label)
    b = g(bak, label)
    print(f'{label}: present={a is not None}, equal_to_bak={a == b}')
print('my md5:', hashlib.md5(open('my.json', 'rb').read()).hexdigest())
print('build.py md5:', hashlib.md5(open('build.py', 'rb').read()).hexdigest())
