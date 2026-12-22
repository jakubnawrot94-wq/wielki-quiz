#!/usr/bin/env python3
"""Dźwięki motywu „Burza” (3.36.0): grzmoty liczone z kształtu błyskawicy i gęsta ulewa.
Grzmot: kanał pioruna to łamana z setek odcinków; od każdego dźwięk (fala N) dociera do ucha w innej chwili i z innym tłumieniem w powietrzu. Blisko: trzask i uderzenia, daleko: długi, niski pomruk.
Ulewa: tysiące kropel + szum; na spodzie prawdziwe nagranie deszczu (barkenov, freesound 640655, CC0).
Użycie: python3 dzwiek/burza.py <katalog wynikowy> <rain-soft.wav>  → grzmot1..grzmot4.wav, daleki1.wav, daleki2.wav, ulewa.wav; potem dzwiek/dodaj.py"""
import sys,os,numpy as np,soundfile as sf
from scipy import signal as sg
SR=48000;C=343.
OUT,RAIN=sys.argv[1:3];os.makedirs(OUT,exist_ok=True)
def pasmo(x,lo=None,hi=None,o=2):
    if lo:x=sg.sosfilt(sg.butter(o,lo,'high',fs=SR,output='sos'),x,axis=0)
    if hi:x=sg.sosfilt(sg.butter(o,hi,'low',fs=SR,output='sos'),x,axis=0)
    return x
def kanal(r,x0,y0,h=3200,krok=7.):
    """punkty kanału pioruna (m): od ziemi do chmury, potem poziomo w chmurze; z odgałęzieniami"""
    P=[np.array([x0,y0,0.])];d=np.array([0,0,1.])
    while P[-1][2]<h:
        d=d*.55+np.array([0,0,.45])+r.normal(0,.55,3)*[1,1,.45];d/=np.linalg.norm(d);d[2]=max(d[2],.05);P.append(P[-1]+d*krok)
    S=[(np.array(P),1.)]
    a=r.uniform(0,6.28)
    for sc in(1,-1):                                  # poziomy kanał w chmurze: długi pomruk
        Q=[P[-1]];g=np.array([np.cos(a)*sc,np.sin(a)*sc,.0])
        for _ in range(int(r.uniform(260,420))):e=g+r.normal(0,.7,3)*[1,1,.5];e/=np.linalg.norm(e);Q.append(Q[-1]+e*krok)
        S.append((np.array(Q),.75))
    for _ in range(7):
        i=int(r.uniform(.15,.95)*len(P));Q=[P[i]];g=r.normal(0,1,3)*[1,1,.3]+[0,0,-.35]
        for _ in range(int(r.uniform(18,70))):e=g/np.linalg.norm(g)+r.normal(0,.6,3);e/=np.linalg.norm(e);Q.append(Q[-1]+e*krok*.8)
        S.append((np.array(Q),.4))
    return S
