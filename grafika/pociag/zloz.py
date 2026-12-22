"""Składa motyw „Nocny pociąg”: python3 grafika/pociag/zloz.py <wagon> <las> <wynik>
Wynik: pociag.png (obraz nieruchomy), kraj-pociag.webp (arkusz pasów lasu do przewijania), okno-pociag.webp (RGB = odbicie wnętrza w szybie, A = kształt szyb), niebo w arkuszu, uklad.json (położenie pasów – wkleja się do zycie.js)."""
import sys,json,math,random,os
import numpy as np,cv2
from PIL import Image
WA,LA,OUT=sys.argv[1:4];os.makedirs(OUT,exist_ok=True);f32=np.float32
def c(h,k=1):h=h.lstrip('#');v=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);return (np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)*k).astype(f32)
AM=np.array([[0.842479062253094,0.0784335999999992,0.0792237451477643],[0.0423282422610123,0.878468636469772,0.0791661274605434],[0.0423756549057051,0.0784336,0.879142973793104]],f32);AI=np.array([[1.19687900512017,-0.0980208811401368,-0.0990297440797205],[-0.0528968517574562,1.15190312990417,-0.0989611768448433],[-0.0529716355144438,-0.0980434501171241,1.15107367264116]],f32)
def agx(x,con=1.04,sat=1.02):
    v=x@AM.T;v=np.clip((np.log2(np.maximum(v,1e-10))+12.47393)/(4.026069+12.47393),0,1);v2=v*v;v4=v2*v2;v=15.5*v4*v2-40.14*v4*v+31.96*v4-6.868*v2*v+.4298*v2+.1191*v-.00232;v=np.maximum(v,0)**(1.18*con);l=(v@np.array([.2126,.7152,.0722],f32))[...,None];v=l+(v-l)*1.22*sat;return np.clip(v@AI.T,0,1)
HG=440   # wysokość pasa okien
def wcz(n):a=np.load(f'{LA}/{n}.npz');return a['a'].astype(f32),a['z']
def pas(n,mgla,ile,dol,kont=1.,exp=0.,zk=None,tint=(1,1,1),poswiata=0):
    """mgła w warstwie: ile – stała część, dol – ile dochodzi przy ziemi; zk – im dalej w głąb warstwy, tym więcej"""
    a,z=wcz(n);al=np.clip(a[...,3:],0,1);rgb=a[...,:3]/np.maximum(al,1e-3)*2**exp*np.array(tint,f32);h=rgb.shape[0];y=np.linspace(0,1,h,dtype=f32)[:,None,None];f=ile+dol*y**1.6
    if zk:zz=np.clip((z-58)/zk,0,1)[...,None];f=f+(1-f)*zz*.55
    f=np.clip(f,0,.97);jas=np.clip(rgb.max(-1,keepdims=True)-1.2,0,6)*(rgb[...,:1]>rgb[...,2:]*1.6);rgb=rgb*(1-f*(jas<.05))+c(mgla)*f*(jas<.05)
    if poswiata:   # ciepła poświata wokół oświetlonych okien leśniczówki
        g=sum(cv2.GaussianBlur((rgb*jas/np.maximum(jas,1e-3)*(jas>.05)*al).astype(f32),(0,0),q)*w for q,w in((5,.5),(18,.8),(46,.9)));rgb=rgb+g*al
    return np.concatenate([agx(rgb*kont),al],-1)
