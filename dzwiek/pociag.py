#!/usr/bin/env python3
"""Odgłosy motywu „Nocny pociąg” (3.37.0), wszystko z syntezy: wagon – stukot kół na złączach szyn, pomruk i cichy brzęk szkła (pętla 16 s); gwizd – daleki gwizd parowozu;
lyzeczka – mieszanie herbaty; przejazd – dzwonek na przejeździe, który nas mija (efekt Dopplera, z prawej na lewą, najbliżej po 4,4 s – tak jak latarnia za oknem).
Użycie: python3 dzwiek/pociag.py <katalog>   potem dzwiek/dodaj.py o:wagon=… j:gwizd=…"""
import sys,os,numpy as np,soundfile as sf
from scipy import signal as sg
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from silnik import kolo,glosn,limit
SR=48000;OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);r=np.random.RandomState(12)
L=16*SR;F=np.fft.rfftfreq(L,1/SR)
def szum(pkt,ziarno=0):
    q=np.random.RandomState(ziarno);a=np.interp(np.log2(np.maximum(F,18)),[np.log2(f) for f,_ in pkt],[d for _,d in pkt]);H=10**(a/20)/np.sqrt(np.maximum(F,18));o=np.stack([np.fft.irfft(np.fft.rfft(q.normal(0,1,L))*H,L) for _ in range(2)],1);return o/np.sqrt((o**2).mean())
def fala(okr,moc,q=1):R=np.random.RandomState(q);t=np.arange(L)/L*2*np.pi;return 1+moc*sum(np.sin(t*k+R.uniform(0,6.28))/len(okr) for k in okr)[:,None]
def mody(lista,dl):t=np.arange(int(dl*SR))/SR;return sum(a*np.sin(2*np.pi*f*t+p)*np.exp(-t/z) for f,a,z,p in lista)
def dodaj(y,x,i,g=1.,pan=0.):
    k=np.arange(i,i+len(x))%len(y);y[k,0]+=x*g*np.cos((pan+1)*np.pi/4);y[k,1]+=x*g*np.sin((pan+1)*np.pi/4)
def stuk(R,moc,dal):
    """uderzenie koła o złącze szyny: stal + pudło wagonu; dal 0..1 – dalszy wózek jest ciemniejszy"""
    n=int(.34*SR);t=np.arange(n)/SR;w=1+R.normal(0,.025)
    th=mody([(62*w,.55,.070,0),(96*w,.80,.060,.4),(148*w,.70,.045,1.),(236*w,.55,.034,.2),(395*w,.38,.022,0)],.34);st=mody([(820*w,.36,.014,0),(1310*w,.28,.011,.5),(1950*w,.17,.008,1.)],.34);sz=R.normal(0,1,n)*np.exp(-t/.009);sz=sg.lfilter(*sg.butter(1,[500,2600],'band',fs=SR),sz)*.55;x=th+(st+sz)*(1-.8*dal);x[:40]*=np.linspace(0,1,40);return x*moc
wag=np.zeros((L,2));szk=np.zeros((L,2));T=16/11      # złącze co 1,45 s
for k in range(11):
    for dt,m,d,p in((0,1.,0,.12),(.150,.86,0,.05),(.420,.80,.12,-.10),(.570,.72,.12,-.16),(.905,.30,.75,.35),(1.055,.26,.75,.32)):
        i=int(((k*T+dt)*SR)+r.normal(0,60))%L;dodaj(wag,stuk(r,m*r.uniform(.78,1.12),d),i,1,p)
        if d<.5 and r.rand()<.55:     # szkło cicho odpowiada na wstrząs
            f=r.uniform(2700,3500);dodaj(szk,mody([(f,1,.16,0),(f*1.72,.6,.10,1),(f*2.61,.35,.06,2)],.6)*r.uniform(.3,1),i+int(r.uniform(.004,.03)*SR),1,r.uniform(-.6,.6))
