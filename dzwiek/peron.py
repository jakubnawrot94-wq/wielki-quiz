#!/usr/bin/env python3
"""Odgłosy motywu „Stacyjka w lesie” (3.40.0), sama synteza: przyjazd – parowóz nadjeżdża, zamyka parę, hamuje i syczy; odjazd – gwizdek, pierwsze ciężkie suwy i coraz szybszy bieg w dal.
Suwy wypadają dokładnie wtedy, gdy na obrazie koło mija ćwierć obrotu: ruch i wymiary bierze z grafika/wbudowane/kraj-peron.json (te same liczby ma AKTY.peron). Użycie: python3 dzwiek/peron.py <katalog>, potem dzwiek/dodaj.py j:przyjazd=… j:odjazd=…"""
import sys,os,json,numpy as np,soundfile as sf
from scipy import signal as sg
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);from silnik import kolo,limit
SR=48000;OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);r=np.random.RandomState(40);K=json.load(open(H+'/../grafika/wbudowane/kraj-peron.json'));V=K['u']['ruch'];M=K['u']['tor']['skala'];R=K['s']['r']['kolod']*M;XS=-V['v0']*(V['tj']+V['th']/2)      # początek drogi względem miejsca postoju
bp=lambda x,a,b,o=2:sg.sosfilt(sg.butter(o,[a,b],'band',fs=SR,output='sos'),x);lp=lambda x,f,o=2:sg.sosfilt(sg.butter(o,f,fs=SR,output='sos'),x)
def mody(lista,dl):t=np.arange(int(dl*SR))/SR;return sum(a*np.sin(2*np.pi*f*t+p)*np.exp(-t/z) for f,a,z,p in lista)
def suw(sila,dl):
    """jeden wydech pary w komin: miękki „puf” z niskim uderzeniem"""
    n=int((dl+.12)*SR);t=np.arange(n)/SR;sz=r.normal(0,1,n);e=(1-np.exp(-t/.010))*np.exp(-t/(dl*.42));y=bp(sz,110,420)*2.6+bp(sz,420,1500)*(.85+.5*sila)+bp(sz,1500,4200)*.22*sila;y=y*e+np.sin(2*np.pi*(74*t-22*t*t))*np.exp(-t/.07)*.55*sila*(1-np.exp(-t/.006));return y*sila
def para(dl,a=.05,op=.5,f=(1500,7500)):n=int(dl*SR);t=np.arange(n)/SR;return (bp(r.normal(0,1,n),*f)*.5+bp(r.normal(0,1,n),500,1500)*.35)*(1-np.exp(-t/a))*np.exp(-t/op)
def dodaj(y,x,s,g=1.,pan=0.):i=int(s*SR);k=min(len(x),len(y)-i);p=(np.clip(pan,-1,1)+1)*np.pi/4;(k>0) and y.__setitem__(slice(i,i+k),y[i:i+k]+np.stack([x[:k]*np.cos(p),x[:k]*np.sin(p)],1)*g)
def suwy(X,t):      # chwile, w których koło mija ćwierć obrotu
    f=(X-XS)/R+.6;q=np.floor(f/(np.pi/2));return t[1:][np.diff(q)>0]
