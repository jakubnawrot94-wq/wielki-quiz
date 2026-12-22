"""Arkusz pociągu i pary: python3 grafika/peron/arkusz.py <elementy z sklad.py> <render sceny> <tarcza> <wynik>
kraj-peron.webp (arkusz), uklad.json (położenia na arkuszu + wymiary; do wbudowane/kraj-peron.json), pociag.png (stojący skład, 1600×900, do nieruchomego obrazu – ta sama geometria co AKTY.peron)."""
import sys,os,json,math;import numpy as np,cv2;from PIL import Image
H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_+'/../noc',H_+'/../pociag'];from barwy import agx
WE,RE,TA,OUT=sys.argv[1:5];os.makedirs(OUT,exist_ok=True);U=json.load(open(H_+'/uklad.json'));S=json.load(open(WE+'/sklad.json'));f32=np.float32
def el(n):
    a=np.load(f'{WE}/{n}.npy').astype(f32);al=np.clip(a[...,3:],0,1);c=np.maximum(a[...,:3]/np.maximum(al,1e-3),0);b=np.minimum(np.maximum(c*al-1.2,0),6);gl=sum(cv2.GaussianBlur(np.pad(b,((0,0),(0,0),(0,0))),(0,0),q)*k for q,k in((2,.10),(7,.06)));o=agx((c+gl)*2**.80);l=o.mean(-1,keepdims=True);return np.concatenate([np.clip(l+(o-l)*1.04,0,1),al],-1)
E={n:el(n) for n in('parowoz','wagon','wagon2','bagazowy','kolod','kolom','kolot','wiazar','korbowod','krzyzulec','ramie','mini0','mini1','mini2')}
import niebo as N
for n in('mini0','mini1','mini2'):E[n][...,:3]=np.clip(E[n][...,:3]*(1.45 if n=='mini0' else 1.12),0,1)      # kolejka na jasnym, ośnieżonym torze
def para(seed,n=192):      # kłąb pary: chmurka z szumu przestrzennego, z góry jaśniejsza
    Y,X=np.mgrid[0:n,0:n].astype(f32);x=(X-n/2+.5)/(n/2);y=(Y-n/2+.5)/(n/2);q=np.hypot(x,y);ge=0;li=0;zs=np.linspace(-.8,.8,18)
    def d(x,y,z):P=np.stack([x*1.0+seed*3.1,y*1.0,z+0*x],-1).astype(f32);P=P+.35*np.stack([N.fbm(P,1.3,2,5),N.fbm(P,1.3,2,6),0*x],-1);return np.clip((1-np.sqrt(x*x+y*y+z*z)*1.12)*1.5+N.fbm(P,2.1,5,seed,.55)*1.9-.36,0,1)
    T=np.ones((n,n),f32)
    for z in zs:a=d(x,y,z);c=d(x-.10,y-.22,z+.10);k=1-np.exp(-a*.62);w=T*k;li=li+w*(.52+.55*np.exp(-c*2.4));ge=ge+w;T=T*(1-k)
    al=np.clip(ge,0,1)*np.clip((1-q)*3.5,0,1);li=np.where(ge>1e-3,li/np.maximum(ge,1e-3),.8);return np.concatenate([np.clip(cv2.GaussianBlur(li,(0,0),1.2)[...,None]*np.array([.86,.92,1.0]),0,1),(al**1.1)[...,None]],-1)
for i in range(3):E[f'para{i}']=para(20+i)
W=1024;x=y=2;hr=0;P={};L=[]
for n in sorted(E,key=lambda n:-E[n].shape[0]):
    h,w=E[n].shape[:2]
    if x+w+2>W:x=2;y+=hr+3;hr=0
    P[n]=[x,y,w,h];L.append((n,x,y));x+=w+3;hr=max(hr,h)
