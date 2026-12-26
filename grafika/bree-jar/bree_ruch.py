import sys; sys.path.insert(0,'robocze'); import numpy as np, OpenImageIO as o
from malarsko import wczytaj, rozmyj
p='robocze/nowe_tla/ruch-bree.webp'; M=wczytaj(p); B=np.pad(M[...,2],((12,0),(0,0)),'edge')[...,None]; B=np.clip((rozmyj(B,2.4)[12:,:,0]-.5)*2.1,0,1)*(np.arange(270)[:,None]<120); M[...,2]=B
s=o.ImageSpec(480,270,3,'uint8'); s.attribute('Compression','lossless'); X=o.ImageBuf(s); X.set_pixels(o.ROI(0,480,0,270,0,1,0,3),np.ascontiguousarray(np.clip(M,0,1),np.float32)); assert X.write(p); N=wczytaj(p); print('bezstratnie, roznica max', float(np.abs(N-np.round(np.clip(M,0,1)*255)/255).max()*255), 'niebo', round(float(B.mean())*100,1),'%')
