#!/usr/bin/env python3
"""Odgłosy motywu „Korytarz pociągu” (3.38.0), sama synteza: deski – ciche skrzypnięcie drewnianego pudła wagonu; drzwi – ktoś odsuwa drzwi przedziału (rolki po szynie, zatrzask).
Stukot kół (wagon), gwizd i dzwonek na przejeździe są wspólne z „Nocnym pociągiem” (pociag.py). Użycie: python3 dzwiek/korytarz.py <katalog>, potem dzwiek/dodaj.py j:deski=… j:drzwi=…"""
import sys,os,numpy as np,soundfile as sf
from scipy import signal as sg
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from silnik import kolo,limit
SR=48000;OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);r=np.random.RandomState(31)
def mody(lista,dl):t=np.arange(int(dl*SR))/SR;return sum(a*np.sin(2*np.pi*f*t+p)*np.exp(-t/z) for f,a,z,p in lista)
def zapisz(n,x,lufs=-27,kon=.4):
    h=int(.4*SR);m=np.sqrt(np.convolve((x**2).mean(1),np.ones(h)/h,'same').max());x=x*(10**(lufs/20)/m);k=int(.004*SR);x[:k]*=np.linspace(0,1,k)[:,None];k=int(kon*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**2;x=limit(x.astype(np.float32),.8);sf.write(f'{OUT}/{n}.wav',x,SR);print(n,round(len(x)/SR,1),'s')
def stereo(y,pan):return np.stack([y*np.cos((pan+1)*np.pi/4),y*np.sin((pan+1)*np.pi/4)],1).astype(np.float32)
# ---- skrzypnięcie: tarcie „łapie i puszcza” coraz szybciej, potem wolniej; każde puszczenie pobudza deskę
n=int(2.6*SR);y=np.zeros(n)
for t0,dl,f0,f1,m,w in((.10,.62,34,66,1.,1.),(1.05,.48,58,30,.55,1.09)):
    t=0
    while t<dl:
        u=t/dl;f=(f0+(f1-f0)*u)*(1+r.normal(0,.05));i=int((t0+t)*SR);e=m*np.sin(np.pi*u)**.7*r.uniform(.7,1.1);x=mody([(265*w,.9,.020,0),(430*w*(1+.05*u),1.,.017,.4),(690*w*(1+.07*u),.62,.012,1.),(1080*w,.30,.008,0),(1720*w,.10,.005,.3)],.12);y[i:i+len(x)]+=x*e;t+=1/f
y=sg.sosfilt(sg.butter(2,[150,2600],'band',fs=SR,output='sos'),y);s=stereo(y,.35);zapisz('deski',s+.45*kolo(s,'pokoj'),-29)
# ---- drzwi przedziału: klamka, toczenie po szynie z lekkim terkotem, miękkie dobicie i zatrzask
n=int(3.4*SR);y=np.zeros(n);t=np.arange(n)/SR
def daj(x,s,g):i=int(s*SR);y[i:i+len(x)]+=x[:n-i]*g
daj(mody([(1850,.8,.018,0),(2960,.5,.012,1),(620,.6,.022,0)],.2),.10,.55);daj(mody([(1540,.8,.02,0),(2480,.4,.012,1),(410,.7,.03,0)],.2),.22,.40)
a,b=.42,1.75;u=np.clip((t-a)/(b-a),0,1);v=np.sin(np.pi*u)**.8;sz=r.normal(0,1,n);tocz=sg.sosfilt(sg.butter(2,[90,520],'band',fs=SR,output='sos'),sz)*1.5+sg.sosfilt(sg.butter(2,[900,2400],'band',fs=SR,output='sos'),sz)*.22;ph=np.cumsum(9+20*v)/SR;ter=(1+.55*np.sin(2*np.pi*ph))*(1+.25*np.sin(2*np.pi*ph*2.3+1));y+=tocz*v*ter*.42
daj(mody([(88,1,.085,0),(142,.9,.06,.5),(236,.6,.04,1),(480,.3,.02,0)],.6),1.74,1.25);daj(mody([(1320,.7,.022,0),(2210,.5,.014,1),(3480,.25,.008,0)],.2),1.80,.55)
s=stereo(y,.45);zapisz('drzwi',s+.55*kolo(s,'pokoj'),-28,.7)
