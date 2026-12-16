"""Wybiela rendery scianek kostki (kostka.png, 6 x 200 px) i wyostrza pomaranczowe oczka. Uzycie: kostka_biala.py <katalog dodatkow>"""
import sys,pathlib,numpy as np
from PIL import Image
D=pathlib.Path(sys.argv[1]);a=np.asarray(Image.open(D/'kostka.png').convert('RGB')).astype(np.float32)/255;S=200
P={1:[(1,1)],2:[(0,0),(2,2)],3:[(0,0),(1,1),(2,2)],4:[(0,0),(2,0),(0,2),(2,2)],5:[(0,0),(2,0),(1,1),(0,2),(2,2)],6:[(0,0),(0,1),(0,2),(2,0),(2,1),(2,2)]}
y,x=np.mgrid[0:S,0:S]+.5;out=[]
for k in range(6):
    f=a[:,k*S:(k+1)*S];L=f@np.array([.3,.59,.11],np.float32);m=np.zeros((S,S),np.float32);rim=m.copy();cien=m.copy();hi=m.copy()
    for i,j in P[k+1]:
        cx,cy=50+50*i,50+50*j;r=np.hypot(x-cx,y-cy);m=np.maximum(m,np.clip(22.5-r,0,1));rim=np.maximum(rim,np.clip((r-17)/4,0,1)*(r<23))
        cien=np.maximum(cien,np.clip(1-(y-cy+21)/25,0,1)*(r<23));hi=np.maximum(hi,np.exp(-(((x-cx+7)/6)**2+((y-cy+8)/4.5)**2)))
    maska=np.zeros((S,S),bool)
    for i,j in P[k+1]:maska|=np.hypot(x-50-50*i,y-50-50*j)<27
    sr=np.median(L[~maska]);s=np.where(maska,1,L/sr)                       # cieniowanie kosci bez oczek
    b=np.clip(1-(1-s)*.75,0,1.06)[...,None]*np.array([.99,.985,.965],np.float32)
    o=np.array([1,.41,0],np.float32)*(1-.16*cien)[...,None];o=o*(1-.34*rim)[...,None]+np.array([1,.9,.7],np.float32)*(hi*.42)[...,None]
    out.append(b*(1-m[...,None])+o*m[...,None])
im=Image.fromarray((np.clip(np.hstack(out),0,1)*255+.5).astype('uint8'));im.save(D/'kostka.webp',quality=88,method=6);im.save('/tmp/k1.png');print('ok',(D/'kostka.webp').stat().st_size)