def zapisz(n,x,lufs,kon=.8,pocz=.004):
    h=int(.4*SR);m=np.sqrt(np.convolve((x**2).mean(1),np.ones(h)/h,'same').max());x=x*(10**(lufs/20)/m);k=int(pocz*SR);x[:k]*=np.linspace(0,1,k)[:,None];k=int(kon*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**2;x=limit(x.astype(np.float32),.8);sf.write(f'{OUT}/{n}.wav',x,SR);print(n,round(len(x)/SR,1),'s',flush=True)
def tocz(v,ziarno):      # pomruk toczenia, głośniejszy przy większej prędkości
    n=len(v);q=np.random.RandomState(ziarno);s=lp(q.normal(0,1,n),190)*3.2+bp(q.normal(0,1,n),200,900)*.42;return s*(v/150)**1.3
def zlacza(y,X,v,t,g):      # stuk wózków na złączach szyn (co 12 m)
    for o in(0,1.3,4.6,5.9,12.6,13.9,18.4,19.7):
        q=np.floor((X-XS-o*M)/(12*M));
        for s in t[1:][np.diff(q)>0]:
            a=np.interp(s,t,v)/150;dodaj(y,mody([(66,.7,.06,0),(112,.8,.05,.4),(190,.6,.035,1),(420,.3,.018,0),(980,.16,.010,0)],.3),s,g*min(1.1,a)*r.uniform(.7,1.1),r.uniform(-.25,.25))
# ---------------- przyjazd
DL=V['tj']+V['th'];n=int((DL+3.4)*SR);t=np.arange(n)/SR;u=np.clip(t-V['tj'],0,V['th']);X=np.where(t<V['tj'],XS+V['v0']*t,XS+V['v0']*(V['tj']+u-u*u/2/V['th']));v=np.gradient(X)*SR;v=np.maximum(v,0);y=np.zeros((n,2));pan=lambda s:np.clip((np.interp(s,t,X)+490)/900,-1,1)*.7
for i,s in enumerate(suwy(X,t)):
    pr=s<V['tj']+1.5;g=min(1,.25+s/3.2);dodaj(y,suw((.95 if pr else .30)*(1,.80,.92,.76)[i%4],.17 if pr else .15),s,g,pan(s))
b=tocz(v,3);y+=np.stack([b,np.roll(b,160)],1)*.30*np.minimum(1,.2+t/3)[:,None];zlacza(y,X,v,t,.55)
# hamulce: ciche, śpiewne tarcie klocków w ostatnich sekundach
a=(t>DL-3.6)*(t<DL);e=np.sin(np.pi*np.clip((t-DL+3.6)/3.6,0,1))**1.4;f=np.cumsum(1.0+.10*np.clip((DL-t)/3.6,0,1)+.004*np.sin(2*np.pi*5.2*t))/SR;h=sum(q*np.sin(2*np.pi*w*f+p) for w,q,p in((742,.6,0),(1118,.42,1),(1493,.20,2),(2230,.07,.5)))*(1+.35*lp(r.normal(0,1,n),14)*9);y+=(h*e*a*.10)[:,None]*np.array([.8,1.])+(bp(r.normal(0,1,n),900,3000)*e*a*.09)[:,None]
dodaj(y,mody([(58,1,.10,0),(96,.8,.07,1),(170,.5,.05,0)],.6),DL-.03,.5);dodaj(y,mody([(130,.6,.05,0),(310,.4,.03,0),(720,.2,.015,0)],.3),DL+.16,.5,.1);dodaj(y,para(3.0,.06,.75),DL+.12,1.15,.35);dodaj(y,para(1.4,.03,.35),DL+1.5,.40,.2)
s=y.astype(np.float32);zapisz('przyjazd',s+.42*kolo(s,'hala'),-23,1.2,.8)
# ---------------- odjazd
GW=V['gw'];n=int((GW+20.5)*SR);t=np.arange(n)/SR;w=np.maximum(t-GW,0);tv=V['vmax']/V['a'];X=np.where(w<tv,V['a']*w*w/2,V['a']*tv*tv/2+V['vmax']*(w-tv));v=np.gradient(X)*SR;y=np.zeros((n,2))
def gwizdek(dl):      # trzy zestrojone piszczałki i szum pary
    n=int((dl+.5)*SR);t=np.arange(n)/SR;e=(1-np.exp(-t/.045))*np.where(t<dl,1,np.exp(-(t-dl)/.11));gl=1-.045*np.exp(-t/.07)-.05*np.clip((t-dl)/.3,0,1);ph=np.cumsum(gl*(1+.0022*np.sin(2*np.pi*5.4*t)))/SR;y=sum(a*(np.sin(2*np.pi*f*ph+p)+.20*np.sin(4*np.pi*f*ph+p)) for f,a,p in((466.2,.62,0),(587.3,.55,1),(698.5,.50,2)));return (y*.45+bp(r.normal(0,1,n),700,3800)*.30)*e
dodaj(y,gwizdek(.34),.15,.62,.30);dodaj(y,gwizdek(.86),.72,.66,.30)
dodaj(y,mody([(70,1,.08,0),(140,.7,.05,1),(330,.3,.03,0)],.5),GW-.05,.6)
for i,s in enumerate(suwy(X+0*t,t)):
    d=s-GW;od=1/(1+max(0,np.interp(s,t,X)-250)/900);dodaj(y,suw((1.25,1.0,1.12,.96)[i%4]*(1.15 if d<6 else 1.),max(.14,.52-.055*d)),s,.98*od**.9,np.clip(.30+np.interp(s,t,X)/1500,-1,.85))
for k in range(5):dodaj(y,para(1.5,.05,.42),GW+.15+k*.72,.62*(1-.13*k),.4)
b=tocz(v,8);e=1/(1+np.maximum(0,X-900)/700);y+=np.stack([b,np.roll(b,200)],1)*(.20*e)[:,None]
for o in np.arange(8)*2.35+10:      # wagony mijają nas jeden po drugim
    pass
yy=np.zeros((n,2));zlacza(yy,X,v,t,.50);y+=yy*np.minimum(1,1/(1+np.maximum(0,X-1500)/600))[:,None]
# w dali robi się ciemniej
c=np.clip((t-GW-8)/11,0,1)[:,None]**.8;y=y*(1-c)+np.stack([lp(y[:,0],900,2),lp(y[:,1],900,2)],1)*c*1.0;y*=(1-.80*np.clip((t-GW-9)/11,0,1)**1.1)[:,None]
s=y.astype(np.float32);zapisz('odjazd',s+.50*kolo(s,'hala'),-22.5,3.0)
