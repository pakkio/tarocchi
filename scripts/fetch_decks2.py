import io, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from PIL import Image
UA="tarocchi/1.0 (https://github.com/pakkio/tarocchi)"; OUT=sys.argv[1]
KEYS=["matto","mago","papessa","imperatrice","imperatore","papa","amanti","carro","giustizia","eremita","ruota","forza","appeso","morte","temperanza","diavolo","torre","stella","luna","sole","giudizio","mondo"]
WIRTH=[7,33,35,37,39,41,43,21,23,25,27,29,31,9,11,13,15,17,19,1,3,5]
WP='Jeu de tarot kabbalistique dit "des imagiers du Moyen-Age" - jeu de cartes, estampe - Oswald Wirth - btv1b105110785 (%02d of 44).jpg'
DECKS={
 "wirth":  lambda i: "File:"+WP%WIRTH[i],
 "bendov": lambda i: f"File:Ben-Dov MA{i:02d}.jpg",
 "renault":lambda i: f"File:Tarot de Besançon - Renault - Trump {i:02d}.jpg",
 "lequart":lambda i: "File:TT Tarot.png" if i==0 else f"File:T{i} Tarot.png",
}
def retry(fn,*a):
    for n in range(12):
        try: return fn(*a)
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            w=int(e.headers.get("retry-after") or 60)+15; print("429, attendo",w,"s",flush=True); time.sleep(w)
    raise SystemExit("429")
def api(title):
    q=urllib.parse.urlencode({"action":"query","titles":title,"prop":"imageinfo","iiprop":"url","iiurlwidth":"420","format":"json"})
    r=urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+q,headers={"User-Agent":UA})
    d=json.load(urllib.request.urlopen(r,timeout=30))
    return next(iter(d["query"]["pages"].values()))["imageinfo"][0]["thumburl"]
def get(url,path):
    r=urllib.request.Request(url,headers={"User-Agent":UA})
    b=urllib.request.urlopen(r,timeout=60).read()
    im=Image.open(io.BytesIO(b)); im.load()
    im.convert("RGB").save(path,"JPEG",quality=86)
only=sys.argv[2:] or list(DECKS)
for deck in only:
    os.makedirs(f"{OUT}/{deck}",exist_ok=True)
    for i,k in enumerate(KEYS):
        dst=f"{OUT}/{deck}/{k}.jpg"
        if os.path.exists(dst): continue
        url=retry(api,DECKS[deck](i)); time.sleep(6)
        retry(get,url,dst); print(deck,k,flush=True); time.sleep(6)
    print(deck,"ok",flush=True)
