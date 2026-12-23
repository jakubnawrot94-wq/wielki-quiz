"""Tło „noc-starylasnoc”: niebo bez gwiazd, poświata nad lasem i dno lasu z obrazu (ścieżka, rzeka, paprocie) – bez drzew. Do tego maski ruchu (ruch-, zyc-)."""
import numpy as np,cv2
from scipy.interpolate import PchipInterpolator as PC
import drzewo as DR
from swiatlo import G,ss
W,H=1600,900;Q=1.28
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
# x w grze → x w obrazie; góra i dół inaczej, żeby środek mniej się rozciągał
GORA=PC([0,250,1010,1330,1600],[230,480,868,1195,1465]);DOL=PC([0,300,960,1300,1600],[110,390,905,1210,1520])
def mapa():
    x=np.arange(W,dtype=np.float32);g,d=GORA(x),DOL(x);t=ss(690,880,YY);return ((1-t)*g[None]+t*d[None]).astype(np.float32),YY.copy()
MX,MY=mapa()
def z_obr(a,q=Q):
    a=a.astype(np.float32);return cv2.remap(a,(MX+.5)*a.shape[1]/W-.5,(MY+.5)*a.shape[0]/H-.5,cv2.INTER_CUBIC if a.ndim==3 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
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
def dno():
    n=DR.nocny().copy();D=DR._D.copy();h,w=D.shape;yy=np.mgrid[0:h,0:w][0]/Q
    P=np.zeros((h,w),np.uint8);cv2.fillPoly(P,[(np.array([(682,500),(810,500),(806,600),(796,650),(720,650),(700,600)])*Q).astype(np.int32)],255);a=G(P/255.,9)[...,None]   # witka z obrazu zwisająca do wody: w grze rosną ruchome
    M=np.float32([[1,0,-112*Q],[0,1,-6*Q]]);n=n*(1-a)+cv2.warpAffine(n,M,(w,h),borderMode=cv2.BORDER_REPLICATE)*a;D=D*(1-a[...,0])+cv2.warpAffine(D,M,(w,h),borderMode=cv2.BORDER_REPLICATE)*a[...,0]
    m=ss(.105,.16,D)*ss(505,560,yy);return z_obr(n),z_obr(m),z_obr(D)
def rzad(z,n,wys,y0=0,gest=1.0):
    import math
    """rząd dalekiego lasu: same sylwetki sękatych drzew (kolor nadaje gra), pas 2400×360"""
    R=np.random.default_rng(z);WW,HH=2400,600;a=np.zeros((HH,WW),np.uint8)
    def gal(x,y,k,l,r,gl):
        m=max(3,int(l/7));f=R.uniform(0,6);P=[(x,y)]
        for i in range(m):k+=(math.cos(f+i*.9)*.16)+R.uniform(-.06,.06);x+=math.cos(k)*l/m;y+=math.sin(k)*l/m;P.append((x,y))
        for i in range(m):cv2.line(a,tuple(int(v*16) for v in P[i]),tuple(int(v*16) for v in P[i+1]),255,max(1,int(round(r*(1-.55*i/m)))),cv2.LINE_AA,4)
        if r<1.6 or gl>5:
            for _ in range(int(7*gest)):q=P[int(R.integers(len(P)))];cv2.ellipse(a,(int((q[0]+R.normal(0,8))*16),int((q[1]+R.normal(0,6))*16)),(int(R.uniform(2,5)*16),int(R.uniform(1,2.4)*16)),R.uniform(0,180),0,360,255,-1,cv2.LINE_AA,4)
            return
        for j in range(2 if R.random()<.7 else 3):q=P[-1] if j==0 else P[int(len(P)*R.uniform(.45,.95))];kk=k+(-1)**j*R.uniform(.25,.75);kk=math.atan2(math.sin(kk)-.12,math.cos(kk));gal(*q,kk,l*R.uniform(.6,.82),r*R.uniform(.58,.76),gl+1)
    xs=np.linspace(-40,WW+40,n)+R.normal(0,28,n)
    for x in xs:h=wys*R.uniform(.72,1.12);gal(x,HH-6,-math.pi/2+R.uniform(-.16,.16),h*.36,h*.062*R.uniform(.8,1.3),0)
    # podszycie
    p=np.array([[x,HH-34-13*math.sin(x*.011+z)-8*math.sin(x*.037+2*z)-5*math.sin(x*.11+z)-R.uniform(0,8)] for x in range(0,WW+8,8)]+[[WW,HH],[0,HH]]);cv2.fillPoly(a,[(p*16).astype(np.int32)],255,cv2.LINE_AA,4);return a.astype(np.float32)/255
GRZ=[(1246,648,1.0),(1228,662,.72),(1262,668,.6),(330,742,1.15),(356,756,.8),(312,758,.7),(1010,742,.95),(986,752,.7),(96,716,1.0),(120,726,.72),(1392,652,.9),(1414,660,.66),(640,672,.62),(655,676,.5)]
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
def tlo():
    n=niebo();g,m,D=dno();g=g*1.16;mg=np.array([.42,.325,.195])
    hor=ss(430,560,YY)*(1-ss(560,760,YY));t=n*(1-hor[...,None]*.35)+mg*hor[...,None]*.35;dal=np.clip(1-(D-.10)/.30,0,1)*.62   # dalsze dno znika we mgle
    g=g*(1-dal[...,None])+mg*.92*dal[...,None];o=grzybki(t*(1-m[...,None])+g*m[...,None]);o=o*(1-.42*np.clip(np.hypot((XX-800)/980,(YY-470)/640)-.45,0,1))[...,None];return np.clip(o+np.random.default_rng(1).normal(0,.0035,o.shape),0,1),m
if __name__=='__main__':
    o,m=tlo();cv2.imwrite('noc-tlo.png',(o*255+.5).astype(np.uint8));R=[rzad(11,26,330,0),rzad(12,19,430,0),rzad(13,14,520,0)];cv2.imwrite('rzedy.png',(np.vstack(R)*255).astype(np.uint8))