wag/=np.sqrt((wag**2).mean());szk/=np.sqrt((szk**2).mean())+1e-9
dud=szum([(18,-30),(32,-14),(55,-5),(95,0),(170,-4),(400,-20),(1500,-34),(20000,-70)],1)*fala((1,2,3,5),.30,2);tocz=szum([(18,-60),(150,-18),(420,-3),(900,0),(1800,-5),(4200,-16),(12000,-34),(20000,-50)],3)*fala((2,3,5,7),.35,4)
# kołysanie pudła: pomruk lekko faluje w rytmie złączy
t=np.arange(L)/SR;dud*=(1+.18*np.sin(2*np.pi*t/T*1.))[:,None];x=wag*.62+dud*.42+tocz*.17+szk*.032;x=np.fft.irfft(np.fft.rfft(x,axis=0)*(1/np.sqrt(1+(46/np.maximum(F,1))**6))[:,None],L,axis=0);x=np.tanh(x*.55)/.55;x=x*10**((-30-glosn(x.astype(np.float32)))/20);sf.write(OUT+'/wagon.wav',x,SR)
def zapisz(n,x,lufs=-26,kon=.6):
    h=int(.4*SR);m=np.sqrt(np.convolve((x**2).mean(1),np.ones(h)/h,'same').max());x=x*(10**(lufs/20)/m);k=int(.004*SR);x[:k]*=np.linspace(0,1,k)[:,None];k=int(kon*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**2;x=limit(x.astype(np.float32),.8);sf.write(f'{OUT}/{n}.wav',x,SR);print(n,round(len(x)/SR,1),'s')
# ---- gwizd: akord pięciu piszczałek, oddech pary, zjazd wysokości na końcu; długi, długi, krótki, długi
n=int(9.5*SR);t=np.arange(n)/SR;y=np.zeros(n)
for a,b in((.1,1.75),(2.35,3.85),(4.35,4.80),(5.15,7.2)):
    e=1/(1+np.exp(-(t-a-.10)/.035))*1/(1+np.exp((t-b)/.055));w=1-.055*np.exp(-np.maximum(t-a,0)/.09)-.05*np.clip((t-b+.16)/.3,0,1)**1.5+.0016*np.sin(2*np.pi*5.1*t)
    for f,g in((311.1,1.),(370.,.9),(466.2,.85),(554.4,.62),(622.3,.40)):ph=2*np.pi*np.cumsum(f*w)/SR;y+=e*g*(np.sin(ph)+.32*np.sin(2*ph+.4)+.13*np.sin(3*ph+1)+.05*np.sin(4*ph))
    q=sg.lfilter(*sg.butter(2,[420,1500],'band',fs=SR),r.normal(0,1,n));y+=e*q*1.1
y=sg.sosfilt(sg.butter(2,1500,'low',fs=SR,output='sos'),y);y=np.stack([y,np.roll(y,int(.004*SR))],1).astype(np.float32);p=np.concatenate([y,np.zeros((int(2.5*SR),2),np.float32)]);x=p*.35+.9*kolo(p,'katedra')*np.sqrt((y**2).mean())/np.sqrt((kolo(p,'katedra')**2).mean()+1e-12);zapisz('gwizd',x,kon=1.8)
# ---- łyżeczka w szklance: kilka obrotów, potem odłożenie na spodek
n=int(3.6*SR);y=np.zeros((n,2));tt=.08
for k in range(9):
    f=2380*(1+r.normal(0,.012));m=[(f,1,.12,0),(f*2.31,.55,.07,1),(f*3.62,.35,.045,2),(f*.5,.18,.05,0),(5900*(1+r.normal(0,.02)),.22,.02,.5)];dodaj(y,mody(m,.7),int(tt*SR),r.uniform(.35,1.)*(1-.05*k),.25*np.sin(k*2.2));tt+=r.uniform(.16,.25)
f=1740;dodaj(y,mody([(f,1,.09,0),(f*2.6,.6,.05,1),(f*4.3,.3,.03,2),(640,.4,.03,0)],.6),int((tt+.35)*SR),1.1,.1);dodaj(y,mody([(f*1.01,1,.07,0),(f*2.6,.5,.05,1)],.5),int((tt+.43)*SR),.4,.1)
y=y.astype(np.float32);zapisz('lyzeczka',y+.35*kolo(y,'pokoj'),-28)
# ---- dzwonek na przejeździe: źródło mija nas z prędkością ok. 20 m/s w odległości 7 m
n=int(9*SR);t=np.arange(n)/SR;v=20.;x0=(4.4-t)*v;d=np.sqrt(x0**2+7**2);ter=t-d/343.;ter-=ter[0];src=np.zeros(n+SR);u=0
while u<9.5:
    m=mody([(1046,1,.42,0),(1046*2.0,.45,.22,1),(1046*2.76,.55,.16,2),(1046*5.4,.25,.05,0),(523,.25,.3,0)],1.0);i=int(u*SR)
    if i+len(m)<len(src):src[i:i+len(m)]+=m*r.uniform(.85,1)
    u+=.36
s=np.interp(ter*SR,np.arange(len(src)),src)*7/d;pan=np.clip(x0/26,-1,1)*.8;y=np.stack([s*np.cos((pan+1)*np.pi/4),s*np.sin((pan+1)*np.pi/4)],1).astype(np.float32);y=sg.sosfilt(sg.butter(2,3800,'low',fs=SR,output='sos'),y,axis=0).astype(np.float32);zapisz('przejazd',y+.25*kolo(y,'plener'),-27,1.5)
