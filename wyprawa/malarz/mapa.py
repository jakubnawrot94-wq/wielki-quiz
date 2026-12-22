"""Mapa Wyprawy: własny krajobraz 3D malowany programem (szum, erozja, światło, rzut ukośny). To nie jest odwzorowanie mapy z książki.
Użycie: python3 wyprawa/malarz/mapa.py [skala 0.25..1] → wyprawa/obrazy/mapa.webp i mapa-ruch.webp (R woda, G lawa, B mgła). Potrzebne: numpy, opencv, gcc."""
import ctypes as C,numpy as np,cv2,sys,pathlib,subprocess
T=pathlib.Path(__file__).resolve().parent;O=T.parent/"obrazy";O.mkdir(exist_ok=True)
subprocess.check_call(f"gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC {T}/teren.c -o /tmp/teren.so -lm",shell=True);L=C.CDLL("/tmp/teren.so")
S=float(sys.argv[1]) if len(sys.argv)>1 else 1.;SP,CP=np.sin(np.radians(57)),np.cos(np.radians(57))
G=200*S;W,H=int(16*G),int(12.4*G)          # siatka świata: 16 × 12,4 jednostki
f=lambda a:a.ctypes.data_as(C.POINTER(C.c_float));F=C.c_float
def szum(k,okt,tryb=0,s=1,ox=0,oy=0):a=np.empty((H,W),np.float32);L.szum(f(a),W,H,F(k/G),F(ox),F(oy),okt,tryb,s);return a
def komorki(k,s):a=[np.empty((H,W),np.float32) for _ in range(3)];L.komorki(*map(f,a),W,H,F(k/G),s);return a
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)/G
Y=lambda y:y/100/SP                         # współrzędna z obrazka 1600×1000 → świat
w1,w2=szum(.9,5,0,11)-.5,szum(.9,5,0,31)-.5;wx,wy=xx+w1*.9,yy+w2*.9          # krzywizny brzegów
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mix=lambda a,b,t:a+(b-a)*t
def linia(p,x=None,y=None):                 # odległość do łamanej i parametr wzdłuż niej
    x=wx if x is None else x;y=wy if y is None else y;p=[(a/100,Y(b)) for a,b in p];D=np.full((H,W),99,np.float32);Q=np.zeros((H,W),np.float32);n=len(p)-1
    for i in range(n):
        (a,b),(c,d)=p[i],p[i+1];t=np.clip(((x-a)*(c-a)+(y-b)*(d-b))/((c-a)**2+(d-b)**2),0,1);e=np.hypot(x-a-t*(c-a),y-b-t*(d-b));m=e<D;D[m]=e[m];Q[m]=((i+t)/n)[m]
    return D,Q
