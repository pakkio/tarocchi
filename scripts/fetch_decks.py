import json, os, sys, time, urllib.error, urllib.parse, urllib.request
UA = "tarocchi-demo/1.0"
OUT = sys.argv[1]
KEYS = ["matto","mago","papessa","imperatrice","imperatore","papa","amanti","carro","giustizia","eremita",
        "ruota","forza","appeso","morte","temperanza","diavolo","torre","stella","luna","sole","giudizio","mondo"]
RWS_ORDER = {k:i for i,k in enumerate(["matto","mago","papessa","imperatrice","imperatore","papa","amanti","carro",
        "forza","eremita","ruota","giustizia","appeso","morte","temperanza","diavolo","torre","stella","luna","sole","giudizio","mondo"])}
CONVER = ["LE MAT","I LE BATELEUR","II LA PAPESSE","II L'IMPÉRATRICE","IIII-L'EMPEREUR","V LE PAPE","VI L'AMOUREUX",
 "VII LE CHARIOT","VIII LA JUSTICE","VIIII L'HERMITE","X LA ROUE DE FORTUNE","XI LA FORCE","XII LE PENDU","13 XIII",
 "XIIII TEMPERANCE","XV LE DIABLE","XVI LA MAISON DE DIEU","XVII L'ETOILE","XVIII LA LUNE","XVIIII LE SOLEIL",
 "XX LE JUGEMENT","XXI LE MONDE"]
def retry(fn, *a):
    for n in range(8):
        try:
            return fn(*a)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(5*(n+1))
    raise SystemExit("429 persistente")
def api(title):
    q = urllib.parse.urlencode({"action":"query","titles":title,"prop":"imageinfo","iiprop":"url|extmetadata",
        "iiurlwidth":"420","format":"json"})
    r = urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+q, headers={"User-Agent":UA})
    d = json.load(urllib.request.urlopen(r, timeout=30))
    p = next(iter(d["query"]["pages"].values()))
    ii = p["imageinfo"][0]
    return ii["thumburl"], ii["extmetadata"].get("LicenseShortName",{}).get("value","?")
def get(url, path):
    r = urllib.request.Request(url, headers={"User-Agent":UA})
    b = urllib.request.urlopen(r, timeout=60).read()
    assert b[:3] == b"\xff\xd8\xff", "non JPEG: "+url
    open(path,"wb").write(b)
lic = {}
for deck, titler in (("dodal", lambda i,k: f"File:Jean Dodal M{i:02d}.jpg"),
                     ("conver", lambda i,k: f"File:{CONVER[i]} Nicolas Conver Tarot 1760.jpg")):
    os.makedirs(f"{OUT}/{deck}", exist_ok=True)
    for i,k in enumerate(KEYS):
        # keys are in Marseille order == i
        dst = f"{OUT}/{deck}/{k}.jpg"
        if os.path.exists(dst): continue
        url, l = retry(api, titler(i,k)); lic[deck]=l
        time.sleep(1.5)
        retry(get, url, dst)
        time.sleep(1.5)
    print(deck, "ok", l)
# rename rws numbered files to keys
for k,i in RWS_ORDER.items():
    src=f"{OUT}/rws/{i:02d}.jpg"
    if os.path.exists(src): os.replace(src, f"{OUT}/rws/{k}.jpg")
print(lic)
