"""Składa motywy z pustka/: python3 grafika/pustka/zloz.py wydmy|tundra <render> <tarcze> <wynik> [<arkusz>]
<klucz>.png (nieruchomy, z gwiazdami), noc-<klucz>.png (pod ruch), maska-<klucz>.webp (gdzie widać niebo), przod-<klucz>.webp (co zasłania karawanę), dla tundry także lod-<klucz>.webp (gdzie lód odbija niebo)."""
import sys,os,json,math;import numpy as np,cv2;from PIL import Image
H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,H_+'/../noc',H_+'/../pociag'];import niebo as N;from barwy import agx
K,WE,TA,OUT=sys.argv[1:5];ARK=sys.argv[5] if len(sys.argv)>5 else '';os.makedirs(OUT,exist_ok=True);f32=np.float32;W,Hh=1600,900;R=json.load(open(H_+'/uklad.json'))[K];RZ=json.load(open(WE+f'/rzut-{K}.json'));F,HO,OKO=R['f'],R['ho'],R['oko'];YH=R['yh']
d=np.load(WE+f'/{K}.npz');a=d['a'].astype(f32);z=d['z'].astype(f32)
if a.shape[1]!=W:a=cv2.resize(a,(W,Hh),interpolation=cv2.INTER_CUBIC);z=cv2.resize(z,(W,Hh),interpolation=cv2.INTER_LINEAR)
al=np.clip(a[...,3:],0,1);Y,X=np.mgrid[0:Hh,0:W].astype(f32);z=np.where(np.isfinite(z),np.maximum(z,.1),500);D=N.kadr(F,800,HO)
def szeroko(o,prog,r,lim):
    b=np.clip(o-prog,0,lim);s=cv2.resize(b,(W//4,Hh//4),interpolation=cv2.INTER_AREA);return cv2.resize(sum(cv2.GaussianBlur(s,(0,0),q)*k for q,k in r),(W,Hh),interpolation=cv2.INTER_LINEAR)*4
zap=lambda n,o:cv2.imwrite(f'{OUT}/{n}.png',(np.clip(o+np.random.RandomState(1).normal(0,.003,o.shape[:2])[...,None],0,1)[...,::-1]*255+.5).astype(np.uint8))
def maska(n,q,g=0):q=(np.clip(q,0,1)*255+.5).astype(np.uint8);Image.fromarray(np.dstack([np.zeros((*q.shape,3),np.uint8),q])).save(f'{OUT}/{n}.webp','WEBP',quality=20,method=6)
def swiatlo(s,h,x,y,rx,ry,k):d=np.hypot((X-x)/rx,(Y-y)/ry);return s+(np.clip(1-d,0,1)**1.8*k)[...,None]*np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],f32)
def koniec(o,exp,vig=.18,sat=1.04):r=np.hypot((X/W-.5)*1.1,Y/Hh-.5)/.74;o=o*2**exp*(1-vig*np.clip(r,0,1)[...,None]**2.4);o=agx(np.maximum(o,0));l=o.mean(-1,keepdims=True);return np.clip(l+(o-l)*sat,0,1)
def tarcza(h=YH):g=np.load(TA+f'/gwiazdy-{K}.npy').astype(f32);PR=R['promien'];return cv2.warpAffine(g,np.float32([[1,0,R['biegun'][0]-PR],[0,1,R['biegun'][1]-PR]]),(W,Hh))
ekran=lambda s,g:s+g*(1-s)
if K=='wydmy':
    G=[(0,'#8a7468'),(.03,'#5c5468'),(.10,'#2c3252'),(.25,'#141c38'),(.5,'#090f22'),(1,'#050914')];nb=N.tlo(D,G);nb=nb+(np.exp(-((X-1250)/360)**2)*np.exp(-np.maximum(HO-30-Y,0)/90)*.05)[...,None]*N.H('#ffa860')
    o=a[...,:3]/np.maximum(al,1e-3);km=N.H('#5e5c78')*.55;f=1-np.exp(-np.maximum(z-60,0)/230);o=o*(1-.72*f[...,None])+km*.72*f[...,None];o=o*al+nb*(1-al);o=o+szeroko(o,1.1,((1.5,.30),(5,.26),(15,.16),(44,.10)),9)*.14;o=koniec(o,.86);zap('noc-wydmy',o)
    m=np.clip(1-al[...,0],0,1)*np.clip((HO-8-Y)/130,0,1)**.7;maska('maska-wydmy',m[:YH]);s=ekran(o,tarcza()*m[...,None]);pr=np.clip((RZ['grzbiet']-7-z)/4,0,1)*al[...,0];y0=420;c=np.clip(o,0,1)
    Image.fromarray(np.dstack([(c[y0:640]*255+.5).astype(np.uint8),(pr[y0:640]*255+.5).astype(np.uint8)])).save(OUT+'/przod-wydmy.webp','WEBP',quality=84,method=6);np.save(OUT+'/przod.npy',pr.astype(np.float16))
    if ARK:
        A=json.load(open(ARK+'/uklad.json'));I=cv2.imread(ARK+'/kraj-wydmy.webp',-1).astype(f32)/255;I[...,:3]*=I[...,3:];dr=np.array(RZ['droga'])
        for i,(n,kl) in enumerate(A['sklad']):
            x=430-i*A['odstep'];y=np.interp(x,dr[:,0],dr[:,1]);k=np.interp(x,dr[:,0],dr[:,2])/A['ppm'];x0,y0_,w,h=A['p'][n][(i*3+1)%len(A['p'][n])];q=cv2.warpAffine(I[y0_:y0_+h,x0:x0+w],np.float32([[k,0,x-w/2*k],[0,k,y+1.5-h*k]]),(W,Hh),flags=cv2.INTER_AREA);q=q*(1-pr[...,None]);s=s*(1-q[...,3:])+q[...,2::-1]
            if i==0:s=swiatlo(s,'#ffb45a',x+1.0*k*A['ppm'],y-1.4*k*A['ppm'],26,22,.55)
    zap('wydmy',s)
