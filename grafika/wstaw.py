#!/usr/bin/env python3
"""Składa grafikę do gry (od 3.28.0 dokłada zmiany do tego, co już jest – nie trzeba mieć wszystkich starych renderów).
Bierze bieżącą paczkę game/grafika.js i podmienia w niej tylko to, co znajdzie w podanych katalogach:
  <rendery>/<motyw>.png        nowe tła (1600×900 lub większe)
  <maski>/<motyw>.npy          maski ruchu z run.py --maska / maski_reczne.py
  <dodatki>                    kostka.webp, puchar.webp, pionek-pelny.webp, pionek-pusty.webp, medale.webp, lights.json, bledne.json
Czego nie ma w <dodatkach>, bierze z grafika/wbudowane/ (tam odkłada też nowe). Plansze 3D: spis grafika/plansze.json z plansze.py.
Wyjście: game/grafika.js (paczka dla aplikacji), grafika/artefakt/grafika/*.webp i artefakt/plansze/*.webp (pliki dla Claude), blok w game/index.html.
Użycie: python3 grafika/wstaw.py [--ren kat] [--maski kat] [--dod kat] [--q jakość]"""
import argparse,base64,hashlib,io,json,pathlib,re,shutil
from PIL import Image
import numpy as np
a=argparse.ArgumentParser();a.add_argument("--ren");a.add_argument("--maski");a.add_argument("--dod");a.add_argument("--zyc");a.add_argument("--warstwy");a.add_argument("--q",type=int,default=77);a.add_argument("--w",type=int,default=1600);A=a.parse_args()
R=pathlib.Path(__file__).resolve().parent;G=R.parent/"game";WB=R/"wbudowane";WB.mkdir(exist_ok=True)
K="wood felt biblioteka kosmos kosmos2 czarnadziura nocne mars stacja wiosna lato jesien szaruga zima gory swieta jarmark mikolajki sylwester walentynki karnawal marzanna wielkanoc kupala zaduszki plaza las zorza burza pustynia night retro synthwave arcade cyberpunk teleturniej szachy steampunk shire rivendell bree lorien moria mordor rohan helmowy isengard emynmuil bagna gondor ithilien puszcza przystanie grabow halloween niepodleglosc fantasy pociag korytarz jezioro meteory starylas starylasnoc peron wydmy tundra".split()
b64=lambda b:base64.b64encode(b).decode();s=(G/"grafika.js").read_text();pack={k:base64.b64decode(v) for k,v in json.loads(s[s.index("=")+1:].strip().rstrip(";")).items()}
nowe=[]
for k in K:
    p=pathlib.Path(A.ren or "/brak")/f"{k}.png"
    if p.exists():
        im=Image.open(p).convert("RGB");im=im.resize((A.w,A.w*9//16),Image.LANCZOS) if im.width>A.w else im;b=io.BytesIO();im.save(b,"WEBP",quality=A.q,method=6);pack["tlo-"+k]=b.getvalue();nowe.append(k)
    f=pathlib.Path(A.maski or "/brak")/f"{k}.npy"
    if f.exists():
        m=np.load(f).astype(float);ch=json.loads(re.search(r"CHMURY=(\{.*?\});",(R/"modul.html").read_text(encoding="utf8")).group(1).replace("{",'{"').replace(":",'":').replace(",",',"'))
        if k not in ch:m[...,2]=0
        if m[...,:2].max()<.02 and m[...,2].max()<.02:pack.pop("ruch-"+k,None)
        else:b=io.BytesIO();Image.fromarray((np.clip(m,0,1)*255+.5).astype("uint8")).save(b,"WEBP",quality=80,method=6);pack["ruch-"+k]=b.getvalue()
if A.dod:
    D=pathlib.Path(A.dod)
    for n in("kostka.webp","puchar.webp","pionek-pelny.webp","pionek-pusty.webp","medale.webp","bledne.json"):
        if (D/n).exists():shutil.copy(D/n,WB/n)
    if (D/"lights.json").exists():L=json.loads((WB/"lights.json").read_text()) if (WB/"lights.json").exists() else {};L.update(json.loads((D/"lights.json").read_text()));(WB/"lights.json").write_text(json.dumps(L))
# życie w tle (3.29.0): maski z zycie.py i tła „noc-” z warstwy.py leżą w game/plansze/ (pobierane przy pierwszym użyciu motywu), nie w paczce grafika.js
PJ=R/"plansze.json";sp=json.loads(PJ.read_text())
def dokl(n,b):
    f=f"{n}.{hashlib.sha256(b).hexdigest()[:8]}.webp"
    if n in sp and sp[n][0]!=f and (G/"plansze"/sp[n][0]).exists():(G/"plansze"/sp[n][0]).unlink()
    (G/"plansze"/f).write_bytes(b);sp[n]=[f]
for p in sorted(pathlib.Path(A.zyc).glob("zyc-*.webp")) if A.zyc else []:dokl(p.stem,p.read_bytes())
if A.warstwy:
    D=pathlib.Path(A.warstwy)
    for p in [*D.glob("noc-*.png"),*D.glob("blysk-*.png")]:b=io.BytesIO();Image.open(p).convert("RGB").save(b,"WEBP",quality=A.q,method=6);dokl(p.stem,b.getvalue())
    for p in [*D.glob("zeb-*.webp"),*D.glob("kraj-*.webp"),*D.glob("okno-*.webp"),*[p for n in("gwiazdy","maska","przod","lod") for p in D.glob(n+"-*.webp")]]:dokl(p.stem,p.read_bytes())
PJ.write_text(json.dumps(sp,separators=(",",":")))
# plansza zapasowa (3.34.0): leży w paczce grafika.js, żeby w aplikacji było co pokazać, zanim pobierze się plansza motywu (rysowanej już nie ma)
ZAPAS=["plansza-wood","pola-emalia","pola-neon","kolo"];pack={n:b for n,b in pack.items() if n[:4]!="mat-"}
for n in ZAPAS:pack[n]=(G/"plansze"/sp[n][0]).read_bytes()
mini=Image.new("RGB",(8*112,10*63));mam=[]
for i,k in enumerate(K):
    if "tlo-"+k in pack:mam.append(k);mini.paste(Image.open(io.BytesIO(pack["tlo-"+k])).convert("RGB").resize((112,63),Image.LANCZOS),((i%8)*112,(i//8)*63))
    else:print("BRAK",k)
zm=[k for k in K if "ruch-"+k in pack]
out=R/"artefakt"/"grafika";shutil.rmtree(R/"artefakt",ignore_errors=True);out.mkdir(parents=True);[(out/f"{n}.webp").write_bytes(b) for n,b in pack.items() if n not in ZAPAS]
if (G/"plansze").exists():shutil.copytree(G/"plansze",R/"artefakt"/"plansze")
(G/"grafika.js").write_text("window.WQG="+json.dumps({n:b64(b) for n,b in pack.items()},separators=(",",":"))+";\n")
b=io.BytesIO();mini.save(b,"WEBP",quality=74,method=6);d=lambda x:"data:image/webp;base64,"+b64(x);w=lambda n:d((WB/n).read_bytes())
m=(R/"modul.html").read_text(encoding="utf8").replace("@@zycie@@",(R/"zycie.js").read_text(encoding="utf8")).replace("@@las@@",(R/"las.js").read_text(encoding="utf8"));cz=lambda x:x.read_text().strip()
for n,v in dict(lasdane=cz(WB/"las-starylasnoc.json"),zapas=json.dumps(ZAPAS),dwa=json.dumps([k[4:] for k in sp if k[:4]=="noc-"]),maszyna=cz(WB/"maszyna.json"),kraj=cz(WB/"kraj-pociag.json"),krajust=cz(R/"pociag"/"warstwy.json"),krajk=cz(WB/"kraj-korytarz.json"),krajkust=cz(R/"pociag"/"korytarz.json"),zegarek=cz(WB/"zegarek.json"),peron=cz(WB/"kraj-peron.json"),wydmy=cz(WB/"kraj-wydmy.json"),tundra=cz(WB/"niebo-tundra.json"),zyc=json.dumps([k[4:] for k in sp if k[:4]=="zyc-"],separators=(",",":")),plzyc=cz(R/"plansze_zycie.json"),zebypl=cz(WB/"zeby-plansza.json"),mini=d(b.getvalue()),kostka=w("kostka.webp"),puchar=w("puchar.webp"),pelny=w("pionek-pelny.webp"),pusty=w("pionek-pusty.webp"),medale=w("medale.webp"),lista=json.dumps(K),lights=(WB/"lights.json").read_text(),bledne=(WB/"bledne.json").read_text(),maski=json.dumps(zm,separators=(",",":")),plansze=(R/"plansze.json").read_text()).items():m=m.replace(f"@@{n}@@",v)
assert "@@" not in re.sub(r"base64,[A-Za-z0-9+/=]+","",m)
f=G/"index.html";s=f.read_text(encoding="utf8");P,Q="<!-- GRAFIKA 3D: początek","<!-- GRAFIKA 3D: koniec -->\n";j=s.index(P);s=s[:j]+m+s[s.index(Q)+len(Q):];f.write_text(s,encoding="utf8")
print("nowe tła:",*nowe or ["–"]);print(len(mam),"teł,",len(zm),"masek ruchu, paczka",round((G/"grafika.js").stat().st_size/1e6,2),"MB, index",round(f.stat().st_size/1e6,2),"MB")
