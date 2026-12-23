"""Cały dzienny „Stary Las” przemalowany na noc w świetle księżyca, z zachowaną zielenią (przyda się do innych nocnych wersji)."""
import sys,os,cv2,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));import srodziemie as Z
G=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
LU=np.array([.114,.587,.299],np.float32)
def zielona_noc(I,D,amb=.62,ks=1.0,kier=(.55,-.70,.46),faktura=1.0):
    lin=np.power(np.clip(I,0,1),2.0);L=lin@LU;osw=G(L,60)+.028;alb=lin/(osw[...,None]**.55)*.30;alb=np.minimum(alb,.9)
    l=alb@LU;zie=np.clip((lin[...,1]-np.maximum(lin[...,0],lin[...,2]*.80))/(L+.01),0,1)          # ile w tym miejscu zieleni/żółci
    zol=np.clip((lin[...,2]-lin[...,0]*1.6)/(L+.01),0,1)*np.clip(1-np.abs(lin[...,2]/(lin[...,1]+1e-4)-1.02)/.6,0,1)  # żółte liście → zieleń
    alb=alb*.86+l[...,None]*.14;z=np.maximum(ss(.02,.30,zie),zol)[...,None];alb=alb*(1-z)+(l[...,None]*np.array([.46,1.18,.66],np.float32))*z
    h=G(D,3)*620+faktura*(G(np.sqrt(L),1.1)*13+G(np.sqrt(L),3)*16);gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8
    n=np.dstack([-gx,-gy,np.ones_like(gx)]);n/=np.linalg.norm(n,axis=2,keepdims=True);k=np.array(kier,np.float32);k/=np.linalg.norm(k);nl=np.clip(n@k,0,1);rim=np.clip(1-n[...,2],0,1)**1.4*np.clip(n[...,0]*k[0]+n[...,1]*k[1],0,1)
    A=np.array([.80,.78,.52],np.float32);K=np.array([.88,.97,.78],np.float32)
    return alb*(A*amb*(.6+.4*np.clip(-n[...,1]*.5+.6,0,1))[...,None]+K*ks*(nl**1.5)[...,None])+K*rim[...,None]*.45*(.08+.9*alb.mean(2,keepdims=True))
def tony(o,e=1.0):o=np.clip(o*e,0,None);o=o/(1+.5*o);return np.clip(np.power(o,1/2.0),0,1)
def obraz():
    I=Z.czytaj('starylas');I=(I[0] if isinstance(I,tuple) else I).astype(np.float32)/255;D=np.load('gleb.npy');o=tony(zielona_noc(I,D))
    mg=np.array([.335,.375,.235],np.float32);d=np.clip((.30-D)/.26,0,1)[...,None]**1.1*.58;YY=np.mgrid[0:1152,0:2048][0][...,None]/1152.;d=d*(.45+.55*ss(.15,.55,YY)*(1-ss(.62,.8,YY)));o=o*(1-d)+mg*d;o[:6]=o[6:12][::-1];o[-6:]=o[-12:-6][::-1];o[:,:6]=o[:,6:12][:,::-1];o[:,-6:]=o[:,-12:-6][:,::-1];return o
