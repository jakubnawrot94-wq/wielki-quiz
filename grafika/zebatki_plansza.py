"""Obracające się zębatki w rogach plansz „steampunk” i „isengard” (3.29.0): czyste rogi planszy i wycięte koła na jednym arkuszu.
v/bin/python -W ignore grafika/zebatki_plansza.py <kat roboczy>  → game/plansze/zeby-<motyw>.<skrót>.webp, wpisy w plansze.json, wbudowane/zeby-plansza.json"""
import sys,os,io,json,math,hashlib,pathlib;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import plansza_motywy as pm,plansza_kit as pk,kit,bpy,numpy as np,cv2
from PIL import Image
KAT=pathlib.Path(sys.argv[1]);KAT.mkdir(exist_ok=True);R=pathlib.Path(__file__).resolve().parent;C=R.parent/"game"/"plansze";PX=1280;U_=PX/59
sp=json.loads((R/"plansze.json").read_text());L=[];org=pm.gear
def g(*a,**k):o=org(*a,**k);L.append(o);return o
pm.gear=g;DK=((.3,0,2.5,18),(3.3,2.4,1.45,12),(3.2,-2.35,1.55,13));opis=None
for k in("steampunk","isengard"):
    L.clear();pm.zrob(k);bpy.context.view_layer.update()
    for o in L:o.rotation_euler=(0,0,0)
    kam=[o for o in bpy.data.objects if o.type=="MESH" and abs(o.location.z-.7)<1e-4 and min(math.hypot(o.location.x-s.location.x,o.location.y-s.location.y) for s in L[::3])<.05];assert len(L)==12 and len(kam)==4,(len(L),len(kam))
    for o in L+kam:o.hide_render=True
    pk.zdjecie(PX,8,str(KAT/f"{k}-pusta.png"));print(k,"pusta",flush=True)
    KO=[];kam_=kit.S.camera;m0=kam_.location.copy();sk=kam_.data.ortho_scale;BX=9.6   # każde koło osobno, w zbliżeniu na swój róg
    for i,(a,b) in enumerate(((-1,1),(1,1),(1,-1),(-1,-1))):
        for j in range(3):
            for o in bpy.data.objects:
                if o.type in("MESH","CURVE","FONT"):o.hide_render=not(o is L[i*3+j] or j==0 and o is min(kam,key=lambda q:(q.location-L[i*3].location).length))
            kam_.location=(a*22.6,b*22.6,m0.z);kam_.data.ortho_scale=BX;pk.zdjecie(int(BX*U_*2),16,str(KAT/"_z.png"));KO.append(np.asarray(Image.open(KAT/"_z.png").convert("RGBA")))
    kam_.location=m0;kam_.data.ortho_scale=sk
    pusta=np.asarray(Image.open(KAT/f"{k}-pusta.png").convert("RGBA"));PB=176;S=[int(2*math.ceil(2*U_*r*1.05)) for _,_,r,_ in DK];A=np.zeros((PB+sum(S),max(4*PB,4*S[0]),4),np.uint8);op=dict(p=[],k=[])
    for i,(a,b) in enumerate(((-1,1),(1,1),(1,-1),(-1,-1))):
        x,y=a*22.6,b*22.6;kt=math.atan2(b,a);T=[];Y=PB
        for j,(d,t,r,n) in enumerate(DK):
            cx,cy=x+d*math.cos(kt+t),y+d*math.sin(kt+t);px,py=(cx+29.5)*U_,(29.5-cy)*U_;s=S[j];kz=KO[i*3+j].shape[0]/BX;M=np.float32([[kz/U_/2,0,(cx-x+BX/2)*kz-s/2*kz/U_/2],[0,kz/U_/2,(y+BX/2-cy)*kz-s/2*kz/U_/2]]);q=KO[i*3+j].astype(np.float32);q[...,:3]*=q[...,3:]/255;w=cv2.warpAffine(q,M,(s,s),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP);w[...,:3]/=np.maximum(w[...,3:]/255,.01);A[Y:Y+s,i*s:i*s+s]=np.clip(w,0,255).astype(np.uint8);T.append((px,py,r*1.05*U_,n,i*s,Y,s));Y+=s
        x0=int(min(p[0]-p[2] for p in T))-6;y0=int(min(p[1]-p[2] for p in T))-6;x0=min(max(x0,0),PX-PB);y0=min(max(y0,0),PX-PB);pt=pusta[y0:y0+PB,x0:x0+PB];A[:PB,i*PB:i*PB+PB]=pt;op["p"].append([i*PB,0,PB,x0,y0])
        # zazębienie: ząb pierwszego koła naprzeciw wrębu sąsiada (kąty w układzie ekranu)
        c=lambda n:-2*math.pi*.45/n;f0=0.0
        for j,(px,py,r,n,sx,sy,s) in enumerate(T):
            if j==0:f=0.0;w=1.0
            else:
                th=math.atan2(py-T[0][1],px-T[0][0]);n1=T[0][3];faza=((th-f0-c(n1))/(2*math.pi/n1))%1;w=-n1/n;f=th+math.pi-c(n)+(faza+.5)*(2*math.pi/n)
            op["k"].append([round(px,2),round(py,2),round(r,2),sx,sy,s,round(w,4),round(f%(2*math.pi),4)])
    m=io.BytesIO();im=Image.fromarray(A);im.save(m,"WEBP",quality=84,method=6,alpha_quality=90);m=m.getvalue();n_=f"zeby-{k}.{hashlib.sha256(m).hexdigest()[:8]}.webp"
    if f"zeby-{k}" in sp and (C/sp[f"zeby-{k}"][0]).exists():(C/sp[f"zeby-{k}"][0]).unlink()
    (C/n_).write_bytes(m);sp[f"zeby-{k}"]=[n_];im.save(KAT/f"zeby-{k}.png");print(k,A.shape,len(m),flush=True);opis=op
(R/"plansze.json").write_text(json.dumps(sp,separators=(",",":")));(R/"wbudowane"/"zeby-plansza.json").write_text(json.dumps(opis,separators=(",",":")));print("gotowe")
