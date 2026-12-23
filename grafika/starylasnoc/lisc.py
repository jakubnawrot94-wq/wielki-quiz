"""Liście z obrazu Lórien: złoto oddzielone od pni i tła, zamienione na zieleń. im – obraz, L – jasność, m – maska liści."""
import os,cv2,numpy as np
from cv2 import GaussianBlur
G=lambda a,s:GaussianBlur(a.astype(np.float32),(0,0),s)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../zrodla/')
im=cv2.imread(R+'lorien.webp').astype(np.float32)/255;H,W=im.shape[:2]
b,g,r=im[...,0],im[...,1],im[...,2];L=.114*b+.587*g+.299*r
cz=(r-b)/(np.maximum(r,.06))           # złoto i brąz: r>>b; pień i tło: szare/niebieskie
zl=(r-b)
m=ss(.30,.52,cz)*ss(.035,.09,zl)
m=np.maximum(m,ss(.25,.6,G(m,2.2))*ss(.12,.3,cz)*.9)
yy=np.arange(H)[:,None];m=m*(1-ss(560,640,yy))
m=m.astype(np.float32)
def ziel(L,c=1.0):
    """złote liście → zieleń w świetle księżyca (BGR)"""
    X=[0,.10,.25,.45,.65,.85,1.0];K=np.array([(8,12,8),(15,27,15),(29,54,29),(50,91,49),(82,136,79),(118,174,112),(150,196,140)],np.float32)/255
    return np.dstack([np.interp(L,X,K[:,i]) for i in range(3)]).astype(np.float32)
