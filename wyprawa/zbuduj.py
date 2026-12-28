#!/usr/bin/env python3
"""Składa osobną grę „Wyprawa przez Śródziemie” z wyprawa/zrodlo.html, wyglad.css, podstawy.js, miejsca.js, pytania.js, zadania.js, mapa-dane.js, punkty.js, mapa-zycie.js, mapa.js, gra.js oraz modułów grafiki i dźwięku Wielkiego Quizu.
Użycie: python3 wyprawa/zbuduj.py [X.Y.Z "opis zmian"]   (bez wersji: tylko składa, do podglądu)
Wynik: wyprawa/gra/ (index.html, grafika.js, mapa-1.js…mapa-6.js z obrazami mapy, icon.png, version.json – stąd aktualizują się aplikacje) i wyprawa/pliki-claude.json (lista plików do artefaktu),
a także wyprawa/edycja/ – ta sama gra jako zwykłe osobne pliki, bez składania (wersja na komputer, którą może zmieniać każde AI; opis w wyprawa/edycja/AGENTS.md).
Silnik w edycja/ rozkłada na wiersze Prettier (npx). Bez niego można wskazać gotowe rozłożone pliki: WYP_SILNIK=<katalog z grafika.css, grafika.js, dzwiek.js>."""
import base64,hashlib,json,os,pathlib,re,shutil,subprocess,sys,zipfile
W=pathlib.Path(__file__).resolve().parent;R=W.parent;G=W/"gra";G.mkdir(exist_ok=True)
K="shire bree rivendell moria lorien emynmuil bagna ithilien mordor przystanie starylas wichrowy parthgalen szeloba cirith".split()
czyt=lambda p:(R/p).read_text(encoding="utf8");b64=lambda b:base64.b64encode(b).decode();J=lambda x:json.dumps(x,separators=(",",":"),ensure_ascii=False)
gra=czyt("game/index.html");wer=sys.argv[1] if len(sys.argv)>1 else (json.loads((G/"version.json").read_text(encoding="utf8"))["version"] if (G/"version.json").exists() else "0.0.0");assert re.fullmatch(r"\d+\.\d+\.\d+",wer)
# grafika: ten sam moduł co w Wielkim Quizie, tylko miejsca Wyprawy
m=czyt("grafika/modul.html");m,ile=re.subn(r"body\.tlo[^{}]*\.cf\[style\*=[^{}]*\{[^{}]*\}","",m);assert ile==2 and "[style" not in m      # reguły kostek patrzą na atrybut style i spowalniały mapę
OZ=json.loads(czyt("wyprawa/ozywienie.json"))         # co się rusza w miejscach, które ma tylko Wyprawa; wspólnych modułów nie zmieniamy, bo Wielki Quiz ma własny Stary Las
def wstaw(t,co):
    for a,b in OZ[co]:assert t.count(a)==1,(co,t.count(a),a[:60]);t=t.replace(a,b)
    return t
m=wstaw(m,"modul")
i=gra.index(",SW=");sw=json.JSONDecoder().raw_decode(gra[i+4:])[0];i=gra.index("BLEDNE=[[");bl=json.JSONDecoder().raw_decode(gra[i+7:])[0]
KG=R/"grafika/artefakt/grafika";OB=W/"obrazy";KG.mkdir(parents=True,exist_ok=True)
paczka=lambda n:(lambda t:json.JSONDecoder().raw_decode(t[t.index("{"):])[0])(czyt("game/"+n));pk=paczka("grafika.js")
if pk.get("_2"):pk={**pk,**paczka(pk.pop("_2"))}      # od 3.48.0 paczka jest w dwóch plikach
# tła Wielkiego Quizu z paczki, własne obrazy Wyprawy z wyprawa/obrazy/
for n,v in pk.items():
    if n.split("-")[0] in("tlo","ruch") and n.split("-",1)[-1] in K:(KG/f"{n}.webp").write_bytes(base64.b64decode(v))
WL=sorted(p.stem for p in OB.glob("*.webp") if p.name[:5]!="mapa-");[(KG/f"{n}.webp").write_bytes((OB/f"{n}.webp").read_bytes()) for n in WL]
pl=[f"tlo-{k}" for k in K]+[f"ruch-{k}" for k in K if (KG/f"ruch-{k}.webp").exists()]+[n for n in WL if n[:4]!="tlo-" and n[:5]!="ruch-"]
pt=[n for n in pl if n[:4]!="pan-"]                     # dawna panorama (2.2.0) zostaje tylko w edycja/, bo sprawdza ją tam sprawdz.js
MP=[]                                                   # obrazy mapy 3.1: 144 pliki w dwóch archiwach, rozpakowywane obok reszty obrazów
for z in("mapa-postacie.zip","mapa-kafle.zip"):
    with zipfile.ZipFile(OB/z) as a:a.extractall(KG);MP+=[n[:-5] for n in sorted(a.namelist())]
