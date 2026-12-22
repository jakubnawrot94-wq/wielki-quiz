#!/usr/bin/env python3
"""Odgłosy motywów „Jezioro o północy” i „Stary Las” (3.39.0), sama synteza: zaby (pętla – chór żab z daleka), plusk (ryba), konar (przeciągłe skrzypienie wielkiego drzewa).
Użycie: python3 dzwiek/noc.py <katalog>, potem dzwiek/dodaj.py o:zaby=… j:plusk=… j:konar=…"""
import sys,os,numpy as np,soundfile as sf
from scipy import signal as sg
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from silnik import kolo,limit
SR=48000;OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);r=np.random.RandomState(41);B=lambda lo,hi,x:sg.sosfilt(sg.butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def stereo(y,pan):return np.stack([y*np.cos((pan+1)*np.pi/4),y*np.sin((pan+1)*np.pi/4)],1).astype(np.float32)
def zapisz(n,x,lufs=-27,kon=.4):
    h=int(.4*SR);m=np.sqrt(np.convolve((x**2).mean(1),np.ones(h)/h,'same').max());x=x*(10**(lufs/20)/m);k=int(.004*SR);x[:k]*=np.linspace(0,1,k)[:,None]
    if kon:k=int(kon*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**2
    x=limit(x.astype(np.float32),.8);sf.write(f'{OUT}/{n}.wav',x,SR);print(n,round(len(x)/SR,1),'s')
# ---- chór żab: każda ma swój głos, miejsce i rytm; zdarzenia zawijają się na końcu pętli, więc szwu nie ma
L=int(26*SR);y=np.zeros((L,2),np.float32)
def rech(f,dl,gest):      # seria krótkich impulsów – „re-re-rech”
    n=int(dl*SR);t=np.arange(n)/SR;ph=np.cumsum(gest*(1+.10*t/dl))/SR;im=np.maximum(0,np.cos(2*np.pi*ph))**9;g=np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*f*.5*t))+.5*np.sin(2*np.pi*f*2.02*t)+.22*np.sin(2*np.pi*f*3.05*t);return (im*g*np.minimum(1,t/.02)*np.minimum(1,(dl-t)/.05)).astype(np.float32)
def kum(f):n=int(.34*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*(f*t-.10*f*t*t))*np.exp(-t/.09)*np.minimum(1,t/.008)).astype(np.float32)
for i in range(9):
    f=r.uniform(620,1180);pan=r.uniform(-.8,.8);od=r.uniform(.25,1.)**1.6;g=r.uniform(26,40);t=r.uniform(0,3);typ=i%3
    while t<26:
        if typ<2:
            for k in range(r.randint(2,5)):
                x=rech(f*r.uniform(.985,1.015),r.uniform(.20,.34),g);j=(int((t+k*.42)*SR)+np.arange(len(x)))%L;y[j]+=stereo(x,pan)*od*(1-.12*k)
            t+=r.uniform(3.2,7.5)
        else:x=kum(f*.42);j=(int(t*SR)+np.arange(len(x)))%L;y[j]+=stereo(x,pan)*od*1.1;t+=r.uniform(1.6,4.2)
e=kolo(np.concatenate([y,y]).astype(np.float32),'hala')[L:2*L] if True else 0
z=.42*y+1.1*e[:L];z=np.stack([sg.sosfiltfilt(sg.butter(1,3200,'low',fs=SR,output='sos'),np.tile(z[:,c],3))[L:2*L] for c in(0,1)],1).astype(np.float32);zapisz('zaby',z,-26,0)
# ---- plusk ryby: uderzenie, wciągnięty bąbel i drobne krople
n=int(1.9*SR);t=np.arange(n)/SR;y=np.zeros(n);x=r.normal(0,1,n);y+=B(500,3800,x)*np.exp(-t/.045)*np.minimum(1,t/.004)*.55+B(180,900,x)*np.exp(-t/.11)*.5
def bab(s,f0,f1,dl,a):
    m=int(dl*SR);u=np.arange(m)/SR;f=f0+(f1-f0)*(u/dl)**.7;i=int(s*SR);y[i:i+m]+=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u/(dl*.33))*np.minimum(1,u/.003)*a
bab(.055,260,620,.16,1.);bab(.12,420,980,.09,.5)
for i in range(13):bab(.20+.9*r.rand()**1.5,r.uniform(900,1900),r.uniform(1700,3200),r.uniform(.018,.045),r.uniform(.05,.20))
s=stereo(y,0);zapisz('plusk',s+.75*kolo(s,'hala'),-28,.8)
# ---- konar: ciężkie drewno ociera się o drewno, powoli i nisko
n=int(4.6*SR);y=np.zeros(n)
def mody(l,dl):u=np.arange(int(dl*SR))/SR;return sum(a*np.sin(2*np.pi*f*u+p)*np.exp(-u/z) for f,a,z,p in l)
for t0,dl,f0,f1,m,w in((.15,1.35,13,30,1.,1.),(1.9,.95,24,15,.7,.90),(3.1,.70,17,34,.45,1.12)):
    t=0
    while t<dl:
        u=t/dl;f=(f0+(f1-f0)*u)*(1+r.normal(0,.10));i=int((t0+t)*SR);e=m*np.sin(np.pi*u)**.6*r.uniform(.6,1.15);x=mody([(118*w*(1+.10*u),1.,.050,0),(196*w*(1+.14*u),.9,.040,.4),(318*w*(1+.10*u),.6,.028,1.),(540*w,.30,.016,0),(910*w,.10,.008,.3)],.25);k=min(len(x),n-i);y[i:i+k]+=x[:k]*e;t+=1/f
y=B(70,1500,y);s=stereo(y,-.35);zapisz('konar',s+.8*kolo(s,'hala'),-28,.8)
