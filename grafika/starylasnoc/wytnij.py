import os,cv2,numpy as np,time
im=cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../zrodla/starylas.webp'));H,W=im.shape[:2];D=np.load('gleb.npy');S=1.28
I=im.astype(np.float32)/255;b,g,r=I[...,0],I[...,1],I[...,2];L=.114*b+.587*g+.299*r
YY,XX=np.mgrid[0:H,0:W].astype(np.float32);YY/=S;XX/=S
def PL(*q):
    a=np.zeros((H,W),np.float32)
    for p in q:cv2.fillPoly(a,[np.array([(x*S,y*S) for x,y in p],np.int32)],1.0)
    return a
G=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
for x,y in((200,100),(300,150),(100,250),(40,150),(480,50),(480,90),(90,60),(280,30),(400,300),(600,100),(760,250),(900,150),(1000,150),(1200,400),(1130,60),(1400,100),(1430,200),(1500,300),(1400,300),(860,350),(950,350)):print((x,y),round(float(D[int(y*S),int(x*S)]),3),round(float(L[int(y*S),int(x*S)]),3))
import cv2.ximgproc as xp
Ig=np.clip(I,0,1)
def dop(a,r=14,e=3e-4):return np.clip(xp.guidedFilter(Ig,a.astype(np.float32),r,e),0,1)
# --- dąb
d=ss(.255,.30,D)*PL([(0,0),(560,0),(540,120),(470,200),(380,215),(345,300),(350,420),(350,500),(385,600),(520,650),(520,760),(0,760)])
d*=1-PL([(232,0),(345,0),(325,70),(300,112),(272,118),(262,60)])*0
d=dop(d);d=ss(.35,.75,d)
ciem=lambda t0,t1:1-ss(t0,t1,G(L,.6))
lisO=PL([(330,0),(790,0),(770,70),(700,130),(640,190),(560,150),(520,130),(505,200),(480,290),(430,280),(400,300),(360,230),(330,110)])*ciem(.095,.17)
lisO2=PL([(0,0),(140,0),(160,170),(120,310),(60,310),(60,230),(0,200)])*ciem(.05,.11)
dab=np.clip(np.maximum.reduce([d,lisO,lisO2]),0,1)
# --- wierzba: drewno, gałązki, zasłona
Rw=PL([(740,0),(1600,0),(1600,270),(1500,270),(1420,235),(1330,300),(1290,380),(1330,500),(1420,600),(1420,660),(1000,690),(860,690),(880,640),(1010,590),(1100,540),(1130,470),(1085,350),(1010,262),(900,238),(780,310),(770,290),(850,225),(790,215),(700,190),(740,110)])
w=ss(.225,.25,D)*Rw;w=dop(w,12);w=ss(.35,.75,w)
gal=PL([(690,170),(1010,90),(1600,0),(740,0),(740,110)])*ciem(.10,.17)*.0
gal2=(PL([(1140,0),(1600,0),(1600,260),(1500,330),(1300,300),(1240,120)])*ciem(.10,.165)*(D>.15))
ziel=ss(.006,.045,g-np.maximum(r*.97,b*1.12))
kor=PL([(655,190),(745,60),(780,40),(950,40),(1110,90),(1100,200),(1010,262),(935,290),(920,470),(905,560),(870,590),(845,560),(835,420),(800,470),(790,600),(770,640),(735,640),(725,480),(690,470),(655,330)],[(1150,150),(1215,170),(1215,260),(1170,280)])
zas=kor*np.maximum(ziel,ciem(.16,.24))*ss(.10,.15,D+.1*(YY<200))
w=w*(1-G(PL([(905,172),(1000,178),(1034,205),(1050,243),(1008,213),(905,203)]),3));wie=np.clip(np.maximum.reduce([w,gal2,zas]),0,1)
np.savez_compressed('alfy.npz',dab=(dab*255).astype(np.uint8),wie=(wie*255).astype(np.uint8),zas=(zas*255).astype(np.uint8),w=(w*255).astype(np.uint8))
def na(a,c=(120,60,20)):return np.clip(I*a[...,None]*255+np.array(c)*(1-a[...,None]),0,255).astype(np.uint8)
cv2.imwrite('w_dab.jpg',cv2.resize(na(dab)[:int(760*S),:int(820*S)],None,fx=.9,fy=.9,interpolation=cv2.INTER_AREA));cv2.imwrite('w_wie.jpg',cv2.resize(na(wie)[:int(720*S),int(640*S):],None,fx=.9,fy=.9,interpolation=cv2.INTER_AREA))
