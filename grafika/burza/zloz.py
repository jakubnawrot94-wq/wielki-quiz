"""Składa motyw „Burza” z renderów (scena.py) i chmur (chmury.c): python3 grafika/burza/zloz.py <katalog> [--w 1600]
Wynik w <katalog>: burza.png (obraz nieruchomy z błyskawicą), noc-burza.png (bez błyskawicy – pod ruch), blysk-lewy.png, blysk-prawy.png (ta sama scena rozświetlona piorunem)."""
import sys,os,subprocess,math,argparse,random
import numpy as np,cv2
a=argparse.ArgumentParser();a.add_argument('kat');a.add_argument('--w',type=int,default=1600);a.add_argument('--probki',type=int,default=4);a.add_argument('--ziarno',type=int,default=7);A=a.parse_args();T=os.path.dirname(os.path.abspath(__file__));K=A.kat;W=A.w;H=W*9//16;k=W/1600;POCH=7.7
exe=K+'/chmury';subprocess.run(['gcc','-O3','-march=native','-ffast-math','-fopenmp',T+'/chmury.c','-lm','-o',exe],check=True)
HOR=450-20/36*1600*math.tan(math.radians(POCH));R=int((HOR+18)*k);raw=f'{K}/chmury-{W}-{A.ziarno}-{A.probki}.raw'
if not os.path.exists(raw) or os.path.getmtime(raw)<os.path.getmtime(T+'/chmury.c'):subprocess.run([exe,raw,str(W),str(H),str(R),str(20/36*W),str(POCH),str(A.probki),str(A.ziarno)],check=True)
C=np.fromfile(raw,np.float32).reshape(R,W,10);f32=np.float32
def c(h):h=h.lstrip('#');v=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);return np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4).astype(f32)
AM=np.array([[0.842479062253094,0.0784335999999992,0.0792237451477643],[0.0423282422610123,0.878468636469772,0.0791661274605434],[0.0423756549057051,0.0784336,0.879142973793104]],f32);AI=np.array([[1.19687900512017,-0.0980208811401368,-0.0990297440797205],[-0.0528968517574562,1.15190312990417,-0.0989611768448433],[-0.0529716355144438,-0.0980434501171241,1.15107367264116]],f32)
def agx(x,con=1.0,sat=1.0):
    v=x@AM.T;v=np.clip((np.log2(np.maximum(v,1e-10))+12.47393)/(4.026069+12.47393),0,1);v2=v*v;v4=v2*v2;v=15.5*v4*v2-40.14*v4*v+31.96*v4-6.868*v2*v+.4298*v2+.1191*v-.00232;v=np.maximum(v,0)**(1.18*con);l=(v@np.array([.2126,.7152,.0722],f32))[...,None];v=l+(v-l)*1.22*sat;return np.clip(v@AI.T,0,1)
Y,X=np.mgrid[0:H,0:W].astype(f32)/k
# ---- niebo: pełna klatka, pod horyzontem powtórzony ostatni wiersz (i tak zasłania go morze)
def pelna(x):o=np.zeros((H,W)+x.shape[2:],f32);o[:R]=x;o[R:]=x[-1:];return o
hh=np.clip((HOR-Y)/330,0,1)[...,None];tr=pelna(C[...,9:10]);chm=pelna(C[...,:3]);mgla=np.exp(-hh*9)
tlo=c('#33434f')*(1-hh)**2*1.2+c('#1a242d')*hh+c('#6f8492')*.55*np.exp(-hh*16)
dal=np.exp(-hh*11)*.72                       # chmury przy horyzoncie toną w deszczu
nieb=(chm*np.array([.86,.98,1.10],f32)*.46+tr*tlo)*(1-dal)+tlo*dal
nieb*=(.62+.38*np.exp(-hh*3.2))
# zasłony deszczu pod chmurami (ukośne, miękkie)
rs=np.random.RandomState(12);zas=np.zeros((H,W),f32)
for x0,sz,m in((250,190,.55),(560,120,.30),(860,240,.62),(1130,90,.35),(1480,170,.55)):
    s=X+(Y-HOR)*.20-x0;g=np.exp(-(s/sz)**2*1.6);n=np.repeat(cv2.GaussianBlur(rs.normal(0,1,(1,2600)).astype(f32),(0,0),5)*3.2,2,0);p=cv2.remap(n,(s+1300).astype(f32),np.zeros_like(s),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);zas=np.maximum(zas,g*m*np.clip(.72+.28*p,.2,1.1)*np.clip((Y-60)/150,0,1)**1.3)
zas=zas[...,None]
def wczytaj(n):
    d=np.load(f'{K}/{n}.npz');a=d['a'].astype(f32);z=d['z'];
    if a.shape[1]!=W:a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC);z=cv2.resize(z,(W,H),interpolation=cv2.INTER_NEAREST)
    return a,z
