#!/usr/bin/env python3
"""Odgłos „Starego Lasu nocą” (3.44.0), sama synteza: chod – wielkie drzewo stawia kilka ciężkich, powolnych kroków (ziemia, szelest korzeni, stęknięcie drewna).
Użycie: python3 dzwiek/las_noca.py <katalog>, potem dzwiek/dodaj.py j:chod=<katalog>/chod.wav"""
import sys,os,numpy as np,soundfile as sf
from scipy import signal as sg
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from silnik import kolo,limit
SR=48000;OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);r=np.random.RandomState(7);B=lambda lo,hi,x:sg.sosfilt(sg.butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
n=int(6.4*SR);y=np.zeros((n,2))
def dod(x,t,pan,a=1.):i=int(t*SR);x=x[:max(0,n-i)]*a;y[i:i+len(x),0]+=x*np.cos((pan+1)*np.pi/4);y[i:i+len(x),1]+=x*np.sin((pan+1)*np.pi/4)
for j,(t0,m) in enumerate(((.25,.8),(1.65,1.),(3.05,.9),(4.4,.65))):
    pan=(-.22,.18)[j%2];m_=int(1.1*SR);t=np.arange(m_)/SR;x=r.normal(0,1,m_)
    f=58*np.exp(-t*3.2)+36;dod(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.17)*np.minimum(1,t/.012),t0,pan,.95*m)            # stąpnięcie
    dod(B(60,240,x)*np.exp(-t/.10)*np.minimum(1,t/.01),t0,pan,.9*m)
    g=np.maximum(0,r.normal(0,1,m_));g=sg.sosfilt(sg.butter(1,28,'low',fs=SR,output='sos'),(g>2.6).astype(float))*34;dod(B(900,5200,r.normal(0,1,m_))*g*np.sin(np.pi*np.clip(t/.95,0,1))**.8,t0-.16,pan,.20*m)   # liście i drobne korzenie
    # drewno: seria tarć o rosnącym, a potem opadającym tempie
    u=0.;dl=r.uniform(.62,.9);b0=r.uniform(.92,1.1)
    while u<dl:
        q=u/dl;l=int(.10*SR);s=np.arange(l)/SR;h=sum(a*np.sin(2*np.pi*f_*b0*(1+.12*q)*s+p)*np.exp(-s/z) for f_,a,z,p in((104,1.,.045,0),(171,.85,.036,.5),(287,.5,.024,1.),(498,.24,.014,.2)));dod(h,t0+.42+u,-pan,.23*m*np.sin(np.pi*q)**.7*r.uniform(.6,1.1));u+=1/((12+17*np.sin(np.pi*q))*(1+r.normal(0,.08)))
x=y+.8*kolo(y.astype(np.float32),'hala');h=int(.4*SR);x*=10**(-27/20)/np.sqrt(np.convolve((x**2).mean(1),np.ones(h)/h,'same').max());k=int(.8*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**2;x=limit(x.astype(np.float32),.8);sf.write(f'{OUT}/chod.wav',x,SR);print('chod',round(len(x)/SR,1),'s')
