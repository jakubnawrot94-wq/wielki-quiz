"""Nocne niebo liczone na piksel: gradient, Droga Mleczna z pasmami pyłu, gwiazdy według jasności. Wspólne dla motywów „Jezioro o północy” i „Spadające gwiazdy”.
obraz(rzut…) – niebo w kadrze kamery bez pochylenia (rzut: F px, środek cx, wiersz horyzontu ho), swiat(…) – to samo jako panorama 2:1 do odbić i światła w Blenderze. Wynik: liniowe RGB."""
import numpy as np,cv2
f32=np.float32
def H(h,k=1.):h=h.lstrip('#');c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);return (np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)*k).astype(f32)
_G=np.random.RandomState(77).uniform(-1,1,(64,64,64)).astype(f32)
def szum(D,k,s=0):
    p=D*k+np.array([s*7.13+11,s*3.71+5,s*5.37+3],f32);i=np.floor(p).astype(np.int32);f=(p-i).astype(f32);f=f*f*(3-2*f);i&=63;j=(i+1)&63;x,y,z=f[...,0],f[...,1],f[...,2]
    a=_G[i[...,0],i[...,1],i[...,2]]*(1-x)+_G[j[...,0],i[...,1],i[...,2]]*x;b=_G[i[...,0],j[...,1],i[...,2]]*(1-x)+_G[j[...,0],j[...,1],i[...,2]]*x
    c=_G[i[...,0],i[...,1],j[...,2]]*(1-x)+_G[j[...,0],i[...,1],j[...,2]]*x;d=_G[i[...,0],j[...,1],j[...,2]]*(1-x)+_G[j[...,0],j[...,1],j[...,2]]*x
    return (a*(1-y)+b*y)*(1-z)+(c*(1-y)+d*y)*z
def fbm(D,k,o=6,s=0,g=.55):
    t=0;a=1.;n=0
    for q in range(o):t=t+a*szum(D,k*2.03**q,s+q);n+=a;a*=g
    return t/n
def norm(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)
def pas(D,P):     # Droga Mleczna: P=(biegun pasa, kierunek jądra); zwraca jasność, udział pyłu, bliskość jądra, sam pas
    p,q=P;t3=np.cross(p,q);b=np.arcsin(np.clip(D@p,-1,1));l=np.arctan2(D@t3,D@q);b=b+.030*fbm(D,3.1,3,40);j=np.exp(-(np.abs(l)/.50)**1.8);E=np.stack([l*1.0,b*2.6,0*b+.3],-1).astype(f32)      # szum rozciągnięty wzdłuż pasa
    g=np.exp(-(np.abs(b)/(.076+.050*j))**1.45);ch=np.clip(.70+1.25*fbm(E,6.5,7,3,.62),.05,2.2);a=1-np.abs(fbm(E+.05*fbm(E,5,3,9)[...,None],3.4,7,20,.60))*3.6
    sz=.030+.022*j;pyl=np.clip((a-.30)/.55,0,1)*np.exp(-((b+.006+.018*fbm(E,2.0,3,33))/sz)**2);pyl=np.maximum(pyl,np.clip((1-np.abs(fbm(E,9,5,26,.6))*4-.5)/.5,0,1)*g*.55);return g*ch*(.34+.95*j),np.clip(pyl*1.1,0,1),j,g
def tlo(D,G,P=None,moc=1.):     # G – kolory: [(wysokość sin 0–1, kolor)]
    z=np.clip(D[...,2],0,1);o=np.stack([np.interp(z,[a for a,_ in G],[H(c)[i] for _,c in G]) for i in range(3)],-1).astype(f32)
    if P is not None:
        m,py,j,g=pas(D,P);ga=np.clip(z/.16,0,1)**.7;kol=H('#86a2ff')*(1-j[...,None])+H('#ffdcc0')*j[...,None];pl=np.clip(fbm(D,7,5,60)*2.6-.55,0,1)*g;o=o+(m[...,None]*kol*(1-.82*py[...,None])+pl[...,None]*H('#e87aa8')*.30)*(.20*moc*ga)[...,None]
    return o
def gwiazdy(o,rzuc,gest,P,seed=4,jas=1.,s0=.62,prog=None):
    """rzuc(kierunki) → x,y,maska; gwiazdy rysowane jako miękkie punkty; zwraca listę najjaśniejszych (do migotania w grze)"""
    r=np.random.RandomState(seed);D=norm(r.normal(0,1,(gest,3)).astype(f32));u=r.uniform(0,1,gest)
    if P is not None:m,py,j,g=pas(D,P);k=u<(.20+1.1*np.clip(m*(1-.85*py),0,1.2));D=D[k]
    n=len(D);J=(.020*(r.uniform(0,1,n)+2e-5)**-.72).clip(0,7)*jas;T_=r.uniform(0,1,n);x,y,ok=rzuc(D);h,w=o.shape[:2];L=[]
    for i in np.nonzero(ok&(D[:,2]>.004))[0]:
        a=J[i]*min(1,(D[i,2]/.10)**.8);c=(H('#a9c4ff')*(1-T_[i])+H('#fff0da')*T_[i]) if T_[i]<.86 else H('#ffc890');s=s0*(1+.22*min(a,4));R=int(2.6*s+1);x0,y0=int(x[i]),int(y[i])
        if not(R<=x0<w-R and R<=y0<h-R):continue
        X=np.arange(x0-R,x0+R+1)-x[i]+.5;Y=np.arange(y0-R,y0+R+1)-y[i]+.5;o[y0-R:y0+R+1,x0-R:x0+R+1]+=(np.exp(-(X**2)[None]/(2*s*s)-(Y**2)[:,None]/(2*s*s))*a)[...,None]*c
        if a>1.1:L.append((float(x[i]),float(y[i]),float(a)))
    return L
def kadr(F,cx,ho,w=1600,h=900):Y,X=np.mgrid[0:h,0:w].astype(f32);return norm(np.stack([(X+.5-cx)/F,np.ones_like(X),(ho-Y-.5)/F],-1))
def obraz(F,cx,ho,G,P=None,moc=1.,gest=150000,jas=1.,seed=4,w=1600,h=900):
    k=w/1600;D=kadr(F*k,cx*k,ho*k,w,h);o=tlo(D,G,P,moc);rz=lambda D:(cx*k+F*k*D[:,0]/np.maximum(D[:,1],1e-3),ho*k-F*k*D[:,2]/np.maximum(D[:,1],1e-3),D[:,1]>.1);return o,gwiazdy(o,rz,gest,P,seed,jas)
def swiat(G,P=None,moc=1.,w=2048,jas=1.,gest=9000,seed=4):
    h=w//2;Y,X=np.mgrid[0:h,0:w].astype(f32);l=((X+.5)/w-.5)*2*np.pi;b=np.pi/2-(Y+.5)/h*np.pi;D=np.stack([-np.cos(l)*np.cos(b),np.sin(l)*np.cos(b),np.sin(b)],-1).astype(f32)
    o=tlo(D,G,P,moc);rz=lambda D:((np.arctan2(D[:,1],-D[:,0])/(2*np.pi)+.5)*w,(np.pi/2-np.arcsin(np.clip(D[:,2],-1,1)))/np.pi*h,np.ones(len(D),bool));gwiazdy(o,rz,gest,P,seed,jas*1.4,.7);return o
def biegun(a,b):   # pas przechodzi przez dwa kierunki (wektory)
    a,b=norm(np.array(a,f32)),norm(np.array(b,f32));return norm(np.cross(a,b))
