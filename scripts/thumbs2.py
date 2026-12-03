import sys,time,os
exec(open("thumbs.py").read().split("W='Jeu")[0].replace("out=sys.argv[1]; os.makedirs(out,exist_ok=True)",""))
N={"noblet":('Jeu de tarot à enseignes italiennes dit "tarot Noblet" - jeu de cartes, estampe - btv1b105109641 (%03d of 154).jpg',154),
   "vieville":('Jeu de tarot à enseignes italiennes dit "tarot Viéville" - jeu de cartes, estampe - btv1b10510963k (%03d of 156).jpg',156)}
for name,(pat,n) in N.items():
    d=f"C:/Users/claud/tarots/scratch_thumbs/{name}"; os.makedirs(d,exist_ok=True)
    for i in range(1,n+1,2):
        dst=f"{d}/{i:03d}.jpg"
        if os.path.exists(dst): continue
        get(api("File:"+pat%i,110),dst); time.sleep(1.0)
print("done")
