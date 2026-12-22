"""Własne pejzaże do gry: skały o zmierzchu (emynmuil) i nocne mokradła (bagna). Użycie: python3 wyprawa/malarz/pejzaz.py [skala] [emynmuil|bagna] → wyprawa/obrazy/tlo-*.webp i ruch-*.webp"""
import json,ctypes as C,numpy as np,cv2,sys,pathlib,subprocess
T=pathlib.Path(__file__).resolve().parent;O=T.parent/"obrazy";O.mkdir(exist_ok=True);subprocess.check_call(f"gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC {T}/pejzaz.c -o /tmp/pejzaz.so -lm",shell=True);L=C.CDLL("/tmp/pejzaz.so")
sys.path.insert(0,str(T.parent.parent/"grafika/shire"));from maluj import kuwahara
S=float(sys.argv[1]) if len(sys.argv)>1 else 1.;KT=sys.argv[2:] or ["emynmuil","bagna"];w,h=int(2048*S),int(1152*S);F=C.c_float;P=C.POINTER(F)
SC=dict(emynmuil=(0,21.3,.15,.62,-.10,1.05,-.50,.115),bagna=(1,3.1,.0,.52,-.085,1.0,.42,.31))
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));GB=lambda a,s:cv2.GaussianBlur(a,(0,0),max(.3,s*S))
rg=np.random.default_rng(11)
def drzewo(a,x,y,dl,kat,gr,g):               # suche drzewo rysowane rekurencyjnie
    if g==0 or dl<2*S:return
    n=5;p=(x,y);k=kat
    for i in range(n):k+=rg.normal(0,.13);q=(p[0]+np.cos(k)*dl/n,p[1]-np.sin(k)*dl/n);cv2.line(a,tuple(int(c*8) for c in p),tuple(int(c*8) for c in q),1.,max(1,int(round(gr*(1-.35*i/n)))),cv2.LINE_AA,3);p=q
    for i in range(rg.integers(2,4)):drzewo(a,p[0],p[1],dl*rg.uniform(.58,.80),k+rg.uniform(-.85,.85),gr*.66,g-1)
