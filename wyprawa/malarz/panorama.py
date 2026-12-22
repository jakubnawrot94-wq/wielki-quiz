#!/usr/bin/env python3
"""Panorama wyprawy (od 2.2.0): dziewięć malowanych miejsc gry sklejonych w jeden długi obraz, w kolejności szlaku.
Użycie: python3 wyprawa/malarz/panorama.py [--podglad plik.jpg]
Wynik w wyprawa/obrazy/: pan-00.webp … (kafle), pan-r00.webp … (maski ruchu), panorama.json (wymiary, środki miejsc, szlak).
Sklejanie: linia szwu szukana tam, gdzie oba obrazy są najbardziej podobne, potem mieszanie wielopasmowe (kolory przechodzą szeroko, szczegóły wąsko) i mgła na złączu.
Obrazy: grafika/zrodla/*.webp (retusz z grafika/srodziemie.py) oraz wyprawa/obrazy/tlo-{emynmuil,bagna}.webp."""
import json,pathlib,sys,cv2,numpy as np
W0=pathlib.Path(__file__).resolve().parents[1];R=W0.parent;OB=W0/"obrazy";sys.path.insert(0,str(R/"grafika"))
import srodziemie as SR
H,WS=1080,1920
K="shire bree rivendell moria lorien emynmuil bagna ithilien mordor".split()
# wycinek obrazu (ułamek szerokości) i zakładka z następnym miejscem w pikselach
WYC=dict(shire=(0,1),bree=(.05,1),rivendell=(.17,1),moria=(0,1),lorien=(0,1),emynmuil=(0,1),bagna=(0,1),ithilien=(0,1),mordor=(0,1))
ZAK=[440,430,430,430,430,560,430,470]
SR_SZ=[.62,.45,.5,.5,.5,.5,.5,.5]   # gdzie w zakładce ma mniej więcej biec szew
MGLA=[.45,.55,.25,.18,.55,.5,.6,.55]
GORA=[1.5,1.3,.5,.5,.8,1.25,1.6,.9]   # ile mgły (chmur) także w górze kadru, żeby nie było widać brzegu nieba
NIEBO=[.24,0,0,0,0,.24,.17,0]   # do tej wysokości samo niebo: szew bardzo szeroki
RNG=np.random.default_rng(7)
def szum(h,w,s,okt=4):
    a=np.zeros((h,w),np.float32);k=1.
    for i in range(okt):
        g=RNG.random((max(2,int(h/s*2**i)+3),max(2,int(w/s*2**i)+3))).astype(np.float32);a+=k*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);k*=.5
    return (a-a.min())/(a.max()-a.min())
