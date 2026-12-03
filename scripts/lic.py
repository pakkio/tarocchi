import sys,time
exec(open("cat.py").read().split("for a in sys.argv")[0])
for t in sys.argv[1:]:
    d=api(action="query",titles=t,prop="imageinfo",iiprop="extmetadata|size",)
    p=next(iter(d["query"]["pages"].values()))
    if "imageinfo" not in p: print(t,"MISSING"); continue
    ii=p["imageinfo"][0]; m=ii["extmetadata"]
    print(t[:70],"|",ii["width"],"x",ii["height"],"|",m.get("LicenseShortName",{}).get("value"),"|",m.get("Artist",{}).get("value","")[:60].replace("\n"," "))
    time.sleep(.8)