m=m.replace("@@zycie@@",wstaw(czyt("grafika/zycie.js"),"zycie")).replace("@@las@@",czyt("grafika/las.js"));SP={n:v for n,v in json.loads(czyt("grafika/plansze.json")).items() if n[:4]=="zyc-" and n[4:] in K and f"tlo-{n[4:]}" not in WL}
m0,pla0=m,J(SP)
WART=dict(lasdane="null",zapas="[]",dwa="[]",maszyna="{}",kraj="{}",krajust='{"pasy":[]}',krajk="{}",krajkust="{}",peron="{}",wydmy="{}",tundra="{}",zegarek="[0,0,0,0,0,0]",zyc=J([n[4:] for n in SP]),plzyc="{}",zebypl="{}",mini="",medale="",pelny="",pusty="",plansze=J(SP),kostka="",puchar="",lista=J(K),lights=J({k:sw[k] for k in K if k in sw}),bledne=(OB/"bledne.json").read_text(encoding="utf8"),maski=J([x[5:] for x in pl if x[:5]=="ruch-"]))
for a,v in WART.items():m=m.replace(f"@@{a}@@",v)
(G/"grafika.js").write_text("window.WQG="+J({n:b64((KG/f"{n}.webp").read_bytes()) for n in pt})+";\n",newline="\n")
# mapa dla aplikacji: paczki 1 całość, 2–3 postacie, 4–5 kafle, 6 zbliżenia budowli
ZY=[n for n in MP if n[:6]=="zycie/"];KF=[n for n in MP if n[:7]=="mapa/k-"];waga=lambda n:(KG/(n+".webp")).stat().st_size
def pol(L):
    s=0;c=sum(map(waga,L))
    for i,n in enumerate(L):
        s+=waga(n)
        if s*2>=c:return[L[:i+1],L[i+1:]]
