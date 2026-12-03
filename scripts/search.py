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
for q in sys.argv[1:]:
    d=api(action="query",list="search",srsearch=q,srnamespace=14,srlimit=10)
    print("==",q)
    for x in d["query"]["search"]:
        t=x["title"]
        c=api(action="query",prop="categoryinfo",titles=t)
        info=next(iter(c["query"]["pages"].values())).get("categoryinfo",{})
        print("  ",t,"| files:",info.get("files"),"subcats:",info.get("subcats"))
    time.sleep(2)
