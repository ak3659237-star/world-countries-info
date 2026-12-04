import urllib.request, json

pop_map = {}
try:
    purl = "https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?format=json&per_page=20000&MRV=1"
    preq = urllib.request.Request(purl, headers={"User-Agent": "Mozilla/5.0"})
    pdata = json.loads(urllib.request.urlopen(preq, timeout=25).read().decode("utf-8"))
    prows = pdata[1] if isinstance(pdata, list) and len(pdata) > 1 and isinstance(pdata[1], list) else []
    for row in prows:
        if not isinstance(row, dict):
            continue
        cobj = row.get("country") if isinstance(row.get("country"), dict) else {}
        cid = str(cobj.get("id") or "").strip().upper()
        val = row.get("value")
        if cid and isinstance(val, (int, float)):
            pop_map[cid] = int(val)
except Exception as e:
    print("Pop err:", e)

cpath = "/sdcard/Download/OpenStream_GitHub/countries.json"
with open(cpath, encoding="utf-8") as f:
    clist = json.load(f)

tv_list = []
try:
    with open("/sdcard/Download/OpenStream_GitHub/all_world_tv.json", encoding="utf-8") as tf:
        loaded = json.load(tf)
        if isinstance(loaded, list):
            tv_list = loaded
except Exception:
    pass

tv_texts = [f"{x.get('name','')} {x.get('cat','')} {x.get('hub','')} {x.get('url','')}".lower() for x in tv_list if isinstance(x, dict)]

for c in clist:
    if not isinstance(c, dict):
        continue
    code = str(c.get("code") or "").strip().upper()
    name = str(c.get("name") or "").strip().lower()
    if code in pop_map:
        c["population"] = pop_map[code]
    cnt = 0
    for txt in tv_texts:
        if (code and f"/{code.lower()}." in txt) or (name and len(name) >= 3 and name in txt):
            cnt += 1
    c["tv_channels"] = cnt

with open(cpath, "w", encoding="utf-8") as f:
    json.dump(clist, f, ensure_ascii=False, indent=2)

print("Updated countries:", len(clist))