PACZ=[[n for n in MP if n[:5]=="mapa-"],*pol(ZY),*pol(KF),[n for n in MP if n[:7]=="mapa/d-"]];assert sorted(sum(PACZ,[]))==sorted(MP) and all(PACZ)
for i,L in enumerate(PACZ,1):(G/f"mapa-{i}.js").write_text(f"window.WQM[{i}]="+J({n:b64((KG/(n+".webp")).read_bytes()) for n in L})+";\n",newline="\n")
PACJS=czyt("wyprawa/paczki.js").replace("@@spismap@@",J({n:i for i,L in enumerate(PACZ,1) for n in L}))
# dźwięk: muzyka i odgłosy tylko tych miejsc, z efektów gry bez kostki, kroków i teleportu
d=czyt("dzwiek/modul.html");i=gra.index("const MUZ=");D=json.JSONDecoder()
S={n:D.raw_decode(gra[re.compile("[ ,]"+n.upper()+"=").search(gra,i).end():])[0] for n in("muz","oto","jed","gra")}
S["muz"].update(json.loads(czyt("wyprawa/muzyka.json")))   # Wyprawa ma własne utwory, Wielki Quiz zostaje przy swoich
OD=json.loads(czyt("wyprawa/odglosy.json"));S["oto"].update(OD["oto"]);S["jed"].update(OD["jed"])   # odgłosy, sceny i kroki, które ma tylko Wyprawa
for k,v in OD["sceny"].items():d=re.sub(r"\n\s*"+k+r":\{.*?\]\]\},",lambda _:"",d,count=1);d=d.replace("const SCENY={",f"const SCENY={{{k}:{v},",1)
for k,v in OD["kroki"].items():d=d.replace('starylas:"drewno",',f'starylas:"drewno",{k}:"{v}",',1)
sc=d[d.index("const SCENY={"):d.index("const KROK=")];uz=set();KD=[*K,"tytul"]   # tytul: ekran główny, ma tylko muzykę i odgłosy
for k in KD:uz|=set(re.findall(r'\["([a-z_0-9]+)"',re.search(r"\b"+k+r":\{(.*?\]\])\}",sc).group(1)))
S["muz"]={k:S["muz"][k] for k in KD};S["oto"]={k:v for k,v in S["oto"].items() if k in uz};S["jed"]={k:v for k,v in S["jed"].items() if k in uz};S["gra"]={k:S["gra"][k] for k in("dobrze","zle","trojkat","wygrana","tyk")};assert uz<=set(S["oto"])|set(S["jed"]),uz
d0=d
for a,v in S.items():d=d.replace(f"@@{a}@@",J(v))
zak={"latin":"U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212","latin-ext":"U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+1EF2-1EFF,U+20A0-20AB"}
fo="".join(f'@font-face{{font-family:"{n}";font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b64((W/"fonty"/f"{p}-{z}-{w}-normal.woff2").read_bytes())}) format("woff2");unicode-range:{u}}}\n' for n,p,w in(("Fondamento","fondamento",400),("Alegreya Sans","alegreya-sans",500),("Alegreya Sans","alegreya-sans",700)) for z,u in zak.items())
PAN="const PANORAMA="+(OB/"panorama.json").read_text(encoding="utf8").strip()+";\n";szk=czyt("wyprawa/zrodlo.html");s=szk
for a,v in dict(fonty=fo,grafika=m.strip(),dzwiek=d.strip(),**{n:czyt(f"wyprawa/{n}.{e}").strip() for n,e in(("wyglad","css"),("podstawy","js"),("miejsca","js"),("pytania","js"),("zadania","js"),("punkty","js"),("mapa","js"),("gra","js"))},mapadane=czyt("wyprawa/mapa-dane.js").strip(),mapazycie=czyt("wyprawa/mapa-zycie.js").strip(),paczki=PACJS.strip()).items():assert s.count(f"@@{a}@@")==1,a;s=s.replace(f"@@{a}@@",v)
s=s.replace('<meta name="wq-version" content="0.0.0">',f'<meta name="wq-version" content="{wer}">');assert "@@" not in re.sub(r"base64,[A-Za-z0-9+/=]+","",s),re.findall(r"@@\w+@@",s)
(G/"index.html").write_text(s,encoding="utf8",newline="\n")
F=["index.html","grafika.js",*[f"mapa-{i+1}.js" for i in range(len(PACZ))],"icon.png"];sha={f:hashlib.sha256((G/f).read_bytes()).hexdigest() for f in F if (G/f).exists()}
if len(sys.argv)>1:assert len(sha)==len(F);(G/"version.json").write_text(json.dumps({"version":wer,"note":sys.argv[2] if len(sys.argv)>2 else "","files":F,"sha256":sha},ensure_ascii=False,indent=2)+"\n",encoding="utf8",newline="\n")
au=[v[0] for v in S["muz"].values()]+[v[0] for v in S["oto"].values()]+list(S["jed"].values())
L=[dict(zip(("as","path"),x)) for x in [("index.html",str(G/"index.html"))]+[(f"grafika/{n}.webp",str(KG/f"{n}.webp")) for n in pt]+[(f"grafika/{n}.webp",str(KG/f"{n}.webp")) for n in MP]+[(f"plansze/{v[0]}",str(R/"game/plansze"/v[0])) for v in SP.values()]+[(f"audio/{n}",str(R/"game/audio"/n)) for n in au]];assert all(pathlib.Path(x["path"]).exists() for x in L)
(W/"pliki-claude.json").write_text(json.dumps(L,indent=0)+"\n")
print("wersja",wer,"| index",round((G/"index.html").stat().st_size/1e6,2),"MB, grafika.js",round((G/"grafika.js").stat().st_size/1e6,2),"MB | dźwięk",len(au),"plików",round(sum((R/"game/audio"/n).stat().st_size for n in au)/1e6,1),"MB | plików w Claude",len(L))
# ---- wersja z osobnymi plikami: wyprawa/edycja/ ----
E=W/"edycja";GE=E/"gra";shutil.rmtree(GE,ignore_errors=True)
for k in("silnik","fonty","grafika"):(GE/k).mkdir(parents=True)
ADR={};TX={}                                            # ADR: skąd aplikacja pobiera plik (ścieżka od korzenia repozytorium)
bez=lambda n:re.sub(r"\.[0-9a-f]{8}\.",".",n)          # nazwa bez skrótu: m-shire.ac85accd.mp3 → m-shire.mp3
for n in("wyglad.css","podstawy.js","miejsca.js","pytania.js","zadania.js","panorama.js","mapa-dane.js","punkty.js","mapa-zycie.js","mapa.js","gra.js"):TX[n]=czyt("wyprawa/"+n).strip()+"\n"
TX["panorama-dane.js"]="/* Dane panoramy, liczone razem z obrazami grafika/pan-*.webp: wymiary, środki miejsc, złącza, kolory mgły i punkty szlaku. */\n"+PAN
me=m0
for a,v in{**WART,"plansze":J({n:[bez(v[0])]+v[1:] for n,v in SP.items()})}.items():me=me.replace(f"@@{a}@@",v)
assert me.count(':"plansze/"')==1;me=me.replace(':"plansze/"',':"grafika/"')
de=d0;zm=lambda x:bez(x) if isinstance(x,str) else [bez(x[0])]+x[1:]
for a,v in S.items():de=de.replace(f"@@{a}@@",J(v if a=="gra" else {k:zm(x) for k,x in v.items()}))
sty=re.findall(r"<style>\n?(.*?)</style>",me,re.S);skr=re.findall(r"<script>\n?(.*?)</script>",me,re.S);skd=re.findall(r"<script>\n?(.*?)</script>",de,re.S);assert [len(x) for x in(sty,skr,skd)]==[1,1,1]
TX["silnik/grafika.css"],TX["silnik/grafika.js"],TX["silnik/dzwiek.js"]=sty[0],skr[0],skd[0]
TX["fonty/fonty.css"]="".join(f'@font-face {{\n  font-family: "{n}";\n  font-weight: {w};\n  font-display: swap;\n  src: url({p}-{z}-{w}-normal.woff2) format("woff2");\n  unicode-range: {u.replace(",",", ")};\n}}\n' for n,p,w in(("Fondamento","fondamento",400),("Alegreya Sans","alegreya-sans",500),("Alegreya Sans","alegreya-sans",700)) for z,u in zak.items())
si=szk;js=lambda *n:"\n".join(f'<script src="{x}"></script>' for x in n)
si=re.sub(r"<!-- Plik składany.*?-->",f"<!-- Wyprawa przez Śródziemie. Zanim coś zmienisz, przeczytaj AGENTS.md w katalogu wyżej. Kolejność plików ma znaczenie. -->",si).replace("<style>\n@@fonty@@\n@@wyglad@@\n</style>",'<link rel="icon" href="icon.png">\n<link rel="stylesheet" href="fonty/fonty.css">\n<link rel="stylesheet" href="wyglad.css">').replace("@@grafika@@",'<link rel="stylesheet" href="silnik/grafika.css">\n'+js("silnik/grafika.js")).replace("@@dzwiek@@",js("silnik/dzwiek.js"))
for n in("podstawy","pytania","miejsca","zadania","gra"):si=si.replace(f"<script>\n@@{n}@@\n</script>",js(n+".js"))
si=si.replace("<script>\n@@paczki@@\n</script>\n","")
for n,f in(("mapadane","mapa-dane.js"),("punkty","punkty.js"),("mapazycie","mapa-zycie.js"),("mapa","mapa.js")):si=si.replace(f"<script>\n@@{n}@@\n</script>",js(f))
si=si.replace('content="0.0.0"',f'content="{wer}"');assert "@@" not in si;TX["index.html"]=si.replace("<html lang","\n<html lang",1).replace("<head>","\n<head>\n",1).replace("<title>","\n<title>",1).replace("</head><body","\n</head>\n<body",1)
for n,t in TX.items():(GE/n).write_text(t,encoding="utf8",newline="\n");ADR[n]="wyprawa/edycja/gra/"+n
def kop(n,zr):(GE/n).write_bytes(pathlib.Path(zr).read_bytes());ADR[n]="wyprawa/edycja/gra/"+n
kop("icon.png",G/"icon.png")
for f in sorted((W/"fonty").glob("*.woff2")):
    if f.name in TX["fonty/fonty.css"]:kop("fonty/"+f.name,f)
