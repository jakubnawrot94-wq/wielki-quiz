"""Niebo motywu „Zimowa stacyjka” jako tarcza wokół Gwiazdy Polarnej: gra obraca ją powoli za drzewami (AKTY.gwiazdozbior). python3 grafika/peron/tarcza.py <wynik>
Wynik: gwiazdy.npy (kolor do DODANIA na tło, 0–1), tarcza-peron.webp, gwiazdy.json (najjaśniejsze gwiazdy: promień, kąt, jasność, ciepła/zimna – do migotania)."""
import sys,os,json,math;import numpy as np,cv2;from PIL import Image
H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_+'/../noc',H_+'/../pociag'];import niebo as N;from barwy import agx
OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);R=json.load(open(H_+'/uklad.json'));f32=np.float32;PR=R['promien'];F=R['f'];W=2*PR
Y,X=np.mgrid[0:W,0:W].astype(f32);dx,dy=X+.5-PR,Y+.5-PR;ro=np.hypot(dx,dy);th=ro/F;s=np.sin(th)/np.maximum(ro,1e-3);D=np.stack([dx*s,dy*s,np.cos(th)],-1).astype(f32)      # biegun = oś z, odwzorowanie równokątne w promieniu
def kier(x,y):x-=R['biegun'][0];y-=R['biegun'][1];q=math.hypot(x,y);return np.array([x*math.sin(q/F)/q,y*math.sin(q/F)/q,math.cos(q/F)],f32)
P=(N.biegun(kier(20,470),kier(395,-40)),N.norm(kier(95,330)))
m,py,j,g=N.pas(D,P);c=(np.clip(g,0,1)**1.6*(.35+.65*j))[...,None];kol=N.H('#5f7cff')*(1-c)+N.H('#ffd9c8')*c;pl=np.clip(N.fbm(D,7,5,60)*2.8-.50,0,1)*g      # brzegi pasma chłodne, jądro ciepłe
o=(m[...,None]**1.15*kol*(1-.90*py[...,None])+pl[...,None]*N.H('#ff6fb4')*.55+(np.clip(N.fbm(D,5.2,5,71)*2.6-.55,0,1)*g)[...,None]*N.H('#59b8ff')*.35)*.30
o=o+(np.clip(N.fbm(D,2.1,5,90),0,1)[...,None]*N.H('#5a78d8')*.020)      # delikatna, nierówna poświata reszty nieba
def rz(D):q=np.arccos(np.clip(D[:,2],-1,1));r=q*F;n=np.maximum(np.hypot(D[:,0],D[:,1]),1e-6);return PR+D[:,0]/n*r,PR+D[:,1]/n*r,r<PR-6
L=N.gwiazdy(o,rz,430000,P,12,2.1,.62);b=np.maximum(o-.7,0);o=o+cv2.GaussianBlur(np.minimum(b,5),(0,0),3.2)*.55+cv2.GaussianBlur(np.minimum(b,5),(0,0),9)*.35
t0=N.H('#12234a')*1.;E=2**.55;dod=np.clip(agx((o+t0)*E)-agx(np.broadcast_to(t0*E,(1,1,3)).astype(f32)),0,1)*np.clip((PR-ro)/30,0,1)[...,None];np.save(OUT+'/gwiazdy.npy',dod.astype(np.float16))
Image.fromarray((dod*255+.5).astype(np.uint8)).save(OUT+'/tarcza-peron.webp','WEBP',quality=74,method=6);print('tarcza',W,os.path.getsize(OUT+'/tarcza-peron.webp')//1024,'kB, jasnych',len(L))
L.sort(key=lambda q:-q[2]);json.dump([[round(math.hypot(x-PR,y-PR),1),round(math.atan2(y-PR,x-PR),4),round(min(a,6)/6,2),int(dod[int(y),int(x),0]>dod[int(y),int(x),2])] for x,y,a in L[:150]],open(OUT+'/gwiazdy.json','w'))
