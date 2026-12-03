import json, sys, time, urllib.parse, urllib.request, urllib.error
UA="tarocchi-demo/1.0"
def api(**p):
    p["format"]="json"
    for n in range(6):
        try:
            r=urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(p),headers={"User-Agent":UA})
            return json.load(urllib.request.urlopen(r,timeout=30))
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(5*(n+1))
def members(c):
    d=api(action="query",list="categorymembers",cmtitle=c,cmlimit=200)
    return [x["title"] for x in d.get("query",{}).get("categorymembers",[])]
def search(q):
    d=api(action="query",list="search",srsearch=q,srnamespace=14,srlimit=8)
    return [x["title"] for x in d.get("query",{}).get("search",[])]
for a in sys.argv[1:]:
    if a.startswith("S:"):
        print("== search",a[2:]); [print("  ",t) for t in search(a[2:])]
    else:
        m=members(a); print("==",a,len(m)); [print("  ",t) for t in m[:int(60)]]
    time.sleep(2)