for n in pl:kop(f"grafika/{n}.webp",KG/f"{n}.webp")
for k in("mapa","zycie"):(GE/"grafika"/k).mkdir()
for n in MP:kop(f"grafika/{n}.webp",KG/f"{n}.webp")
for v in SP.values():kop("grafika/"+bez(v[0]),R/"game/plansze"/v[0])
gotowy=os.environ.get("WYP_SILNIK");npx=None if gotowy else shutil.which("npx")
if gotowy:[(GE/"silnik"/n).write_bytes((pathlib.Path(gotowy)/n).read_bytes()) for n in("grafika.css","grafika.js","dzwiek.js")]
#                                 # silnik jest pisany gęsto; do czytania i zmieniania rozkładam go na wiersze
if npx:subprocess.run([npx,"--yes","prettier@3","--config",str(W/".prettierrc"),"--log-level","warn","--write",*[str(GE/n) for n in("silnik/grafika.css","silnik/grafika.js","silnik/dzwiek.js")]],check=True,cwd=W)
SH={n:hashlib.sha256((GE/n if (GE/n).exists() else R/z).read_bytes()).hexdigest() for n,z in ADR.items()}
for n in au:x="audio/"+bez(n);assert x not in ADR,x;ADR[x]="game/audio/"+n;SH[x]=hashlib.sha256((R/"game/audio"/n).read_bytes()).hexdigest()
(E/"version.json").write_text(json.dumps({"version":wer,"note":json.loads((G/"version.json").read_text(encoding="utf8")).get("note",""),"pliki":{n:{"z":ADR[n],"sha256":SH[n]} for n in sorted(ADR)}},ensure_ascii=False,indent=1)+"\n",encoding="utf8",newline="\n")
print("edycja:",len(ADR),"plików, w repozytorium",round(sum(f.stat().st_size for f in GE.rglob("*") if f.is_file())/1e6,1),"MB")
