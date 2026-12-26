import json, hashlib
from pathlib import Path

root = Path('.')
my = json.loads((root / 'my.json').read_text(encoding='utf-8'))
old = json.loads((root / 'bak20261226_1910_my.json').read_text(encoding='utf-8'))
state = json.loads((root / 'build_state.json').read_text(encoding='utf-8'))
oldstate = json.loads((root / 'bak20261226_1910_build_state.json').read_text(encoding='utf-8'))
rank = json.loads((root / 'rank.json').read_text(encoding='utf-8'))
sites = my['sites']
print('sites total:', len(sites), 'md5:', hashlib.md5((root / 'my.json').read_bytes()).hexdigest()[:8])
strict = [s for s in sites if s.get('type') == 0 and str(s.get('api', '')).startswith('http') and 'cf.ddngo.space' not in s['api']]
print('strict direct (type0+http+non-cf):', len(strict))
stale_direct = [s['name'] for s in strict if s['name'].endswith('~')]
print('strict direct with ~:', stale_direct)
print('strict direct without ~:', len(strict) - len(stale_direct))
for s in sites[:8]:
    print('  top:', s['name'], s.get('type'), s.get('api'))
t0 = [s for s in sites if s.get('type') == 0]
print('type0 count:', len(t0))
print('last 4 type0:', [s['name'] for s in t0[-4:]])
print('type3 count:', sum(1 for s in sites if s.get('type') == 3))
print('tilde sites:', [s['name'] for s in sites if s['name'].endswith('~')])
for k in ('parses', 'flags', 'lives', 'spider'):
    print(k, 'EQUAL' if my.get(k) == old.get(k) else 'DIFF', 'len', len(my.get(k)) if isinstance(my.get(k), list) else 'obj')
ok = {s['key']: s for s in old['sites']}
nk = {s['key']: s for s in sites}
print('keys removed:', [ok[k]['name'] for k in ok if k not in nk])
print('keys added:', [nk[k]['name'] for k in nk if k not in ok])
print('api changed:', [(ok[k]['name'], nk[k]['name']) for k in ok if k in nk and ok[k]['api'] != nk[k]['api']])
print('state entries:', len(state), 'old:', len(oldstate))
print('state fail>0:', {k.split('//')[-1]: v.get('fail') for k, v in state.items() if v.get('fail', 0) > 0})
print('state keys removed:', [k for k in oldstate if k not in state])
print('new state keys:', [k for k in state if k not in oldstate])
rok = [r for r in rank if r.get('ok')]
rfail = [r for r in rank if r.get('ms', -1) < 0]
rlist = [r for r in rank if r.get('ms', -1) >= 0 and not r.get('ok')]
print('rank total:', len(rank), 'ok:', len(rok), 'all-fail:', len(rfail), 'list-only:', len(rlist))
print('rank all-fail apis:', [r['api'].split('/')[2] for r in rfail])
print('rank list-only apis:', [(r['api'].split('/')[2], r['ms']) for r in rlist])
print('build.py unchanged:', (root / 'build.py').read_bytes() == (root / 'bak20261226_1910_build.py').read_bytes())
# state hist
for k, v in state.items():
    if 'guangsu' in k or 'hongniu' in k or 'huya' in k or 'lzi' in k or 'jyzy' in k or '360' in k or 'wujin' in k or 'jinying' in k:
        print('hist', k.split('//')[-1], v.get('hist'), 'ms', v.get('ms'), 'fail', v.get('fail'))
