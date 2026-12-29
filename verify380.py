import json, hashlib, re

my = json.load(open("my.json", encoding="utf-8"))
bak = json.load(open("bak20261230_0300_my.json", encoding="utf-8"))
sites = my["sites"]

direct = [s for s in sites if str(s.get("type")) == "0" and str(s.get("api", "")).startswith("http") and "cf.ddngo.space" not in s.get("api", "")]
print("total sites:", len(sites))
print("type counts:", {t: sum(1 for s in sites if str(s.get("type")) == t) for t in sorted({str(s.get("type")) for s in sites})})
print("strict direct (type0+http+non-cf):", len(direct))

print("\n--- direct/type0 stations in order ---")
for i, s in enumerate(sites):
    if str(s.get("type")) == "0":
        print(f"{i+1:3d}. {s.get('name')} | type={s.get('type')} | api={s.get('api')}")

print("\n--- with ~ ---")
for s in sites:
    if "~" in str(s.get("name", "")):
        print("  DEGRADED:", s.get("name"), s.get("api"))

print("\n--- first 5 ---")
for s in sites[:5]:
    print(" ", s.get("name"))

print("\n--- removed vs backup ---")
bk = {(s.get("name"), s.get("api")) for s in bak["sites"]}
nk = {(s.get("name"), s.get("api")) for s in sites}
print("removed:", sorted(x[0] for x in bk - nk))
print("added:", sorted(x[0] for x in nk - bk))
print("key count bak/new:", len(bak["sites"]), len(sites))

# field equivalence checks
for k in ["lives", "parses", "flags", "spider", "rules", "wallpaper", "doh", "ads"]:
    if k in my or k in bak:
        print(f"{k}: EQUAL" if my.get(k) == bak.get(k) else f"{k}: DIFF")

print("md5 my.json:", hashlib.md5(open("my.json", "rb").read()).hexdigest())

st = json.load(open("build_state.json", encoding="utf-8"))
print("\nstate entries:", len(st) if isinstance(st, dict) else len(st))
fails = []
items = st.items() if isinstance(st, dict) else enumerate(st)
for k, v in items:
    if isinstance(v, dict):
        f = v.get("fail", 0)
        if f:
            fails.append((k, f, v.get("name") or v.get("ms")))
print("fail>0 entries:", fails)
