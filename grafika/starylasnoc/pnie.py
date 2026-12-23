"""Dodatkowe stare drzewa i paprocie wycięte z obrazu Mrocznej Puszczy (ten sam styl), żeby zagęścić las. nocne(nazwa) → rgb w świetle księżyca, alfa, środek podstawy pnia."""
import os,cv2,numpy as np
from swiatlo import G,ss,zielona_noc,tony
im=cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../zrodla/puszcza.webp'))
P=dict(   # wielokąt „na pewno drzewo”, wielokąt „może drzewo” (piksele 2048×1152), podstawa pnia
 a=([[(405,20),(520,20),(530,330),(540,470),(515,560),(525,700),(470,740),(380,740),(330,690),(420,560),(450,470),(420,330)],[(530,420),(640,320),(715,250),(700,170),(712,175),(728,250),(700,320),(640,345),(560,450)]],[(385,0),(760,0),(760,340),(600,480),(560,560),(560,700),(640,790),(640,820),(280,790),(300,650),(400,520),(400,300)],(440,760)),
 b=([[(1050,400),(1150,440),(1180,520),(1185,680),(1210,740),(1000,740),(1045,650),(1045,540),(1040,440)],[(905,215),(935,300),(930,350),(960,385),(1040,420),(1050,450),(960,415),(910,365),(915,310),(890,230)]],[(860,170),(960,170),(960,330),(1000,360),(1010,180),(1200,180),(1215,500),(1220,650),(1260,780),(940,780),(1010,660),(1010,470),(900,400),(870,300)],(1105,755)),
 c=([[(1810,350),(1860,400),(1930,480),(1970,560),(1965,650),(1890,650),(1880,560),(1850,470)],[(1862,215),(1915,215),(1930,420),(1890,400)]],[(1790,320),(1840,0),(1960,0),(1960,380),(2030,480),(2047,690),(1860,690),(1850,560),(1790,380)],(1930,665)),
 d=([[(610,450),(660,440),(665,520),(650,620),(660,690),(600,690),(620,600)],[(660,500),(740,480),(820,480),(745,495),(670,520)]],[(560,340),(720,330),(700,450),(830,460),(830,500),(720,510),(690,560),(690,680),(720,740),(560,740),(590,600),(590,460)],(630,715)))
def bez_nici(a):   # pajęczyna i świecące kropki: usunięte cienkie jasne linie
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7));o=cv2.morphologyEx(a,cv2.MORPH_OPEN,k);d=(a.max(2).astype(int)-o.max(2)).clip(0);m=cv2.dilate((d>16).astype(np.uint8),np.ones((3,3)));return cv2.inpaint(a,m,4,cv2.INPAINT_TELEA)
def wytnij(n):
    if n[0]=='p':return paproc(n)
    pew,_,base=P[n];q=np.array([p for w in pew for p in w]);x0,y0=np.maximum(q.min(0)-60,0);x1,y1=q.max(0)+60;x1=min(x1,2048);a=im[y0:y1,x0:x1].copy();h,w=a.shape[:2];f=lambda L:cv2.fillPoly(np.zeros((h,w),np.uint8),[np.array(p)-[x0,y0] for p in L],1)
    a=bez_nici(a);m=np.full((h,w),cv2.GC_BGD,np.uint8);L=G(a.max(2),1.5);S=f(pew);M=cv2.dilate(S,np.ones((47,47),np.uint8));m[M>0]=np.where(L[M>0]<np.percentile(L[M>0],45),cv2.GC_PR_FGD,cv2.GC_PR_BGD);m[S>0]=cv2.GC_FGD
    b1,b2=np.zeros((1,65)),np.zeros((1,65));cv2.grabCut(a,m,None,b1,b2,6,cv2.GC_INIT_WITH_MASK);u=((m==1)|(m==3)).astype(np.uint8)
    k,l,st,_=cv2.connectedComponentsWithStats(u);u=np.isin(l,[i for i in range(1,k) if st[i,4]>900]).astype(np.float32);al=ss(.40,.66,G(u,4.2))*(1-ss(.40,.56,G(a.max(2)/255.,1.6)));y=np.arange(h)[:,None]+y0;return a.astype(np.float32)/255,al*(1-ss(base[1]-34,base[1]+16,y)),(base[0]-x0,base[1]-y0)