P={}
P['grzbiet']=pas('grzbiet','#5f7ba6',.66,.30,exp=-.6,zk=20);P['las']=pas('las','#4d678f',.34,.56,exp=-.6,zk=12);P['polana']=pas('polana','#3a4f70',.06,.62,exp=-.75,zk=11,poswiata=1)
for i in range(8):P[f'drzewo{i}']=pas(f'drzewo{i}','#1a2942',.10,.10,exp=-1.1)
P['skarpa']=pas('skarpa','#141f33',.06,.0,exp=-1.0)
# ---- niebo: gradient, gwiazdy, księżyc z poświatą, cienkie chmury
def niebo(w=1600,h=HG):
    Y,X=np.mgrid[0:h,0:w].astype(f32);v=np.clip(Y/250,0,1)[...,None];im=c('#0e1a36')*(1-v)**1.2+c('#6a86b0')*v**1.9+c('#223a66')*(v*(1-v)*2.0);r=np.random.RandomState(4)
    for _ in range(420):
        x,y=r.uniform(0,w),r.uniform(0,190)**1.0;s=r.pareto(2.2)*.10+.05;s=min(s,1.6)*(1-y/260);xx,yy=int(x),int(y);im[yy:yy+(2 if s>.7 else 1),xx:xx+(2 if s>.7 else 1)]+=c('#e6eeff')*s*1.6
    mx,my=1238,60;d=np.hypot(X-mx,Y-my);im=im+c('#a8c0f0')*(np.exp(-(d/90)**1.1)*.34+np.exp(-(d/330)**1.2)*.16)[...,None]
    tar=np.clip((23-d)*1.2,0,1)[...,None];n=cv2.resize(np.random.RandomState(2).normal(0,1,(28,100)).astype(f32),(w,h),interpolation=cv2.INTER_CUBIC);im=im*(1-tar)+(c('#fff6e0')*(1.9+.35*n[...,None]))*tar
    q=np.zeros((h,w),f32)
    for o in range(5):q+=cv2.resize(np.random.RandomState(20+o).normal(0,1,(4*2**o,5*2**o)).astype(f32),(w,h),interpolation=cv2.INTER_CUBIC)*.55**o
    ch=np.clip((q-.55)*.55,0,1)*np.exp(-((Y-128)/62)**2);im=im*(1-.45*ch[...,None])+(c('#6f8cc4')*(.30+.95*np.exp(-(d/260)**2))[...,None])*ch[...,None]*.8
    return np.concatenate([agx(im),np.ones((h,w,1),f32)],-1)
P['niebo']=niebo()
# ---- arkusz
KOL=[('niebo',),('grzbiet',),('las',),('polana',),('skarpa',),tuple(f'drzewo{i}' for i in range(8))];SZ=3200;y=0;U={};ark=np.zeros((4000,SZ,4),f32)
for rz in KOL:
    x=0;hh=0
    for n in rz:h,w=P[n].shape[:2];ark[y:y+h,x:x+w]=P[n];U[n]=[x,y,w,h];x+=w;hh=max(hh,h)
    y+=hh+4
ark=ark[:y];b=(np.clip(ark,0,1)*255+.5).astype(np.uint8);b[b[...,3]==0]=0;Image.fromarray(b,'RGBA').save(OUT+'/kraj-pociag.webp','WEBP',quality=74,alpha_quality=80,method=6);json.dump(U,open(OUT+'/uklad.json','w'));print('arkusz',b.shape,os.path.getsize(OUT+'/kraj-pociag.webp')//1024,'kB',U)
# ---- krajobraz w jednej chwili (ta sama kolejność i wysokości co w AKTY.pociag)
UST=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'warstwy.json')))
def kraj(t=20.):
    o=P['niebo'][...,:3].copy();r=random.Random(3)
    def na(im,x,y):
        h,w=im.shape[:2];x0,x1=max(0,x),min(1600,x+w);y0,y1=max(0,y),min(HG,y+h)
        if x1<=x0 or y1<=y0:return
        q=im[y0-y:y1-y,x0-x:x1-x];o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-q[...,3:])+q[...,:3]*q[...,3:]
    Y=np.arange(HG,dtype=f32)[:,None,None]
    for n,v,yy,mg in UST['pasy']:
        w=P[n].shape[1];x=-int(v*t)%w-w
        while x<1600:na(P[n],x,yy);x+=w
        if mg:kol=np.array([int(mg[0][i:i+2],16)/255 for i in(1,3,5)],f32);f=mg[3]*np.exp(-((Y-mg[1])/mg[2])**2);o[:]=o*(1-f)+kol*f
    for k,x in enumerate((-120,470,1010,1330)):na(P[f'drzewo{[3,1,2,5][k]}'],x,UST['drzewa'][1])
    w=P['skarpa'].shape[1];na(P['skarpa'],-300,UST['skarpa'][1]);na(P['skarpa'],-300+w,UST['skarpa'][1]);return o
