"""Z gotowego nagrania robi petle bez szwu: szuka dwoch podobnych miejsc na raz taktu i skleja je krotkim przenikaniem."""
import sys,numpy as np,librosa,soundfile as sf;from silnik import SR,zapisz,mistrz,filt,glosn
def wczytaj(p):
    x,sr=librosa.load(p,sr=SR,mono=False);x=x if x.ndim==2 else np.stack([x,x]);return x.T.astype(np.float32)
def petla(x,muz=True,minu=.7,xf=None,bpm=None,miara=4):
    n=len(x);m=x.mean(1);hop=480
    rms=librosa.feature.rms(y=m,frame_length=4800,hop_length=hop)[0];th=np.percentile(rms,60)*.25;ok=np.where(rms>th)[0];A0,B0=ok[0]*hop,min(n,(ok[-1]+1)*hop)   # bez ciszy z przodu i wygaszenia
    # koniec: gdzie glosnosc zaczyna trwale spadac
    sm=np.convolve(rms,np.ones(100)/100,'same');lv=np.median(sm);k=len(sm)-60
    while k>len(sm)*.6 and sm[k]<lv*.55:k-=5
    B0=min(B0,k*hop+SR//2)
    if not muz:
        xf=int((xf or 1.5)*SR);a=A0+xf;b=B0;L=b-a;y=x[a:b].copy();w=np.linspace(0,1,xf)[:,None];y[-xf:]=y[-xf:]*np.sqrt(1-w)+x[a-xf:a]*np.sqrt(w);return y,dict(a=a/SR,b=b/SR)
    C=librosa.feature.chroma_cens(y=m,sr=SR,hop_length=hop*2,norm=2);E=librosa.power_to_db(librosa.feature.melspectrogram(y=m,sr=SR,hop_length=hop,n_mels=40,fmax=9000));E=(E-E.mean(1,keepdims=True))/(E.std(1,keepdims=True)+1e-6)
    on=librosa.onset.onset_strength(y=m,sr=SR,hop_length=hop);tempo,bt=librosa.beat.beat_track(onset_envelope=on,sr=SR,hop_length=hop);tempo=float(np.atleast_1d(tempo)[0])
    if bpm:   # znane tempo z opisu: doprecyzuj autokorelacja po 16 uderzeniach
        o=on-on.mean();ac=np.correlate(o,o,'full')[len(o)-1:];C_=np.arange(bpm*.96,bpm*1.04,.05);sc=[sum(np.interp(j*60/t*SR/hop,np.arange(len(ac)),ac) for j in ((4,8,12,16,24,32) if miara==4 else (3,6,12,18,24,36))) for t in C_];tempo=float(C_[int(np.argmax(sc))])
    per=60/tempo
    W=100;best=[]
    for a in range(max(A0//hop+W//2+20,W+5),int(A0/hop+900)):
        if a+int(minu*n/hop)>=B0//hop-W:break
        Bs=np.arange(a+int(minu*(B0-A0)/hop),B0//hop-W);L=(Bs-a)*hop/SR;q=L/per;e=np.abs(q/miara-np.round(q/miara))*miara;S=np.ones(len(Bs))*9.
        g=np.where(e<.12)[0]
        if len(g)==0:continue
        ea=E[:,a-W:a+W]
        for i in g[::2]:
            b=Bs[i];d=((E[:,b-W:b+W]-ea)**2).mean();ca,cb=C[:,(a-W)//2:(a+W)//2],C[:,(b-W)//2:(b+W)//2];d+=2.2*(1-(ca*cb).sum(0).mean());d-=.22*(round(q[i])%(8*miara)==0)+.12*(round(q[i])%(4*miara)==0);best.append((d+e[i]*.6-.10*L[i]/ (n/SR),a,b))
        if len(best)>400000:break
    best.sort();d,a,b=best[0];a*=hop;b*=hop
    # dokladne zgranie: przesuniecie b o +-25 ms wg korelacji
    w=int(.5*SR);ref=m[a-w:a+w];z=int(.025*SR);seg=m[b-w-z:b+w+z];c=np.correlate(seg,ref,'valid') if len(seg)>=len(ref) else np.zeros(1);b+=int(np.argmax(c))-z if len(c)>1 else 0
    xf=int((xf or .35)*SR);y=x[a:b].copy();w=np.linspace(0,1,xf)[:,None];y[-xf:]=y[-xf:]*np.cos(w*np.pi/2)+x[a-xf:a]*np.sin(w*np.pi/2)
    cc=float(c.max()/(np.linalg.norm(ref)*np.linalg.norm(m[b-len(ref)//2:b+len(ref)//2])+1e-9)) if len(c)>1 else 0
    return y,dict(sa=int(a),a=round(a/SR,2),b=round(b/SR,2),L=round((b-a)/SR,2),tempo=round(tempo,1),takty=round((b-a)/SR/per/miara,2),blad=round(float(d),3),kor=round(cc,2))
