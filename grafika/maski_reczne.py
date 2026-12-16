import numpy as np,cv2,sys
H='/home/claude/render/hf/';OUT='/home/claude/render/maski/';F='/home/claude/render/full/'
def zap(n,R,G,B):
    a=np.stack([R,G,B],-1).astype(np.float32);a=cv2.resize(a,(480,270),interpolation=cv2.INTER_AREA);np.save(OUT+n+'.npy',np.clip(a,0,1))
def elipsa(sh,x,y,rx,ry,v):
    m=np.zeros(sh,np.float32);cv2.ellipse(m,(x,y),(rx,ry),0,0,360,float(v),-1);return m
def shire():
    im=cv2.imread(H+'shire.webp');h,w=im.shape[:2];b,g,r=[im[...,i].astype(np.float32) for i in range(3)];Y,X=np.mgrid[0:h,0:w]/np.array([h,w]).reshape(2,1,1)
    sky=((Y<.345)&(b>g*.97)&(b>120)).astype(np.float32);sky=cv2.erode(sky,np.ones((9,9)));sky=cv2.GaussianBlur(sky,(0,0),5)*(Y<.36)
    gr=((g>r*1.03)&(g>b*1.12)).astype(np.float32);gr=cv2.GaussianBlur(cv2.morphologyEx(gr,cv2.MORPH_CLOSE,np.ones((7,7))),(0,0),3)
    R=np.zeros((h,w),np.float32)
    for x,y,rx,ry,v in((85,250,155,150,.42),(1060,335,64,55,.25),(1565,190,235,160,.5),(1975,320,140,140,.42),(255,385,48,36,.15)):
        e=elipsa((h,w),x,y,rx,ry,1);R=np.maximum(R,e*v*np.clip(1.15-(np.arange(h)[:,None]-y+ry)/(2*ry)*.6,0,1)*(gr>.2))
    tr=np.clip((Y-.40)/.6,0,1);R=np.maximum(R,gr*(.05+.22*tr)*(Y>.36));dol=np.clip((Y-.80)/.16,0,1);R=np.maximum(R,dol*.62)
    for x,y,rx,ry in((360,800,130,150),(1570,760,180,190),(95,875,80,60)):R*=1-cv2.GaussianBlur(elipsa((h,w),x,y,rx,ry,1),(0,0),8)*np.clip(1.2-dol*1.2,0,1)
    zap('shire',cv2.GaussianBlur(R,(0,0),7),0*R,sky);cv2.imwrite(F+'shire.png',cv2.resize(im,(1600,900),interpolation=cv2.INTER_AREA))
def rohan():
    im=cv2.imread(H+'rohan.webp');h,w=im.shape[:2];m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(1650,512),(2047,533),255,-1);im=cv2.inpaint(im,m,7,cv2.INPAINT_TELEA);Y,X=np.mgrid[0:h,0:w].astype(np.float32);b=im[...,0].astype(np.float32);r=im[...,2].astype(np.float32)
    sky=((Y<300)&(b>r*.93)&(b>150)).astype(np.float32);sky*=((Y<150)|((Y<250)&((X>880)&(X<1100)))|((Y<170)&(X>1500))).astype(np.float32);sky[:,70:260]=0;sky=cv2.GaussianBlur(cv2.erode(sky,np.ones((15,15))),(0,0),10)
    R=np.clip((Y-590)/420,0,1)**1.2*.72;kam=np.zeros((h,w),np.float32)
    for x,y,rx,ry in((200,920,215,115),(510,975,90,50),(1735,1060,210,110),(470,1115,95,35),(1130,632,45,14),(1425,622,35,10)):kam=np.maximum(kam,elipsa((h,w),x,y,rx,ry,1))
    R*=1-cv2.GaussianBlur(kam,(0,0),9)
    ban=np.zeros((h,w),np.float32);cv2.fillPoly(ban,[np.array([(98,185),(242,200),(222,680),(86,668)])],1.0);ban*=(X>93);ban=cv2.GaussianBlur(ban,(0,0),5);R=np.maximum(R*(1-ban),ban*(.10+.55*np.clip((Y-200)/470,0,1)));pal=((X>55)&(X<94)&(Y>110)&(Y<870)).astype(np.float32);R*=1-pal
    zap('rohan',cv2.GaussianBlur(R,(0,0),4),0*R,sky);cv2.imwrite(F+'rohan.png',cv2.resize(im,(1600,900),interpolation=cv2.INTER_AREA))
def biblioteka():
    R=np.zeros((900,1600),np.float32)
    for x,y in((107,132),(60,205),(1099,155)):R=np.maximum(R,elipsa(R.shape,x,y,12,24,.22))
    zap('biblioteka',cv2.GaussianBlur(R,(0,0),4),0*R,0*R)
for f in(shire,rohan,biblioteka):f()
