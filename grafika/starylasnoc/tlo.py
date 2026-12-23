"""Niebo bez gwiazd (gwiazdy rysuje gra) i świecące grzybki."""
import numpy as np,cv2
from swiatlo import ss
W,H=1600,900
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def szum(s,z,okt=4):
    r=np.random.default_rng(z);o=0;a=1;su=0
    for i in range(okt):n=cv2.resize(r.random((max(2,int(H/s)+2),max(2,int(W/s)+2)),np.float32),(W,H),interpolation=cv2.INTER_CUBIC);o=o+n*a;su+=a;a*=.5;s=max(2,s/2)
    return o/su
def niebo():
    t=np.clip(YY/520,0,1)[...,None];c=np.array([.150,.070,.034])*(1-t)**1.3+np.array([.40,.285,.150])*t**1.7+np.array([.245,.135,.066])*(t*(1-t)*2.0)   # BGR
    gl=np.exp(-(((XX-1130)/520)**2+((YY-470)/250)**2))[...,None]*np.array([.20,.165,.10]);gl2=np.exp(-(((XX-120)/330)**2+((YY-520)/190)**2))[...,None]*np.array([.07,.055,.03])
    # Droga Mleczna: słaba smuga z drobnym szumem
    a=np.deg2rad(-38);u=(XX-760)*np.cos(a)+(YY-120)*np.sin(a);v=-(XX-760)*np.sin(a)+(YY-120)*np.cos(a);n=szum(120,3);n2=szum(46,4);mw=np.exp(-((v+60*(n-.5)*2)/92)**2)*(.45+1.1*np.clip(n2-.32,0,1))*(1-ss(250,480,YY));ciem=np.exp(-((v-14+90*(n2-.5))/26)**2)*.55
    mw=(mw*(1-ciem))[...,None]*np.array([.150,.118,.105]);return (c+gl+gl2+mw).astype(np.float32)
GRZ=[]   # miejsca podaje scena.py
def grzybki(o):
    """świecące grzybki przy ścieżce i nad rzeką (x, y podstawy, wielkość) oraz ich blask na mchu"""
    Z=6;R=np.random.default_rng(8);blask=np.zeros((H,W),np.float32)
    for x,y,sk in GRZ:blask+=np.exp(-(((XX-x)/(46*sk))**2+((YY-y+6*sk)/(26*sk))**2))*.50*sk
    o=o+(o*2.1+.045)*np.clip(blask,0,1.1)[...,None]*np.array([.74,.80,.30])
    for x,y,sk in GRZ:
        w,h=int(44*Z),int(52*Z);im=np.zeros((h,w,4),np.float32);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);xx=xx/Z-22;yy=yy/Z-46;n=R.uniform(-.12,.12)
        xs=xx-n*(-yy);tr=np.clip((2.7-.028*-yy+.9*np.exp(yy/3)-np.abs(xs))*Z*.5,0,1)*(yy<1)*(yy>-22);c=np.dstack([.62+.02*xs,.70+.02*xs,.55+.02*xs])*(.55+.45*np.clip(-yy/22,0,1))[...,None];im[...,:3]=c;im[...,3]=tr
        e=np.clip((1-np.sqrt((xs/13.5)**2+((yy+20)/13)**2))*13*Z*.5,0,1)*(yy<-19.2+1.6*np.cos(xs/9));l=np.clip(.62+.030*xs-.030*(yy+26),.35,1.15);kap=np.dstack([1.02*l,1.10*l,.62*l]);im[...,:3]=im[...,:3]*(1-e[...,None])+kap*e[...,None];im[...,3]=np.maximum(im[...,3],e)
        for q in range(8):a,b=R.uniform(-9,9),R.uniform(-31,-22);m=np.clip((R.uniform(.9,1.7)-np.hypot((xs-a),(yy-b)*1.2))*Z*.5,0,1)*e;im[...,:3]=im[...,:3]*(1-m[...,None])+np.array([.98,1.,.80])*m[...,None]
        M=np.float32([[sk/Z*.86,0,x-22*sk*.86],[0,sk/Z*.86,y-46*sk*.86]]);im[...,:3]*=im[...,3:];q=cv2.warpAffine(cv2.GaussianBlur(im,(0,0),Z/sk*.35),M,(W,H),flags=cv2.INTER_AREA);o=o*(1-q[...,3:])+q[...,:3]
    return o