D,z=wczytaj('dzien');zf=np.where(D[...,3]>.02,z,1e5);mg=(1-np.exp(-np.maximum(zf-26,0)*.0062))[...,None];mg=np.minimum(mg,.93)
HAZ=c('#4a5c69')*.62
def zloz(sc,niebo,haze):al=np.clip(sc[...,3:4],0,1);m=sc[...,:3]*(1-mg)+haze*mg*al;return m+niebo*(1-al)
dz=zloz(D,nieb*(1-zas*.62)+c('#5a6e7c')*.62*zas*.62,HAZ*np.array([1,1.02,1.05],f32))
def pior(n,i,x0):
    L,_=wczytaj(n);cl=pelna(C[...,3+3*i:6+3*i]);g=np.exp(-((X-x0)/420)**2-((Y-150)/230)**2)[...,None];nb=cl*(1-dal*.55)*1.35+(np.array([.62,.70,1.0],f32)*g*(.10+.32*zas+.25*np.exp(-hh*7)));hz=np.array([.46,.54,.80],f32)*np.exp(-((X-x0)/520)**2)[...,None]*.42;return zloz(L*np.array([.34,.34,.34,1],f32),nb,hz)
PL,PP=pior('lewy',0,150),pior('prawy',1,1130)
def koniec(a,exp=.55,bloom=.16,vig=.34,sat=1.02,con=1.04):
    a=a*2**exp;b=np.minimum(np.maximum(a-1,0),30);s=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA);acc=0
    for r,q in((2,.5),(6,.3),(16,.2),(40,.14)):acc=acc+cv2.GaussianBlur(s,(0,0),r*k)*q
    a=a+cv2.resize(acc,(W,H))*bloom*4;r=np.hypot((X/1600-.5)*1.1,Y/900-.5)/.74;a=a*(1-vig*np.clip(r,0,1)[...,None]**2.4);return agx(a.astype(f32),con,sat)
def blyskawica(x0,y0,x1,y1,seed,gr=1.0):
    """łamana z odgałęzieniami, rysowana liniowo (HDR)"""
    r=random.Random(seed);o=np.zeros((H,W),f32);ga=np.zeros((H,W),f32)
    def lam(p,q,d,n):
        P=[p,q]
        for _ in range(n):
            N=[P[0]]
            for u,v in zip(P,P[1:]):L=math.hypot(v[0]-u[0],v[1]-u[1]);t=r.uniform(.4,.6);j=r.gauss(0,d)*L;N+=[(u[0]+(v[0]-u[0])*t-(v[1]-u[1])/L*j,u[1]+(v[1]-u[1])*t+(v[0]-u[0])/L*j),v]
            P=N
        return P
    def rys(P,w0,w1,im,m):
        n=len(P)
        for i,(u,v) in enumerate(zip(P,P[1:])):t=np.zeros_like(im) if 0 else im;w=w0+(w1-w0)*i/n;cv2.line(t,(int(u[0]*k*16),int(u[1]*k*16)),(int(v[0]*k*16),int(v[1]*k*16)),float(m*min(1,w)),max(1,int(round(w*k))),cv2.LINE_AA,4)
    G=lam((x0,y0),(x1,y1),.17,7);rys(G,2.6*gr,1.7*gr,o,1)
    for _ in range(9):
        i=int(r.uniform(.08,.78)*len(G));p=G[i];s=r.choice((-1,1));L=r.uniform(40,130)*(1-i/len(G)*.5);an=r.uniform(.35,1.0);g=lam(p,(p[0]+s*math.sin(an)*L,p[1]+math.cos(an)*L),.16,5);rys(g,1.3*gr,.35,ga,.75)
        if r.random()<.6:q=g[len(g)//2];rys(lam(q,(q[0]+s*r.uniform(10,40),q[1]+r.uniform(15,45)),.16,4),.8,.3,ga,.5)
    o=np.maximum(o,ga);return (o*22+cv2.GaussianBlur(o,(0,0),2.2*k)*7+cv2.GaussianBlur(o,(0,0),9*k)*5+cv2.GaussianBlur(o,(0,0),34*k)*4)[...,None]*np.array([.80,.86,1.0],f32)
z0=(1-np.clip(D[...,3:4],0,1))
S=lambda n,im:cv2.imwrite(f'{K}/{n}.png',(np.clip(im+np.random.RandomState(1).normal(0,.0035,im.shape[:2])[...,None],0,1)[...,::-1]*255+.5).astype(np.uint8))
S('noc-burza',koniec(dz));S('blysk-lewy',koniec(dz+PL*1.0));S('blysk-prawy',koniec(dz+PP*1.0))
S('burza',koniec(dz+PL*.40+PP*.14+z0*(blyskawica(150,62,196,HOR-1,5)*.9+blyskawica(700,70,742,HOR-1,9,.9)*.8)))
print('gotowe',dz.mean(),PL.mean(),PP.mean())