A=np.zeros((y+hr+2,W,4),f32)
for n,x,y in L:h,w=E[n].shape[:2];A[y:y+h,x:x+w]=E[n]
# kolor pod przezroczystością: rozlany z krawędzi, żeby nie było ciemnych obwódek
c=A[...,:3]*A[...,3:];k=A[...,3:].copy()
for q in(1.5,4):b=cv2.GaussianBlur(c,(0,0),q);w=cv2.GaussianBlur(k,(0,0),q)[...,None] if k.ndim==2 else cv2.GaussianBlur(k,(0,0),q).reshape(k.shape[0],k.shape[1],1);f=np.where(w>1e-4,b/np.maximum(w,1e-4),0);A[...,:3]=np.where(A[...,3:]>.02,A[...,:3],f)
im=(np.clip(A,0,1)*255+.5).astype(np.uint8);Image.fromarray(im).save(OUT+'/kraj-peron.webp','WEBP',quality=84,method=6,exact=True);print(im.shape,os.path.getsize(OUT+'/kraj-peron.webp')//1024,'kB')
RZ=json.load(open(RE+'/rzut.json'));json.dump(dict(p=P,s=S,rz=dict(semafor=RZ['semafor'],swiatlo=RZ['swiatlo'],kominy=RZ['kominy'],zegar=RZ['zegar'],latarnie=RZ['latarnie']),u={k:U[k] for k in('tor','stoi','sklad','ruch','biegun','promien','obrot')},j=json.load(open(TA+'/gwiazdy.json'))[:64]),open(OUT+'/uklad.json','w'),separators=(',',':'))
# stojący skład
K=U['tor']['skala'];k=K/S['ppm'];T=np.zeros((900,1600,4),f32)
def poloz(n,px,py,rot=0,ax=None,ay=None,k=k,lu=1):      # punkt (ax,ay) elementu trafia w (px,py)
    e=E[n];h,w=e.shape[:2];ax=w/2 if ax is None else ax;ay=h/2 if ay is None else ay;c,s=math.cos(rot)*k,math.sin(rot)*k;M=np.float32([[lu*c,-lu*s,px-lu*(c*ax-s*ay)],[s,c,py-s*ax-c*ay]]);p=np.concatenate([e[...,:3]*e[...,3:],e[...,3:]],-1);q=cv2.warpAffine(p,M,(1600,900),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR);T[:]=q+T*(1-q[...,3:])
YT=U['tor']['y'];X0=U['stoi']-S['parowoz']['przod']*K;f=.6
def kola(xs,n,r,x0):[poloz(n,x0+x*K,YT-r*K,f*S['r']['kolod']/r if n!='kolod' else f) for x in xs]
def lok(x0):
    q=S['parowoz'];poloz('parowoz',x0,YT,0,-q['x0']*S['ppm'],q['z1']*S['ppm']);kola(q['osT'],'kolot',S['r']['kolot'],x0);kola(q['osM'],'kolom',S['r']['kolom'],x0);kola(q['osD'],'kolod',S['r']['kolod'],x0);c,s=S['korba']*math.cos(f),S['korba']*math.sin(f);r=S['r']['kolod'];pk=(q['osD'][1]+c,r-s);z=S['krz'];xk=pk[0]+math.sqrt(S['korbowod']**2-(z-pk[1])**2);poloz('krzyzulec',x0+xk*K,YT-z*K,0,.3*S['ppm'],.2*S['ppm']);poloz('wiazar',x0+(q['osD'][0]+c)*K,YT-(r-s)*K,0,.2*S['ppm'],.2*S['ppm']);poloz('korbowod',x0+pk[0]*K,YT-pk[1]*K,-math.atan2(z-pk[1],xk-pk[0]),.2*S['ppm'],.2*S['ppm'])
poloz('ramie',*RZ['semafor'],-.80,.2*S['ppm'],None,.61,-1);xw=X0+(S['parowoz']['tyl']-S['wagon']['pol'])*K
for n in U['sklad']:
    q=S['wagon'];poloz(n,xw,YT,0,-q['x0']*S['ppm'],q['z1']*S['ppm']);kola(q['osie'],'kolot',S['r']['kolot'],xw);xw-=2*q['pol']*K
lok(X0);o=T.copy();o[...,:3]=np.where(T[...,3:]>1e-3,T[...,:3]/np.maximum(T[...,3:],1e-3),0);cv2.imwrite(OUT+'/pociag.png',(np.clip(o[...,[2,1,0,3]],0,1)*255+.5).astype(np.uint8))