def scena(k):
    im=cv2.imread(str(OB/f"tlo-{k}.webp")) if k in("emynmuil","bagna") else SR.czytaj(k)
    im=cv2.resize(im,(WS,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255;a,b=WYC[k];return im[:,int(a*WS):int(b*WS)]
def szew(A,B,sr=.5):
    """droga z góry na dół po najmniejszej różnicy między obrazami (w skali 1/6), zwraca x dla każdego wiersza"""
    s=6;h,w=H//s,A.shape[1]//s;a,b=[cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA) for x in(A,B)];g=lambda x:np.abs(cv2.Sobel(x.mean(2),cv2.CV_32F,1,0))+np.abs(cv2.Sobel(x.mean(2),cv2.CV_32F,0,1))
    a2,b2=a-cv2.GaussianBlur(a,(0,0),12),b-cv2.GaussianBlur(b,(0,0),12);C=np.abs(a2-b2).sum(2)+.35*(g(a)+g(b));u=np.linspace(0,1,w)-sr;u=np.where(u<0,u/sr,u/(1-sr));C=cv2.GaussianBlur(C,(0,0),1.5)+.9*np.abs(u)**4;D=C.copy();P=np.zeros((h,w),int)
    for y in range(1,h):
        best=np.full(w,1e9);kr=np.zeros(w,int)
        for d in range(-3,4):
            q=np.full(w,1e9);q[max(0,-d):w-max(0,d)]=D[y-1][max(0,d):w-max(0,-d)]+.02*abs(d);m=q<best;best[m]=q[m];kr[m]=d
        D[y]+=best;P[y]=kr
    x=int(D[-1].argmin());X=[x]
    for y in range(h-1,0,-1):x=min(w-1,max(0,x+P[y][x]));X.append(x)
    return cv2.GaussianBlur(np.interp(np.arange(H),(np.arange(h)+.5)*s,np.array(X[::-1])*s).astype(np.float32)[:,None],(1,41),0)[:,0]
def miesz(A,B,M,n=7):
    ga,gb,gm=[A],[B],[M]
    for i in range(n):ga.append(cv2.pyrDown(ga[-1]));gb.append(cv2.pyrDown(gb[-1]));gm.append(cv2.pyrDown(gm[-1]))
    o=ga[n]*(1-gm[n][...,None])+gb[n]*gm[n][...,None]
    for i in range(n-1,-1,-1):
        z=(ga[i].shape[1],ga[i].shape[0]);la=ga[i]-cv2.pyrUp(ga[i+1],dstsize=z);lb=gb[i]-cv2.pyrUp(gb[i+1],dstsize=z);m=gm[i][...,None];o=cv2.pyrUp(o,dstsize=z)+la*(1-m)+lb*m
    return o
def sklej():
    S=[scena(k) for k in K];X=[0]
    for i in range(1,9):X.append(X[-1]+S[i-1].shape[1]-ZAK[i-1])
    W=X[-1]+S[-1].shape[1];P=np.zeros((H,W,3),np.float32);MS=np.zeros((9,H//4,W//4),np.float32);SZ=[]
    for i,s in enumerate(S):P[:,X[i]:X[i]+s.shape[1]]=s if i==0 else P[:,X[i]:X[i]+s.shape[1]]*0+s
    P=np.zeros_like(P);P[:,:S[0].shape[1]]=S[0]
    for i in range(1,9):
        z=ZAK[i-1];x0=X[i];m=384;A,B=S[i-1],S[i];sz=szew(A[:,-z:],B[:,:z],SR_SZ[i-1]);SZ.append(sz+x0)
        wa=np.concatenate([P[:,x0-m:x0+z],P[:,x0+z-m:x0+z][:,::-1]],1);wb=np.concatenate([B[:,:m][:,::-1],B[:,:z+m]],1);xx=np.arange(wa.shape[1],dtype=np.float32)[None]
        sr=np.interp(np.arange(H)/H,[0,NIEBO[i-1]*.7,NIEBO[i-1]+1e-6,1],[330 if NIEBO[i-1] else 14,330 if NIEBO[i-1] else 14,14,14])[:,None];M=np.clip((xx-(sz[:,None]+m))/sr+.5,0,1).astype(np.float32);o=miesz(wa,wb,M);t=np.ones(wa.shape[1],np.float32);r=np.arange(wa.shape[1]);t=np.clip(np.minimum(r/m*1.0,(wa.shape[1]-1-r)/m),0,1);t=(t*t*(3-2*t))[None,:,None]
        N=np.concatenate([P[:,x0-m:x0],P[:,x0:x0+z]*0+o[:,m:m+z],B[:,z:z+m]],1);P[:,x0:x0+B.shape[1]]=B;P[:,x0-m:x0+z+m]=np.concatenate([o[:,:m]*t[:,:m]+wa[:,:m]*(1-t[:,:m]),o[:,m:m+z],o[:,m+z:]*t[:,m+z:]+wb[:,m+z:]*(1-t[:,m+z:])],1)
    return np.clip(P,0,1),X,SZ
def nastroj(P,SZ):
    """pora dnia zmienia się stopniowo: w pobliżu szwu wymieniam wolnozmienne światło na szeroko rozmyte w poziomie; na koniec mgła przy ziemi"""
    h,w=P.shape[:2];q=cv2.resize(P,(w//10,h//10),interpolation=cv2.INTER_AREA);l1=cv2.GaussianBlur(q,(0,0),sigmaX=6,sigmaY=5,borderType=cv2.BORDER_REPLICATE);l2=cv2.GaussianBlur(q,(0,0),sigmaX=44,sigmaY=7,borderType=cv2.BORDER_REPLICATE);x=np.arange(w//10,dtype=np.float32)[None]*10;g=np.zeros((h//10,w//10),np.float32)
    for s in SZ:c=np.interp(np.arange(h//10)*10,np.arange(H),s)[:,None];d=np.clip(1-np.abs(x-c)/760,0,1);g=np.maximum(g,d*d*(3-2*d))
    r=np.clip(((l2+.03)/(l1+.03))**(g[...,None]*.85),.34,2.7);r=cv2.GaussianBlur(r,(0,0),2.2);P=P*cv2.resize(r,(w,h),interpolation=cv2.INTER_CUBIC);P=P/(1+np.clip(P-.82,0,9)*.75)
    kol=cv2.GaussianBlur(cv2.resize(P,(w//10,h//10),interpolation=cv2.INTER_AREA),(0,0),sigmaX=30,sigmaY=16);kol=cv2.resize(kol,(w,h),interpolation=cv2.INTER_CUBIC);kol=np.clip(kol*1.12+.09,0,1);yy=np.arange(h,dtype=np.float32)[:,None]/h;xx=np.arange(w,dtype=np.float32)[None];a=np.zeros((h,w),np.float32);n=szum(h,w,340,5)
    for s,m,g in zip(SZ,MGLA,GORA):
        d=np.clip(1-np.abs(xx-s[:,None]+(n-.5)*260*(yy<.5))/np.where(yy<.45,360,470),0,1);pion=np.interp(yy,[0,.3,.5,.68,.86,1],[g,g*.8,.8,1,.80,.5]).astype(np.float32);a=np.maximum(a,m*pion*d*d*(3-2*d))
    a=np.clip(a*(.35+1.15*n),0,.94)[...,None];return np.clip(P*(1-a)+kol*a,0,1)
# --- maski ruchu: te same, co w scenach gry (ruch-*, zyc-*), przeniesione z ich układu na panoramę
TX=1600;PAD=64;N=10
def maski(X,SZ,W):
    """M (1/3 skali): R kołysanie, G woda, B niebo; A,F (1/2,25): światło (siła, faza, rodzaj) i przepływ – jak w grafika/modul.html"""
    import glob
    hm,wm=H//3,W//3;hz,wz=480,round(W*480/H);M=np.zeros((hm,wm,3),np.float32);A=np.zeros((hz,wz,3),np.uint8);F=np.zeros((hz,wz,3),np.uint8);F[...,1:]=128;KG=R/"grafika/artefakt/grafika"
    for i,k in enumerate(K):
        a,b=WYC[k];ws=int(b*WS)-int(a*WS);lewy=SZ[i-1] if i else np.full(H,-9e3);prawy=SZ[i] if i<8 else np.full(H,9e6)
        def ten(h,w,mk):   # waga: wewnątrz własnego kawałka, przy szwie do zera
            x=(np.arange(w,dtype=np.float32)[None]+.5)*W/w;y=(np.arange(h)+.5)*H/h;l=np.interp(y,np.arange(H),lewy)[:,None];p=np.interp(y,np.arange(H),prawy)[:,None];return np.clip((x-l)/mk,0,1)*np.clip((p-x)/mk,0,1)
        def mapa(h,w,sh):
            u=((np.arange(w,dtype=np.float32)+.5)*W/w-X[i]+int(a*WS))/WS;t=np.array([SR.dst(k,min(1600,max(0,q*1600)))/1600 if k in SR.DST else q for q in u],np.float32);return np.repeat((t*sh[1]-.5)[None],h,0).astype(np.float32),np.repeat(((np.arange(h,dtype=np.float32)+.5)*sh[0]/h-.5)[:,None],w,1).astype(np.float32)
        q=OB/f"ruch-{k}.webp";q=q if q.exists() else KG/f"ruch-{k}.webp"
        if q.exists():im=cv2.imread(str(q)).astype(np.float32)/255;m=cv2.remap(im,*mapa(hm,wm,im.shape),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);t=ten(hm,wm,90);M=np.where(t[...,None]>0,m*t[...,None],M)
        z=glob.glob(str(R/f"game/plansze/zyc-{k}.*.webp"))
        if z and k not in("emynmuil","bagna"):
            im=cv2.imread(z[0],cv2.IMREAD_COLOR);h2=im.shape[0]//2;mx=mapa(hz,wz,(h2,im.shape[1]));t=ten(hz,wz,60)[...,None];g=cv2.remap(im[:h2],*mx,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE);d=cv2.remap(im[h2:],*mx,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
            g=g.astype(np.float32);g[...,2]*=t[...,0];A=np.where(t>0,g,A).astype(np.uint8);d=d.astype(np.float32);d[...,1:]=128+(d[...,1:]-128)*t;F=np.where(t>0,d,F).astype(np.uint8)
    return M,A,F
# szlak: punkty na pierwszym planie (miejsce, x i y jako ułamek obrazu miejsca); etap stoi w punkcie oznaczonym *
SZL=[("shire",.30,.90),("shire",.42,.83),("shire*",.53,.775),("shire",.70,.80),("shire",.86,.83),("bree",.27,.80),("bree*",.42,.80),("bree",.62,.85),("bree",.84,.87),("rivendell",.36,.86),("rivendell*",.52,.83),("rivendell",.72,.88),("rivendell",.90,.90),("moria",.16,.86),("moria*",.37,.80),("moria",.60,.84),("moria",.82,.87),
 ("lorien",.17,.84),("lorien*",.40,.80),("lorien",.62,.83),("lorien",.85,.87),("emynmuil",.20,.83),("emynmuil*",.45,.79),("emynmuil",.66,.83),("emynmuil",.84,.80),("bagna",.22,.76),("bagna*",.44,.79),("bagna",.66,.86),("bagna",.84,.85),("ithilien",.20,.80),("ithilien*",.40,.80),("ithilien",.60,.85),("ithilien",.83,.86),("mordor",.20,.86),("mordor*",.40,.80),("mordor",.60,.80),("mordor",.80,.84)]
def szlak(X):
    P=[(X[K.index(k.strip("*"))]+x*WS-int(WYC[k.strip("*")][0]*WS),y*H) for k,x,y in SZL];e=[i for i,q in enumerate(SZL) if "*" in q[0]];Q=[];ET=[];n=14   # gładka krzywa Catmulla-Roma
    for i in range(len(P)-1):
        p0,p1,p2,p3=[np.array(P[min(len(P)-1,max(0,j))]) for j in(i-1,i,i+1,i+2)]
        if i in e:ET.append(len(Q))
        for t in np.arange(n)/n:Q.append((.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)).round().astype(int).tolist())
    Q.append([round(v) for v in P[-1]]);return Q,ET
if __name__=="__main__":
    P,X,SZ=sklej();P=nastroj(P,SZ).astype(np.float32);W=P.shape[1];print(P.shape,X);Q,ET=szlak(X)
    if "--podglad" in sys.argv:
        z=(P*255).astype(np.uint8).copy();cv2.polylines(z,[np.array(Q,np.int32)],0,(90,220,255),7,cv2.LINE_AA);[cv2.circle(z,tuple(Q[i]),24,(40,40,220),-1,cv2.LINE_AA) for i in ET]
        q=cv2.resize(z,None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA);w=q.shape[1];n=3;s=w//n+1;cv2.imwrite(sys.argv[-1],np.concatenate([np.pad(q[:,i*s:(i+1)*s],((0,8),(0,s-q[:,i*s:(i+1)*s].shape[1]),(0,0))) for i in range(n)],0),[1,88]);sys.exit()
    M,A,F=maski(X,SZ,W);TW=W/N;suma=0
    for f in OB.glob("pan-*.webp"):f.unlink()
    def wytnij(a,i):   # kafel z zapasem po bokach, w skali danej tablicy
        s=a.shape[1]/W;w=round((TW+2*PAD)*s);x=((np.arange(w,dtype=np.float32)+.5)/w*(TW+2*PAD)+i*TW-PAD)*s-.5;y=np.arange(a.shape[0],dtype=np.float32);return cv2.remap(a,np.repeat(x[None],len(y),0),np.repeat(y[:,None],w,1),cv2.INTER_NEAREST if s<1 and a.dtype==np.uint8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    for i in range(N):
        cv2.imwrite(str(OB/f"pan-{i}.webp"),(np.clip(wytnij(P,i),0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,87]);cv2.imwrite(str(OB/f"pan-m{i}.webp"),(np.clip(wytnij(M,i),0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,70])
        cv2.imwrite(str(OB/f"pan-z{i}.webp"),np.concatenate([wytnij(A,i),wytnij(F,i)],0),[cv2.IMWRITE_WEBP_QUALITY,101])
    kol=[];q=cv2.GaussianBlur(cv2.resize(P,(W//10,H//10),interpolation=cv2.INTER_AREA),(0,0),14)
    for s in SZ:c=q[72,int(s[720])//10][::-1];kol.append([round(float(v),3) for v in np.clip(c*1.15+.10,0,1)])
    J=dict(w=W,h=H,n=N,tw=round(TW,2),pad=PAD,sr=[Q[i][0] for i in ET],szw=[round(float(s[700])) for s in SZ],kol=kol,szlak=Q,etapy=ET);(OB/"panorama.json").write_text(json.dumps(J,separators=(",",":")))
    print({n:round(sum(f.stat().st_size for f in OB.glob(g))/1e6,2) for n,g in(("obraz","pan-[0-9].webp"),("m","pan-m*"),("z","pan-z*"))},"MB")
