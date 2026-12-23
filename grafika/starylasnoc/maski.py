"""Maska ruchu dna lasu (paprocie, trawa, rzeka) w układzie gry: ta sama co w dziennym „Starym Lesie”, przesunięta jak obraz."""
import sys,os,numpy as np,cv2;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));os.makedirs('mas',exist_ok=True)
import srodziemie as Z,tlo as T
from swiatlo import ss
im=Z.czytaj('starylas');R,w,_=Z.starylas(*Z.kolory(im));g=ss(540,640,T.YY);f=lambda a:np.clip(T.z_obr(a),0,1)
pap=np.zeros((900,1600),np.float32)
R=f(R)*g*1.25;w=f(w)*ss(560,600,T.YY);np.save('mas/starylasnoc.npy',np.dstack([np.clip(R,0,1),w,0*w]).astype(np.float32))
cv2.imwrite('/tmp/ms.jpg',(np.dstack([w,0*w,np.clip(R,0,1)])*255).astype(np.uint8))
def gra(x,y):   # punkt obrazu → punkt gry
    r=int(min(899,y));return float(np.interp(x,T.MX[r],np.arange(1600)))
print([(round(gra(x,y)),y) for x,y in((660,600),(790,608),(860,640),(1010,665),(1180,712),(1400,770),(1560,830))],[(round(gra(x,y)),y) for x,y in((424,562),)])
