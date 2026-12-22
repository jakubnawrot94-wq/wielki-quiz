"""Składa motyw „Korytarz w pociągu”: python3 grafika/pociag/zloz_korytarz.py <wagon (korytarz.py)> <drzewa (las.py cale podszyt)> <wynik>
Wynik: korytarz.png (obraz nieruchomy), kraj-korytarz.webp (arkusz całych drzew i podszytu), okno-korytarz.webp (RGB = odbicie w szybach, A = kształt szyb), uklad.json (→ wbudowane/kraj-korytarz.json).
Dalekie pasy lasu i niebo bierze z arkusza „Nocnego pociągu” (game/plansze/kraj-pociag.*). Rzut i rozstaw drzew: korytarz.json – te same liczby ma AKTY.korytarz w zycie.js."""
import sys,json,math,random,os,glob
import numpy as np,cv2
from PIL import Image
H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H_);from barwy import c,agx
WA,LA,OUT=sys.argv[1:4];os.makedirs(OUT,exist_ok=True);f32=np.float32;R=json.load(open(H_+'/korytarz.json'));F,VX,VY=R['f'],R['vx'],R['vy'];SW,SH=R['plotno'];OG=R['oko']   # OG – oko nad ziemią
def wcz(n):return np.load(f'{LA}/{n}.npz')['a'].astype(f32)
def krzew(n,mgla,ile,dol,exp,tint=(1,1,1),cie=0):
    a=wcz(n);al=np.clip(a[...,3:],0,1);h=a.shape[0];y=np.linspace(0,1,h,dtype=f32)[:,None,None];rgb=a[...,:3]/np.maximum(al,1e-3)*2**exp*np.array(tint,f32)
    if cie:rgb=rgb*(1+y**2*np.array([1.6,.75,.1],f32)*cie)      # ciepłe światło z okien pociągu na dole
    r=np.random.RandomState(len(n)+h+a.shape[1]);k=.10 if h<300 else .035;br=cv2.resize(r.uniform(0,1,(1,a.shape[1]//10)).astype(f32),(a.shape[1],1),interpolation=cv2.INTER_CUBIC)[...,None];al=al*np.clip((1-y-k*.25*br)/(k*(.4+.8*br)),0,1)      # nierówny, miękki dół zamiast ostrego cięcia
    f=np.clip(ile+dol*y**1.6,0,.97);return np.concatenate([agx(rgb*(1-f)+c(mgla)*f),al],-1)
P={}
for i in range(10):P[f'c{i}']=krzew(f'cale{i}','#22344f',.10,.10,-.95+(i in(5,6))*-.35,cie=.25)
for i in range(8):P[f'p{i}']=krzew(f'podszyt{i}','#1c2a40',.05,0,-.95,(1.1,1.,.85),.5)
U={};x=0;ark=np.zeros((1316,3200,4),f32);X=0
for i in range(8):h,w=P[f'c{i}'].shape[:2];ark[:h,X:X+w]=P[f'c{i}'];U[f'c{i}']=[X,0,w,h];X+=w
X=0;yy=804
for i in range(8):h,w=P[f'p{i}'].shape[:2];ark[yy:yy+h,X:X+w]=P[f'p{i}'];U[f'p{i}']=[X,yy,w,h];X+=w
# 8 i 9 w osobnym rzędzie dawałyby dużo pustego miejsca: zastępują najmniej potrzebne (sosna z małym świerkiem, trzy małe świerki)
for a,b in((4,8),(1,9)):h,w=P[f'c{b}'].shape[:2];ark[:h,U[f'c{a}'][0]:U[f'c{a}'][0]+w]=P[f'c{b}'];P[f'c{a}']=P[f'c{b}']
def ziemia(w=800,h=512):     # mech, igliwie i trawa z góry; kolumny = w bok od toru (30 px na metr), wiersze = wzdłuż toru (zawija się)
    r=np.random.RandomState(9);v=np.zeros((h,w),f32);u=np.zeros((h,w),f32)
    def pn(n,m,q=r):a=q.normal(0,1,(n,m)).astype(f32);a=np.concatenate([a[-3:],a,a[:3]],0);g=cv2.resize(a,(w,round(h*(n+6)/n)),interpolation=cv2.INTER_CUBIC);k=round(h*3/n);return g[k:k+h]
    for o in range(6):v+=pn(4*2**o,6*2**o)*.62**o;u+=pn(3*2**o,5*2**o)*.6**o
    v=(v-v.mean())/v.std();u=(u-u.mean())/u.std();a=np.clip(.5+.32*v,0,1)[...,None];m=np.clip(u*.6-.1,0,1)[...,None];k=c('#1a2a1c')*(1-a)+c('#4e6238')*a;k=k*(1-m)+c('#57503a')*(.35+.8*a)*m;k=k*(1+.35*cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(f32),(0,0),.9)*3)[...,None].clip(.3,2.4)
    return np.concatenate([agx(k*np.array([.42,.52,.46],f32)),np.ones((h,w,1),f32)],-1)
P['ziemia']=ziemia();ark[804:1316,2400:3200]=P['ziemia'];U['ziemia']=[2400,804,800,512]
b=(np.clip(ark,0,1)*255+.5).astype(np.uint8);b[b[...,3]==0]=0;Image.fromarray(b,'RGBA').save(OUT+'/kraj-korytarz.webp','WEBP',quality=76,alpha_quality=82,method=6);json.dump(U,open(OUT+'/uklad.json','w'));print('arkusz',b.shape,os.path.getsize(OUT+'/kraj-korytarz.webp')//1024,'kB')
A0=np.asarray(Image.open(glob.glob(H_+'/../../game/plansze/kraj-pociag.*.webp')[0]).convert('RGBA')).astype(f32)/255;UP=json.load(open(H_+'/../wbudowane/kraj-pociag.json'))
def hx(s):return np.array([int(s[i:i+2],16)/255 for i in(1,3,5)],f32)
Y,X=np.mgrid[0:SH,0:SW].astype(f32)
def kraj(t):
    x0,y0,w,h=UP['niebo'];dx,dy,sk=R['niebo'];n=A0[y0:y0+h,x0:x0+w,:3];i=(X-dx)/sk;i=np.where(i>w-4,2*(w-4)-i,i);o=cv2.remap(n,i.astype(f32),((Y-dy)/sk).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    for L,n,ppm,wys,kol,D,Hm,mx in R['plany']:
        x0,y0,w,h=UP[n];a=A0[y0:y0+h,x0:x0+w];Z=F*L/(VX-X);hh=OG+(VY-Y)*Z/F-wys;sx=((Z+R['v']*t)*ppm)%(w-1);sy=h-1-hh*ppm;al=cv2.remap(a,sx.astype(f32),sy.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
        o=o*(1-al[...,3:])+al[...,:3]*al[...,3:]
        f=(mx*(1-np.exp(-Z/D))*np.exp(-np.maximum(hh+wys,0)/Hm))[...,None];o=o*(1-f)+hx(kol)*f
    # ziemia: poziome paski (w grze tak samo), im dalej, tym więcej mgły
    zg=F*OG/np.maximum(Y-VY,.5);la=(VX-X)*zg/F;m=(Y>VY+R['ziemia'][0])[...,None];e=cv2.remap(np.concatenate([P['ziemia'][...,:3]]*2,0),((la-R['ziemia'][1])*30).clip(0,798).astype(f32),(511-((zg+R['v']*t)*30)%512).astype(f32),cv2.INTER_LINEAR);f=(1-np.exp(-(zg/R['ziemia'][2])**1.2))[...,None];o=np.where(m,e*(1-f)+hx(R['mgkol'])*f,o)
    r=random.Random(5);L_=[]
    for ro in R['rzedy']:
        z=ro['L']*F/VX*.75-r.uniform(0,ro['co'][0])
        while z<ro['do']:L_.append((z,ro['L']+r.uniform(-.5,.5)*ro['roz'],r.choice(ro['k']),r.uniform(*ro['s']),ro['ppm']));z+=r.uniform(*ro['co'])
    L_.sort(reverse=True);bi=sorted(R['mgly'],reverse=True);bi.append([-1,0])
    for z,L,k,s,ppm in L_:
        while z<bi[0][0]:
            yg=VY+F*OG/max(bi[0][0],1);f=bi[0][1]*(np.exp(-np.maximum(yg-Y,0)/190)*np.clip(1-(Y-yg)/60,0,1))[...,None];o=o*(1-f)+hx(R['mgkol'])*f;bi.pop(0)
        if z<1:continue
        a=P[k];q=F/z/ppm*s;w,h=a.shape[1]*q,a.shape[0]*q;x=VX-F*L/z-w/2;y=VY+F*(OG+.04)/z-h;x1,y1=max(0,int(x)),max(0,int(y));x2,y2=min(SW,int(x+w)+1),min(SH,int(y+h)+1)
        if x2<=x1 or y2<=y1:continue
        gx,gy=np.meshgrid((np.arange(x1,x2)+.5-x)/q-.5,(np.arange(y1,y2)+.5-y)/q-.5);src=a if q>.6 else cv2.GaussianBlur(a,(0,0),.42/q);pm=np.concatenate([src[...,:3]*src[...,3:],src[...,3:]],-1);e=cv2.remap(pm,gx.astype(f32),gy.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0);o[y1:y2,x1:x2]=o[y1:y2,x1:x2]*(1-e[...,3:])+e[...,:3]
    return np.clip(o,0,1)
K=kraj(R.get('chwila',3.));cv2.imwrite(OUT+'/kraj.png',(K[...,::-1]*255).astype(np.uint8))
if WA=='-':sys.exit()
W_=np.load(WA+'/wagon.npz')['a'].astype(f32);O_=np.load(WA+'/odbicie.npz')['a'].astype(f32);H,W=900,1600
if W_.shape[1]!=W:W_,O_=[cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC) for q in(W_,O_)]
Y,X=np.mgrid[0:H,0:W].astype(f32);EXP=.52
a=W_[...,:3]*2**EXP;b=np.minimum(np.maximum(a-1,0),12);s=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA);acc=0
for r,q in((2,.5),(6,.3),(16,.2),(40,.10)):acc=acc+cv2.GaussianBlur(s,(0,0),r)*q
po=cv2.resize(acc,(W,H))*.10*4;vg=1-.26*np.clip(np.hypot((X/1600-.5)*1.1,Y/900-.5)/.74,0,1)[...,None]**2.4;al=np.clip(W_[...,3:],0,1);zero=agx(np.zeros((1,1,3),f32))
od=np.clip(O_[...,:3],0,14)*(1-al);tlo=cv2.erode(cv2.GaussianBlur(od,(0,0),2),np.ones((47,47),np.uint8));tlo=np.minimum(cv2.GaussianBlur(cv2.dilate(tlo,np.ones((47,47),np.uint8)),(0,0),9),od);O_[...,:3]=od-.86*tlo      # bez szerokiej, płaskiej łuny (sufit, ściana): zostają lampy, klamki, krawędzie
refl=np.maximum(agx(cv2.GaussianBlur(np.clip(O_[...,:3],0,14)*(1-al),(0,0),1.0)*.058*2**EXP)-zero,0)+.8*np.maximum(agx(cv2.GaussianBlur(po,(0,0),1.))-zero,0)
okno=1-al[:SH,:SW];rr=np.clip(refl[:SH,:SW],0,1)*(okno>0);A4=np.concatenate([rr,okno],-1);Image.fromarray((A4*255+.5).astype(np.uint8),'RGBA').save(OUT+'/okno-korytarz.webp','WEBP',quality=72,alpha_quality=92,method=6);print('okno',os.path.getsize(OUT+'/okno-korytarz.webp')//1024,'kB')
wk=agx(np.where(al>.02,W_[...,:3]/np.maximum(al,.02),0)*2**EXP*vg+po*vg);o=wk.copy();o[:SH,:SW]=wk[:SH,:SW]*al[:SH,:SW]+np.clip(K+rr,0,1)*okno;cv2.imwrite(OUT+'/korytarz.png',np.clip(o[...,::-1]*255+.5,0,255).astype(np.uint8));print('gotowe')
