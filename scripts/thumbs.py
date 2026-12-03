import sys,time,os,json,urllib.parse,urllib.request,urllib.error
UA="tarocchi-demo/1.0"
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
def api(title,w):
    q=urllib.parse.urlencode({"action":"query","titles":title,"prop":"imageinfo","iiprop":"url","iiurlwidth":w,"format":"json"})
    for n in range(8):
        try:
            r=urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+q,headers={"User-Agent":UA})
            d=json.load(urllib.request.urlopen(r,timeout=30))
            return next(iter(d["query"]["pages"].values()))["imageinfo"][0]["thumburl"]
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(5*(n+1))
def get(url,path):
    for n in range(8):
        try:
            r=urllib.request.Request(url,headers={"User-Agent":UA})
            b=urllib.request.urlopen(r,timeout=60).read(); open(path,"wb").write(b); return
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(5*(n+1))
W='Jeu de tarot kabbalistique dit "des imagiers du Moyen-Age" - jeu de cartes, estampe - Oswald Wirth - btv1b105110785 (%02d of 44).jpg'
for i in range(1,45):
    dst=f"{out}/w{i:02d}.jpg"
    if os.path.exists(dst): continue
    get(api("File:"+W%i,160),dst); time.sleep(1.2)
dst=f"{out}/lequart_TT.png"
if not os.path.exists(dst): get(api("File:TT Tarot.png",160),dst)
print("ok")
