"""Punkty świecące na planszach (lampki w ramie, żarówki, gwiazdy) → grafika/plansze_zycie.json, współrzędne w promilach obrazka planszy.  python3 grafika/zycie_plansze.py"""
import glob,json,pathlib,math;import numpy as np,cv2
from scipy import ndimage as nd
from PIL import Image
R=pathlib.Path(__file__).resolve().parent;C=R.parent/"game"/"plansze";O={}
def im(k):a=np.asarray(Image.open(glob.glob(str(C/f"plansza-{k}.*"))[0]).convert("RGBA").resize((1280,1280),Image.LANCZOS)).astype(np.float32)/255;return a[...,:3],a[...,3]
def plamy(m,mi,mx):
    l,n=nd.label(m);A=nd.sum(m,l,range(1,n+1));P=nd.center_of_mass(m,l,range(1,n+1));return[(p[1]/1.28,p[0]/1.28) for a,p in zip(A,P) if mi<=a<=mx]
Y,X=np.mgrid[0:1280,0:1280];kr=np.minimum(np.minimum(X,1279-X),np.minimum(Y,1279-Y))
for k in("swieta","jarmark"):
    a,al=im(k);L=a.mean(2);m=(L>.80)&(a[...,0]>.93)&(a[...,2]>.55)&(kr<62)&(al>.9);O[k]=[[round(x),round(y)] for x,y in plamy(m,14,160)]
for k in("karnawal","teleturniej"):
    a,al=im(k);L=a.mean(2);m=(L>.86)&(a[...,2]>.6)&(kr<62)&(al>.9);P=plamy(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),40,900);P.sort(key=lambda p:math.atan2(p[1]-500,p[0]-500) if 0 else ((p[0] if p[1]<60 else 1000+p[1] if p[0]>940 else 3000-p[0] if p[1]>940 else 4000-p[1])));O[k]=[[round(x),round(y)] for x,y in P]
for k in("kosmos","kosmos2","kupala","lorien","nocne","sylwester"):
    a,al=im(k);L=a.mean(2);m=(L-cv2.GaussianBlur(L,(0,0),4)>.16)&(kr>70);rog=(np.minimum(X,1279-X)<250)&(np.minimum(Y,1279-Y)<250);m&=~rog;m&=(a.max(2)-a.min(2)<.30);P=plamy(m,3,60);P=[p for i,p in enumerate(P) if all(i==j or math.hypot(p[0]-q[0],p[1]-q[1])>15 for j,q in enumerate(P))];O[k]=[[round(x),round(y)] for x,y in P][:110]
print({k:len(v) for k,v in O.items()});(R/"plansze_zycie.json").write_text(json.dumps(O,separators=(",",":")))
