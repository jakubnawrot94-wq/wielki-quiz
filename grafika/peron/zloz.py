"""Składa motyw „Stacyjka w lesie”: python3 grafika/peron/zloz.py <render> <tarcza> <wynik> [<pociag>]
noc-peron.png (bez gwiazd i pociągu – pod ruch), peron.png (nieruchomy: z gwiazdami i stojącym pociągiem), maska.npy (gdzie widać niebo), przod.npy (co stoi przed torem)."""
import sys,os,json,math;import numpy as np,cv2
H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,H_+'/../noc',H_+'/../pociag'];import niebo as N;from barwy import agx
WE,TA,OUT=sys.argv[1:4];POC=sys.argv[4] if len(sys.argv)>4 else '';os.makedirs(OUT,exist_ok=True);f32=np.float32;W,Hh=1600,900;R=json.load(open(H_+'/uklad.json'));RZ=json.load(open(WE+'/rzut.json'));F,HO,OKO=R['f'],R['ho'],R['oko']
d=np.load(WE+'/peron.npz');a=d['a'].astype(f32);z=d['z'].astype(f32)
if a.shape[1]!=W:a=cv2.resize(a,(W,Hh),interpolation=cv2.INTER_CUBIC);z=cv2.resize(z,(W,Hh),interpolation=cv2.INTER_LINEAR)
al=np.clip(a[...,3:],0,1);Y,X=np.mgrid[0:Hh,0:W].astype(f32);z=np.where(np.isfinite(z),np.maximum(z,.1),500)
def szeroko(o,prog,r,lim):
    b=np.clip(o-prog,0,lim);s=cv2.resize(b,(W//4,Hh//4),interpolation=cv2.INTER_AREA);return cv2.resize(sum(cv2.GaussianBlur(s,(0,0),q)*k for q,k in r),(W,Hh),interpolation=cv2.INTER_LINEAR)*4
G=[(0,'#4c7e90'),(.045,'#2f5e80'),(.14,'#193a62'),(.34,'#0e2140'),(.6,'#081429'),(1,'#050c1c')];D=N.kadr(F,800,HO);nb=N.tlo(D,G)
nb=nb+(np.exp(-((X-1240)/420)**2)*np.exp(-np.maximum(HO-Y,0)/120)*.10)[...,None]*N.H('#ffb070')      # łuna świateł stacji
o=a[...,:3]/np.maximum(al,1e-3);km=N.H('#4f7fa6')*.80;hh=OKO-(Y-HO)/F*z
f=(1-np.exp(-np.maximum(z-44,0)/120))*np.exp(-np.maximum(hh-2,0)/30);o=o*(1-.80*f[...,None])+km*.80*f[...,None];o=o*al+nb*(1-al)
n=.5+.9*N.fbm(np.stack([X/250,(Y-HO)/24,0*X+.4],-1).astype(f32),1.,5,31);p=np.clip((np.exp(-((Y-470)/26)**2)*.55+np.exp(-((Y-540)/22)**2)*.45)*n,0,1)*np.clip((z-44)/30,0,1);o=o*(1-.55*p[...,None])+N.H('#8fb6d4')*.62*p[...,None]*.55
o=o+szeroko(o,1.1,((1.5,.30),(5,.26),(15,.16),(44,.10)),9)*.13
exp=.85;r=np.hypot((X/W-.5)*1.1,Y/Hh-.5)/.74;o=o*2**exp*(1-.20*np.clip(r,0,1)[...,None]**2.4);o=agx(np.maximum(o,0));l=o.mean(-1,keepdims=True);o=np.clip(l+(o-l)*1.04,0,1)
zap=lambda n,o:cv2.imwrite(f'{OUT}/{n}.png',(np.clip(o+np.random.RandomState(1).normal(0,.003,o.shape[:2])[...,None],0,1)[...,::-1]*255+.5).astype(np.uint8))
zap('noc-peron',o)
m=np.clip(1-al[...,0],0,1)*np.clip((HO-20-Y)/150,0,1)**.8;np.save(OUT+'/maska.npy',m.astype(np.float16));pr=np.clip((25.3-z)/.9,0,1)*al[...,0];np.save(OUT+'/przod.npy',pr.astype(np.float16))
g=np.load(TA+'/gwiazdy.npy').astype(f32);PR=R['promien'];g=cv2.warpAffine(g,np.float32([[1,0,R['biegun'][0]-PR],[0,1,R['biegun'][1]-PR]]),(W,Hh))*m[...,None];s=g+o*(1-g.max(-1,keepdims=True))
if POC:
    t=cv2.imread(POC,-1).astype(f32)/255;ta=t[...,3:]*(1-pr[...,None]);s=s*(1-ta)+t[...,2::-1]*ta;q=json.load(open(os.path.dirname(POC)+'/uklad.json'));K=R['tor']['skala'];YT=R['tor']['y'];S=q['s'];x0=R['stoi']-S['parowoz']['przod']*K
    def sw(s,h,x,y,rx,ry,a,maska=1):d=np.hypot((X-x)/rx,(Y-y)/ry);return s+(np.clip(1-d,0,1)**1.8*a*maska)[...,None]*np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],f32)
    for a_,b_ in S['parowoz']['lampy']:s=sw(sw(s,'#ffe2a0',x0+a_*K+3,YT-b_*K,34,30,.6),'#fff6dc',x0+a_*K+1,YT-b_*K,9,9,.95)
    s=sw(sw(s,'#ffdf9c',x0+(5.3+2.6)*K,YT-14,130,50,.22),'#ffdf9c',x0+(5.3+3.2)*K,YT+16,160,28,.28);xw=x0+(S['parowoz']['tyl']-S['wagon']['pol'])*K
    for i in range(3):
        for u in list(np.linspace(-4.35,4.35,8))+[-5.55,5.55]:s=sw(sw(s,'#ff9a48',xw+u*K,YT+30,40,18,.20),'#ff9440',xw+u*K,YT+52,58,46,.13)
        xw-=2*S['wagon']['pol']*K
    s=sw(sw(s,'#4affa0',*q['rz']['swiatlo'],19,19,.6),'#ffffff',*q['rz']['swiatlo'],5,5,.9)
    x,y=q['rz']['zegar'];k_=16      # wskazówki zegara (w grze pokazuje prawdziwą godzinę)
    u=(np.clip(s,0,1)*255).astype(np.uint8).copy();[cv2.line(u,(round(x*k_),round(y*k_)),(round((x+L*math.sin(w))*k_),round((y-L*math.cos(w))*k_)),(26,22,18),g,cv2.LINE_AA,4) for w,L,g in((2*math.pi*(11.8/12),8,2),(2*math.pi*(48/60),12,1))];d_=np.abs(u.astype(f32)-np.clip(s,0,1)*255).max(-1,keepdims=True)>1.5;s=np.where(d_,u/255.,s)
    # para nad kominem
    A=cv2.imread(os.path.dirname(POC)+'/kraj-peron.webp',-1).astype(f32)/255;r_=np.random.RandomState(4);kx,ky=x0+S['parowoz']['komin'][0]*K,YT-S['parowoz']['komin'][1]*K
    for i in range(15):
        u=i/15;e=q['p'][f'para{i%3}'];p=A[e[1]:e[1]+e[3],e[0]:e[0]+e[2]];rr=9+58*u**.6;k_=2*rr/e[2];th=r_.uniform(0,6.28);cx,cy=kx-150*u**1.35+r_.uniform(-6,6)*u,ky-6-128*u**.8+r_.uniform(-6,6)*u;c_,s_=math.cos(th)*k_,math.sin(th)*k_;h=e[2]/2;M=np.float32([[c_,-s_,cx-c_*h+s_*h],[s_,c_,cy-s_*h-c_*h]]);w=cv2.warpAffine(np.concatenate([p[...,:3]*p[...,3:],p[...,3:]],-1),M,(W,Hh));a_=.72*(1-u)**1.3*min(1,u*6+.4);s=s*(1-w[...,3:]*a_)+w[...,2::-1]*a_
zap('peron',s)
# pliki pod ruch: maska nieba (w przezroczystości) i to, co stoi przed torem
from PIL import Image
q=(m[:500]*255+.5).astype(np.uint8);Image.fromarray(np.dstack([np.zeros((500,W,3),np.uint8),q])).save(OUT+'/maska-peron.webp','WEBP',quality=20,method=6)
Image.fromarray(np.dstack([(np.clip(o[430:640],0,1)*255+.5).astype(np.uint8),(pr[430:640]*np.clip((640-Y[430:640])/14,0,1)*255+.5).astype(np.uint8)])).save(OUT+'/przod-peron.webp','WEBP',quality=84,method=6);print([(n,os.path.getsize(OUT+f'/{n}-peron.webp')//1024) for n in('maska','przod')],'kB')
