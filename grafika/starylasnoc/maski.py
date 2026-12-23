"""Maska ruchu dna lasu (paprocie, trawa, rzeka): ta sama co w dziennym „Starym Lesie”, tylko dolna część – górę porusza las.js."""
import sys,os,numpy as np
from swiatlo import ss,Z
YY=np.mgrid[0:900,0:1600][0];im=Z.czytaj('starylas');im=im[0] if isinstance(im,tuple) else im;R,w,_=Z.starylas(*Z.kolory(im));f=lambda a:np.clip(Z.rozsun('starylas',a.astype(np.float32)),0,1)
os.makedirs('mas',exist_ok=True);R=f(R)*ss(600,700,YY);w=f(w)*ss(590,640,YY);np.save('mas/starylasnoc.npy',np.dstack([np.clip(R,0,1),w,0*w]).astype(np.float32))
