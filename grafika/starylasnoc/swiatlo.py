# przemalowanie obrazu dziennego na noc: barwa bez światła dziennego + chłodny półmrok + światło księżyca z normalnych (głębia + faktura z jasności)
import os,cv2,numpy as np
import cv2.ximgproc as xp
G=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
AMB=np.array([.98,.60,.36],np.float32);KS=np.array([1.0,.86,.66],np.float32)   # BGR: półmrok i księżyc
def noc(I,D,kier=(.62,-.62,.48),amb=.50,ks=1.05,alfa=None,faktura=1.0,brzeg=.5):
    """I: BGR 0..1, D: głębia 0..1 (jasne = blisko); zwraca obraz nocny 0..1"""
    lin=np.power(np.clip(I,0,1),2.0);L=lin@np.array([.114,.587,.299],np.float32)
    osw=G(L,46)+.02;alb=lin/(osw[...,None]**.62)*.30            # zdejmujemy duże różnice światła dziennego
    alb=np.minimum(alb,.9);l=alb@np.array([.114,.587,.299],np.float32);alb=alb*.62+l[...,None]*.38   # noc odbiera kolor
    h=G(D,3)*620+faktura*(G(np.sqrt(L),1.1)*13+G(np.sqrt(L),3)*16)
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8
    n=np.dstack([-gx,-gy,np.full_like(gx,1.0)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
    k=np.array(kier,np.float32);k/=np.linalg.norm(k);nl=np.clip(n@k,0,1);rim=np.clip(1-n[...,2],0,1)**1.4*np.clip(n[...,0]*k[0]+n[...,1]*k[1],0,1)
    o=alb*(AMB*amb*(.55+.45*np.clip(-n[...,1]*.5+.6,0,1))[...,None]+KS*ks*(nl**1.6)[...,None])+KS*rim[...,None]*brzeg*(.10+.9*alb.mean(2,keepdims=True))*.55
    return o
def tony(o,eks=1.0):o=np.clip(o*eks,0,None);o=o/(1+.55*o);return np.clip(np.power(o,1/2.0),0,1)
if __name__=='__main__':
    im=cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../zrodla/starylas.webp'));I=im.astype(np.float32)/255;D=np.load('gleb.npy')
    o=tony(noc(I,D),1.0);cv2.imwrite('n_caly.jpg',cv2.resize((o*255).astype(np.uint8),(1600,900),interpolation=cv2.INTER_AREA));print(o.mean())
