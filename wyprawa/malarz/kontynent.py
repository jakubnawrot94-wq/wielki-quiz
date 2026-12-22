"""Mapa Wyprawy (od 2.1.0): cały kontynent 3D malowany programem. Geografia i nazwy krain są własne; to nie jest odwzorowanie mapy z książki.
Układ projektu: 2400×1500. Użycie: python3 wyprawa/malarz/kontynent.py [skala 0.25..1] → wyprawa/obrazy/mapa.webp, mapa-ruch.webp (R woda, G lawa, B mgła), szlak.json. Potrzebne: numpy, opencv, gcc."""
import ctypes as C,numpy as np,cv2,sys,pathlib,subprocess,json,time
T=pathlib.Path(__file__).resolve().parent;O=T.parent/"obrazy";O.mkdir(exist_ok=True)
subprocess.check_call(f"gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC {T}/teren.c -o /tmp/teren.so -lm",shell=True);L=C.CDLL("/tmp/teren.so")
S=float(sys.argv[1]) if len(sys.argv)>1 else 1.;SP,CP=np.sin(np.radians(57)),np.cos(np.radians(57));t0=time.time()
def log(x):print(f"{time.time()-t0:5.0f}s {x}",flush=True)
G=160*S;W,H=int(24*G),int(18.5*G)
f=lambda a:a.ctypes.data_as(C.POINTER(C.c_float));F=C.c_float
def szum(k,okt,tryb=0,s=1):a=np.empty((H,W),np.float32);L.szum(f(a),W,H,F(k/G),F(0),F(0),okt,tryb,s);return a
def komorki(k,s):a=[np.empty((H,W),np.float32) for _ in range(3)];L.komorki(*map(f,a),W,H,F(k/G),s);return a
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)/G
Y=lambda y:y/100/SP
w1,w2=szum(.9,5,0,11)-.5,szum(.9,5,0,31)-.5;wx,wy=xx+w1*1.1,yy+w2*1.1
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1).astype(np.float32));mix=lambda a,b,t:a+(b-a)*t
c=lambda *q:np.array(q,np.float32)
h2,w2_=H//2,W//2;y2,x2=np.mgrid[0:h2,0:w2_].astype(np.float32)*2/G          # odległości liczone na połowie siatki
def przenies(a,dx,dy):return cv2.remap(a,((xx+dx)*G/2).astype(np.float32),((yy+dy)*G/2).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def linia(p,k=1.,pr=0):
    p=[(a/100,b/100/SP) for a,b in p];D=np.full((h2,w2_),99,np.float32);Q=np.zeros((h2,w2_),np.float32);n=len(p)-1
    for i in range(n):
        (a,b),(q,d)=p[i],p[i+1];l=(q-a)**2+(d-b)**2+1e-9;t=np.clip(((x2-a)*(q-a)+(y2-b)*(d-b))/l,0,1);e=np.hypot(x2-a-t*(q-a),y2-b-t*(d-b));m=e<D;D[m]=e[m];Q[m]=((i+t)/n)[m]
    return przenies(D,w1*k,w2*k),przenies(Q,w1*k,w2*k)
def kolo(x,y,rx,ry=None,zn=1.):ry=ry or rx;return np.hypot((xx+w1*1.1*zn-x/100)/(rx/100),(yy+w2*1.1*zn-Y(y))/(ry/100/SP))
def wiel(p):
    m=np.zeros((h2,w2_),np.uint8);cv2.fillPoly(m,[np.array([(a/100*G/2,Y(b)*G/2) for a,b in p],np.int32)],1);d=cv2.distanceTransform(m,cv2.DIST_L2,5)-cv2.distanceTransform(1-m,cv2.DIST_L2,5);return przenies((d*2/G).astype(np.float32),w1*1.1,w2*1.1)
def gladko(P,n):
    P=[P[0]]+list(P)+[P[-1]];o=[]
    for i in range(1,len(P)-2):
        a,b,q,d=map(np.array,P[i-1:i+3])
        for k in range(n):t=k/n;o.append(tuple(.5*((2*b)+(-a+q)*t+(2*a-5*b+4*q-d)*t*t+(-a+3*b-3*q+d)*t**3)))
    return o+[tuple(P[-1])]
log("start")
# ===== KSZTAŁT LĄDU: podkowa otwarta na południe, z wielką zatoką =====
lad=wiel([(250,350),(330,225),(470,170),(610,205),(760,150),(930,120),(1090,160),(1230,120),(1420,95),(1600,140),(1790,115),(1960,165),(2110,250),(2190,390),(2150,540),(2240,660),(2255,820),(2140,930),(2180,1060),(2090,1210),(1930,1260),(1840,1355),(1660,1385),(1520,1310),(1420,1200),(1330,1130),(1400,1010),(1390,900),(1290,850),(1190,890),(1150,990),(1210,1100),(1190,1220),(1080,1330),(900,1365),(740,1405),(560,1350),(440,1250),(470,1120),(400,1010),(270,960),(165,850),(200,715),(320,640),(300,540),(190,460)])
morze=-lad
for x,y,r in((205,1215,46),(300,1315,34),(150,1320,24),(330,1190,18),(245,1410,30),(95,1240,16),(390,1420,20),(2320,1010,42),(2300,1130,24),(2345,900,15),(1275,1300,40),(1330,1400,26),(1235,1405,17),(1290,1000,30),(85,560,34),(120,650,18),(2310,300,30),(90,170,30),(2290,1330,36),(2200,1390,20)):morze=np.minimum(morze,(kolo(x,y,r)-1)*r/100)
jez=np.maximum.reduce([(1-kolo(930,560,62,30))*.35,(1-kolo(1660,420,46,46,.35))*.42,(1-kolo(700,1255,40,18))*.2])
woda=np.maximum(morze,jez);ziem=np.clip(-woda,0,9);log("ląd")
# ===== RZEKI =====
RZ=[([(640,560),(610,660),(520,700),(470,790),(380,830),(300,905),(262,968)],.060),([(935,575),(905,680),(950,780),(880,880),(830,1000),(700,1090),(560,1130),(455,1130)],.075),([(1110,420),(1130,520),(1080,650),(1130,760),(1240,860)],.070),([(1660,440),(1600,560),(1640,650),(1560,730),(1500,820),(1400,890)],.065),([(1790,560),(1830,690),(1790,800),(1700,900),(1560,980),(1395,1000)],.060),([(1960,760),(2050,850),(2090,960),(2175,1010)],.045),([(780,560),(870,640),(905,690)],.028),([(1370,520),(1470,590),(1590,600)],.028),([(1010,1120),(1080,1180),(1200,1190)],.035)]
me1,me2=(szum(2.1,2,0,43)-.5)*.40,(szum(2.1,2,0,47)-.5)*.40;rz=np.full((H,W),-9,np.float32);dol=np.zeros((H,W),np.float32);zmr=.75+.5*szum(2.3,2,0,61);b1,b2=w1,w2
w1,w2=w1*.34+me1,w2*.34+me2
for p,sz in RZ:d,q=linia(p);rz=np.maximum(rz,mix(.010,sz*.8,q)*zmr-d);dol=np.maximum(dol,np.exp(-(d/.18)**2))
w1,w2=b1,b2;log("rzeki")
# ===== GÓRY =====
er=szum(1.55,9,1,3);er2=szum(3.1,8,1,57);gr=szum(1.2,7,2,91);drob=szum(5,6,0,5)
def pasmo(p,sz,v,kon=0):d,q=linia(p,.55);return np.exp(-(d/sz)**2)*v*(1-kon*q)
g1=np.maximum.reduce([pasmo([(395,300),(520,360),(640,400),(760,400),(850,470),(860,560)],.52,1.05),pasmo([(1200,240),(1290,330),(1310,440),(1390,520),(1500,560)],.50,1.0),pasmo([(560,250),(700,235),(820,270)],.30,.62),
 pasmo([(1010,1010),(960,1110),(870,1160),(760,1180)],.32,.66),pasmo([(1660,1050),(1760,1120),(1890,1100),(1990,1040)],.36,.74),pasmo([(2080,640),(2120,730),(2110,820)],.26,.60),pasmo([(250,800),(330,760),(400,700)],.24,.50),pasmo([(1480,1230),(1580,1270),(1690,1290)],.24,.46)])
ringD,_=linia([(1835,585),(1755,500),(1772,390),(1838,330),(1850,240),(1960,262),(2040,225),(2085,325),(2062,400),(2125,480),(2075,560),(1985,575),(1960,640),(1880,632)],.85);g2=np.exp(-(ringD/(.20+.16*er))**2)*(.62+.55*er2)
A=.05+.05*sm(0,.9,ziem)+.11*szum(1.1,6,0,71)*sm(.05,.7,ziem);stok=lambda g:g**.85*(.16+1.12*er+.62*gr*er+.20*er2)
A=A+stok(g1)*1.40*sm(0,.35,ziem)+stok(g2)*1.36*sm(0,.3,ziem)
WU=(1945,415);st=kolo(*WU,88,None,.35);A=np.maximum(A,(1.72-1.55*np.clip(st,0,1.35)**.60)*(st<1.35)+(.10*er+.05*er2)*(st<1.35)*np.clip(st*2,0,1));kr=kolo(*WU,14,None,.1);A=np.where(kr<1.05,np.minimum(A,1.08+.10*kr),A)
st2=kolo(1660,420,92,None,.3);A=np.where(st2<1.5,np.maximum(A,(.62*np.exp(-((st2-.80)/.26)**2)+.06*er)*(ziem>0)),A)      # jezioro w kraterze dawnego wulkanu
sk=kolo(1190,650,104,78);ms=sm(1.05,.55,sk);tt=(szum(2.6,6,2,17)*.95+szum(6,4,0,8)*.25)*3.4;ter=(np.floor(tt)+sm(.55,.95,tt-np.floor(tt)))/4;A=A+ms*(ter*.56+.22*er2+.10*er)
pust=sm(1.08,.74,kolo(1905,1215,300,150))*sm(.06,.22,ziem)*(1-sm(.1,.35,g1));wd=szum(.8,3,0,113);wyd=np.abs(np.sin((xx*1.1+yy*2.1+wd*3.2)*5.2))**.7;A=A+pust*(.012+.060*wyd*sm(.3,.6,szum(1.1,3,0,117)))
mesy=np.zeros((H,W),np.float32)
for x,y,r in((1800,1240,22),(1850,1275,15),(2010,1170,20),(2060,1130,14),(1960,1255,12),(1735,1290,16)):q=kolo(x,y,r,r*.8,.8);mesy=np.maximum(mesy,sm(1.04,.93,q)*(.22+.10*sm(.8,.65,q)))
A=A+mesy;wz=kolo(600,1205,165,100);mw=sm(1.1,.4,wz);A=A+mw*.10*sm(.25,.8,szum(2.4,3,0,23));A=A-dol*np.clip(A-.05,0,.5)*.86
snieg=sm(300,215,yy*SP*100+(w2*170)+60*(drob-.5));snieg=np.maximum(snieg,sm(1.3,.7,kolo(90,170,40)));log("góry")
# ===== LASY =====
kD,kN,kE=komorki(20,7);kor=np.sqrt(np.clip(1-(kD/.62)**2,0,1));ln=szum(3.2,4,0,41)-.5
def las(p,g=.55):
    m=np.full((H,W),-9,np.float32)
    for x,y,rx,ry in p:m=np.maximum(m,1.12-kolo(x,y,rx,ry))
    return sm(0,.12,m+ln*g-.06)
plask=sm(.42,.26,A)*(woda<-.03)*(rz<-.02)
zloty=las([(1040,330,104,66),(1100,385,60,42),(975,385,48,34)]);ciemny=las([(1500,330,118,96),(1420,250,80,52),(1560,440,60,50),(1390,390,52,60)])*(1-zloty)
rdzawy=las([(1040,1250,120,62),(930,1290,80,46),(1110,1180,56,40)]);ogrod=las([(1800,945,120,82),(1890,900,82,60),(1730,1000,66,40)],.8)
gest=szum(2.0,5,0,63);ziel=np.maximum.reduce([las([(800,985,84,58),(730,930,52,38),(870,1040,50,36),(700,1010,50,34)]),las([(560,480,110,40),(700,520,80,34),(430,560,70,56),(360,430,50,44),(560,860,82,56),(640,790,58,46),(350,880,54,36),(1290,700,54,58),(1360,650,60,40),(2010,900,70,50),(2130,1050,44,56),(1620,860,70,52),(1700,760,60,44),(1540,1080,70,54),(1480,1150,50,34),(500,1290,60,34)]),sm(.60,.63,gest)*(1-mw)*sm(0,.4,ziem)])
bag=kolo(1540,722,132,82);mb=sm(1.08,.72,bag);cz=np.maximum(sm(1.0,.80,kolo(1940,430,172,158,.95)),sm(.62,.95,g2))
pola=np.maximum(sm(1.02,.8,wz),sm(1.02,.8,kolo(1290,805,88,34)));step=sm(1.1,.6,kolo(1020,870,170,90))
ziel=ziel*(1-pola*.88)*(1-mb)*(1-cz)*(1-ms)*(1-pust)*(1-.75*step);dr=np.maximum.reduce([zloty,ciemny,ogrod*.92,rdzawy,ziel])*plask*(1-cz)*(1-mb)*(1-pust)
MIASTA=[(800,985,16,24,14,0),(1310,830,46,46,22,1),(210,1212,9,26,14,0),(330,905,12,20,12,0),(1995,1195,15,22,13,2),(2130,975,12,18,12,0),(460,1255,9,20,11,0),(1590,1345,11,20,11,2),(1000,150,9,18,9,3),(1880,150,7,16,8,3),(1115,1300,9,18,10,0),(1700,650,9,18,10,0),(600,1195,9,40,22,0),(700,1165,6,24,12,0),(560,770,9,16,10,4),(1290,1002,5,12,7,1),(2318,1008,7,16,10,0)]
for x,y,n,rx,ry,k in MIASTA:dr=dr*sm(1.,1.5,kolo(x,y,rx+3,ry+3,.2))
A0=A.copy();A=A+dr*(.028+kor*(.050+.030*kN))
# ===== BUDOWLE (małe okna siatki) =====
bud=np.zeros((H,W),np.float32);kb=np.zeros((H,W,3),np.float32);rg=np.random.default_rng(4)
def okno(x,y,r):i,j=int(x/100*G),int(Y(y)*G);R=int(r*G)+3;return slice(max(0,j-R),min(H,j+R)),slice(max(0,i-R),min(W,i+R))
def dom(x,y,a,b,h,kat,k):
    s=okno(x,y,a+b);X=(xx[s]-x/100)*np.cos(kat)+(yy[s]-Y(y))*np.sin(kat);Z=-(xx[s]-x/100)*np.sin(kat)+(yy[s]-Y(y))*np.cos(kat);m=(abs(X)<a)&(abs(Z)<b);v=h*(.62+.38*(1-abs(Z)/b));u=m&(v>bud[s]);bud[s][u]=v[u];kb[s][u]=k
def wieza(x,y,r,h,k,dach=None):
    s=okno(x,y,r*1.3);d=np.hypot(xx[s]-x/100,yy[s]-Y(y))/r;m=d<1;v=np.where(d<1,h+(.9*r*2.4*(1-d) if dach is not None else 0),0);u=m&(v>bud[s]);bud[s][u]=v[u];kb[s][u]=k if dach is None else dach
PALD=[[(.60,.27,.15),(.52,.33,.2),(.45,.36,.28)],[(.42,.55,.68),(.60,.68,.74),(.70,.66,.58)],[(.80,.62,.38),(.72,.50,.30),(.86,.74,.52)],[(.62,.66,.72),(.50,.44,.40),(.78,.82,.88)],[(.55,.66,.74),(.50,.60,.70),(.66,.74,.78)]]
for x,y,n,rx,ry,k in MIASTA:
    for i in range(n):
        a=rg.uniform(0,6.28);r=rg.uniform(.12,1)**.6;X,Z=x+rx*r*np.cos(a),y+ry*r*np.sin(a);j,q=int(Y(Z)*G),int(X/100*G)
        if 0<j<H and 0<q<W and woda[j,q]<-.03 and rz[j,q]<-.02:dom(X,Z,rg.uniform(.034,.052),rg.uniform(.022,.032),rg.uniform(.055,.080),rg.uniform(-.5,.5),PALD[k][rg.integers(3)])
def mur(x,y,rx,ry,n,h,kol,dach):
    for i in range(n):a=6.283*i/n;wieza(x+rx*np.cos(a),y+ry*np.sin(a),.030,h,kol,dach if i%2==0 else None)
mur(1310,830,52,26,16,.115,(.74,.72,.66),(.32,.45,.62));[wieza(1310+a,828+b,.032,q,(.86,.84,.78),(.30,.46,.66)) for a,b,q in((0,0,.30),(-12,4,.21),(12,3,.23),(-5,-8,.24),(7,-7,.19))]
for x,y in((205,1200),(2322,1000),(1332,1392),(95,555),(2296,1322)):wieza(x,y,.030,.20,(.90,.88,.84),(.70,.22,.16))                                     # latarnie morskie
for i in range(15):a=6.283*i/15;(wieza(1450+30*np.cos(a),985+15*np.sin(a),.017,rg.uniform(.05,.17),(.72,.69,.60)) if rg.uniform()<.8 else None)      # ruiny
for i in range(9):wieza(1080+rg.uniform(-26,26),800+rg.uniform(-11,11),.020,rg.uniform(.07,.13),(.50,.49,.46))                                       # kamienny krąg na stepie
for a,b,q in((-10,0,.16),(10,0,.16),(0,-6,.25)):wieza(2120+a,470+b,.036,q,(.10,.085,.09))
A=np.where(bud>0,A0+bud,A)
# ===== WODA, LÓD, BAGNO, MOSTY =====
pl=szum(4.2,5,0,83);kaluz=mb*sm(.50,.53,pl+.05*mb)
ST=[(600,1205),(800,985),(560,770),(705,455),(1040,335),(1190,640),(1540,722),(1805,945),(1935,500)]
SZ=[(600,1205),(668,1140),(735,1060),(800,985),(752,905),(660,868),(585,832),(560,770),(515,700),(545,610),(625,545),(705,455),(775,350),(860,330),(950,300),(1040,335),(1095,420),(1165,480),(1230,560),(1190,640),(1235,735),(1310,775),(1395,745),(1465,775),(1540,722),(1610,770),(1625,840),(1700,905),(1805,945),(1905,870),(1935,775),(1890,690),(1905,600),(1935,500)]
b1,b2=w1,w2;w1,w2=w1*0,w2*0;dg,_=linia(gladko(SZ,4));w1,w2=b1,b2;droga=sm(.030,.014,dg);most=(droga>.4)&(rz>-.01)&(woda<0)
wod=np.maximum.reduce([(woda>0).astype(np.float32),(rz>0).astype(np.float32),kaluz])
A=mix(A,np.minimum(A0*.25+.03,.09),mb*.8);A=np.where(wod>.5,np.where(woda>0,.02,np.minimum(A,A0)-.012),A);A=np.where(most,.075,A);wod[most]=0
A=np.where((jez>0)&(xx>16)&(xx<17.3)&(yy*SP*100<520),.16,A)
kry=np.zeros((H,W),np.float32);pp,pn,pe=komorki(7.5,131);kry=((pe>.17)&(pn>.66)&(morze>.22)).astype(np.float32)*sm(200,90,yy*SP*100+w2*150);A=A+kry*(.05+.10*pn);wod=wod*(1-(kry>.3))
A=cv2.GaussianBlur(A.astype(np.float32),(0,0),max(.5,.8*S));log("budowle i woda")
# ===== BARWY =====
dy,dx=np.gradient(cv2.GaussianBlur(A0.astype(np.float32),(0,0),2*S)*G);nach=np.hypot(dx,dy);v=drob[...,None]
import gc;del kD,kE,gest,dg,zmr,me1,me2,b1,b2;gc.collect();B=mix(c(.12,.215,.07),c(.27,.30,.105),sm(.35,.65,szum(1.5,5,0,19))[...,None]);B=mix(B,c(.36,.33,.13),(step*.8)[...,None]);B=B*(.62+.76*v)
B=mix(B,c(.60,.50,.33)*(.8+.4*v),(sm(.09,.0,ziem)*.85*(1-snieg))[...,None])
B=mix(B,mix(c(.62,.40,.17),c(.80,.58,.28),(wyd*.6+.4*drob)[...,None])*(.86+.28*v),pust[...,None])
skala=mix(c(.25,.215,.20),c(.44,.375,.32),szum(7,5,0,29)[...,None]);mg=np.clip(np.maximum(sm(.55,1.2,nach),sm(.36,.62,A0)),0,1)*(1-cz);war=(.97+.06*np.sin(A0*60+w1*14))[...,None];B=mix(B,skala*war,(mg*(1-pust*.9))[...,None])
B=mix(B,c(.56,.25,.13)*(.75+.35*np.sin(A0*150)[...,None]*.5+.2*v),(sm(.03,.10,mesy))[...,None])
sn=np.maximum(sm(.64,.80,A0+.10*(er2-.5)+.05*(drob-.5)),snieg*(ziem>.05))*sm(2.1,1.0,nach)*(1-cz);B=mix(B,c(.86,.90,.97)*(.90+.14*v),sn[...,None])
B=mix(B,mix(c(.40,.345,.28),c(.25,.235,.24),v)*(.93+.05*np.sin(A0*70)[...,None]),(ms*.82)[...,None])
pD,pN,pE=komorki(5.2,77);ix=(pN*5.99).astype(int);pal=np.array([(.58,.44,.11),(.24,.37,.08),(.40,.41,.11),(.17,.30,.07),(.68,.50,.16),(.31,.35,.10)],np.float32)[ix]
Bp=pal*(.93+.10*np.sin((xx*np.cos(pN*9)+yy*np.sin(pN*9))*160))[...,None]*(.84+.3*v);Bp=mix(Bp,c(.20,.30,.11),sm(.10,.03,pE)[...,None]);B=mix(B,Bp,(pola*(ziem>.10)*sm(-.05,-.1,rz))[...,None])
B=mix(B,mix(c(.21,.25,.15),c(.36,.34,.19),pl[...,None]),(mb*.92)[...,None])
pop=mix(c(.026,.021,.023),c(.082,.060,.055),szum(6,6,0,37)[...,None]);pop=mix(pop,c(.13,.088,.075),(sm(.5,1.5,nach)*.6)[...,None]);B=mix(B,pop,cz[...,None])
kc=lambda a,b:mix(c(*a),c(*b),kN[...,None])*(.42+.78*kor[...,None])
for m,q in((ziel,kc((.065,.15,.04),(.17,.26,.06))),(ciemny,kc((.022,.085,.062),(.055,.145,.085))),(ogrod,kc((.15,.27,.09),(.44,.42,.13))),(rdzawy,kc((.36,.075,.03),(.72,.27,.06))),(zloty,kc((.62,.29,.025),(.95,.56,.07)))):
    q=mix(q,c(.70,.77,.86),(snieg*sm(.35,.8,kor)*.85)[...,None]);B=mix(B,q,(m*plask*(dr>.05))[...,None])
B=mix(B,c(.74,.62,.42)*(.85+.3*v),(droga*.75*(wod<.5))[...,None]);B=np.where(most[...,None],c(.46,.33,.20),B);B=np.where((bud>0)[...,None],kb*(.85+.3*v),B);B=mix(B,c(.80,.89,.96),(kry>.3).astype(np.float32)[...,None]);log("barwy")
# ===== ŚWIATŁO =====
sun=np.array([-.62,-.50,.60]);sun/=np.linalg.norm(sun);dy,dx=np.gradient(A*G);nz=1/np.sqrt(dx*dx+dy*dy+1);lam=np.clip((-dx*sun[0]-dy*sun[1]+sun[2])*nz,0,1)
Ag=(A*G).astype(np.float32).copy();cn=np.empty((H,W),np.float32);hz=np.hypot(sun[0],sun[1]);L.cien(f(Ag),f(cn),W,H,F(sun[0]/hz),F(sun[1]/hz),F(sun[2]/hz),F(190*S),F(5.))
ao=np.clip(1-1.7*np.clip(cv2.GaussianBlur(A,(0,0),13*S)-A,0,.3)-1.5*np.clip(cv2.GaussianBlur(A,(0,0),3.4*S)-A,0,.2),.30,1)
K=B*(c(2.05,1.58,.98)*(lam*cn)[...,None]+c(.24,.34,.56)*((.62+.38*nz)*ao)[...,None])*1.02;del B,Bp,pop,skala,pal,v,war,q,lam,ao,pD,pN,pE,ix,mg,sn;gc.collect()
fal=szum(13,4,0,101);gl=sm(0,2.3,woda+.35*(szum(.7,4,0,103)-.5));Wd=mix(c(.075,.29,.32),c(.010,.075,.145),sm(0,.34,gl)[...,None]);Wd=mix(Wd,c(.004,.028,.070),sm(.34,.85,gl)[...,None]);Wd=mix(Wd,c(.055,.20,.27),((rz>0)&(woda<=0)).astype(np.float32)[...,None]);Wd=mix(Wd,c(.13,.33,.44),(snieg*sm(.8,.1,woda)*(woda>0)*.6)[...,None])
Wd=Wd*(.80+.40*fal[...,None]);Wd=mix(Wd,c(.035,.075,.075),(kaluz*(woda<=0))[...,None])
for o,m in((.030,.42),(.085,.13)):Wd=Wd+(np.exp(-((woda-o+(fal-.5)*.03)/.011)**2)*m*(woda>0))[...,None]*c(.9,1.,1.)
gwn=cv2.GaussianBlur(fal,(0,0),1.2*S);gy,gx=np.gradient(gwn*G);bl=np.clip(1-abs(gx*.9+gy*.6-2.2)/1.3,0,1)**3;Wd+=(bl*.12*sm(.05,.4,gl))[...,None]*c(1.,.93,.75);Wd*=(.62+.38*cn)[...,None]
wm=cv2.GaussianBlur((wod>.5).astype(np.float32),(0,0),.7*S);K=mix(K,Wd,wm[...,None]);del Wd,fal,gwn,gx,gy,bl,gl,cn;gc.collect()
ld=np.full((H,W),9,np.float32);b1,b2=w1,w2;w1,w2=w1*.55,w2*.55;X,Z=WU
for p in([(X,Z),(X-30,Z+48),(X-18,Z+105),(X-65,Z+150)],[(X,Z),(X+46,Z+52),(X+38,Z+115),(X+88,Z+150)],[(X,Z),(X+46,Z-36),(X+95,Z-50),(X+135,Z-18)],[(X-18,Z+105),(X+18,Z+140),(X+6,Z+178)],[(X,Z),(X-52,Z-20),(X-105,Z+10),(X-140,Z-18)]):d,q=linia(p);ld=np.minimum(ld,d/mix(.022,.030,q))
w1,w2=b1,b2;pek=komorki(6.5,55)[2];sz=np.exp(-(pek/.035)**2)*cz*sm(.45,.7,szum(1.7,3,0,66))*sm(.62,.35,A0)*.55
lawa=np.maximum(np.maximum(np.exp(-ld**2),sm(1.,.55,kr)),sz).astype(np.float32);zar=cv2.GaussianBlur(lawa,(0,0),7*S)+.7*cv2.GaussianBlur(lawa,(0,0),21*S)
K=K+zar[...,None]*c(1.5,.27,.045)*.42;K=mix(K,mix(c(1.7,.30,.04),c(2.2,1.45,.45),(np.clip(lawa,0,1)**3)[...,None]),np.clip(lawa*1.25,0,1)[...,None]).astype(np.float32);log("światło")
# ===== RZUT NA EKRAN =====
ow,oh=int(3600*S),int(2250*S);iw,ih=int(ow*1.6),int(oh*1.6);sk=np.float32(W/iw);U,V=[np.empty((ih,iw),np.float32) for _ in range(2)];L.rzut(f(Ag),f(U),f(V),W,H,iw,ih,F(sk),F(SP),F(CP),F(float(Ag.max())+2))
ma=lambda a:cv2.resize(a,(ow,oh),interpolation=cv2.INTER_AREA);rm2=lambda a:ma(cv2.remap(a.astype(np.float32),U,V,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE));rm=lambda a:ma(np.clip(cv2.remap(a.astype(np.float32),U,V,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,4))
I=np.dstack([rm(K[...,i]) for i in range(3)]);del K;wo,lw=rm(wm),np.clip(rm(np.clip(lawa+zar*.35,0,1)),0,1);h,w=oh,ow;log("rzut")
def ns(k,o,s):a=np.empty((h,w),np.float32);L.szum(f(a),w,h,F(k/(w/24)),F(0),F(0),o,0,s);return a
yv,xv=np.mgrid[0:h,0:w].astype(np.float32);xv/=w;yv/=h;m2=ns(1.2,6,221);ed=np.minimum.reduce([xv*1.6,(1-xv)*1.6,yv,1-yv])
# ===== WYKOŃCZENIE: kredka i tusz na ciepłym papierze =====
I=I*1.20;I=(I*(2.51*I+.03))/(I*(2.43*I+.59)+.14);I=np.clip(I,0,1)**(1/2.0)
q=cv2.GaussianBlur(A0.astype(np.float32),(0,0),2.2*S);gy,gx=np.gradient(q*G);gx,gy=rm2(gx),rm2(gy);wod_=np.clip(wo,0,1);mor_=rm2((morze>0).astype(np.float32));lod_=np.clip(rm2((kry>.3).astype(np.float32)),0,1);st_=np.hypot(gx,gy)
kx,ky=-gx,-gy*SP+(gx*gx+gy*gy)*CP;fa=ns(2.2,3,301);bx,by=np.cos(-.62+fa*.9),np.sin(-.62+fa*.9);t=sm(.12,.5,st_)*(1-wod_)                      # stoki: kreska w dół zbocza, reszta: skośne pociągnięcia
l=np.hypot(kx,ky)+1e-6;dx_=mix(bx,kx/l,t);dy_=mix(by,ky/l,t);fx,fy=np.ones_like(bx),(ns(3.5,3,303)-.5)*.9;dx_=mix(dx_,fx,wod_);dy_=mix(dy_,fy,wod_);l=np.hypot(dx_,dy_)+1e-6;dx_=(dx_/l).astype(np.float32);dy_=(dy_/l).astype(np.float32)
rg=np.random.default_rng(9);bs=cv2.GaussianBlur(rg.random((h,w)).astype(np.float32),(0,0),max(.6,.9*S));kr_=np.empty((h,w),np.float32);L.kreska(f(bs.copy()),f(dx_.copy()),f(dy_.copy()),f(kr_),w,h,max(5,int(17*S)))
kr_=np.clip(.5+(kr_-kr_.mean())/kr_.std()*.27,0,1);zi=np.clip(.5+(cv2.GaussianBlur(rg.random((h,w)).astype(np.float32),(0,0),.8)-.5)*2.6,0,1)
pap=c(.957,.905,.795)*(.955+.075*ns(1.4,6,311)+.035*zi)[...,None]*(1-.16*sm(.13,.0,ed+(m2-.5)*.08))[...,None]
lu=I.mean(2,keepdims=True);kol=np.clip(lu+(I-lu)*1.08,0,1);jas=np.clip(kol*1.05+.10,0,1)
kry_=(.70+.06*wod_)*(.80+.40*kr_)*(.86+.22*zi);kry_=np.clip(np.maximum(kry_,lw*1.15),0,1)[...,None];R_=pap*(1-kry_)+pap**.35*jas*kry_
cie=np.clip((.56-lu[...,0])/.56,0,1);kres=sm(.62,.34,kr_)*(cie**.8)*(.35+.75*sm(.10,.6,st_))*(1-.55*wod_)*(1-lw);tusz=c(.17,.115,.095)
gw=wod_-cv2.GaussianBlur(wod_,(0,0),1.6*S);lap=lambda a,m:np.clip(abs(cv2.Laplacian(cv2.GaussianBlur(a.astype(np.float32),(0,0),1.1*S+.3),cv2.CV_32F))*m,0,1);brz=np.maximum(lap(mor_,9),lap(wod_,9)*.42)*(1-.9*cv2.GaussianBlur(lod_,(0,0),2*S+.3).clip(0,.5)*2)
sil=ma((np.abs(np.diff(V,axis=0,prepend=V[:1]))>(5.2*sk/SP)).astype(np.float32));sil=np.clip(cv2.GaussianBlur(sil,(0,0),.55*S+.2)*1.9,0,1)*(1-lw)*(1-.85*cv2.GaussianBlur(lod_,(0,0),2*S+.3).clip(0,.5)*2)
lin=np.clip(np.maximum(brz*.85,sil*.95)*(.62+.55*zi),0,1);R_=mix(R_,tusz,np.clip(kres*.72,0,1)[...,None]);R_=mix(R_,tusz,(lin*.82)[...,None])
fl=(np.abs(((yv*h+(fa-.5)*26*S)%(15*S+2))-3)<.62)*(kr_>.66)*wod_*sm(.03,.09,ed);R_=mix(R_,c(.10,.20,.27),(fl*.30)[...,None])                                  # drobne kreseczki fal
log("kredka")
# ===== RAMKA I RÓŻA WIATRÓW (rysunek własny) =====
o=np.clip(R_[...,::-1]*255,0,255).astype(np.float32);mg_=sm(.0245,.0255,np.minimum.reduce([xv*2400,(1-xv)*2400,yv*1500,(1-yv)*1500])/2600)[...,None];o=(pap[...,::-1]*255*.97)*(1-mg_)+o*mg_;nak=np.zeros((h,w),np.float32);jsn=np.zeros((h,w),np.float32);u=w/2400
def pt(x,y):return (int(round(x*u*16)),int(round(y*u*16)))
def kres_(a,x1,y1,x2,y2,g):cv2.line(a,pt(x1,y1),pt(x2,y2),1.,max(1,int(round(g*u))),cv2.LINE_AA,4)
for m,g in((36,3.0),(48,1.2),(65,2.2)):[kres_(nak,*q,g) for q in((m,m,2400-m,m),(2400-m,m,2400-m,1500-m),(2400-m,1500-m,m,1500-m),(m,1500-m,m,m))]
for i in range(1,76):
    x=65+(2400-130)*i/76;[kres_(nak,x,y,x,y+17,1.2) for y in(48,1500-65)];([kres_(nak,x,y,x+(2400-130)/76,y,6) for y in(56.5,1500-56.5)] if i%2 and i<75 else None)
for i in range(1,46):
    y=65+(1500-130)*i/46;[kres_(nak,x,y,x+17,y,1.2) for x in(48,2400-65)];([kres_(nak,x,y,x,y+(1500-130)/46,6) for x in(56.5,2400-56.5)] if i%2 and i<45 else None)
RX,RY,RR=122,1030,64
def ost(kat,r,b):
    a=np.radians(kat);e=(RX+r*np.sin(a),RY-r*np.cos(a))
    for z_,dst in((1,nak),(-1,jsn)):d=np.radians(kat+z_*45);cv2.fillPoly(dst,[np.array([pt(RX,RY),pt(*e),pt(RX+b*np.sin(d),RY-b*np.cos(d))],np.int32)],1.,cv2.LINE_AA,4)
    kres_(nak,RX,RY,*e,1.1);[kres_(nak,*e,RX+b*np.sin(np.radians(kat+z_*45)),RY-b*np.cos(np.radians(kat+z_*45)),1.1) for z_ in(1,-1)]
for r in(46,41,17):cv2.circle(nak,pt(RX,RY),int(r*u*16),1.,max(1,int(1.3*u)),cv2.LINE_AA,4)
for k_ in(45,135,225,315):ost(k_,46,13)
for k_ in(0,90,180,270):ost(k_,RR if k_ else RR+12,15)
o=o*(1-.94*jsn[...,None])+np.array([188,225,244],np.float32)*.94*jsn[...,None];o=o*(1-(nak*.86*(.8+.3*zi)).clip(0,1)[...,None])+np.array([24,30,44],np.float32)*(nak*.86*(.8+.3*zi)).clip(0,1)[...,None]
br=sm(.002,.010,ed-(ns(5,5,331)-.5)*.013);o=o*br[...,None]+np.array([24,20,13],np.float32)*(1-br[...,None]);o=np.clip(o,0,255).astype(np.uint8);cv2.imwrite("/tmp/mapa.png",o);ch=ns(.5,7,201)*0
def ekr(x,y0):q=float(cv2.remap(A.astype(np.float32),np.float32([[x/100*G]]),np.float32([[Y(y0)*G]]),cv2.INTER_LINEAR)[0,0]);return [round(float(x),1),round(float(y0-q*CP*100),1)]
gs=gladko(SZ,6);ix=[SZ.index(s)*6 for s in ST];(O/"szlak.json").write_text(json.dumps(dict(szlak=[ekr(*q) for q in gs],etapy=ix,krater=ekr(*WU))))
R=np.dstack([np.clip(ch*.8,0,1),lw,wo*sm(.01,.06,ed)]);R=cv2.resize(R,(1200,750),interpolation=cv2.INTER_AREA);cv2.imwrite(str(O/"mapa-ruch.webp"),(np.clip(R,0,1)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,86])
if S>=.8:cv2.imwrite(str(O/"mapa.webp"),o if o.shape[1]<=3200 else cv2.resize(o,(3200,2000),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,76]);print((O/"mapa.webp").stat().st_size)
log("gotowe")