PAP=dict(p1=(0,850,440,1152),p2=(1476,800,2048,1090),p3=(320,730,480,850))
def paproc(n):
    """liście jaśniejsze od tła: przezroczystość z jasności"""
    x0,y0,x1,y1=PAP[n];a=im[y0:y1,x0:x1].astype(np.float32)/255;h,w=a.shape[:2];g=a[...,1];zi=np.clip((a[...,1]-np.maximum(a[...,0]*.92,a[...,2]))*5,0,1);l=ss(.16,.34,g)*zi;y,x=np.mgrid[0:h,0:w].astype(np.float32);b=np.minimum.reduce([x,w-x,y,h-y]);l=np.maximum(l,.8*ss(.2,.5,G(l,4)));return a,l*ss(0,26,b),(w//2,h-20)
def swoje(n,noc):
    """dąb (D) i wierzba (W) z tego samego obrazu, już nocne: dalsze drzewa z prawdziwą korą"""
    A=np.load('alfy.npz');h,w=noc.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32)/1.28
    if n=='D':a=A['dab']/255.*(1-ss(610,668,y+.06*abs(x-215)))*ss(2,40,x)*(1-ss(400,520,x)*ss(150,60,y));k=(0,0,700,680);b=(215,655)
    else:a=A['w']/255.*(1-ss(585,640,y+.10*abs(x-1200)))*(1-ss(1530,1590,x)*ss(330,200,y))*ss(852,930,x);k=(850,0,1600,670);b=(1200,632)
    k_,l,st,_=cv2.connectedComponentsWithStats((a>.3).astype(np.uint8));a=a*cv2.dilate((l==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((7,7)))   # bez oderwanych kawałków konarów
    a=a*ss(0,70,y);x0,y0,x1,y1=[int(v*1.28) for v in k];return noc[y0:y1,x0:x1].copy(),a[y0:y1,x0:x1].astype(np.float32),(b[0]*1.28-x0,b[1]*1.28-y0)
def nocne(n,noc=None):
    if n in 'DW':return swoje(n,noc)
    c,a,b=wytnij(n);d=cv2.distanceTransform((a>.4).astype(np.uint8),cv2.DIST_L2,5);D=G(np.sqrt(np.clip(d/60,0,1)),11)*.15 if n[0]!='p' else d*0   # pień zaokrąglony według odległości od brzegu
    o=tony(zielona_noc(c,D.astype(np.float32),amb=.60,ks=1.05));l=o.mean(2);l2=l+1.5*(l-G(l,7));o=o*np.clip(l2/(l+.02),.3,2.2)[...,None]*np.array([.80,1.0,1.02]);return np.clip(o,0,1).astype(np.float32),a.astype(np.float32),b   # wyraźniejsza kora, mniej błękitu
if __name__=='__main__':
    T=[]
    for n in list(P)+list(PAP):c,a,_=nocne(n);o=c*a[...,None]+np.array([.5,.2,.4])*(1-a[...,None]);s=420/o.shape[0];T.append(cv2.resize((np.clip(o,0,1)*255).astype(np.uint8),(int(o.shape[1]*s),420)))
    cv2.imwrite('/tmp/dr.jpg',np.vstack([np.hstack(T[:4]+[np.zeros((420,max(0,2100-sum(t.shape[1] for t in T[:4])),3),np.uint8)]),np.hstack(T[4:]+[np.zeros((420,max(0,2100-sum(t.shape[1] for t in T[4:])),3),np.uint8)])]) if sum(t.shape[1] for t in T[4:])<=2100 else np.hstack(T[:4]))
