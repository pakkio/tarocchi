import sys,time
sys.argv=[sys.argv[0]]+sys.argv[1:]
exec(open("cat.py").read().split("for a in sys.argv")[0])
for c in sys.argv[1:]:
    d=api(action="query",list="categorymembers",cmtitle=c,cmlimit=200,cmtype="subcat")
    print("==",c)
    for x in d["query"]["categorymembers"]:
        i=api(action="query",prop="categoryinfo",titles=x["title"])
        inf=next(iter(i["query"]["pages"].values())).get("categoryinfo",{})
        print("  ",x["title"][:110],"| files",inf.get("files"),"sub",inf.get("subcats")); time.sleep(.6)
