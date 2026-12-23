"""Sękate drzewo „chodzące” malowane korą z obrazu Starego Lasu: szkielet (rekurencja) → pole wysokości z gładkim łączeniem konarów → kora, mech, liście → światło nocy.
Zwraca obraz RGBA (wstępnie nie pomnożony) i kości (łańcuchy punktów), którymi gra porusza drzewem."""
import os,numpy as np,cv2,math
from swiatlo import noc,tony,G,ss
ZR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../zrodla/starylas.webp');_im=cv2.imread(ZR).astype(np.float32)/255;S_=1.28
def lata(x0,y0,x1,y1,rot=0):
    a=_im[int(y0*S_):int(y1*S_),int(x0*S_):int(x1*S_)].copy();a=np.rot90(a,rot).copy();sr=G(a,24);a=np.clip(a/(sr+.02)*sr.mean((0,1)),0,1)   # wyrównane światło
    a=np.concatenate([a,a[::-1]],0);return np.concatenate([a,a[:,::-1]],1)
KORA=[lata(1132,372,1262,560),lata(205,300,300,610),lata(178,40,262,250)];MECH=lata(150,560,300,650)
def pr(t,x,y):   # próbka powtarzalnej łaty; y – wzdłuż konaru
    return cv2.remap(t,(x%(t.shape[1]-1)).astype(np.float32),(y%(t.shape[0]-1)).astype(np.float32),cv2.INTER_LINEAR)
