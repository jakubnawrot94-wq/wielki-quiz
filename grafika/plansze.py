#!/usr/bin/env python3
"""Pakuje plansze 3D: PNG z plansza_motywy.py / plansza_pola.py / plansza_dodatki.py → game/plansze/<nazwa>.<skrót>.webp i spis grafika/plansze.json.
Użycie: python3 grafika/plansze.py <katalog plansz> <pola-emalia.png> <pola-neon.png> <katalog dodatków>   (potem grafika/wstaw.py)
Pojedyncze plansze bez kompletu pozostałych: python3 grafika/plansze.py --dodaj <plansza.png> …"""
import sys,io,json,hashlib,pathlib
from PIL import Image
import numpy as np
R=pathlib.Path(__file__).resolve().parent;C=R.parent/"game"/"plansze";C.mkdir(exist_ok=True);DOD_=sys.argv[1]=="--dodaj"
if not DOD_:D,E,N,DOD=map(pathlib.Path,sys.argv[1:5])
ROG=dict.fromkeys("zaduszki moria mordor helmowy emynmuil".split(),1.2)|dict.fromkeys("las kupala shire ithilien puszcza bagna".split(),2.2)|{"plaza":1.5,"retro":.6}|dict.fromkeys("kosmos kosmos2 czarnadziura mars stacja".split(),5.2)|dict.fromkeys("swieta jarmark".split(),3.5)
sp={};suma=0
def zapisz(n,im,q,m=6,**k):
    global suma;b=io.BytesIO();im.save(b,"WEBP",quality=q,method=m,alpha_quality=90,**k);b=b.getvalue();f=f"{n}.{hashlib.sha256(b).hexdigest()[:8]}.webp";(C/f).write_bytes(b);suma+=len(b);return f
for p in(map(pathlib.Path,sys.argv[2:]) if DOD_ else sorted(D.glob("*.png"))):
    im=Image.open(p).convert("RGBA");a=np.asarray(im).astype(float);w=a.shape[0];t=round(w*.0225);y0=round(w*.975)-t//2;pas=a[y0:y0+t,w//5:4*w//5];pas=pas[pas[...,3]>250][:,:3];k=np.median(pas,0)*.42;kol="#%02x%02x%02x"%tuple(int(v) for v in k)
    sp["plansza-"+p.stem]=[zapisz("plansza-"+p.stem,im,80),kol,ROG.get(p.stem,6.3)]
if DOD_:
    J=json.loads((R/"plansze.json").read_text())
    for n,v in sp.items():
        if n in J and J[n][0]!=v[0] and (C/J[n][0]).exists():(C/J[n][0]).unlink()
        J[n]=v
    (R/"plansze.json").write_text(json.dumps(J,separators=(",",":")));print("dodane:",{n:v for n,v in sp.items()});sys.exit()
sp["pola-emalia"]=[zapisz("pola-emalia",Image.open(E),86)];sp["pola-neon"]=[zapisz("pola-neon",Image.open(N),86)];sp["kolo"]=[zapisz("kolo",Image.open(DOD/"kolo.png"),88)]
sp.update({k:v for k,v in json.loads((R/"plansze.json").read_text()).items() if k.startswith(("zeby-","zeb-","zyc-","noc-","blysk-","kraj-","okno-"))});uz={v[0] for v in sp.values()};[f.unlink() for f in C.glob("*.webp") if f.name not in uz]
(R/"plansze.json").write_text(json.dumps(sp,separators=(",",":")))
A=Image.new("RGBA",(6*176,176));[A.paste(Image.open(DOD/f"medal{k}.png").resize((176,176),Image.LANCZOS),(k*176,0)) for k in range(6)];A.save(DOD/"medale.webp","WEBP",quality=86,method=6)
print(len(sp),"plików,",round(suma/1e6,2),"MB, medale",(DOD/"medale.webp").stat().st_size)
