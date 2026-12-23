"""Składanie sceny (układ gry 1600×900): niebo, obraz lasu z prześwitami, liściaste gałęzie."""
import cv2,numpy as np
import swiatlo as noc2,lisc,tlo
from swiatlo import G,ss,Z
W,H=1600,900
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
roz=lambda a,w=W,h=H:Z.rozsun('starylas',a,w,h)
def szum(s,z,o=4):return tlo.szum(s,z,o)
def blob(x,y,rx,ry,z=1,s=60,sila=.55):n=szum(s,z)-.5;d=np.sqrt(((XX-x)/rx)**2+((YY-y)/ry)**2)+n*sila*2;return 1-ss(.86,1.02,d)
def popraw(n):
    """resztki żółtych liści i jasne plamy → zieleń"""
    b,g,r=n[...,0],n[...,1],n[...,2];h=n.shape[0]/H;y=np.arange(n.shape[0])[:,None]/h;z=(ss(.02,.09,G(r-b,2))*ss(-.10,-.02,G(r-g,2))*(1-ss(330,420,y)))[...,None];L=(n@noc2.LU)[...,None];return n*(1-z)+np.concatenate([L*.74,L*1.12,L*.72],2)*z
# dodatkowe drzewa i paprocie, od najdalszych: (nazwa, x i y podstawy, wielkość, odbicie, mgła, jasność)
DRZEWA=[('c',560,556,.50,0,.66,1),('b',430,560,.46,0,.64,1),('a',905,552,.44,0,.66,1),('d',770,556,.52,0,.66,1),('b',1000,556,.44,1,.66,1),('a',1300,560,.50,0,.62,1),('c',1400,560,.56,1,.62,1),('b',1575,560,.50,1,.62,1),('d',1470,560,.60,1,.62,1),
 ('b',640,578,.56,0,.44,1),('W',455,576,.34,0,.42,1),('W',890,574,.33,1,.46,1),('W',338,580,.40,1,.34,1),('a',1046,576,.50,0,.44,1),
 ('W',1330,588,.54,1,.20,1),('D',1470,600,.56,1,.14,1),('W',1570,606,.62,0,.10,1),('p2',1395,628,.42,0,.05,.8),('p1',620,612,.34,1,.10,.75),('p2',380,606,.36,1,.10,.75),('p1',1560,640,.46,0,.04,.8)]
def zagesc(n,noc):
    """stare drzewa z obrazu Mrocznej Puszczy między drzewami Starego Lasu; dąb, wierzba i jej witki zostają z przodu. Zwraca obraz i to, co dodane (alfa)"""
    import pnie
    h,w=n.shape[:2];q=w/W;o=n.copy();al=np.zeros((h,w),np.float32);A=np.load('alfy.npz');f=lambda k:roz(A[k],w,int(round(H*q)))[:h].astype(np.float32)/255;MG=np.array([.300,.345,.215],np.float32);bufor={}
    for k,x,y,s,odb,mg,jas in DRZEWA:
        if k not in bufor:bufor[k]=pnie.nocne(k,noc)
        c,a,(bx,by)=bufor[k]
        if odb:c,a,bx=c[:,::-1],a[:,::-1],a.shape[1]-bx
        t=s*q;yy=np.arange(a.shape[0])[:,None];m=mg*(.75+.25*ss(-420,0,yy-by))[...,None];p=np.dstack([(np.clip(c*jas,0,1)*(1-m)+MG*m)*a[...,None],a]).astype(np.float32);p=cv2.GaussianBlur(p,(0,0),max(.01,.42/t)) if t<.9 else p
        p=cv2.warpAffine(p,np.float32([[t,0,x*q-bx*t],[0,t,y*q-by*t]]),(w,h),flags=cv2.INTER_AREA);o=o*(1-p[...,3:])+p[...,:3];al=al*(1-p[...,3])+p[...,3]
    przod=np.maximum.reduce([f('dab'),f('wie'),f('w')])[...,None];return o*(1-przod)+n*przod,al*(1-przod[...,0])*ss(120,215,np.mgrid[0:h,0:w][0]/q)   # prześwity u góry zostają wolne
def przeswit(noc):
    """ile nieba widać przez korony (0–1); brzeg ma kształt liści"""
    I=Z.czytaj('starylas');I=I[0] if isinstance(I,tuple) else I;I=roz(I).astype(np.float32)/255;L=np.sqrt(np.power(I,2.0)@noc2.LU);A=np.load('alfy.npz');f=lambda k:roz(A[k]).astype(np.float32)/255
    g1=blob(596,62,158,150,3,70,.5);wierz=f('w');g=g1*ss(.20,.36,G(L,.6))*(1-.97*ss(.35,.8,wierz)*ss(600,680,XX))*(1-f('dab'))
    g2=blob(1224,78,60,100,5,40,.35);zas=np.maximum(f('wie')*(1-f('w')*ss(1160,1175,XX)),0);g2=g2*(1-ss(.25,.7,G(zas,.8)));g3=0*blob(236,40,52,74,8,30,.4)*(1-ss(.3,.7,f('dab')))
    g=np.clip(np.maximum.reduce([g,g2,g3]),0,1);l=noc@noc2.LU;t=(l-G(l,9))/(.02+G(abs(l-G(l,9)),14));m=G(g,7);w=np.clip(m*(1-m)*4,0,1)**.5   # na brzegu zostają jaśniejsze liście
    e=ss(.38,.62,m-.17*np.clip(t,-1.5,1.5));return np.clip(g*(1-w)+np.minimum(e,1-ss(.3,.7,np.maximum(zas,f('dab'))))*w,0,1)
