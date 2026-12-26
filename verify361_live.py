import json, re, hashlib, sys
from pathlib import Path

p = Path('verify361_my.json')
b = p.read_bytes()
print('bytes:', len(b), 'md5:', hashlib.md5(b).hexdigest()[:8])
d = json.loads(b.decode('utf-8'))
s = d.get('sites', [])
print('sites:', len(s))
for x in s[:5]:
    print('  ', x.get('name'), '| ms mark:', bool(re.search(r'\d+ms', x.get('name', ''))))
local = Path('my.json').read_bytes()
print('matches local my.json:', hashlib.md5(b).hexdigest() == hashlib.md5(local).hexdigest())
