"""Plansza 3D: koło na środku, pionek (puste i pełne trójkąty), medaliony kategorii. python plansza_dodatki.py <katalog> [kolo pionek medale]"""
from plansza_kit import *
import cv2
OUT=sys.argv[1];CO=sys.argv[2:] or ['kolo','pionek','medale'];os.makedirs(OUT,exist_ok=True)
def klin(a0,a1,r0,r1,h,wyp,m,z=0,n=14,k=9):
    """trójkącik: wycinek koła z wypukłym wierzchem i zaokrąglonym brzegiem"""
    V=[];F=[];odst=.05*r1
    def pt(u,v):   # u: 0..1 kąt, v: 0..1 promień; margines stały od krawędzi
        r=r0+(r1-r0)*v;mg=min(.46,odst/max(r,1e-3)/(a1-a0));a=a0+(a1-a0)*(mg+(1-2*mg)*u);return r*math.cos(a),r*math.sin(a)
    for i in range(n+1):
        for j in range(k+1):
            u,v=i/n,j/k;x,y=pt(u,v);e=min(u,1-u,)*2*max(.25,v);e=min(e,(1-v)*1.6,v*2.2+.0);V.append((x,y,z+h+wyp*(1-(1-min(1,e*1.9))**2.2)))
    for i in range(n):
        for j in range(k):F.append((i*(k+1)+j,(i)*(k+1)+j+1,(i+1)*(k+1)+j+1,(i+1)*(k+1)+j))
    m0=len(V);R_=[(i,0) for i in range(n+1)]+[(n,j) for j in range(1,k+1)]+[(i,k) for i in range(n-1,-1,-1)]+[(0,j) for j in range(k-1,0,-1)];
    for i,j in R_:x,y,_=V[i*(k+1)+j];V.append((x,y,z))
    L=len(R_)
    for q in range(L):i,j=R_[q];i2,j2=R_[(q+1)%L];F.append((i*(k+1)+j,m0+q,m0+(q+1)%L,i2*(k+1)+j2))
    return one((np.array(V),F),m)
if 'kolo' in CO:
    K.reset(2);otoczenie(1.0);swiatla();kamera(6.2);one(cyl(2.98,2.98,.2,96),mat('#1a1024',.5));G=zloto('#ffd27a',.2)
    for k in range(6):a0=pi/2-(k+1)*pi/3;klin(a0,a0+pi/3,.3,2.86,.28,.26,emalia(KOL[k]),.1)
    for k in range(6):a=pi/2-k*pi/3;one(tube([(.3*math.cos(a),.3*math.sin(a),.42),(2.92*math.cos(a),2.92*math.sin(a),.36)],.075,10),G)
    one(torus(2.93,.12,128,14),G,(0,0,.34));one(torus(.78,.13,64,14),G,(0,0,.62));one(sph(.74,48,24,.62),mat('#fff6e0',.08,Coat_Weight=1,Subsurface_Weight=.2),(0,0,.5));zdjecie(420,64,OUT+'/kolo.png')
if 'pionek' in CO:
    from PIL import Image
    med=None
    for n in('pelny','pusty'):
        K.reset(1);otoczenie(1.0);swiatla(1.0,46,8);kamera(2.06);m=mat('#8a8a8a',.22,Coat_Weight=.8,Coat_Roughness=.05);b=MB();b.add(lathe(pro([(.80,.02),(.81,.2),(.845,.27),(.9,.29),(.965,.23),(1.0,.08),(1.0,-.2)],7),160),m);b.add(cyl(.86,.86,.02,96),mat('#8a8a8a' if n=='pelny' else '#4c4c4c',.6),True,(0,0,-.03))
        for i in range(6):a=pi/2-i*pi/3;b.add(box(.86,.05,.2,0),m,False,(.43*math.cos(a),.43*math.sin(a),-.02),(0,0,a))
        b.add(cyl(.12,.1,.24,40),m,True);b.obj(bevel=.012,seg=2)
        if n=='pelny':
            for i in range(6):a0=pi/2-(i+1)*pi/3;klin(a0,a0+pi/3,.1,.8,.13,.12,m,0)
        p=f'{OUT}/{n}.png';zdjecie(256,96,p);im=np.array(Image.open(p)).astype(np.float32);l=im[...,:3]@np.array([.3,.59,.11]);a=im[...,3]/255
        if med is None:med=np.median(l[a>.9])
        g=np.where(l<med,l/med*128,128+(l-med)/(255-med)*127);g=np.clip(g,0,255);Image.fromarray(np.dstack([g,g,g,a*255]).astype(np.uint8)).save(f'{OUT}/pionek-{n}.webp',quality=84,method=6)
if 'medale' in CO:
    for k in range(6):
        K.reset(3);otoczenie(1.0);swiatla();kamera(6.3);G=zloto('#ffd27a',.2);one(lathe(pro([(2.45,.1),(2.5,.42),(2.7,.56),(2.95,.42),(3.06,.1),(3.06,-.1)],7),128),G);b=[(2.52*f,.2+.5*(1-f**2.2)) for f in np.linspace(1,0,16)];one(lathe(b[::-1][::-1],96),emalia(KOL[k]));m=mat('#fffaf0',.22,Coat_Weight=1,Coat_Roughness=.04,Emission_Color='#fffaf0',Emission_Strength=.12);q=MB()
        for vf in ikona(k,3.75,.17):q.add(vf,m)
        q.obj((0,0,.74));zdjecie(256,64,f'{OUT}/medal{k}.png')
