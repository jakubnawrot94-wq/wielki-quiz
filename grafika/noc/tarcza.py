"""Gwiaździste niebo jako obracana tarcza (AKTY.gwiazdozbior w zycie.js) dla dowolnego motywu: python3 grafika/noc/tarcza.py <uklad.json> <klucz> <wynik>
uklad[klucz]: f – ogniskowa w px, biegun – Gwiazda Polarna w kadrze, promien, pas – dwa punkty kadru, przez które przechodzi Droga Mleczna, jadro, moc, kolory (brzeg, srodek, mgl, mgl2), ziarno, gest, jas, tlo.
Wynik: gwiazdy-<klucz>.webp, gwiazdy-<klucz>.npy (kolor do dodania na tło), gwiazdy-<klucz>.json (najjaśniejsze: promień, kąt, jasność, ciepła?)."""
import sys,os,json,math;import numpy as np,cv2;from PIL import Image
H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,H_+'/../pociag'];import niebo as N;from barwy import agx
R=json.load(open(sys.argv[1]))[sys.argv[2]];K,OUT=sys.argv[2:4];os.makedirs(OUT,exist_ok=True);f32=np.float32;PR=R['promien'];F=R['f'];W=2*PR;zi=R['ziarno']
Y,X=np.mgrid[0:W,0:W].astype(f32);dx,dy=X+.5-PR,Y+.5-PR;ro=np.hypot(dx,dy);th=ro/F;s=np.sin(th)/np.maximum(ro,1e-3);D=np.stack([dx*s,dy*s,np.cos(th)],-1).astype(f32)
def kier(p):x,y=p[0]-R['biegun'][0],p[1]-R['biegun'][1];q=math.hypot(x,y);return np.array([x*math.sin(q/F)/q,y*math.sin(q/F)/q,math.cos(q/F)],f32)
P=(N.biegun(kier(R['pas'][0]),kier(R['pas'][1])),N.norm(kier(R['jadro'])));m,py,j,g=N.pas(D,P);c=(np.clip(g,0,1)**1.6*(.35+.65*j))[...,None];kol=N.H(R['brzeg'])*(1-c)+N.H(R['srodek'])*c
pl=np.clip(N.fbm(D,7,5,60+zi)*2.8-.50,0,1)*g;p2=np.clip(N.fbm(D,5.2,5,71+zi)*2.6-.55,0,1)*g;dr=1+.55*N.fbm(D,22,4,5+zi)      # drobna ziarnistość: miliony słabych gwiazd
o=(m[...,None]**1.15*kol*(1-.92*py[...,None])*dr[...,None]+pl[...,None]*N.H(R['mgl'])*.55+p2[...,None]*N.H(R['mgl2'])*.40)*R['moc'];o=np.maximum(o,0)+np.clip(N.fbm(D,2.1,5,90+zi),0,1)[...,None]*N.H('#5a78d8')*.020
def rz(D):q=np.arccos(np.clip(D[:,2],-1,1));r=q*F;n=np.maximum(np.hypot(D[:,0],D[:,1]),1e-6);return PR+D[:,0]/n*r,PR+D[:,1]/n*r,r<PR-6
L=N.gwiazdy(o,rz,R['gest'],P,zi,R['jas'],.62);b=np.maximum(o-.7,0);o=o+cv2.GaussianBlur(np.minimum(b,5),(0,0),3.2)*.55+cv2.GaussianBlur(np.minimum(b,5),(0,0),9)*.35
t0=N.H(R['tlo']);E=2**.55;dod=np.clip(agx((o+t0)*E)-agx(np.broadcast_to(t0*E,(1,1,3)).astype(f32)),0,1)*np.clip((PR-ro)/30,0,1)[...,None];np.save(f'{OUT}/gwiazdy-{K}.npy',dod.astype(np.float16))
Image.fromarray((dod*255+.5).astype(np.uint8)).save(f'{OUT}/gwiazdy-{K}.webp','WEBP',quality=74,method=6);print(K,W,os.path.getsize(f'{OUT}/gwiazdy-{K}.webp')//1024,'kB, jasnych',len(L))
L.sort(key=lambda q:-q[2]);json.dump([[round(math.hypot(x-PR,y-PR),1),round(math.atan2(y-PR,x-PR),4),round(min(a,6)/6,2),int(dod[int(y),int(x),0]>dod[int(y),int(x),2])] for x,y,a in L[:90]],open(f'{OUT}/gwiazdy-{K}.json','w'))