def ton(I,e):I=I*e;I=(I*(2.51*I+.03))/(I*(2.43*I+.59)+.14);return np.clip(I,0,1)**(1/2.2)
for k in KT:
    a=SC[k];I=np.empty((h,w,3),np.float32);M=np.empty((h,w,2),np.float32);L.maluj(I.ctypes.data_as(P),M.ctypes.data_as(P),w,h,a[0],*map(F,a[1:]));t,wd=M[...,0],M[...,1];yv,xv=np.mgrid[0:h,0:w].astype(np.float32);xv/=w;yv/=h
    if k=="bagna":
        hor=float(np.argmax((wd>0).any(1)))/h
        for x,yb,dl,z,c in((.86,.62,.085,1.0,.50),(.10,.60,.075,1.0,.52),(.70,.575,.045,.7,.72),(.30,.57,.040,.6,.76),(.955,.72,.150,1.4,.20),(.035,.78,.175,1.6,.13)):
            m=np.zeros((h,w),np.float32);rg=np.random.default_rng(int(x*1000)+3);drzewo(m,x*w,yb*h,dl*h,1.57+rg.uniform(-.12,.12),10.5*S*z,8);m=np.clip(m,0,1);kol=I[int(max(0,yb-.09)*h)].mean(0)*c*.7+np.array([.004,.010,.011])
            od=np.flipud(m);yy=int(2*yb*h-h);od=np.roll(od,yy,0);od[:int(yb*h)]=0;od=GB(od,2.2)*(wd>0)*.75;I=I*(1-od[...,None])+kol*.8*od[...,None];I=I*(1-m[...,None])+kol*m[...,None]
        # trzciny na pierwszym planie
        m=np.zeros((h,w),np.float32);jas=np.zeros((h,w),np.float32);rg=np.random.default_rng(5)
        for i in range(1500):
            u=rg.uniform(0,1);b=abs(u-.52)*2;
            if rg.uniform()>.12+b**1.6:continue
            x=u*w;y=h*rg.uniform(.93,1.06);l=h*rg.uniform(.08,.17)*(.55+1.05*b);kr=rg.normal(0,.26);pt=[(x+kr*l*(s/7)**2,y-l*s/7) for s in range(8)];q=np.array(pt)*8;cv2.polylines(m,[q.astype(np.int32)],False,1.,max(1,int(rg.uniform(1.2,3.4)*S)),cv2.LINE_AA,3)
            if rg.uniform()<.16:e=pt[-1];cv2.ellipse(m,(int(e[0]),int(e[1])),(max(1,int(4*S)),max(2,int(17*S))),float(np.degrees(kr)*.8),0,360,1.,-1,cv2.LINE_AA)
        m=np.clip(m,0,1);kol=np.stack([.006+.012*xv,.016+.024*xv,.015+.019*xv],2)*(1.6-1.0*sm(.75,1,yv))[...,None];I=I*(1-m[...,None])+kol*m[...,None];tr=m
        # blade światła pod wodą
        dw=cv2.distanceTransform(((wd>0)&(tr<.2)).astype(np.uint8),cv2.DIST_L2,5)/w;BL=[]
        for x,y,r in((.245,.735,20),(.385,.665,12),(.575,.645,9),(.655,.755,20),(.505,.845,24),(.800,.690,13),(.150,.675,10),(.450,.610,6),(.735,.625,6),(.335,.835,15),(.70,.90,22),(.90,.80,15),(.27,.93,20)):
            kr=np.hypot((xv-x),(yv-y)*1.4)+(dw<.006+r*.00035)*9
            for q in BL:kr+=(np.hypot(xv-q[0]/1600,(yv-q[1]/900)*1.4)<.05)*9
            j,i=np.unravel_index(np.argmin(kr),kr.shape)
            if kr[j,i]>5:continue
            x,y=i/w,j/h;BL.append([round(x*1600),round(y*900),r]);d=np.hypot((xv-x)*w,(yv-y)*h*2.4)/(r*2.2*S);I+=(np.exp(-d*1.1)*(1-tr)*(wd>0))[...,None]*np.array([.05,.27,.23])*.55
        (O/"bledne.json").write_text(json.dumps(BL))
        I=ton(I,.62);I=np.clip(I+(I-I.mean(2,keepdims=True))*.20,0,1);I=I*(1-.25*sm(.45,.95,np.hypot((xv-.5)*1.1,yv-.5)))[...,None]
    else:tr=np.zeros((h,w),np.float32);I=ton(I,.50);I=np.clip(I+(I-I.mean(2,keepdims=True))*.16,0,1);I=I*(1-.22*sm(.45,.95,np.hypot((xv-.5)*1.1,yv-.5)))[...,None]
    q=(I[...,::-1]*255).astype(np.float32);p=kuwahara(q,4.2*max(S,.5),.014);p=p+(p-GB(p,1.5))*.7;o=np.clip(p*.78+q*.22,0,255);o=np.clip(128+(o-128)*1.05,0,255).astype(np.uint8);cv2.imwrite(f"/tmp/{k}.png",o)
    nb=sm(60,90,t)*(1-(tr>0));nb=GB(cv2.erode(nb.astype(np.float32),np.ones((9,9))),6)
    if k=="bagna":R=np.clip(GB(tr,3)*sm(1.02,.80,yv)*.9,0,1);G_=GB(wd,3)*(1-R)*.75
    else:R=0*t;G_=0*t
    z=cv2.resize(np.dstack([nb,G_,R]),(480,270),interpolation=cv2.INTER_AREA);np.save(f"/tmp/{k}-ruch.npy",z)
    if S>=1:cv2.imwrite(str(O/f"tlo-{k}.webp"),cv2.resize(o,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,86]);cv2.imwrite(str(O/f"ruch-{k}.webp"),(z*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92])
    print(k,flush=True)