def niebo():
    n=tlo.niebo();return np.clip(n*np.array([.86,1.02,1.12])*.80,0,1)
GAL=dict(   # gałęzie z liśćmi: wycinek obrazu (x0,y0,x1,y1) w pikselach 2048×1152
 a=(0,0,262,172),b=(300,0,712,276),c=(690,150,1100,372),d=(752,0,1130,240),e=(960,0,1345,240),f=(1120,0,1395,196),g=(500,325,730,494),h=(1690,0,2048,292),i=(1072,212,1268,440),j=(742,365,1010,495))
def galaz(k,jas=1.0):
    x0,y0,x1,y1=GAL[k];M=lisc.m;Lc=lisc.L;Lk=np.clip(.42+(Lc-G(Lc,38))*1.75+(G(Lc,38)-.42)*.45,0,1);L=Lk[y0:y1,x0:x1];m=M[y0:y1,x0:x1].copy();h,w=m.shape
    n,c,st,_=cv2.connectedComponentsWithStats((m>.4).astype(np.uint8));z=np.isin(c,[i for i in range(1,n) if st[i,4]>260]);m*=cv2.dilate(z.astype(np.uint8),np.ones((5,5)))   # bez pojedynczych plamek
    # brzeg cięcia ma kształt liści: im bliżej krawędzi wycinka, tym jaśniejszy musi być liść, żeby zostać
    r=np.random.default_rng(ord(k));q=cv2.resize(r.random((h//26+2,w//26+2),np.float32),(w,h),interpolation=cv2.INTER_CUBIC);y,x=np.mgrid[0:h,0:w].astype(np.float32);b=np.minimum.reduce([x,w-x,h-y,y+(999 if y0==0 else 0)])
    l=G(L,1.2);l=(l-G(l,14))*3.2+.5;pr=1-np.clip((b+(q-.5)*34)/46,0,1);m=m*ss(-.05,.10,l-pr*1.15+.10)*ss(1,5,b)
    return lisc.ziel(np.clip(L*jas,0,1)),m
MROK=.66   # jasność liści na pierwszym planie po przyciemnieniu
def mrok(o):
    """mroczny las (życzenie Jakuba): głębie prawie czarne, brzegi ciemne, światło księżyca tylko pod prześwitami; kolor zostaje zielony"""
    h,w=o.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32)*W/w
    L=(o@noc2.LU)[...,None];k=np.clip(o,0,1)**1.26*.90                                              # ciemniej i mocniejszy kontrast
    e=lambda cx,cy,rx,ry:np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2))
    sw=.70+.42*np.maximum.reduce([e(600,430,270,330),1.15*e(1200,420,130,380),.7*e(700,700,330,150),1.1*e(90,360,150,260)])   # smugi księżyca
    sw=sw*(1-.34*np.clip(np.hypot((x-760)/930,(y-430)/600)-.45,0,1));k=k*sw[...,None]
    return k*(1-.10)+k.mean(2,keepdims=True)*np.array([1.02,1.04,.80],np.float32)*.10
# (wycinek, x, y górnego środka, wielkość, obrót °, odbicie, jasność, mgła, konar, na którym rośnie)
GALEZIE=[('c',570,222,.60,0,0,.62,.52,''),('g',450,232,.72,4,1,.55,.50,'m2'),('j',690,252,.62,0,0,.55,.50,''),('g',1235,196,.42,0,0,.5,.45,'d'),
 ('b',395,-60,.74,3,0,.50,.05,'p'),('a',60,-30,.80,4,0,.50,.05,'l'),('d',905,-60,.70,3,0,.50,.05,'a'),('h',1420,-40,.72,0,0,.50,.05,'d'),('e',760,-70,.62,0,0,.52,.05,'a2'),
 ('b',250,-44,.66,-3,1,.84,0,'p'),('a',30,-40,.70,-6,1,.90,0,'l'),('f',420,-34,.50,4,0,.95,0,'p'),('d',840,-50,.62,-5,1,.90,0,'a'),('e',985,-40,.60,4,0,.88,0,'a'),('f',1085,-22,.46,3,0,.98,0,'c'),('h',1530,-30,.74,-3,1,.84,0,'d'),('e',1385,-38,.58,-3,1,.92,0,'d'),('f',1310,-26,.44,-5,1,.98,0,'d'),('i',1500,150,.50,6,0,.74,.10,'e'),('i',60,120,.40,0,1,.8,.05,'l'),('j',335,14,.46,8,0,.80,0,'p'),('j',1296,64,.34,-6,1,.80,.04,'d'),('g',1555,20,.60,0,0,.86,0,'d'),
 ('c',455,96,.46,-3,1,.52,.42,'m2'),('i',356,150,.52,4,0,.60,.30,'m1a'),('g',1262,232,.46,3,0,.62,.22,'e'),('c',1395,178,.52,2,0,.56,.34,'e'),('j',1236,318,.40,0,1,.56,.34,''),('b',655,-58,.56,4,1,.80,.02,'a2'),('d',545,-66,.50,3,0,.66,.04,'p'),('a',1185,-44,.44,8,0,.86,0,'c'),('i',206,96,.46,-6,0,.78,.04,'p'),('i',1500,372,.40,0,1,.62,.10,''),('g',1452,455,.30,8,0,.60,.10,'')]
GRZ=[(300,612,.62),(322,622,.5),(26,652,.7),(48,660,.5),(640,612,.5),(655,619,.42),(985,790,1.0),(1008,800,.7),(1236,612,.72),(1254,622,.55)]
def grzybki(o):
    tlo.GRZ=GRZ;return tlo.grzybki(o)
