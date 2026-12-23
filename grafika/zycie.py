"""Maski życia w tle (3.29.0): zyc-<motyw>.webp, 640×720 bez strat. Góra = światło (R siła, G faza, B rodzaj/16), dół = ruch (R,G kierunek, 128 = zero; B < 128 przepływ, B > 128 kołysanie).
Użycie: python3 grafika/zycie.py <katalog wynikowy> [motywy] [--podglad katalog]     (potem wstaw.py --zyc <katalog wynikowy>)
Rodzaje światła odpowiadają numerom w shaderze w modul.html: 0 lampki, 1 ogień, 2 okna, 3 fala, 4 ekrany, 5 żar, 6 zorza, 7 błyski, 8 migot, 9 neon, 10 oczy, 11 lawa, 12 gwiazdy."""
import sys,os,math,json,pathlib
import numpy as np,cv2
from scipy import ndimage as nd
R=pathlib.Path(__file__).resolve().parent;G=R/"artefakt"/"grafika";W,H=1600,900
LAMP,OGIEN,OKNO,FALA,EKRAN,ZAR,ZORZA,BLYSK,MIGOT,NEON,OCZY,LAWA,GWIAZDA=range(13)
class S:
    def __init__(s,k):
        p=next(iter(sorted((R.parent/"game"/"plansze").glob(f"noc-{k}.*.webp"))),G/f"tlo-{k}.webp");s.k=k;s.im=cv2.resize(cv2.imread(str(p)),(W,H)).astype(np.float32)/255;s.b,s.g,s.r=[s.im[...,i] for i in range(3)];s.V=s.im.max(2);s.mn=s.im.min(2);s.L=s.r*.3+s.g*.6+s.b*.1
        z=np.zeros((H,W),np.float32);s.A=z.copy();s.P=z.copy();s.T=z.copy();s.fx=z.copy();s.fy=z.copy();s.fb=z.copy();s.Y,s.X=np.mgrid[0:H,0:W].astype(np.float32);s.rs=np.random.RandomState(sum(map(ord,k)))
        q=G/f"ruch-{k}.webp";s.woda=cv2.resize(cv2.imread(str(q)),(W,H)).astype(np.float32)[...,1]/255 if q.exists() else z.copy()
    def pud(s,x0,y0,x1,y1,m=0):
        a=np.zeros((H,W),np.float32);a[max(0,int(y0)):max(0,int(y1)),max(0,int(x0)):max(0,int(x1))]=1;return cv2.GaussianBlur(a,(0,0),m) if m else a
    def wiel(s,*P,m=0):
        a=np.zeros((H,W),np.float32);cv2.fillPoly(a,[np.array(p,np.int32) for p in P],1.0);return cv2.GaussianBlur(a,(0,0),m) if m else a
    def eli(s,x,y,rx,ry,m=.35):   # miękka elipsa
        d=np.sqrt(((s.X-x)/rx)**2+((s.Y-y)/ry)**2);return np.clip((1-d)/m,0,1)
    def swiatlo(s,m,faza,typ):    # wpisz tam, gdzie mocniejsze
        w=m>s.A;s.A=np.where(w,m,s.A);s.P=np.where(w,faza,s.P);s.T=np.where(w,typ,s.T)
    def punkty(s,m,typ,sila=.6,roz=3,mi=2,mx=1e9,faza=None):
        """każda jasna plamka maski dostaje własną fazę; faza(x,y) – fala biegnąca"""
        if typ==OKNO and roz>2.4:m=nd.binary_fill_holes(cv2.morphologyEx((m>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))>0).astype(np.float32)   # całe okno, razem z prześwietlonym środkiem
        l,n=nd.label(m>.5)
        if not n:print("  brak plamek",s.k,typ);return 0
        ar=nd.sum(m>.5,l,range(1,n+1));cen=nd.center_of_mass(m>.5,l,range(1,n+1));ok=np.array([mi<=a<=mx for a in ar]);t=np.zeros(n+1,np.float32)
        for i,(cy,cx) in enumerate(cen):t[i+1]=(faza(cx,cy)%1 if faza else s.rs.rand())*.94+.03
        kk=np.concatenate([[False],ok])[l];d,(iy,ix)=nd.distance_transform_edt(~kk,return_indices=True);a=np.exp(-(d/roz)**2)*(d<roz*2.6);s.swiatlo((a*sila).astype(np.float32),t[l[iy,ix]],typ);return int(ok.sum())
    def plomien(s,*L,sila=.8,jas=.80):
        """płomienie (x,y,szer,wys): elipsa wokół jasnego miejsca, u góry rusza się mocniej"""
        for i,(x,y,w,h) in enumerate(L):
            f=s.rs.rand()*.9+.05;e=s.eli(x,y,w*.95,h*.85,.55);mc=np.clip(.55+.45*(y-s.Y)/h,.25,1);s.swiatlo(e*mc*sila,f,OGIEN)
            s.swiatlo(s.eli(x,y+h*.2,w*3.2,h*2.6,.95)*.24,f,MIGOT)
    def zar(s,m,sila,faza=None,typ=ZAR):s.swiatlo(m*sila,s.rs.rand()*.9+.05 if faza is None else faza,typ)
    def plyn(s,m,dx,dy):          # przepływ; dx,dy: liczby albo tablice, |d| <= 1
        w=m>.02;s.fx=np.where(w,dx*m,s.fx);s.fy=np.where(w,dy*m,s.fy);s.fb=np.where(w,0,s.fb)
    def rzeka(s,m,L,v=.7):        # kierunek wzdłuż łamanej L
        d2=np.full((H,W),1e9,np.float32);dx=np.zeros((H,W),np.float32);dy=dx.copy();wsp=0;P=[]
        for (x0,y0),(x1,y1) in zip(L,L[1:]):
            for i in range(24):P.append((x0+(x1-x0)*i/24,y0+(y1-y0)*i/24))
        P=np.array(P+[L[-1]],np.float32);T_=np.gradient(P,axis=0);T_=cv2.GaussianBlur(T_.astype(np.float32),(1,41),0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-6
        sm=cv2.resize(m,(400,225));X,Y=np.meshgrid(np.arange(400)*4,np.arange(225)*4);i=((X[...,None]-P[:,0])**2+(Y[...,None]-P[:,1])**2).argmin(-1);D=cv2.resize(T_[i].astype(np.float32),(W,H))
        sk=np.clip(.35+.65*(s.Y-L[0][1])/max(1,abs(L[-1][1]-L[0][1])),.3,1);s.plyn(m,D[...,0]*v*sk,D[...,1]*v*sk)
    def buja(s,m,dx,dy,faza=None):   # kołysanie całego przedmiotu; m z zapasem na tło
        w=m>.01;f=s.rs.rand()*.9+.05 if faza is None else faza;s.fx=np.where(w,dx*m,s.fx);s.fy=np.where(w,dy*m,s.fy);s.fb=np.where(w,1,s.fb)
        z=w&(s.A<.02);s.P=np.where(z,f,s.P);s.bf=getattr(s,'bf',np.zeros((H,W),bool))|z
    def gwiazdy(s,m,sila=.75,prog=.12,mx=60):
        w=np.array([np.percentile(s.L[y][m[y]>.5],70) if (m[y]>.5).any() else 1 for y in range(H)],np.float32);w=cv2.GaussianBlur(w[:,None],(1,31),0);t=(s.L-cv2.GaussianBlur(s.L,(0,0),5)>prog)&(m>.5)&(s.L>w+prog*.9);return s.punkty(t.astype(np.float32),GWIAZDA,sila,2.2,1,mx)
    def kontrast(s,sg=8,prog=.2):return ((s.V-cv2.GaussianBlur(s.V,(0,0),sg))>prog)
    def zapisz(s,out,pod=None):
        A=cv2.resize(s.A,(640,360),interpolation=cv2.INTER_AREA);kr=(s.A>.02)|getattr(s,'bf',False);iy,ix=nd.distance_transform_edt(~kr,return_distances=False,return_indices=True) if kr.any() else np.mgrid[0:H,0:W];P=s.P[iy,ix][::1,::1];T=s.T[iy,ix]
        c=(np.linspace(0,H-1,360).round().astype(int)[:,None],np.linspace(0,W-1,640).round().astype(int)[None]);P=P[c];T=T[c];q=lambda a,n:np.round(a*n)/n
        g=np.zeros((720,640,3),np.uint8);nz=cv2.dilate((A>.01).astype(np.uint8),np.ones((5,5)))>0;nzp=nz|(cv2.resize((getattr(s,'bf',np.zeros((H,W),bool))).astype(np.uint8),(640,360))>0);g[:360,:,0]=(q(A,31)*255);g[:360,:,1]=np.where(nzp,q(P,60)*255,0);g[:360,:,2]=np.where(nz,T*16+8,0)
        fx,fy=[cv2.resize(np.clip(a,-1,1),(640,360),interpolation=cv2.INTER_AREA) for a in(s.fx,s.fy)];fb=cv2.resize(s.fb,(640,360),interpolation=cv2.INTER_NEAREST);g[360:,:,0]=128+np.round(fx*31)*4;g[360:,:,1]=128+np.round(fy*31)*4;g[360:,:,2]=fb*255
        p=f"{out}/zyc-{s.k}.webp";from PIL import Image;Image.fromarray(g).save(p,"WEBP",lossless=True,quality=100,method=6)
        if pod:
            o=s.im*.45;hs=np.zeros((H,W,3),np.uint8);hs[...,0]=(s.T*16+4).astype(np.uint8);hs[...,1]=230;hs[...,2]=255;kol=cv2.cvtColor(hs,cv2.COLOR_HSV2BGR).astype(np.float32)/255;a=np.clip(s.A*1.3,0,1)[...,None];o=o*(1-a)+kol*a;ff=np.clip(np.hypot(s.fx,s.fy)*1.5,0,.8)[...,None];o=o*(1-ff)+np.where(s.fb[...,None]>.5,np.array([1,1,0],np.float32),np.array([1,.3,.1],np.float32))*ff;cv2.imwrite(f"{pod}/{s.k}.jpg",(np.clip(o,0,1)*255).astype(np.uint8))
        return os.path.getsize(p)
def Q_(k,*P):   # współrzędne obrazu źródłowego (układ 1600×900) → po rozsunięciu w srodziemie.py
    from srodziemie import dst
    return [[(dst(k,x),y) for x,y in p] for p in P]
D={}
def m(f):D[f.__name__]=f;return f
def cieple(s,v=.72,d=.22):return ((s.V>v)&(s.r-s.b>d))
@m
def arcade(s):
    e=((s.V>.62)|(s.L>.45)).astype(np.float32)
    for x in(165,262,360,462,560,655,752,850,950,1040,1150,1245,1350,1440):s.zar(s.pud(x-24,195,x+24,248,2)*e,.75,(x%97)/97,EKRAN)
    s.zar(s.wiel([(1062,285),(1165,305),(1160,415),(1048,400)],m=3)*np.clip(e+.2,0,1),.75,.3,EKRAN);s.zar(s.wiel([(0,270),(72,262),(88,365),(0,385)],m=3)*np.clip(e+.2,0,1),.75,.7,EKRAN)
    s.punkty(((s.V>.85)&(s.Y>163)&(s.Y<192)).astype(np.float32),ZAR,.5,7,60);s.zar(s.pud(1048,236,1170,284,5),.4);s.zar(s.pud(0,215,65,258,6),.4)
    t=s.pud(270,50,1330,94,6);s.swiatlo(t*.42,(s.X-270)/1060*.9+.05,FALA);s.punkty(((s.V>.6)&(s.Y>300)&(s.V-s.mn>.35)).astype(np.float32)*(1-s.pud(1000,180,1210,540)),ZAR,.6,5,12)
@m
def bagna(s):
    for x,y,r in json.loads((R/"wbudowane"/"bledne.json").read_text()):s.zar(s.eli(x,y+r*2.2,r*6,r*2.6,.95),.42,(x*.37)%1)
    s.swiatlo((s.woda>.3)*.45,.5,BLYSK)
@m
def biblioteka(s):s.plomien((107,144,16,34),(60,212,17,34),(1099,160,16,34),sila=.75)
@m
def bree(s):
    s.punkty((cieple(s,.86,.34)&(s.Y>250)&(s.Y<650)&(s.X>150)&(np.hypot(s.X-1200,(s.Y-480)*1.1)>82)).astype(np.float32),OKNO,.75,3,60);P=Q_("bree",[(234,436),(955,478),(342,558)])[0]
    for i,((x,y),r) in enumerate(zip(P,(30,30,14))):s.plomien((x,y,r*.55,r),sila=.55);s.swiatlo(s.eli(x,y+30,r*5,r*6,1)*np.clip((s.L-.25)*3,0,1)*.32,.2+i*.3,MIGOT)
    s.swiatlo(((s.Y>650)&cieple(s,.45,.22))*.55,.5,BLYSK)
@m
def burza(s):   # odblask na wodzie, blask latarni i okien na falach, żaglowiec kołysze się na fali
    s.swiatlo((cv2.GaussianBlur((s.L>.40).astype(np.float32),(0,0),1.5)*(s.Y>342)*(s.X<660)).astype(np.float32)*.55,.5,BLYSK);w=np.clip((s.r-s.b-.10)*4,0,1)*(s.Y>505)*(s.X>1050);s.swiatlo(cv2.GaussianBlur(w.astype(np.float32),(0,0),3)*.75,.4,MIGOT);s.zar(s.eli(1250,202,62,50,.95),.32,.2);s.zar(s.eli(40,372,34,24,.9),.5,.7,MIGOT)
    s.buja(cv2.GaussianBlur(s.wiel([(8,262),(128,262),(130,404),(4,404)]),(0,0),7),.20,.42)
@m
def cyberpunk(s):
    j=((s.V>.62)&(s.V-s.mn>.18)&(s.Y<345+(abs(s.X-800)>330)*230)).astype(np.float32);s.punkty(j,OKNO,.8,1.6,14,900)
    for a in([(290,35),(345,20),(385,190),(330,200)],[(360,75),(425,65),(450,245),(395,255)],[(440,0),(490,0),(505,100),(450,105)],[(515,0),(550,0),(560,180),(525,250)],[(1040,120),(1070,115),(1060,235),(1030,230)],[(1078,150),(1120,150),(1115,275),(1080,265)],[(1130,75),(1185,75),(1190,220),(1140,225)],[(1200,0),(1270,0),(1260,105),(1210,110)],[(1290,0),(1420,0),(1395,135),(1300,140)]):s.zar(s.wiel(a,m=4)*np.clip((s.V-.5)*4,0,1),.55,None,NEON)
    for x,y,r in((1130,720,62),(160,725,95),(355,625,60),(475,570,42),(1465,720,75),(1205,625,50),(1165,460,42),(1045,425,30),(1092,465,30),(1110,545,40),(605,365,26),(650,350,24),(965,340,26),(530,435,26),(600,410,24)):s.zar(s.eli(x,y,r*1.4,r*1.4,.95),.36)
@m
def czarnadziura(s):
    s.gwiazdy(s.pud(0,0,W,285)*(1-s.eli(1005,150,500,190)),.8);[s.zar(s.eli(x,y,75,75,.8),.6) for x,y in((95,610),(1105,655))]
    cx,cy=1005,115;dx,dy=s.X-cx,s.Y-cy;cl=(s.L>.30)&(s.Y<290);d=np.hypot(dx,dy*5.2);m1=(np.clip((560-d)/120,0,1)*np.clip(1-abs(s.Y-118)/52,0,1)*cl).astype(np.float32);m1=cv2.GaussianBlur(m1,(0,0),3);s.plyn(m1,-.75*np.ones_like(s.X),.10*np.sign(-dx))
    rr=np.hypot(dx/165,(s.Y-118)/172);m2=cv2.GaussianBlur(((rr>.86)&(rr<1.12)&(abs(s.Y-118)>40)&(s.Y<288)).astype(np.float32),(0,0),3);n=np.hypot(dx,s.Y-118)+1e-3;s.plyn(m2,-(s.Y-118)/n*.5*-1,dx/n*.5*-1)
    for x,y,r in((95,136,20),(222,155,18),(582,128,20),(585,192,14),(512,216,24),(652,240,14),(750,250,16),(1270,135,16),(1335,130,20),(1300,275,30),(1370,265,20),(1435,215,22),(1470,260,24),(1500,128,30),(1555,270,20)):s.buja(s.eli(x,y,r*1.9,r*1.9,.45),.10*s.rs.choice((-1,1)),.30)
@m
def emynmuil(s):
    (x,y),=Q_("emynmuil",[(677,169)])[0];s.zar(s.eli(x,y,120,120,.95),.22)
@m
def pociag(s):   # lampy oddychają ciepłym światłem, frędzle przy zasłonach i róża lekko się kołyszą
    for x in(70,1214):s.zar(s.eli(x,440,104,70,.8),.22,.3+x/3000,MIGOT);s.zar(s.eli(x,600,150,60,.95),.16,.3+x/3000,MIGOT)
    for x in(337,1070):s.zar(s.eli(x,80,44,46,.9),.24,x/1500,MIGOT)
    for i,x in enumerate((291,400,1013,1112)):s.buja(cv2.GaussianBlur(s.pud(x-13,306,x+13,364)*np.clip((s.Y-300)/50,0,1),(0,0),3).astype(np.float32),.30,.0,.2+.2*i)
    s.buja(cv2.GaussianBlur(s.pud(1336,338,1424,412)*np.clip((430-s.Y)/70,0,1),(0,0),6).astype(np.float32),.16,.05,.55)
@m
def korytarz(s):   # lampy oddychają, zasłony z frędzlami i zasłonka w przedziale kołyszą się razem z wagonem
    for x,y,rx,ry,k in((770,112,120,70,.20),(770,174,60,38,.18),(392,232,62,62,.26),(541,260,34,34,.22),(606,270,24,24,.2),(643,277,20,20,.2),(1058,236,40,44,.22),(1123,236,40,44,.22),(1263,326,74,64,.24),(1557,326,74,64,.24),(893,272,18,20,.2),(943,262,22,24,.2)):s.zar(s.eli(x,y,rx,ry,.9),k,.1+(x%97)/110,MIGOT)
    zas=lambda P,sila,f:s.buja(cv2.GaussianBlur((s.wiel(P,m=3)).astype(np.float32),(0,0),2.5)*np.clip((s.Y-P[0][1]-20)/160,0,1).astype(np.float32),sila,.05,f)
    zas([(280,106),(336,122),(357,450),(358,512),(345,605),(300,605)],.34,.15);zas([(393,150),(431,156),(424,540),(394,540)],.30,.35);zas([(496,190),(519,198),(519,455),(500,455)],.24,.55);zas([(534,206),(553,210),(553,442),(536,442)],.22,.7)
    zas([(1407,80),(1474,64),(1476,732),(1408,700)],.30,.25)
@m
def jezioro(s):   # smuga księżyca i odbicia okien migocą na fali, latarnie i chatka lekko przygasają, gwiazdy mrugają
    w=np.clip(s.woda,0,1);s.swiatlo(cv2.GaussianBlur((s.L>.30).astype(np.float32),(0,0),1.6)*w*(s.X<220)*.62,.5,BLYSK);c=np.clip((s.r-s.b-.06)*4,0,1)*(s.Y>352)*(s.Y<470)*(s.X>1100)*(s.X<1225);s.swiatlo(cv2.GaussianBlur(c.astype(np.float32),(0,0),2.5)*.7,.35,BLYSK)
    s.zar(s.eli(1257,346,66,68,.95),.36,.2,MIGOT);s.zar(s.eli(1150,328,30,18,.9),.3,.45,MIGOT);s.gwiazdy(s.pud(0,0,W,250)*(1-s.eli(105,128,150,130)),.8,.10)
@m
def meteory(s):   # gwiazdy mrugają, latarenka i okna we wsi oddychają, strumień odbija niebo
    s.gwiazdy(s.pud(0,0,W,478)*(1-s.eli(1210,390,250,220)),.75,.09);s.zar(s.eli(1155,596,54,40,.95),.42,.3,MIGOT);s.punkty((cieple(s,.60,.22)&(s.Y>560)&(s.Y<586)&(s.X>315)&(s.X<640)).astype(np.float32),OKNO,.5,3,2);s.swiatlo(cv2.GaussianBlur(s.woda,(0,0),2)*.4,.6,FALA)
@m
def wydmy(s):   # ognisko, lampy w namiocie i ciepły blask na piasku
    s.zar(s.eli(1238,648,34,44,.95),.75,.2,OGIEN);s.zar(s.eli(1240,668,150,34,.9),.34,.55,MIGOT);s.zar(s.eli(1265,628,30,26,.9),.34,.1,MIGOT);s.zar(s.eli(1353,626,30,26,.9),.34,.7,MIGOT)
@m
def tundra(s):   # ogień w czumie prześwieca przez skóry, latarenka, odbicie w lodzie
    s.zar(s.eli(1250,510,66,70,.95),.40,.3,MIGOT);s.zar(s.eli(1255,556,120,26,.9),.30,.45,MIGOT);s.zar(s.eli(1300,551,24,22,.95),.42,.8,MIGOT);s.zar(s.eli(1248,690,40,34,.9),.34,.3,MIGOT)
@m
def peron(s):   # latarnie na peronie i latarenka przy sankach oddychają, okna stacji lekko przygasają (gwiazdami, pociągiem i zegarem rusza AKTY)
    for i,(x,y) in enumerate(((250,463),(560,446),(870,446),(1118,446),(1372,446),(1590,446))):s.zar(s.eli(x,y,30,34,.9),.30,.13+.29*i%1,MIGOT)
    s.zar(s.eli(1425,806,60,46,.95),.42,.4,MIGOT);[s.zar(s.eli(x,512,24,30,.9),.22,f,OKNO) for x,f in((1109,.1),(1160,.5),(1226,.8),(1292,.3),(1342,.65),(1476,.9))]
@m
def fantasy(s):
    s.swiatlo((s.woda>.4)*(s.L>.62)*.85,.5,BLYSK);s.rzeka(np.clip(s.woda*1.4,0,1),[(640,480),(560,520),(470,585),(640,620),(760,640),(1000,680),(1500,730)],.55)
@m
def felt(s):s.zar(s.pud(0,120,W,180,20)*(s.L>.10),.22)
@m
def gondor(s):
    s.swiatlo((s.woda>.25)*.75,.5,BLYSK)
@m
def gory(s):s.punkty((cieple(s,.85,.3)&(s.Y<360)).astype(np.float32),MIGOT,.75,14,60)
@m
def grabow(s):
    w=s.wiel([(1385,549),(1326,519),(1246,499),(1163,492),(1092,498),(1046,517),(1039,546),(1080,580),(1167,609),(1276,621),(1366,611),(1404,583)],m=3)*np.clip((s.b-s.r-.06)*7,0,1);s.plyn(w*.8,(s.X-1213)/170*.22,(s.Y-549)/60*.16);s.swiatlo(w*.7,.5,BLYSK)
@m
def halloween(s):
    j=(cieple(s,.86,.30)&(s.Y>390)&(s.g>.5));s.punkty(j.astype(np.float32),MIGOT,.85,16,30);s.punkty((cieple(s,.72,.18)&(s.Y<245)&(s.X>1020)&(s.X<1180)).astype(np.float32),OKNO,.8,2.6,20)
    s.plomien((317,780,14,32),(722,812,14,32),(806,780,14,36),(847,812,13,30),sila=.7);s.zar(s.eli(446,728,120,60,.7),.45);s.zar(s.eli(217,50,110,95,.8),.22);s.gwiazdy(s.pud(560,0,1000,170),.7,.10)
@m
def helmowy(s):
    P=lambda *q:Q_("helmowy",[(x/1.28,y/1.28) for x,y in q])[0]
    for (x,y),(w,h) in zip(P((138,492),(1238,630),(1605,500)),((30,48),(14,26),(10,18))):s.plomien((x,y,w,h),sila=.9)
    s.plomien(*[(x,y,7,11) for x,y in P((606,592),(684,595),(787,600),(902,598),(1041,597))],sila=.7);s.punkty((cieple(s,.62,.3)&(s.X>1200)&(s.X<1480)&(s.Y>285)&(s.Y<345)).astype(np.float32),OKNO,.75,2.6,20)
    (x,_),=P((1240,900));mok=np.clip((s.r-s.b-.06)*5,0,1)*(s.Y>690);s.swiatlo(s.eli(x,800,75,150,.8)*mok*.7,.35,MIGOT);s.swiatlo(s.eli(130,850,150,80,.8)*mok*.6,.8,MIGOT);s.swiatlo(((s.L>.24)&(s.Y>690)&(s.r-s.b<.05))*.5,.5,BLYSK)
@m
def isengard(s):
    s.plomien((145,545,46,64),(663,612,20,32),(462,570,13,22),(1545,578,34,44),(1446,564,12,18),sila=.95);s.plomien((1007,563,6,7),(880,564,5,5),(919,564,5,5),(1365,553,7,8),sila=.6)
    s.punkty((cieple(s,.62,.35)&(s.X>1170)&(s.X<1230)&(s.Y>250)&(s.Y<495)).astype(np.float32),MIGOT,.7,4,6);s.zar(s.eli(640,630,120,16,.6)*np.clip((s.r-.45)*5,0,1),.6)
@m
def ithilien(s):
    w=s.wiel(*Q_("ithilien",[(990,320),(1106,310),(1104,440),(1092,582),(958,584),(980,440)]),m=4)*np.clip((s.L-.40)*4,0,1);s.plyn(w,0*s.X,np.ones_like(s.X));x=Q_("ithilien",[(1030,0)])[0][0][0];s.swiatlo(s.eli(x,582,100,22,.6)*.9,.5,BLYSK);s.swiatlo((s.woda>.3)*.6,.5,BLYSK)
@m
def jarmark(s):
    s.punkty(((s.V>.93)&(s.mn>.5)&s.kontrast(9,.12)&(((s.Y>86)&(s.Y<128))|((s.Y>255)&(s.Y<350)))).astype(np.float32),LAMP,.62,6,8);t=s.wiel([(770,15),(812,195),(722,195)]);s.punkty(((s.V>.82)&s.kontrast(6,.10)&(t>.5)).astype(np.float32),LAMP,.85,4,3)
    s.plomien((140,806,16,34),(990,806,15,34),sila=.55);s.punkty((cieple(s,.86,.35)&(s.Y>108)&(s.Y<250)&(t<.5)).astype(np.float32),OKNO,.8,3,70,900);s.gwiazdy(s.pud(0,0,W,80),.7,.10)
@m
def jesien(s):s.zar(s.eli(230,140,26,34,.7),.5,.2,MIGOT);s.zar(s.eli(1172,134,28,36,.7),.5,.6,MIGOT)
@m
def karnawal(s):
    z=((s.V>.90)&(s.mn>.42)&s.kontrast(9,.10)&(s.Y<92)&(abs(s.X-388)>90)&(abs(s.X-1326)>74));s.punkty(z.astype(np.float32),FALA,.72,7,10,900,lambda x,y:x/1600*2.6)
    s.zar(s.eli(388,108,78,78,.15),.8,.3,EKRAN);s.zar(s.eli(1326,92,60,60,.15),.8,.7,EKRAN)
    for x,y,rx,ry in((92,205,52,60),(208,218,44,54),(158,308,42,52),(36,285,44,56),(1217,198,46,58),(1163,268,42,54),(1265,300,40,52),(1505,238,52,62),(1560,310,48,58)):s.buja(np.maximum(s.eli(x,y,rx*1.5,ry*1.45,.45),s.eli(x+20,y+ry*1.4,26,50,.6)*.6),.42*s.rs.uniform(.7,1.1),.30)
    y0=lambda x:np.interp(x,[40,220,420,600,770,940,1130,1330,1560],[125,158,150,110,78,110,150,158,120]);b=np.clip(1-abs(s.Y-y0(s.X)-14)/44,0,1)*(abs(s.X-388)>92)*(abs(s.X-1326)>76);w=(b>.02)&(s.fb<.5);s.fx=np.where(w,.10*b,s.fx);s.fy=np.where(w,.16*b,s.fy);s.fb=np.where(w,1,s.fb);z=w&(s.A<.02);s.P=np.where(z,(s.X/1600*.9+.05),s.P);s.bf|=z
@m
def kosmos(s):
    s.gwiazdy(s.pud(0,0,W,235)*(1-s.eli(1065,112,110,110)),.85);r=s.eli(1062,112,92,96,.12)*(1-cv2.GaussianBlur(s.wiel([(1118,70),(1165,150),(1180,250),(1030,250),(1060,150)]),(0,0),4));s.plyn(r,.32*np.ones_like(s.X),.03*np.ones_like(s.X))
@m
def kosmos2(s):
    s.gwiazdy(s.pud(260,0,W,345),.85);sl=s.eli(75,45,262,262,.25);s.swiatlo(sl*.22,.4,OGIEN);s.zar(s.eli(75,45,300,300,.9),.16)
    for x,y,r in((85,410,48),(1110,410,42),(85,600,85),(1090,645,85)):s.zar(s.eli(x,y,r*1.25,r*1.25,.7),.6)
    j=((s.L<.20)&(s.Y<330)&(s.X>200)&(cv2.GaussianBlur(s.L,(0,0),14)-s.L>.03)).astype(np.float32);j=cv2.morphologyEx(j,cv2.MORPH_OPEN,np.ones((5,5)));l,n=nd.label(j)
    for i,(o,a) in enumerate(zip(nd.find_objects(l),nd.sum(j,l,range(1,n+1)))):
        if 90<a<1800:
            y,x=[(q.start+q.stop)/2 for q in o];r=max(o[0].stop-o[0].start,o[1].stop-o[1].start)/2
            if abs(x-1062)<80 and abs(y-200)<80:continue
            s.buja(s.eli(x,y,r*2+6,r*2+6,.5),.12*s.rs.choice((-1,1)),.34)
    s.plyn(s.eli(1062,205,84,88,.10)*(1-s.eli(1062,205,20,8,.1)*0),.22*np.ones_like(s.X),.06*np.ones_like(s.X))
@m
def kupala(s):
    s.plomien((50,420,44,56),(415,762,12,26),(851,772,14,32),(1104,775,13,32),(1115,600,13,30),(112,648,14,30),(347,308,6,14),(700,308,6,14),(1010,358,6,13),(1077,408,7,15),sila=.85);s.gwiazdy(s.pud(0,0,W,120)*(1-s.eli(1118,55,60,60)),.8,.10);s.zar(s.eli(1118,55,120,100,.95),.22)
    for x,y,rx,ry in((1130,615,85,42),(115,665,100,45)):s.buja(s.eli(x,y,rx,ry,.5),.16,.26)
@m
def las(s):
    s.punkty(((s.r>.72)&(s.g>.72)&s.kontrast(7,.16)&(s.Y>130)&(s.Y<430)).astype(np.float32),LAMP,.9,6,2,400)
    for x,y,rx,ry in((1455,760,75,60),(1560,735,55,45),(1520,805,60,45),(1240,745,46,34),(1265,698,28,24),(1265,520,40,30),(960,845,30,26),(560,852,32,28),(607,862,20,18),(45,835,70,55),(20,570,40,40),(62,540,26,22),(115,885,45,30)):s.zar(s.eli(x,y,rx*1.2,ry*1.2,.7),.55)
    s.rzeka(np.clip(s.woda*1.5,0,1),[(640,345),(690,390),(745,440),(720,510),(620,590),(500,680),(330,780),(180,880)],.75);s.swiatlo((s.woda>.5)*.55,.5,BLYSK)
@m
def lato(s):s.zar(s.eli(1060,50,330,170,1),.22)
@m
def lorien(s):
    for (x,y),r in zip(Q_("lorien",[(299,280),(443,452),(761,402),(1091,210)])[0],(40,20,24,40)):s.zar(s.eli(x,y,r*2.6,r*2.6,.95),.55);s.buja(s.eli(x,y,r*.85,r*1.5,.35),.30,.05)
@m
def mars(s):s.punkty((cieple(s,.85,.12)&(s.Y>285)&(s.Y<390)&(s.L>.7)).astype(np.float32),MIGOT,.45,7,30);s.zar(s.eli(1090,462,75,34,.6),.35)
@m
def marzanna(s):
    s.rzeka(np.clip(s.woda*1.5,0,1),[(1145,290),(1110,320),(1180,380),(1230,440),(1215,520),(1130,600),(1040,690),(950,790),(890,890)],.85);s.swiatlo((s.woda>.5)*.7,.5,BLYSK)
@m
def mikolajki(s):
    s.punkty((cieple(s,.80,.30)&(s.Y>200)&(s.Y<290)).astype(np.float32),OKNO,.9,3.2,60);s.plomien((103,602,14,34),(1002,528,10,24),sila=.6);s.gwiazdy(s.pud(0,0,W,95)*(1-s.eli(1100,65,60,60)),.8,.09);s.zar(s.eli(1100,65,110,90,.95),.2)
@m
def mordor(s):
    q=lambda *P:Q_("mordor",*P);lw=np.clip((s.r-.72)*6,0,1)*np.clip((s.g-.20)*7,0,1);lw=cv2.GaussianBlur(cv2.morphologyEx(lw,cv2.MORPH_CLOSE,np.ones((7,7))),(0,0),1.8)
    ld=lw*np.clip((s.Y-334)/44,0,1)
    for P,L,v in(([(596,325),(710,325),(790,560),(640,640),(440,640),(440,560),(640,480)],[(645,360),(665,420),(690,480),(730,528),(690,552),(610,585),(505,610)],.8),([(400,340),(614,325),(600,440),(250,560),(240,520)],[(605,385),(560,425),(500,475),(390,512),(290,540)],.6),([(740,500),(1600,560),(1600,640),(700,640)],[(745,530),(853,572),(1013,592),(1467,614)],.55),([(1090,735),(1420,860),(1420,899),(1080,780)],[(1106,752),(1173,787),(1280,813),(1380,887)],.7),([(230,560),(700,600),(700,690),(230,780)],[(690,625),(590,650),(400,680),(250,712)],.4)):s.rzeka(np.clip(ld*s.wiel(*q(P),m=13)*1.4,0,1),q(L)[0],v)
    s.swiatlo(ld*.6,.5,LAWA);x=q([(623,0)])[0][0][0];s.plomien((x,330,84,66),sila=.75);s.zar(s.eli(x,250,250,170,1),.22,.4,MIGOT);s.punkty(((s.r>.62)&(s.g<.42)&(s.wiel(*q([(1225,120),(1335,120),(1345,430),(1420,300),(1430,440),(1190,450)]))>.5)).astype(np.float32),MIGOT,.8,5,4)
@m
def moria(s):
    q=Q_("moria",[(195,553),(1052,444),(420,571),(723,532),(547,545)])[0];s.plomien(*[(x,y,w,h) for (x,y),(w,h) in zip(q,((36,58),(24,48),(10,18),(10,20),(26,40)))],sila=.85)
    for x,y,rx,ry,f in((40,360,120,260,.15),(110,820,150,90,.15),(1250,380,130,270,.6),(1200,820,150,80,.6),(480,350,110,200,.3),(1010,430,120,220,.6)):s.swiatlo(s.eli(x,y,rx,ry,1)*np.clip((s.L-.10)*5,0,1)*.42,f,MIGOT)
    s.zar(s.eli(q[4][0],520,130,130,1),.42,.4)
@m
def niepodleglosc(s):
    s.plomien((1445,440,46,80),(40,322,30,44),(1083,325,26,44),(238,266,14,26),(902,266,12,24),sila=.9);s.punkty(((s.V>.80)&(s.Y>805)&(((s.X<360))|((s.X>840)&(s.X<1390)))).astype(np.float32),MIGOT,.7,12,120);s.punkty((cieple(s,.80,.20)&(s.Y>60)&(s.Y<285)&((s.X<480)|(s.X>1140))).astype(np.float32),OKNO,.85,2.6,70,1500)
    for x,y,rx,ry,f in((1470,640,110,120,.2),(40,450,70,110,.5),(1090,440,70,90,.7)):s.swiatlo(s.eli(x,y,rx,ry,1)*np.clip((s.L-.3)*3,0,1)*.34,f,MIGOT)
@m
def night(s):
    z=[(220,155,95,95),(415,165,50,85),(595,165,85,85),(792,165,80,80),(995,165,85,90),(1180,160,75,75),(1365,155,60,85),(40,515,60,55),(1092,520,55,50),(90,840,80,65),(1075,830,60,65),(995,850,50,50),(330,862,90,22),(560,867,90,22),(780,863,95,22)]
    for i,(x,y,rx,ry) in enumerate(z):f=s.rs.rand()*.9+.05;s.zar(s.eli(x,y,rx*1.5,ry*1.5,.7),.62,f,NEON);(s.zar(s.eli(x if i!=0 else 280,470,80,80,.6),.45,f,NEON) if i<7 else None)
@m
def nocne(s):s.gwiazdy(s.pud(0,0,W,228)*(1-s.eli(1105,55,70,70)),.9,.10);s.zar(s.wiel([(0,335),(80,330),(150,410),(105,450),(0,400)],m=9),.5,.3,MIGOT);s.plomien((90,565,12,22),sila=.6);s.zar(s.eli(1105,55,130,110,.95),.24)
@m
def plaza(s):s.swiatlo((s.woda>.4)*np.clip((s.L-.45)*4,.15,1)*.62,.5,BLYSK)
@m
def przystanie(s):
    q=lambda *P:Q_("przystanie",*P);s.swiatlo(np.maximum(s.wiel(*q([(470,556),(720,556),(700,612),(480,602)]),m=8)*1.0,(s.woda>.4)*.45)*.95,.5,BLYSK);s.zar(s.wiel(*q([(420,380),(600,380),(640,540),(430,540)]),m=30),.22)
    for i,((x,y),r) in enumerate(zip(q([(131,428),(275,522),(205,508)])[0],(24,9,8))):s.zar(s.eli(x,y,r*2.6,r*3,.95),.6,.2+i*.3,MIGOT)
    s.buja(s.wiel(*q([(775,470),(850,180),(995,95),(1110,200),(1140,380),(1195,455),(1140,610),(810,600)]),m=16),.10,.14,.5)
@m
def pustynia(s):
    s.plomien((1064,530,34,52),(78,800,13,30),(1044,818,12,28),sila=.85);s.gwiazdy(s.pud(0,0,W,140)*(1-s.eli(1092,46,60,60)),.8,.10);s.zar(s.wiel([(1060,240),(1125,240),(1190,345),(1005,345)],m=12),.42,.3,MIGOT);s.zar(s.wiel([(0,250),(60,240),(100,340),(0,360)],m=12),.42,.7,MIGOT);s.zar(s.eli(1064,590,230,95,1),.32,.5,MIGOT);s.zar(s.eli(1092,46,120,100,.95),.22)
@m
def puszcza(s):
    for x,y,r in((1347,555,34),(1378,660,48),(1313,702,18),(1334,745,20),(1593,415,18),(1020,633,16),(1337,222,10),(1665,268,18),(1048,1090,28),(180,540,12),(406,845,11),(1335,928,11),(1622,1045,14),(1115,1003,14),(1213,995,10),(1035,987,12),(960,960,18),(1328,1033,14),(558,903,9),(750,1013,8),(1705,1095,22),(1368,970,18),(987,707,10)):
        (a,b),=Q_("puszcza",[(x/1.28,y/1.28)])[0];s.zar(s.eli(a,b,r*1.3,r*1.1,.8),.62)
    s.zar(s.wiel([(560,60),(760,60),(700,560),(470,600)],m=40),.20)
@m
def retro(s):
    w=((s.b>.42)&(s.b-s.r>.25)&(s.Y>270)&(s.X>1100)).astype(np.float32);w=cv2.GaussianBlur(cv2.morphologyEx(w,cv2.MORPH_OPEN,np.ones((7,7))),(0,0),3);s.rzeka(np.clip(w,0,1),[(1190,290),(1180,340),(1260,390),(1350,450),(1330,560),(1260,650),(1230,760),(1260,890)],.6);s.swiatlo((w>.6)*.9,.5,BLYSK)
    for x,y,rx,ry in((50,545,52,44),(1095,510,34,48),(62,860,36,38),(180,866,38,34),(978,865,36,34),(1090,845,42,32)):s.buja(s.eli(x,y,rx*1.35,ry*1.35,.35),0,.55)
@m
def rivendell(s):
    q=Q_("rivendell",[(610,395),(652,395),(660,590),(606,590)],[(758,384),(802,384),(800,604),(752,604)],[(955,398),(1002,398),(992,625),(936,625)],[(1366,342),(1432,342),(1436,560),(1402,632),(1362,632)]);w=s.wiel(*q,m=3)*np.clip((s.L-.36)*4,0,1);s.plyn(w,0*s.X,.9*np.ones_like(s.X))
    s.rzeka(np.clip(s.woda*1.6,0,1)*(s.fy<.05),Q_("rivendell",[(612,604),(660,625),(700,650),(780,668),(900,690),(1110,694),(1320,690)])[0],.45);s.swiatlo((s.woda>.3)*.6,.5,BLYSK)
    for (x,y),r in zip(Q_("rivendell",[(632,596),(778,606),(962,628),(1396,634)])[0],(46,52,60,70)):s.swiatlo(s.eli(x,y,r,r*.35,.8)*.7,.5,BLYSK)
@m
def stacja(s):
    o=np.hypot((s.X-690)/500,(s.Y-330)/360)<.985;z=cv2.GaussianBlur((o&(s.Y<262)&~((s.X>395)&(s.X<436))&~((s.X>650)&(s.X<692))&~((s.X>906)&(s.X<948))&(s.X>205)&(s.X<1175)&((s.L>.05)|(s.b>.1))).astype(np.float32),(0,0),3);s.plyn(z,.40*np.ones_like(s.X),-.05*np.ones_like(s.X));s.gwiazdy(s.pud(0,0,W,260)*(1-o),.8,.10)
    n=((s.b>.72)&(s.b-s.r>.12)&(s.Y>318)&(s.Y<580)&(np.minimum(abs((s.Y-330)*1.96-(470-s.X)),abs((s.Y-330)*1.92-(s.X-1130)))<46)).astype(np.float32);s.swiatlo(cv2.GaussianBlur(n,(0,0),4)*.75,np.clip((s.Y-320)/280,0,1)*.9+.05,FALA);s.swiatlo(s.pud(205,322,1395,344,5)*.5,abs(s.X-800)/650*.9+.05,FALA)
    s.zar(s.wiel([(1008,402),(1112,408),(1100,455),(990,445)],m=2)*(s.V>.5),.9,.3,EKRAN);s.zar(s.wiel([(1118,405),(1212,412),(1205,462),(1106,458)],m=5),.35);s.zar(s.wiel([(0,380),(46,375),(46,408),(0,415)],m=2)*(s.V>.5),.9,.7,EKRAN);s.zar(s.wiel([(48,372),(148,365),(140,410),(48,418)],m=5),.35)
@m
def starylas(s):
    s.rzeka(np.clip(s.woda*1.5,0,1),[(660,600),(790,608),(860,640),(1010,665),(1180,712),(1400,770),(1600,830)],.75);s.swiatlo((s.woda>.3)*.7,.5,BLYSK)
    s.zar(s.wiel([(560,60),(700,60),(640,520),(440,560)],m=44),.24);s.zar(s.wiel([(1290,120),(1440,120),(1400,330),(1300,330)],m=26),.12)
@m
def starylasnoc(s):   # rzeka jak w dziennym lesie, świecące grzybki
    s.rzeka(np.clip(s.woda*1.5,0,1),[(660,600),(790,608),(860,640),(1010,665),(1180,712),(1400,770),(1600,830)],.6);s.swiatlo((s.woda>.3)*.7,.5,BLYSK)
    for i,(x,y,r) in enumerate(((311,612,52),(36,652,46),(646,612,36),(996,790,72),(1245,612,52))):s.zar(s.eli(x,y,r,r*.62,.9),.5,(i*.37)%.9+.05,NEON)
@m
def steampunk(s):s.zar(s.eli(1257,360,46,60,.9),.6,.2,MIGOT);s.zar(s.eli(36,405,52,64,.9),.6,.7,MIGOT);s.zar(s.eli(560,118,175,175,.4),.13)
@m
def swieta(s):
    s.plomien((1357,243,52,56),(1256,312,12,32),(12,460,15,34),(85,445,11,26),sila=.85);t=s.wiel([(120,0),(260,0),(320,240),(110,250)]);s.punkty(((s.V>.86)&s.kontrast(6,.12)&((t>.5)|((s.Y<72)&(s.X>1215)))).astype(np.float32),LAMP,.85,5,3,500);s.zar(s.eli(1366,350,190,130,1),.34,.4,MIGOT)
@m
def sylwester(s):
    s.punkty(((s.V>.93)&s.kontrast(9,.12)&(s.Y>288)&(s.Y<326)).astype(np.float32),LAMP,.62,7,8,900);s.punkty(((s.V>.62)&s.kontrast(6,.15)&(s.Y>140)&(s.Y<288)).astype(np.float32),OKNO,.85,1.8,3,120)
@m
def synthwave(s):
    j=np.clip((s.r-.45)*2.2,0,1)*(s.b>.4);ff=np.clip(1-60/(np.maximum(s.Y-262,1)+55),0,1);s.swiatlo((j*np.clip((s.Y-275)/30,0,1)*(s.Y>272)*.78).astype(np.float32),ff*.94+.03,FALA)
    g=((s.b>.55)&(s.g-s.r>.05)&(s.Y<345)).astype(np.float32);s.swiatlo(cv2.GaussianBlur(g,(0,0),2)*.8,abs(s.X-790)/800*.9+.05,FALA);s.gwiazdy(s.pud(0,0,W,150)*(1-s.eli(785,130,150,150)),.8,.09);s.zar(s.eli(785,130,170,150,.5),.22);s.zar(s.eli(1065,770,120,50,.8),.5)
    for x,y in((965,825),(100,800),(30,820)):s.zar(s.eli(x,y,75,65,.7),.55,None,NEON)
@m
def szachy(s):s.zar(s.pud(0,0,W,270,40),.34,.3)
@m
def szaruga(s):
    s.punkty((cieple(s,.62,.20)&(s.Y<360)&~((abs(s.X-1117)<40)&(s.Y>140)&(s.Y<235))&~((abs(s.X-990)<20)&(s.Y>185)&(s.Y<220))).astype(np.float32),OKNO,.9,2.6,24);s.zar(s.eli(1117,188,70,80,.9),.5,.2,MIGOT);s.zar(s.eli(990,202,36,40,.9),.5,.6,MIGOT);s.swiatlo(s.eli(960,470,90,190,1)*np.clip((s.L-.2)*4,0,1)*.4,.2,MIGOT)
@m
def teleturniej(s):
    z=((s.V>.92)&(s.mn>.38)&s.kontrast(9,.10));u=z&((s.Y<110)|((s.Y>290)&(s.Y<405))|((s.Y>545)&(s.Y<740)&((s.X<440)|(s.X>1190)))|(s.Y>825))&~((s.X<120)&(s.Y>330)&(s.Y<620));s.punkty(u.astype(np.float32),FALA,.72,7,8,700,lambda x,y:x/1600*3.4+(y>700)*.3)
    for i,x in enumerate((385,540,676,800,925,1062,1212)):s.zar(s.pud(x-62,124,x+62,248,7),.42,i/7*.9+.05,FALA)
    a=np.arctan2((s.Y-615)/220,(s.X-800)/535)/(2*math.pi)+.5;rr=np.hypot((s.X-800)/535,(s.Y-618)/222);s.swiatlo(np.clip(1-abs(rr-1)/.05,0,1)*.6,(a*2%1)*.94+.03,FALA);r2=np.hypot((s.X-800)/290,(s.Y-540)/110);a2=np.arctan2((s.Y-540)/110,(s.X-800)/290)/(2*math.pi)+.5;s.swiatlo(np.clip(1-abs(r2-1)/.07,0,1)*.6,(a2%1)*.94+.03,FALA)
    s.zar(s.wiel([(1040,395),(1145,400),(1138,460),(1045,460)],m=8),.42);s.zar(s.wiel([(0,375),(80,378),(82,430),(0,432)],m=8),.42)
@m
def walentynki(s):
    s.punkty(((s.V>.95)&(s.mn>.5)&s.kontrast(9,.08)&(s.Y<100)&((s.X<535)|(s.X>1020))).astype(np.float32),LAMP,.6,7,8,700);z=s.wiel([(505,60),(720,60),(710,170),(615,255),(500,170)]);s.punkty(((s.V>.95)&(s.mn>.66)&(z>.5)).astype(np.float32),FALA,.75,6,4,900,lambda x,y:math.atan2(y-150,x-608)/(2*math.pi)+.5);s.zar(s.eli(608,140,170,160,.95),.22)
    s.plomien((1268,540,16,38),(1282,545,11,30),(42,505,15,34),(80,390,12,28),(10,385,14,32),sila=.75)
@m
def zaduszki(s):
    z=((s.V>.72)&(s.V-s.mn>.25)&((s.Y>235))&(s.Y<470)).astype(np.float32);s.punkty(z,MIGOT,.95,7,10,2500);s.punkty(((s.V>.80)&(s.Y>560)&(s.V-s.mn>.2)&~((s.X>170)&(s.X<385)&(s.Y<830))&~((s.X>785)&(s.X<900))).astype(np.float32),MIGOT,.95,18,150)
@m
def zima(s):s.plomien((82,560,13,38),(1004,808,14,40),sila=.6);s.zar(s.eli(120,580,150,70,1),.3,.3,MIGOT);s.zar(s.eli(1010,830,190,80,1),.3,.7,MIGOT);s.gwiazdy(s.pud(0,0,W,100)*(1-s.eli(1092,42,60,60)),.8,.07);s.zar(s.eli(1092,42,110,100,.95),.22)
@m
def zorza(s):
    z=np.clip((s.g-s.r-.10)*3.2,0,1)*np.clip((205-s.Y)/40,0,1);c=cv2.GaussianBlur((s.L<.17).astype(np.float32)*(s.Y>40),(0,0),2);s.swiatlo(cv2.GaussianBlur(z,(0,0),5)*np.clip(1-c*1.5,0,1)*.95,.5,ZORZA);s.gwiazdy(s.pud(0,0,W,110)*(1-np.clip(z*2,0,1)),.8,.10);s.plomien((66,520,11,26),sila=.55);s.zar(s.eli(80,545,170,45,1),.3,.4,MIGOT)
    for x,y in((60,875),(158,878),(520,875),(990,860),(1038,840),(1085,868),(1120,868)):s.zar(s.eli(x,y,34,36,.6),.7)
@m
def shire(s):
    for i,(x,y,rx,ry) in enumerate(((137,332,13,20),(1138,308,13,26),(695,298,13,24),(979,290,22,18),(1390,297,19,18),(1103,231,11,11),(656,217,11,11),(1428,234,9,9))):s.zar(s.eli(x,y,rx*1.5,ry*1.5,.6),.62,i*.137%.9+.05,OKNO)
if __name__=="__main__":
    a=sys.argv[1:];pod=None
    if "--podglad" in a:i=a.index("--podglad");pod=a[i+1];os.makedirs(pod,exist_ok=True);a=a[:i]+a[i+2:]
    os.makedirs(a[0],exist_ok=True);sm=0
    for k in a[1:] or D:s=S(k);D[k](s);n=s.zapisz(a[0],pod);sm+=n;print(k,n)
    print("razem",round(sm/1024),"kB")
