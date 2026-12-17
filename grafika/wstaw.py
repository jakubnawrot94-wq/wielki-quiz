#!/usr/bin/env python3
"""Składa grafikę do gry.
Wejście: katalog z renderami (tlo: <motyw>.png 1600x900 + biblioteka.png), katalog z dodatkami (t_*.webp, kostka, pionek, puchar, lights.json).
Wyjście: game/grafika.js (paczka dla aplikacji), artefakt/grafika/*.webp (pliki dla Claude), blok w game/index.html.
Użycie: python3 grafika/wstaw.py <rendery> <dodatki> [jakość]"""
import sys,base64,io,json,pathlib,re
from PIL import Image
R=pathlib.Path(__file__).resolve().parent;G=R.parent/"game";REN,DOD=map(pathlib.Path,sys.argv[1:3]);QL=int(sys.argv[3]) if len(sys.argv)>3 else 77
K="wood felt biblioteka kosmos kosmos2 czarnadziura nocne mars stacja wiosna lato jesien szaruga zima gory swieta jarmark mikolajki sylwester walentynki karnawal marzanna wielkanoc kupala zaduszki plaza las zorza burza pustynia night retro synthwave arcade cyberpunk teleturniej szachy steampunk shire rivendell bree lorien moria mordor rohan helmowy isengard emynmuil bagna gondor ithilien puszcza przystanie grabow halloween niepodleglosc fantasy".split()
out=R/"artefakt"/"grafika";out.mkdir(parents=True,exist_ok=True);[p.unlink() for p in out.glob("*.webp")]
b64=lambda b:base64.b64encode(b).decode();pack={};mini=Image.new("RGB",(8*112,8*63));mam=[]
for i,k in enumerate(K):
    p=REN/f"{k}.png"
    if not p.exists():print("BRAK",k);continue
    im=Image.open(p).convert("RGB");im=im.resize((1600,900),Image.LANCZOS) if im.width>1600 else im;b=io.BytesIO();im.save(b,"WEBP",quality=QL,method=6);pack["tlo-"+k]=b.getvalue();mam.append(k);mini.paste(im.resize((112,63),Image.LANCZOS),((i%8)*112,(i//8)*63))
for p in sorted(DOD.glob("t_*.webp")):pack["mat-"+p.stem[2:]]=p.read_bytes()
import numpy as np
MASKI=DOD.parent/"maski";zm=[]
for k in mam:
    f=MASKI/f"{k}.npy"
    if not f.exists():continue
    a=np.load(f)
    if k not in json.loads(re.search(r"CHMURY=(\{.*?\});",(R/"modul.html").read_text(encoding="utf8")).group(1).replace("{",'{"').replace(":",'":').replace(",",',"')):a[...,2]=0
    if k=="mordor":g=np.asarray(Image.open(REN/f"{k}.png").convert("L").resize(a.shape[1::-1],Image.LANCZOS),float);a[...,1]*=np.clip((g-70)/90,0,1)  # faluje tylko lawa, nie skala
    if a[...,:2].max()<.02 and a[...,2].max()<.02:continue
    b=io.BytesIO();Image.fromarray((np.clip(a,0,1)*255+.5).astype("uint8")).save(b,"WEBP",quality=80,method=6);pack["ruch-"+k]=b.getvalue();zm.append(k)
for n,b in pack.items():(out/f"{n}.webp").write_bytes(b)
(G/"grafika.js").write_text("window.WQG="+json.dumps({n:b64(b) for n,b in pack.items()},separators=(",",":"))+";\n")
b=io.BytesIO();mini.save(b,"WEBP",quality=72,method=6);d=lambda x:"data:image/webp;base64,"+b64(x)
m=(R/"modul.html").read_text(encoding="utf8")
for a,v in dict(mini=d(b.getvalue()),pionek=d((DOD/"pionek.webp").read_bytes()),kostka=d((DOD/"kostka.webp").read_bytes()),puchar=d((DOD/"puchar.webp").read_bytes()),lista=json.dumps(K),lights=(DOD/"lights.json").read_text(),bledne=(DOD/"bledne.json").read_text(),maski=json.dumps(zm,separators=(",",":"))).items():m=m.replace(f"@@{a}@@",v)
assert "@@" not in re.sub(r"base64,[A-Za-z0-9+/=]+","",m)
f=G/"index.html";s=f.read_text(encoding="utf8");A,B="<!-- GRAFIKA 3D: początek","<!-- GRAFIKA 3D: koniec -->\n"
if A in s:j=s.index(A);s=s[:j]+s[s.index(B)+len(B):]   # zostaje na swoim miejscu: następne bloki (synchronizacja, płynność, telefon) muszą być po nim
else:j=s.rindex("</body>")
s=s[:j]+m+s[j:];f.write_text(s,encoding="utf8")
print(len(mam),"teł,",len(zm),"masek ruchu, paczka",round((G/"grafika.js").stat().st_size/1e6,2),"MB, pliki",round(sum(map(len,pack.values()))/1e6,2),"MB, index",round(f.stat().st_size/1e6,2),"MB")
