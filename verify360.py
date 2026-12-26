import json
m=json.load(open('my.json',encoding='utf-8'))
b=json.load(open('bak20261225_0600_my.json',encoding='utf-8'))
old=json.load(open('bak20261225_0600_build_state.json',encoding='utf-8'))
new=json.load(open('build_state.json',encoding='utf-8'))
sites=m.get('sites',[])
print('total sites:',len(sites))
strict=[s for s in sites if s.get('type')==0 and str(s.get('api','')).startswith('http') and 'cf.ddngo.space' not in str(s.get('api',''))]
print('strict direct:',len(strict))
print('type counts:',{t:sum(1 for s in sites if s.get('type')==t) for t in {s.get('type') for s in sites}})
print('degraded(~):',[s['name'] for s in sites if s['name'].endswith('~')])
print('first 6:',[s['name'] for s in sites[:6]])
withms=[s for s in sites if 'ms' in s['name'] and not s['name'].endswith('~')]
print('with ms non-~:',len(withms))
print('slowest 3 with ms non-~:',[s['name'] for s in withms[-3:]])
print('last 3 sites overall:',[s['name'] for s in sites[-3:]])
ok_old=set(old.keys()) if isinstance(old,dict) else set()
ok_new=set(new.keys()) if isinstance(new,dict) else set()
print('state type:',type(new).__name__, 'old entries',len(ok_old),'new entries',len(ok_new))
print('removed state keys:',sorted(ok_old-ok_new))
print('added state keys:',sorted(ok_new-ok_old))
def keys(x): return {(s.get('key'),s.get('name')) for s in x.get('sites',[])}
ko,kn=keys(b),keys(m)
print('site keys removed:',sorted(ko-kn)[:10])
print('site keys added:',sorted(kn-ko)[:10])
print('prev type0:',[s['name'] for s in b.get('sites',[]) if s.get('type')==0])
# check build.py protected sections equal to backup
import re
src_new=open('build.py',encoding='utf-8').read()
src_old=open('bak20261225_0600_build.py',encoding='utf-8').read()
print('build.py unchanged:', src_new==src_old)
for name in ['BRAND','FIXED','lives','parses','spider']:
    a=re.search(name+r'\s*=',src_new)
    print(name,'present:',bool(a))
# verify protected fields in my.json equal backup
for k in ['lives','parses','spider','flags','rules','wallpaper','doh','ads']:
    if k in m or k in b:
        print('field',k,'EQUAL' if m.get(k)==b.get(k) else 'DIFF')
# state failures
if isinstance(new,dict):
    fails=[(k,v) for k,v in new.items() if isinstance(v,dict) and v.get('fail',0)]
    print('state fail>0:',fails[:10])