def grzmot(seed,odl,dl,uderzen=2,echo=.5):
    r=np.random.RandomState(seed);n=int(dl*SR);W=np.zeros((n,2));S=kanal(r,odl,0);usz=[np.array([0,-6.,1.6]),np.array([0,6.,1.6])]
    # impulsy sortowane według odległości: im dalej, tym mocniej gasną wysokie tony
    D0=min(np.linalg.norm(P-usz[0],axis=1).min() for P,_ in S);PR=[(0,250),(250,600),(600,1200),(1200,2400),(2400,4000),(4000,9000)];NT=7;war=[[np.zeros((n+SR,2)) for _ in range(NT)] for _ in PR]   # NT szerokości impulsu, żeby nie było słychać stałego tonu
    for u in range(uderzen):
        op=0 if u==0 else r.uniform(.05,.42)*u;m=1. if u==0 else r.uniform(.35,.75)
        for P,a in S:
            mid=(P[1:]+P[:-1])/2;T=P[1:]-P[:-1];T/=np.linalg.norm(T,axis=1,keepdims=True);nb=r.randint(0,NT,len(mid))
            g=sg.fftconvolve(r.normal(0,1,len(mid)+400),sg.windows.hann(int(r.uniform(9,16))),'same')[200:-200];g2=sg.fftconvolve(r.normal(0,1,len(mid)+400),sg.windows.hann(int(r.uniform(38,64))),'same')[200:-200];g=np.exp(.85*g/g.std()+.55*g2/max(1e-6,g2.std())) if len(mid)>30 else np.ones(len(mid))   # „klapnięcia”: jedne części kanału są dużo głośniejsze
            for e,us in enumerate(usz):
                v=us-mid;d=np.linalg.norm(v,axis=1);c=np.abs((T*v).sum(1)/d);amp=a*m*g*(1.02-c)**1.6*(1+.5*r.normal(0,1,len(d)).clip(-1.5,2.5))/d**1.15*odl   # odcinek ustawiony bokiem do słuchacza słychać najmocniej
                k=((d-D0)/C+op+.02)*SR
                for (lo,hi),ww in zip(PR,war):
                  for b,w in enumerate(ww):
                    q=(d>=lo)&(d<hi)&(k<n-2)&(nb==b);i=k[q].astype(int);fr=k[q]-i;np.add.at(w[:,e],i,amp[q]*(1-fr));np.add.at(w[:,e],i+1,amp[q]*fr)
    for (lo,hi),ww in zip(PR,war):
        d=(lo+hi)/2;fc=min(16000,9.0e6/max(120,d)**1.18)
        for b,w in enumerate(ww):
            T=(.0030+.0040*min(1,d/2500))*(.55+1.35*(b/(NT-1))**1.4);m=int(T*SR);N=np.linspace(1,-1,m)*np.minimum(1,np.minimum(np.arange(m),np.arange(m)[::-1])/(6+d*.010));W+=pasmo(sg.fftconvolve(w,N[:,None],axes=0)[:n],None,fc,2)
    # pogłos od chmur, morza i lądu: gęste, ciemniejące odbicia
    L=int(3.6*SR);t=np.arange(L)/SR;ir=r.normal(0,1,(L,2))*np.exp(-t*1.55)[:,None]*(1-np.exp(-t*9))[:,None];ir=pasmo(ir,30,520,1)*.8+pasmo(ir,None,1700,1)*np.exp(-t*4)[:,None]*.35;ir/=np.sqrt((ir**2).sum(0));o=sg.fftconvolve(W,ir,axes=0)[:n];W=W+o*echo
    W=pasmo(W,26,None,2);return W
def szlif(y,szczyt=-2.5,sila=1.,konc=2.2):
    y=y/np.abs(y).max();e=np.sqrt(sg.sosfiltfilt(sg.butter(1,2.2,'low',fs=SR,output='sos'),(y**2).mean(1)).clip(1e-9));g=(e/e.max()+.03)**(-.20*sila);y=y*g[:,None];y=np.tanh(y/np.abs(y).max()*1.9);y/=np.abs(y).max();k=int(konc*SR);y[-k:]*=np.linspace(1,0,k)[:,None]**1.6;y[:96]*=np.linspace(0,1,96)[:,None];return y*10**(szczyt/20)
def trzask(r,dl=.55):
    """suchy trzask tuż przed uderzeniem: gęste, coraz mocniejsze pęknięcia"""
    n=int(dl*SR);x=np.zeros((n,2));t=0
    while t<dl-.02:
        t+=r.exponential(.010*(1.25-t/dl));i=int(t*SR);m=int(r.uniform(.0006,.004)*SR)
        if i+m>=n:break
        x[i:i+m]+=r.normal(0,1,(m,1))*np.exp(-np.arange(m)/m*4)[:,None]*(.12+.88*(t/dl)**2.2)*r.uniform(.3,1.)*np.array([[r.uniform(.6,1),r.uniform(.6,1)]])
    return pasmo(x,700,9500,1)
def ocena(y,spad,start):
    """jak dobrze głośność idzie po typowej krzywej grzmotu: mocny początek, potem falujący spadek"""
    h=SR//20;e=20*np.log10(np.sqrt((y[:len(y)//h*h].reshape(-1,h,2)**2).mean((1,2)))+1e-6);t=np.arange(len(e))/20;e=e-np.sort(e)[-6:].mean();c=-spad*np.maximum(t-start,0)-np.maximum(0,start*.5-t)*20;m=t<len(y)/SR-2.5;lk=np.convolve(e,np.ones(15)/15,'same');w=(e-lk)[m].std()
    return -np.abs(lk-c-(-3))[m].mean()+min(w,4.2)*1.3