K=kraj(32.5);cv2.imwrite(OUT+'/kraj.png',(K[...,::-1]*255).astype(np.uint8))
if WA=='-':sys.exit()
# ---- wagon
W_=np.load(WA+'/wagon.npz')['a'].astype(f32);O_=np.load(WA+'/odbicie.npz')['a'].astype(f32);H,W=900,1600
if W_.shape[1]!=W:W_,O_=[cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC) for q in(W_,O_)]
Y,X=np.mgrid[0:H,0:W].astype(f32);EXP=.35
def koniec(a,vig=.30):
    a=a*2**EXP;b=np.minimum(np.maximum(a-1,0),12);s=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA);acc=0
    for r,q in((2,.5),(6,.3),(16,.2),(40,.10)):acc=acc+cv2.GaussianBlur(s,(0,0),r)*q
    return a+cv2.resize(acc,(W,H))*.10*4,1-vig*np.clip(np.hypot((X/1600-.5)*1.1,Y/900-.5)/.74,0,1)[...,None]**2.4
al=np.clip(W_[...,3:],0,1);wn,vg=koniec(W_[...,:3]);wnm=agx(wn*vg);od=np.clip(O_[...,:3],0,14)*(1-al);refl=agx(cv2.GaussianBlur(od,(0,0),1.1)*.085*2**EXP);refl=np.maximum(refl-agx(np.zeros((1,1,3),f32)),0)
bl=agx(cv2.GaussianBlur(np.maximum(wn-W_[...,:3]*2**EXP,0),(0,0),1.));bl=np.maximum(bl-agx(np.zeros((1,1,3),f32)),0)     # poświata lamp na szybie
okno=1-al[:HG];rr=np.clip(refl[:HG]+bl[:HG]*.8,0,1);A4=np.concatenate([rr,okno],-1);Image.fromarray((A4*255+.5).astype(np.uint8),'RGBA').save(OUT+'/okno-pociag.webp','WEBP',quality=70,alpha_quality=92,method=6);print('okno',os.path.getsize(OUT+'/okno-pociag.webp')//1024,'kB')
# wagon ma alfę przemnożoną: przy krawędzi szyby bierzemy kolor wagonu bez tła
wk=agx(np.where(al>.02,W_[...,:3]/np.maximum(al,.02),0)*2**EXP*vg+np.maximum(wn-W_[...,:3]*2**EXP,0)*vg);o=wk.copy();o[:HG]=wk[:HG]*al[:HG]+np.clip(K+rr,0,1)*okno
for x0 in(335,1070):   # klosze kinkietów: cieplejszy kolor (na górze ekranu gra przyciemnia tło i biel szarzeje)
    g=np.exp(-(((X-x0)/30)**2+((Y-78)/34)**2)**2)[...,None];o=o*(1-g)+np.clip(o*np.array([1.03,.86,.60],f32),0,1)*g
if os.path.exists(WA+'/zegarek.json'):   # wskazówki tylko na obrazie nieruchomym (w ruchu rysuje je gra)
    cx,cy,ux,uy,vx,vy=json.load(open(WA+'/zegarek.json'));o2=(np.clip(o,0,1)*255).astype(np.uint8).copy();cv2.imwrite(OUT+'/noc-pociag.png',np.clip(o[...,::-1]*255+.5,0,255).astype(np.uint8))
    for an,L,w in((math.tau*(10.15/12),.50,4),(math.tau*(9/60),.78,2)):p=(cx+(ux*math.sin(an)+vx*math.cos(an))*L,cy+(uy*math.sin(an)+vy*math.cos(an))*L);cv2.line(o2,(int(cx*16),int(cy*16)),(int(p[0]*16),int(p[1]*16)),(26,22,18),w,cv2.LINE_AA,4)
    o=o2.astype(f32)/255
cv2.imwrite(OUT+'/pociag.png',np.clip(o[...,::-1]*255+.5,0,255).astype(np.uint8));print('gotowe')