if K=='tundra':
    G=[(0,'#3f8890'),(.04,'#2a6680'),(.13,'#16405e'),(.32,'#0b2440'),(.6,'#06142a'),(1,'#040c1a')];nb=N.tlo(D,G)
    o=a[...,:3]/np.maximum(al,1e-3);km=N.H('#4a8498')*.62;hh=OKO-(Y-HO)/F*z;f=(1-np.exp(-np.maximum(z-60,0)/150))*np.exp(-np.maximum(hh-4,0)/26);o=o*(1-.74*f[...,None])+km*.74*f[...,None];o=o*al+nb*(1-al)
    n=.5+.9*N.fbm(np.stack([X/270,(Y-HO)/20,0*X+.4],-1).astype(f32),1.,5,31);p=np.clip((np.exp(-((Y-(HO+16))/12)**2)*.7+np.exp(-((Y-(HO-6))/16)**2)*.45)*n,0,1)*np.clip((z-40)/40,0,1);o=o*(1-.55*p[...,None])+N.H('#8cc4cc')*.55*p[...,None]*.55
    o=o+szeroko(o,1.1,((1.5,.30),(5,.26),(15,.16),(44,.10)),9)*.13;o=koniec(o,.92);zap('noc-tundra',o)
    m=np.clip(1-al[...,0],0,1)*np.clip((HO-6-Y)/110,0,1)**.7;maska('maska-tundra',m[:YH]);l_=np.load(WE+'/lod.npz')['a'].astype(f32)[...,0]
    if l_.shape[1]!=W:l_=cv2.resize(l_,(W,Hh),interpolation=cv2.INTER_LINEAR)
    # odbicie: przy kamerze bez pochylenia punkt nieba y widać w lodzie dokładnie w 2*horyzont-y; gwiazd nie ma tam, gdzie odbijają się drzewa i brzeg
    lu=np.clip((2*HO-Y).astype(int),0,Hh-1);mo=np.where(Y>HO,m[lu,X.astype(int)],0);y0,h=HO,300;l_=np.clip(l_,0,1)*mo;maska('lod-tundra',l_[y0:y0+h]);json.dump(dict(y0=y0,h=h),open(OUT+'/lod.json','w'))
    def zorza(t=11.):      # te same wzory co AKTY.zorza w zycie.js
        s=np.zeros((Hh,W,3),f32)
        for (yb,am,wy,x0,x1,mo_,fa) in R['zorza']:
            xs=np.arange(x0,x1,1.);u=(xs-x0)/(x1-x0);y=yb+am*np.sin(xs*.0047+t*.05+fa)+am*.45*np.sin(xs*.0121-t*.07+fa*2);I=np.sin(np.pi*u)**1.2*(.50+.30*np.sin(xs*.011+t*.11+fa)+.20*np.sin(xs*.031-t*.16+fa*3))*mo_;hh_=wy*(.75+.35*np.sin(xs*.017-t*.09+fa))
            for i,x in enumerate(xs.astype(int)):
                if not 0<=x<W or I[i]<=0:continue
                v=(y[i]-Y[:,x])/hh_[i];g=np.where(v<0,np.exp(-(v/.055)**2),np.exp(-v*2.6)*np.clip(1-v,0,1));c=np.array([.30,1.,.62])*(1-np.clip(v*1.6,0,1))[:,None]+np.array([.45,.38,1.])*np.clip(v*1.6,0,1)[:,None];s[:,x]+=(g*I[i])[:,None]*c
        return cv2.GaussianBlur(s,(0,0),4)
    g=np.clip(tarcza()+zorza(),0,1);s=ekran(o,g*m[...,None]);gl=cv2.GaussianBlur(g[lu,X.astype(int)],(1,5),0);s=ekran(s,gl*l_[...,None]*.72);zap('tundra',s)