def wybierz(ziarna,odl,dl,ud,echo,spad,start):
    N=[]
    for z in ziarna:y=szlif(grzmot(z,odl,dl,ud,echo),-3.);N.append((ocena(y,spad,start),z,y))
    N.sort(key=lambda a:-a[0]);print(odl,'m: ziarno',N[0][1],'ocena',round(N[0][0],1),'(najgorsza',round(N[-1][0],1),')',flush=True);return N[0][2]
for i,(odl,dl,ud,ec,sp) in enumerate(((190,8.0,3,.16,4.6),(330,8.5,2,.20,4.0),(650,9.0,2,.24,3.4),(1100,9.5,2,.30,3.0))):
    r=np.random.RandomState(50+i);y=wybierz(range(100*i,100*i+16),odl,dl,ud,ec,sp,1.0)
    if i<2:t=trzask(r,.42 if i==0 else .26);z=np.zeros((len(y)+len(t)-int(.05*SR),2));z[len(t)-int(.05*SR):]+=y/np.abs(y).max();z[:len(t)]+=t/np.abs(t).max()*(.42 if i==0 else .2);y=z[:len(y)]*.79
    sf.write(f'{OUT}/grzmot{i+1}.wav',y,SR)
for i,odl in enumerate((3000,4600)):
    y=wybierz(range(700+100*i,700+100*i+12),odl,10.5,2,.6,2.6,1.6);k=int(.5*SR);y[:k]*=np.linspace(0,1,k)[:,None]**1.5;sf.write(f'{OUT}/daleki{i+1}.wav',y*.8,SR)
# ---- ulewa: pętla 24 s bez szwu
L=24*SR;r=np.random.RandomState(6);F=np.fft.rfftfreq(L,1/SR)
def szum(pkt):
    a=np.interp(np.log2(np.maximum(F,20)),[np.log2(f) for f,_ in pkt],[d for _,d in pkt]);H=10**(a/20)/np.sqrt(np.maximum(F,20));o=np.stack([np.fft.irfft(np.fft.rfft(r.normal(0,1,L))*H,L) for _ in range(2)],1);return o/np.sqrt((o**2).mean())
def fala(okr,moc):t=np.arange(L)/L*2*np.pi;return 1+moc*sum(np.sin(t*k+r.uniform(0,6.28))/len(okr) for k in okr)[:,None]
hiss=szum([(20,-26),(90,-16),(200,-9),(500,-5),(1200,-1),(3000,1),(7000,1),(12000,-3),(20000,-14)])*fala((1,2,3,5,7),.32)
dud=szum([(20,-30),(60,-10),(130,0),(300,-2),(700,-10),(2000,-26),(20000,-60)])*fala((2,3,5,8),.45)
kr=np.zeros((L,2));NK=24*2600;pos=r.randint(0,L,NK);am=r.pareto(2.3,NK).clip(0,9)
bank=[]
for f in np.geomspace(900,8200,40):m=int(SR*r.uniform(.002,.006));t=np.arange(m)/SR;bank.append(np.sin(2*np.pi*f*t*(1+t*18))*np.exp(-t*r.uniform(700,1700)))
for p,a,b,pn in zip(pos,am,r.randint(0,40,NK),r.uniform(.15,.85,NK)):
    g=bank[b];i=np.arange(p,p+len(g))%L;kr[i,0]+=g*a*(1-pn);kr[i,1]+=g*a*pn
kr/=np.sqrt((kr**2).mean())
x,sr=sf.read(RAIN,always_2d=True);x=x[:,:2] if x.shape[1]>1 else np.repeat(x,2,1);x=pasmo(x,180,None);x=np.clip(x,-np.quantile(np.abs(x),.9995),np.quantile(np.abs(x),.9995));nag=np.zeros((L,2));z=int(1.5*SR)
for q in range(4):
    s=r.randint(0,len(x)-L-z);y=x[s:s+L+z].copy();w=np.sin(np.linspace(0,np.pi/2,z))[:,None];y[:z]=y[:z]*w+y[L:L+z]*w[::-1];y=y[:L];nag+=np.roll(y if q%2 else y[:,::-1],r.randint(L),0)
nag/=np.sqrt((nag**2).mean());u=hiss*.52+kr*.40+nag*.55+dud*.40;u=np.tanh(u/np.sqrt((u**2).mean())*.30)/.30;u=u/np.sqrt((u**2).mean())*10**(-24/20);sf.write(OUT+'/ulewa.wav',u,SR)
print('gotowe')