def kolo(x,y,rx,ry=None,zn=1.):ry=ry or rx;return np.hypot((mix(xx,wx,zn)-x/100)/(rx/100),(mix(yy,wy,zn)-Y(y))/(ry/100/SP))
def wiel(p):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.array([(a/100*G,Y(b)*G) for a,b in p],np.int32)],1);d=cv2.distanceTransform(m,cv2.DIST_L2,5)-cv2.distanceTransform(1-m,cv2.DIST_L2,5);d=(d/G).astype(np.float32)
    return cv2.remap(d,(wx*G).astype(np.float32),(wy*G).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
# --- morze (dodatnie = w wodzie), wyspy, jeziora
morze=wiel([(-200,790),(60,800),(150,772),(240,800),(330,850),(430,812),(520,850),(610,905),(730,890),(800,930),(905,902),(985,960),(1100,1000),(1180,1100),(-200,1300)])
morze=np.maximum(morze,wiel([(-200,330),(40,350),(85,400),(70,450),(105,500),(40,540),(-200,560)]))
for x,y,r in((330,945,46),(205,905,24),(560,985,30),(95,890,15)):morze=np.minimum(morze,(kolo(x,y,r)-1)*r/100)
jez=np.maximum.reduce([(1-kolo(300,205,88,40))*.42,(1-kolo(1130,440,46,22))*.25,(1-kolo(1240,905,95,38))*.4])
woda=np.maximum(morze,jez)
me1,me2=(szum(2.1,2,0,43)-.5)*.34,(szum(2.1,2,0,47)-.5)*.34
# --- rzeki: (punkty, szerokość na końcu)
RZ=[([(318,235),(292,330),(318,430),(262,540),(232,640),(255,735),(238,815)],.052),([(612,262),(560,330),(500,372),(470,470),(505,580),(452,700),(438,830)],.05),
 ([(905,190),(925,290),(900,400),(935,500),(925,590),(968,690),(930,790),(900,915)],.075),([(1128,455),(1150,540),(1190,640),(1170,760),(1215,880)],.045),([(655,430),(560,520),(505,580)],.026),([(1040,330),(985,360),(910,395)],.026)]
rz=np.full((H,W),-9,np.float32);dol=np.zeros((H,W),np.float32)
for p,sz in RZ:d,q=linia(p,xx+w1*.34+me1,yy+w2*.34+me2);s=mix(.010,sz*.72,q)*(.8+.5*szum(2.3,2,0,61));rz=np.maximum(rz,s-d);dol=np.maximum(dol,np.exp(-(d/.17)**2))
# --- góry
er=szum(1.55,9,1,3);er2=szum(3.1,8,1,57);gr=szum(1.2,7,2,91);drob=szum(5,6,0,5)
def pasmo(p,sz,v,k=None):d,q=linia(p,xx+w1*.5,yy+w2*.5);a=np.exp(-(d/sz)**2);return a*v*(k(q) if k else 1)
g1=np.maximum.reduce([pasmo([(395,55),(520,120),(650,165),(770,135),(890,70),(1010,40)],.50,1.),pasmo([(735,190),(728,300),(690,400),(668,500),(610,590)],.36,.86,lambda q:1-.5*q),pasmo([(60,60),(140,130),(120,230)],.36,.62),pasmo([(640,760),(760,770),(840,820)],.24,.42),pasmo([(1120,110),(1060,60)],.3,.5)])
ringD,_=linia([(1235,470),(1195,370),(1190,240),(1250,120),(1370,58),(1500,75),(1590,190),(1600,340),(1560,470),(1440,525),(1340,520)],xx+w1*.4,yy+w2*.4);g2=np.exp(-(ringD/.27)**2)*.86
ziem=np.clip(-woda,0,9);A=.05+.05*sm(0,.9,ziem)+.10*szum(1.1,6,0,71)*sm(.05,.7,ziem)
stok=lambda g:g**.85*(.16+1.12*er+.62*gr*er+.20*er2)
A=A+stok(g1)*1.42*sm(0,.35,ziem)+stok(g2)*1.36
st=kolo(1405,300,82,None,.35);A=np.maximum(A,(1.62-1.46*np.clip(st,0,1.35)**.60)*(st<1.35)+(.10*er+.05*er2)*(st<1.35)*np.clip(st*2,0,1));kr=kolo(1405,300,13,None,.1);A=np.where(kr<1.05,np.minimum(A,1.02+.10*kr),A)
sk=kolo(880,632,98,74);ms=sm(1.05,.55,sk);t=(szum(2.6,6,2,17)*.95+szum(6,4,0,8)*.25)*3.4;ter=(np.floor(t)+sm(.55,.95,t-np.floor(t)))/4;A=A+ms*(ter*.52+.22*er2+.10*er)
wz=kolo(205,655,150,110);mw=sm(1.1,.4,wz);A=A+mw*.10*sm(.25,.8,szum(2.4,3,0,23));A=A-dol*np.clip(A-.05,0,.5)*.86
# --- lasy
kD,kN,kE=komorki(21,7);kor=np.sqrt(np.clip(1-(kD/.62)**2,0,1))
def las(p,prog=1.,g=.55):
    m=np.full((H,W),-9,np.float32)
    for x,y,rx,ry in p:m=np.maximum(m,1.12-kolo(x,y,rx,ry))
    return sm(0,.12,m*prog+(szum(3.2,4,0,41)-.5)*g-.06)
zak=lambda s,p:sm(p,p+.03,szum(2.2,5,0,s))
plask=sm(.42,.26,A)*(woda<-.03)*(rz<-.02)
zloty=las([(965,400,78,60),(1015,430,45,34)]);ciemny=las([(1085,225,98,72),(1010,175,60,46),(1140,300,46,40)])*(1-zloty)
ogrod=las([(1275,612,96,72),(1240,690,58,46),(1325,560,50,34)],1,.8)*(1-sm(.0,.04,np.zeros_like(A)))
ziel=np.maximum.reduce([las([(405,470,62,40),(345,520,36,26),(462,540,44,30)]),las([(560,700,60,48),(130,560,40,34),(720,600,46,60)]),zak(63,.60)*(1-mw)*sm(0,.4,ziem)])
bag=kolo(1078,778,128,84);mb=sm(1.08,.72,bag);cz=np.maximum(sm(1.0,.80,kolo(1400,300,205,205,.55)),sm(.62,.95,g2))
wies=np.maximum(kolo(205,655,20,14),0);pola=sm(1.02,.8,wz)
ziel=ziel*(1-pola*.86)*(1-mb)*(1-cz)*(1-ms);dr=np.maximum.reduce([zloty,ciemny,ogrod*.92,ziel])*plask*(1-cz)*(1-mb);dr[(kolo(400,500,22,15,.2)<1)|(kolo(575,300,17,12,.2)<1)]=0
A0=A.copy();A=A+dr*(.030+kor*(.050+.030*kN))
# --- osady: małe domy z dachami dwuspadowymi
dom=np.zeros((H,W),np.float32);rg=np.random.default_rng(4);dach=np.zeros((H,W,3),np.float32)
def dom_(x,y,a,b,h,kat,c):
    X=(xx-x/100)*np.cos(kat)+(yy-Y(y))*np.sin(kat);Z=-(xx-x/100)*np.sin(kat)+(yy-Y(y))*np.cos(kat);m=(abs(X)<a)&(abs(Z)<b);v=h*(.62+.38*(1-abs(Z)/b));dom[m]=np.maximum(dom,v)[m];dach[m]=c
for cx,cy,n,rx,ry in((400,500,17,20,13),(205,652,8,34,20),(262,690,5,20,12),(150,705,5,18,12),(575,303,8,14,8),(500,775,7,16,9),(1010,900,6,14,8)):
    for i in range(n):
        a=rg.uniform(0,6.28);r=rg.uniform(.15,1)**.6;x,y=cx+rx*r*np.cos(a),cy+ry*r*np.sin(a);j,i2=int(Y(y)*G),int(x/100*G)
        if 0<j<H and 0<i2<W and woda[j,i2]<-.05 and rz[j,i2]<-.03:dom_(x,y,rg.uniform(.034,.05),rg.uniform(.022,.03),rg.uniform(.055,.075),rg.uniform(-.5,.5),np.array([(.60,.27,.15),(.52,.33,.2),(.45,.36,.28)][rg.integers(3)]) if cx!=575 else np.array((.55,.66,.74)))
A=np.where(dom>0,A0+dom,A)
# --- woda i bagno
pl=szum(4.2,5,0,83);kaluz=mb*sm(.50,.53,pl+.05*mb);wod=np.maximum.reduce([(woda>0).astype(np.float32),(rz>0).astype(np.float32),kaluz])
A=mix(A,np.minimum(A0*.25+.03,.09),mb*.8);A=np.where(wod>.5,np.where(woda>0,.02,A0-.02 if False else np.minimum(A,A0)-.012),A)
A=cv2.GaussianBlur(A,(0,0),max(.5,.8*S))
# --- barwy ziemi
c=lambda *q:np.array(q,np.float32);dy,dx=np.gradient(cv2.GaussianBlur(A0,(0,0),2*S)*G);nach=np.hypot(dx,dy);v=drob[...,None]
B=mix(c(.12,.215,.07),c(.27,.30,.105),sm(.35,.65,szum(1.5,5,0,19))[...,None]);B=B*(.62+.76*v)
B=mix(B,c(.60,.50,.33)*(.8+.4*v),(sm(.09,.0,ziem)*.85)[...,None])
skala=mix(c(.25,.215,.20),c(.44,.375,.32),szum(7,5,0,29)[...,None]);war=(.97+.06*np.sin(A0*60+w1*14))[...,None];mg=np.clip(np.maximum(sm(.55,1.2,nach),sm(.36,.62,A0)),0,1)*(1-cz);B=mix(B,skala*war,mg[...,None])
sn=sm(.64,.80,A0+.10*(er2-.5)+.05*(drob-.5))*sm(1.9,1.0,nach)*(1-cz);B=mix(B,c(.93,.95,1.),sn[...,None])
B=mix(B,mix(c(.40,.345,.28),c(.25,.235,.24),v)*(.93+.05*np.sin(A0*70)[...,None]),(ms*.82)[...,None])
pD,pN,pE=komorki(5.2,77);pc=np.choose((pN*5.99).astype(int),[0,1,2,3,4,5])[...,None];pal=np.array([(.58,.44,.11),(.24,.37,.08),(.40,.41,.11),(.17,.30,.07),(.68,.50,.16),(.31,.35,.10)],np.float32)[(pN*5.99).astype(int)]
pas=(.93+.10*np.sin((xx*np.cos(pN*9)+yy*np.sin(pN*9))*160))[...,None];Bp=pal*pas*(.84+.3*v);Bp=mix(Bp,c(.20,.30,.11),sm(.10,.03,pE)[...,None]);B=mix(B,Bp,(pola*(ziem>.12)*sm(-.05,-.1,rz))[...,None])
B=mix(B,mix(c(.21,.25,.15),c(.36,.34,.19),pl[...,None]),(mb*.92)[...,None])
pop=mix(c(.026,.021,.023),c(.082,.060,.055),szum(6,6,0,37)[...,None]);pop=mix(pop,c(.13,.088,.075),(sm(.5,1.5,nach)*.6)[...,None]);B=mix(B,pop,cz[...,None])
kc=lambda a,b:mix(c(*a),c(*b),kN[...,None])*(.42+.78*kor[...,None])
for m,q in((ziel,kc((.065,.15,.04),(.17,.26,.06))),(ciemny,kc((.022,.085,.062),(.055,.145,.085))),(ogrod,kc((.15,.27,.09),(.44,.42,.13))),(zloty,kc((.62,.29,.025),(.95,.56,.07)))):B=mix(B,q,(m*plask*(dr>.05))[...,None])
# droga
ST=[(205,655),(400,500),(575,303),(790,250),(958,405),(880,632),(1078,778),(1275,612),(1330,440),(1398,345)]
SZ=[(205,655),(262,618),(318,560),(400,500),(470,430),(505,360),(575,303),(655,300),(712,262),(790,238),(850,300),(905,352),(958,405),(968,480),(922,548),(880,632),(925,705),(995,742),(1078,778),(1165,768),(1222,690),(1275,612),(1312,540),(1330,470),(1352,405),(1398,345)]
def gladko(P,n):
    P=[P[0]]+P+[P[-1]];o=[]
    for i in range(1,len(P)-2):
        a,b,c_,d_=map(np.array,P[i-1:i+3])
        for k in range(n):t=k/n;o.append(tuple(.5*((2*b)+(-a+c_)*t+(2*a-5*b+4*c_-d_)*t*t+(-a+3*b-3*c_+d_)*t**3)))
    return o+[tuple(P[-1])]
d,_=linia(gladko(SZ,4),xx,yy);B=mix(B,c(.74,.62,.42)*(.85+.3*v),(sm(.030,.014,d)*.75*(wod<.5))[...,None]);B=np.where((dom>0)[...,None],dach*(.85+.3*v),B)
# --- światło
sun=np.array([-.62,-.50,.60]);sun/=np.linalg.norm(sun);dy,dx=np.gradient(A*G);n=np.dstack([-dx,-dy,np.ones_like(A)]);n/=np.linalg.norm(n,axis=2,keepdims=True);lam=np.clip((n*sun).sum(2),0,1)
Ag=(A*G).astype(np.float32).copy();cn=np.empty((H,W),np.float32);hz=np.hypot(sun[0],sun[1]);L.cien(f(Ag),f(cn),W,H,F(sun[0]/hz),F(sun[1]/hz),F(sun[2]/hz),F(230*S),F(5.))
ao=np.clip(1-1.7*np.clip(cv2.GaussianBlur(A,(0,0),16*S)-A,0,.3)-1.5*np.clip(cv2.GaussianBlur(A,(0,0),4*S)-A,0,.2),.30,1)
nieb=.62+.38*n[...,2];K=B*(c(2.05,1.58,.98)*(lam*cn)[...,None]+c(.24,.34,.56)*(nieb*ao)[...,None])*1.02
# --- woda: głębia, piana, odblask
gl=sm(0,1.5,woda);fal=szum(13,4,0,101);Wd=mix(c(.10,.36,.38),c(.012,.085,.16),sm(0,1,gl)[...,None]);Wd=mix(Wd,c(.055,.20,.27),((rz>0)&(woda<=0)).astype(np.float32)[...,None]);Wd=Wd*(.84+.32*fal[...,None]);Wd=mix(Wd,c(.035,.075,.075),(kaluz*(woda<=0))[...,None])
for o,m in((.030,.42),(.085,.13)):Wd=Wd+(np.exp(-((woda-o+(fal-.5)*.03)/.011)**2)*m*(woda>0))[...,None]*c(.9,1.,1.)
gwn=cv2.GaussianBlur(fal,(0,0),1.2*S);gy,gx=np.gradient(gwn*G);bl=np.clip(1-abs(gx*.9+gy*.6-2.2)/1.3,0,1)**3;Wd+=(bl*.16*sm(.05,.4,gl))[...,None]*c(1.,.93,.75);Wd*=(.62+.38*cn)[...,None]
wm=cv2.GaussianBlur((wod>.5).astype(np.float32),(0,0),.7*S);K=mix(K,Wd,wm[...,None])
# --- lawa
ld=np.full((H,W),9,np.float32)
for p in([(1405,300),(1372,345),(1385,395),(1340,440)],[(1405,300),(1450,350),(1440,410),(1490,450)],[(1405,300),(1450,262),(1500,250),(1545,285)],[(1385,395),(1420,440),(1410,480)]):
    d,q=linia(p,xx+w1*.55,yy+w2*.55);ld=np.minimum(ld,d/mix(.020,.030,q))
pek=komorki(6.5,55)[2];sz=np.exp(-(pek/.035)**2)*cz*sm(.45,.7,szum(1.7,3,0,66))*sm(.62,.35,A0)*.55
lawa=np.maximum(np.maximum(np.exp(-ld**2),sm(1.,.55,kr)),sz);zar=cv2.GaussianBlur(lawa,(0,0),9*S)+.7*cv2.GaussianBlur(lawa,(0,0),26*S)
K=K+zar[...,None]*c(1.5,.27,.045)*.42;K=mix(K,mix(c(1.7,.30,.04),c(2.2,1.45,.45),(np.clip(lawa,0,1)**3)[...,None]),np.clip(lawa*1.25,0,1)[...,None])
# --- rzut na ekran (2× i zmniejszenie)
iw,ih=int(2400*S)*2,int(1500*S)*2;sk=np.float32(16*G/iw);U,V=[np.empty((ih,iw),np.float32) for _ in range(2)];L.rzut(f(Ag),f(U),f(V),W,H,iw,ih,F(sk),F(SP),F(CP),F(float(Ag.max())+2))
rm=lambda a:cv2.remap(a.astype(np.float32),U,V,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);ma=lambda a:cv2.resize(a,(iw//2,ih//2),interpolation=cv2.INTER_AREA)
I=ma(np.clip(rm(K),0,4));wo,lw=ma(np.clip(rm(wm),0,1)),ma(np.clip(rm(np.clip(lawa+zar*.35,0,1)),0,1));hh=ma(rm(A));h,w=I.shape[:2]
# --- powietrze: mgiełka w dolinach i chmury przy brzegach, wtopienie w ciemne tło strony
def ns(k,o,s,ox=0):a=np.empty((h,w),np.float32);L.szum(f(a),w,h,F(k/(w/16)),F(ox),F(0),o,0,s);return a
yv,xv=np.mgrid[0:h,0:w].astype(np.float32);xv/=w;yv/=h;m1=ns(.55,7,201);m2=ns(1.3,6,221)
bz=np.minimum.reduce([xv*1.6,(1-xv)*1.6,yv,1-yv])+ (m1-.5)*.16;kraw=sm(.060,-.015,bz)
ch=sm(.66,.90,m1*.62+m2*.38+.46*sm(.12,.0,bz));I=mix(I,c(.74,.80,.90)*(.74+.40*sm(.35,.75,m2))[...,None],(ch*.72)[...,None])
I=mix(I,c(.52,.60,.72),(.10*sm(.30,.0,yv))[...,None])
I=I*1.22;I=(I*(2.51*I+.03))/(I*(2.43*I+.59)+.14);I=np.clip(I,0,1)**(1/2.0);lu=I.mean(2,keepdims=True);I=np.clip(lu+(I-lu)*1.16,0,1);I=mix(I,c(13,20,24)/255.,(kraw**.8)[...,None])
kr2=np.minimum.reduce([xv*1.6,(1-xv)*1.6,yv,1-yv])-(m2-.5)*.035;I=mix(c(13,20,24)/255.,I,sm(.004,.062,kr2)[...,None])   # brzeg zawsze wtopiony w tło strony
o=(np.clip(I[...,::-1],0,1)*255).astype(np.uint8)
sys.path.insert(0,str(T.parent.parent/"grafika/shire"));from maluj import kuwahara
q=o.astype(np.float32);p=kuwahara(q,3.4*max(S,.5),.02);p=p+(p-cv2.GaussianBlur(p,(0,0),1.4))*.75;o=np.clip(p*.72+q*.28,0,255).astype(np.uint8)
cv2.imwrite("/tmp/mapa.png",o)
import json
def ekr(x,y0):w_=float(cv2.remap(A.astype(np.float32),np.float32([[x/100*G]]),np.float32([[Y(y0)*G]]),cv2.INTER_LINEAR)[0,0]);return [round(float(x),1),round(float(y0-w_*CP*100),1)]
gs=gladko(SZ,6);ix=[min(range(len(SZ)),key=lambda i:abs(SZ[i][0]-s_[0])+abs(SZ[i][1]-s_[1]))*6 for s_ in ST[:8]+[ST[9]]]
(O/"szlak.json").write_text(json.dumps(dict(szlak=[ekr(*q_) for q_ in gs],etapy=ix,krater=ekr(1405,300))))
R=np.dstack([np.clip(ch*.8+kraw*.0,0,1),lw,wo*(1-kraw)]);R=cv2.resize(R,(800,500),interpolation=cv2.INTER_AREA);cv2.imwrite(str(O/"mapa-ruch.webp"),(np.clip(R,0,1)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,88])
if S==1:cv2.imwrite(str(O/"mapa.webp"),cv2.resize(o,(2048,1280),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,84]);print((O/"mapa.webp").stat().st_size)