class Drzewo:
    def __init__(s,ziarno,W=1000,H=1150,px=1.0,**o):
        s.R=np.random.default_rng(ziarno);s.W,s.H,s.px=W,H,px;s.seg=[];s.lan=[];s.konce=[];s.o=dict(wys=430,grub=50,przech=.12,konary=4,lisc=1.0,kora=0,rozw=1.0,korzenie=7);s.o.update(o);s.buduj()
    def u(s,a,b):return float(s.R.uniform(a,b))
    def krzywa(s,p,kat,dl,r0,r1,skret,n,fal=.5,g=0.):
        P=[p];a=kat;f=s.u(0,6.28);w=s.u(.9,1.6)
        for i in range(n):t=(i+.5)/n;a+=skret/n+fal*math.cos(f+w*t*6.28)/n*2.2+g*math.sin(a)/n*0;q=P[-1];P.append((q[0]+math.cos(a)*dl/n,q[1]+math.sin(a)*dl/n))
        r=[r0+(r1-r0)*((i/n)**.85) for i in range(n+1)];return P,r,a
    def dodaj(s,P,r,z,lan):
        L=0;kw=s.u(0,900)
        for i in range(len(P)-1):
            d=math.dist(P[i],P[i+1]);s.seg.append((P[i],P[i+1],r[i],r[i+1],z,L+kw,d,lan));L+=d
    def galaz(s,p,kat,dl,r,z,gl,lan):
        n=max(4,int(dl/16));P,rr,a=s.krzywa(p,kat,dl,r,max(.9,r*.38),s.u(-1,1)*(.7+.25*gl),n,s.u(.3,.9));s.dodaj(P,rr,z,lan)
        if r<2.6 or gl>=5:s.konce+=[(P[-1],a),(P[int(n*.6)],a)];return P
        m=int(s.R.integers(2,4)) if gl<3 else 2
        for j in range(m):
            i=min(n,int(n*(s.u(.35,.95) if j else 1)));zn=(-1)**(j+int(s.R.integers(0,2)));k=math.atan2(P[i][1]-P[i-1][1],P[i][0]-P[i-1][0]);k+=zn*s.u(.35,.95) if j else s.u(-.35,.35);k=math.atan2(math.sin(k)-.10,math.cos(k))
            s.galaz(P[i],k,dl*s.u(.48,.72),rr[i]*s.u(.62,.85),z+s.u(-6,6),gl+1,lan)
        return P
    def buduj(s):
        o=s.o;x0,y0=s.W/2,s.H-95;h=o['wys'];g=o['grub'];n=26
        P,r,a=s.krzywa((x0,y0),-math.pi/2+o['przech'],h,g,g*.58,-1.6*o['przech'],n,.55);r=[q*(1+.42*max(0,1-i/n*4.5)**2) for i,q in enumerate(r)];s.dodaj(P,r,0,0);s.lan.append((-1,0,[P[0],P[int(n*.3)],P[int(n*.62)],P[n]]))
        K=o['konary']
        for j in range(K):
            t=(1. if j<2 else s.u(.56,.86));i=int(n*t);zn=(-1)**j;k=-math.pi/2+(zn*s.u(.30,.75) if j<2 else zn*s.u(.85,1.35))*o['rozw'];l=len(s.lan)
            s.lan.append(None);Q=s.galaz(P[i],k,h*s.u(.50,.72)*(1 if j<2 else .9),r[i]*(.80 if j<2 else .58),(3 if zn>0 else -8),0,l);m=len(Q)-1;s.lan[l]=(0,t,[Q[0],Q[m//3],Q[2*m//3],Q[m]])
        for j in range(o['korzenie']):   # korzenie jak nogi: rozchodzą się na boki i lekko zaginają do ziemi
            u=(j+.5)/o['korzenie']*2-1;k=math.pi/2-u*1.25;l=len(s.lan);Q,rr,_=s.krzywa((x0+u*g*.75,y0-14),k,g*s.u(1.5,2.3)*(1+.5*abs(u)),g*.40,3.,-u*s.u(.3,.8)*-1,12,.35);Q=[(q[0],min(q[1],y0+44+20*(1-abs(u))+4*math.sin(q[0]))) for q in Q]
            s.dodaj(Q,rr,14*(1-abs(u)),l);s.lan.append((0,0,[Q[0],Q[6],Q[12]]))
    def maluj(s,swiatlo=1.0):
        W,H=s.W,s.H;Z=np.full((H,W),-1e3,np.float32);A=np.zeros((H,W),np.float32);UU=np.zeros((H,W),np.float32);VV=np.zeros((H,W),np.float32);RR=np.ones((H,W),np.float32);LL=np.zeros((H,W),np.int16)
        for (p,q,r0,r1,z,u0,d,lan) in s.seg:
            m=max(r0,r1)*1.35+3;x0,x1=int(max(0,min(p[0],q[0])-m)),min(W,int(max(p[0],q[0])+m)+1);y0,y1=int(max(0,min(p[1],q[1])-m)),min(H,int(max(p[1],q[1])+m)+1)
            if x1<=x0 or y1<=y0:continue
            yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);dx,dy=(q[0]-p[0])/max(d,1e-3),(q[1]-p[1])/max(d,1e-3);a=(xx-p[0])*dx+(yy-p[1])*dy;t=np.clip(a/max(d,1e-3),0,1);r=r0+(r1-r0)*t;ax=np.clip(a,0,d)
            ox=xx-p[0]-ax*dx;oy=yy-p[1]-ax*dy;v=ox*-dy+oy*dx;ds=np.hypot(ox,oy);r=r*(1+.10*np.sin((u0+ax)*.045+v*.05)+.05*np.sin((u0+ax)*.13))
            c=r-ds;h=np.where(c>-1.2,np.sqrt(np.maximum(r*r-ds*ds,0))+z,-1e3).astype(np.float32);B=Z[y0:y1,x0:x1];al=np.clip(c+.7,0,1);A[y0:y1,x0:x1]=np.maximum(A[y0:y1,x0:x1],al)
            k=np.maximum(6.,r*.35);w=np.clip(.5+.5*(h-B)/k,0,1);Zn=B*(1-w)+h*w+k*w*(1-w);dob=(h>-900)&(B>-900);Zn=np.where(dob,Zn,np.maximum(h,B));M=h>B;Z[y0:y1,x0:x1]=Zn
            for F,val in((UU,u0+ax),(VV,v),(RR,r)):f=F[y0:y1,x0:x1];f[M]=np.broadcast_to(val,f.shape)[M]
            f=LL[y0:y1,x0:x1];f[M]=lan
        maska=A>0;zz=np.where(Z>-900,Z,0);kora=KORA[s.o['kora']];C=pr(kora,VV*1.05+300,UU*.95)
        ny=cv2.Sobel(G(zz,2),cv2.CV_32F,0,1,ksize=3)/8;gora=np.clip(ny*1.1,0,1)*ss(4,11,RR);mc=pr(MECH,VV+90,UU);szum=G(s.R.random((H,W),np.float32),5);szum=(szum-szum.mean())/szum.std();mo=np.clip(gora*1.1+.22*szum*gora+.55*ss(s.H-250,s.H-120,np.arange(H,dtype=np.float32)[:,None])*ss(-.2,1.2,szum),0,.92)[...,None]
        C=C*(1-mo)+mc*mo;cien=np.clip(1-G((zz>1).astype(np.float32),1)*0,0,1);kr=np.clip(np.abs(VV)/np.maximum(RR,1),0,1);C=C*(1-.55*kr**3)[...,None]
        D=(zz-zz.min())/620*.9;o=noc(C,D,faktura=.75,amb=.42*swiatlo,ks=1.15*swiatlo,brzeg=.9);rgb=tony(o)
        # liście: drobne pędzle przy końcach gałązek, część złapana przez księżyc
        a=A.copy();rgb=rgb.copy();N=int(len(s.konce)*9*s.o['lisc'])
        if N:
            sk=4;kol=np.array([(.10,.13,.07),(.15,.19,.10),(.24,.27,.17),(.40,.42,.30)],np.float32);ka=np.zeros((H,W,4),np.uint8)
            for i in range(N):
                (x,y),k=s.konce[int(s.R.integers(len(s.konce)))];rr=abs(s.R.normal(0,17));t=s.u(0,6.28);x+=rr*math.cos(t);y+=rr*math.sin(t)*.8+3;c=kol[int(s.R.choice(4,p=[.42,.32,.19,.07]))]*s.u(.8,1.2);l=s.u(3.2,6.4);an=s.u(0,360)
                cv2.ellipse(ka,(int(x*16),int(y*16)),(int(l*16),int(l*7)),an,0,360,(*(int(v*255) for v in c),255),-1,cv2.LINE_AA,4)
            q=ka[...,3].astype(np.float32)/255;rgb=np.where(q[...,None]>0,ka[...,:3].astype(np.float32)/255*q[...,None]+rgb*(1-q[...,None]),rgb);a=np.maximum(a,q)
        s.zz=zz;s.LL=LL;return rgb,a
# ---- pnie wycięte z obrazu (pędzone nocą) + dorysowana korona: żywe drzewa o pełnym kształcie
_A=np.load('alfy.npz');_D=np.load('gleb.npy');_N=None
def nocny():
    global _N
    if _N is None:_N=tony(noc(_im,_D,amb=.46,ks=1.2,brzeg=.8))
    return _N
PNIE=dict(   # wycinek obrazu (x0,y0,x1,y1), miejsca przeszczepu konarów: (x, y, kąt, promień, długość); nogi = dół pnia
 dab=dict(a='dab',okno=(-60,0,640,700),sz=[(-8,92,-2.55,46,250),(176,10,-1.72,50,300),(292,8,-1.35,40,250),(492,8,-1.25,36,300)]),
 wie=dict(a='wie',okno=(690,0,1610,690),sz=[(886,6,-1.75,22,230),(1130,6,-1.62,33,300),(1546,8,-1.05,17,220),(1592,114,-.1,8,120)]))
def zywe(ktore,ziarno,k=.8,gora=230,lisc=1.0,marg=60,bez=None):
    """k: piksele na jednostkę obrazu (1600 szer.); gora: ile jednostek korony ponad obrazem. Zwraca rgb, alfa, przesunięcie (x0,y0) w jednostkach obrazu"""
    q=PNIE[ktore];x0,y0,x1,y1=q['okno'];x0-=marg;x1+=marg;y0-=gora;W,H=int((x1-x0)*k),int((y1-y0)*k)
    d=Drzewo.__new__(Drzewo);d.R=np.random.default_rng(ziarno);d.W,d.H,d.px=W,H,1;d.seg=[];d.lan=[];d.konce=[];d.o=dict(lisc=lisc,kora=1 if ktore=='dab' else 0)
    for j,(x,y,kat,r,dl) in enumerate(q['sz']):
        X,Y=(x-x0)*k,(y-y0)*k;kat+=d.u(-.12,.12);cof=70 if x<5 else 26;bx,by=X-math.cos(kat)*cof*k,Y-math.sin(kat)*cof*k;d.galaz((bx,by),kat,dl*k*d.u(.9,1.15),r*k,0,1,j)
    c,a=d.maluj();M=np.float32([[k/S_,0,-x0*k],[0,k/S_,-y0*k]]);f=lambda im:cv2.warpAffine(cv2.GaussianBlur(im,(0,0),max(.01,.5*S_/k-.35)) if k<S_*.8 else im,M,(W,H),flags=cv2.INTER_CUBIC if k>.9 else cv2.INTER_AREA)
    al=_A[q['a']].astype(np.float32)/255
    if bez is not None:al=al*(1-bez)
    p=f(nocny());b=f(al)
    if ktore=='dab':X_=np.arange(W,dtype=np.float32)[None]/k+x0;Y_=np.arange(H,dtype=np.float32)[:,None]/k+y0;b=b*(1-(1-ss(4,58,X_))*(1-ss(300,420,Y_)))   # konar ucięty lewym brzegiem obrazu
    Y=np.arange(H,dtype=np.float32)[:,None]/k+y0;b=np.clip(b,0,1)*ss(0,34,Y)*(1-ss(y1-60,y1-4,Y));p=np.clip(p,0,1)
    A=b+a*(1-b);C=(p*b[...,None]+c*(a*(1-b))[...,None])/np.maximum(A,1e-4)[...,None];d.seg=[(x[0],x[1],x[2],x[3],x[7]) for x in d.seg]
    return C,A,(x0,y0),d
if __name__=='__main__':
    T=[];bg=np.array([.23,.13,.07],np.float32)
    for w,z in(('dab',4),('wie',5)):
        c,a,o,d=zywe(w,z);T.append(((c*a[...,None]+bg*(1-a[...,None]))*255).astype(np.uint8))
    h=max(t.shape[0] for t in T);T=[cv2.copyMakeBorder(t,h-t.shape[0],0,0,0,cv2.BORDER_CONSTANT,value=(58,33,18)) for t in T];cv2.imwrite('zyw.jpg',np.hstack(T))
