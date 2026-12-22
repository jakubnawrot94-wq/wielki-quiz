#!/usr/bin/env python3
"""Odgłosy motywów „Pustka pod gwiazdami” i „Zimna pustka” (3.41.0), sama synteza: dzwonki – daleka karawana (miedziane dzwonki kołyszą się w rytmie kroków);
lod – „śpiew” zamarzniętego jeziora: pęknięcie niesie się po tafli, wysokie dźwięki biegną szybciej niż niskie, więc słychać opadający świst i głuche dudnienie.
Użycie: python3 dzwiek/pustka.py <katalog>, potem dzwiek/dodaj.py j:dzwonki=… j:lod=…"""
import sys,os,numpy as np,soundfile as sf
from scipy import signal as sg
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from silnik import kolo,limit
SR=48000;OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);r=np.random.RandomState(63)
lp=lambda x,f,o=2:sg.sosfilt(sg.butter(o,f,fs=SR,output='sos'),x,axis=0);hp=lambda x,f,o=2:sg.sosfilt(sg.butter(o,f,'high',fs=SR,output='sos'),x,axis=0)
def dodaj(y,x,s,g=1.,pan=0.):i=int(s*SR);k=min(len(x),len(y)-i);p=(np.clip(pan,-1,1)+1)*np.pi/4;(k>0) and y.__setitem__(slice(i,i+k),y[i:i+k]+np.stack([x[:k]*np.cos(p),x[:k]*np.sin(p)],1)*g)
def zapisz(n,x,lufs,kon=1.2):
    h=int(.4*SR);m=np.sqrt(np.convolve((x**2).mean(1),np.ones(h)/h,'same').max());x=x*(10**(lufs/20)/m);k=int(.004*SR);x[:k]*=np.linspace(0,1,k)[:,None];k=int(kon*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**2;x=limit(x.astype(np.float32),.8);sf.write(f'{OUT}/{n}.wav',x,SR);print(n,round(len(x)/SR,1),'s',flush=True)
def dzwon(f,dl,moc):t=np.arange(int(dl*SR))/SR;return moc*sum(a*np.sin(2*np.pi*f*q*t+p)*np.exp(-t/(z*dl)) for q,a,z,p in((1,.8,.30,0),(1.52,.45,.22,1),(2.04,.40,.17,.3),(2.74,.26,.12,2),(3.76,.14,.08,.6),(5.1,.06,.05,1)))*(1-np.exp(-t/.0015))
# ---- dzwonki: siedem zwierząt, każde z własnym tonem i krokiem; dźwięk narasta i odpływa z wiatrem
D=11.;y=np.zeros((int((D+2.5)*SR),2))
for f,kr,pan,g in((392,1.62,-.5,1.),(523,1.55,-.3,.7),(440,1.70,-.1,.9),(659,1.58,.05,.5),(349,1.66,.25,.95),(587,1.61,.4,.6),(466,1.68,.55,.7)):
    t=r.uniform(0,1.2)
    while t<D:
        o=np.sin(np.pi*min(1,t/D))**.8*(.75+.25*np.sin(t*1.3+f));dodaj(y,dzwon(f*(1+r.normal(0,.002)),.9,r.uniform(.5,1.)*o),t,g,pan)
        if r.rand()<.6:dodaj(y,dzwon(f*1.006,.6,r.uniform(.2,.5)*o),t+r.uniform(.10,.24),g,pan)
        t+=kr/2*r.uniform(.86,1.14)
y=lp(hp(y,260),2600);s=y.astype(np.float32);zapisz('dzwonki',s*.55+1.0*kolo(s,'katedra')*np.sqrt((s**2).mean())/np.sqrt((kolo(s,'katedra')**2).mean()+1e-12)*.6,-30,2.2)
# ---- śpiew lodu: rozproszenie fal w tafli (opóźnienie rośnie jak pierwiastek z 1/f)
def pisk(dal,moc,f1=3800,f0=130):
    n=int(2.2*SR);F=np.fft.rfftfreq(n,1/SR);op=dal/np.sqrt(np.maximum(F,60));A_=np.exp(-((np.log2(np.maximum(F,20))-np.log2(620))/1.35)**2)*(F>f0*.5)*(F<f1);x=np.fft.irfft(A_*np.exp(-2j*np.pi*np.cumsum(op)*(F[1]-F[0])),n);x/=np.abs(x).max()+1e-9;t=np.arange(n)/SR;return x*np.exp(-t/.55)*moc
D=6.5;y=np.zeros((int(D*SR),2));t=np.arange(int(1.6*SR))/SR;hu=np.sin(2*np.pi*(58*t-9*t*t))*np.exp(-t/.34)*(1-np.exp(-t/.012))+.5*np.sin(2*np.pi*(93*t-12*t*t)+1)*np.exp(-t/.22)
for s,dal,m,p in((.12,7.5,1.,-.35),(.52,11.,.55,.30),(1.55,9.,.42,.05),(1.9,14.,.30,-.5),(3.1,12.,.22,.5)):dodaj(y,pisk(dal,m),s,.9,p);dodaj(y,hu,s+.03,.42*m,p*.5)
s=lp(y,3600).astype(np.float32);zapisz('lod',s*.7+.9*kolo(s,'katedra')*np.sqrt((s**2).mean())/np.sqrt((kolo(s,'katedra')**2).mean()+1e-12)*.55,-28,2.5)
