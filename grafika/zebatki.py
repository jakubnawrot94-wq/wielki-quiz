"""Składa arkusz zębatek dla motywu steampunk z wyniku warstwy.py: <kat>/zeb-steampunk.webp i wbudowane/maszyna.json.  python3 grafika/zebatki.py <kat>"""
import sys,json,math,pathlib;import numpy as np,cv2;from PIL import Image
K=pathlib.Path(sys.argv[1]);d=np.load(K/"_steam.npz");j=json.load(open(K/"_steam.json"));im=d["im"][...,::1].astype(np.float32);A=d["A"].astype(np.float32)/255;mp=d["mp"].astype(np.float32)/255;DX,DY=j["dx"],j["dy"]
tlo=cv2.cvtColor(cv2.resize(cv2.imread(str(K/"noc-steampunk.png")),(1600,900)),cv2.COLOR_BGR2RGB)
Z=[];x=y=wys=0;SZ=1120;L=[];przod=np.zeros((900,1600),np.float32)
for m,a in zip(j["zeby"],A):
    r=max(math.hypot(m[2],m[3]),math.hypot(m[4],m[5]));s=int(math.ceil(2.12*r*1.12/2)*2);k=s/2.12   # układ zębatki: [-1.06,1.06], y w górę
    M=np.array([[m[2]/k,m[4]/k,m[0]+DX-(m[2]+m[4])*1.06],[m[3]/k,m[5]/k,m[1]+DY-(m[3]+m[5])*1.06]],np.float32)
    a=cv2.GaussianBlur(a,(0,0),.7);al=a[...,None];kol=cv2.warpAffine(im*al,M,(s,s),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP);aa=np.clip(cv2.warpAffine(a,M,(s,s),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP),0,1);rgb=np.clip(kol/np.maximum(aa,.02)[...,None],0,255)
    if x+s>SZ:x=0;y+=wys+2;wys=0
    L.append((x,y,s,rgb,aa));Z.append(dict(m=[round(float(v),2) for v in m],s=[x,y,s]));x+=s+2;wys=max(wys,s)
    cv2.circle(przod,(int(m[0]),int(m[1])),int(r*1.05)+4,1.0,-1)
Hh=y+wys;S=np.zeros((Hh,2*SZ,4),np.float32)
for x,y,s,rgb,aa in L:
    S[y:y+s,x:x+s,:3]=rgb;S[y:y+s,x:x+s,3]=aa*255;c=cv2.GaussianBlur(aa,(0,0),s*.018+1.2);S[y:y+s,SZ+x:SZ+x+s,3]=c*255
F=mp[DY:DY+900,DX:DX+1600]*przod;F=np.where(F>.03,mp[DY:DY+900,DX:DX+1600],0);P=[];n,l,st,_=cv2.connectedComponentsWithStats((F>0).astype(np.uint8));kaw=[]
py=Hh+2;px=0;rz=0
for i in range(1,n):
    X,Y,w,h,ar=st[i]
    if ar<60 or Y>345:continue
    if px+w>2*SZ:px=0;py+=rz+2;rz=0
    a=np.where(l[Y:Y+h,X:X+w]==i,F[Y:Y+h,X:X+w],0);kaw.append((px,py,w,h,tlo[Y:Y+h,X:X+w],a));P.append([int(v) for v in(px,py,w,h,X,Y)]);px+=w+2;rz=max(rz,h)
O=np.zeros((py+rz,2*SZ,4),np.float32);O[:Hh]=S
for px,py,w,h,t,a in kaw:O[py:py+h,px:px+w,:3]=t;O[py:py+h,px:px+w,3]=a*255
Image.fromarray(np.clip(O,0,255).astype(np.uint8)).save(K/"zeb-steampunk.webp","WEBP",quality=82,alpha_quality=85,method=6)
W=[.055,-.072,.085,-.075,.06,-.072,.066,-.054,.058,-.13,.11]
for i,z in enumerate(Z):z["w"]=W[i%len(W)];z["f"]=0
json.dump(dict(k=Z,cx=SZ,p=P,t=[round(float(v),2) for v in j["tarcza"]]),open(pathlib.Path(__file__).parent/"wbudowane"/"maszyna.json","w"),separators=(",",":"));print(O.shape,(K/"zeb-steampunk.webp").stat().st_size,len(P),"kawałków przodu")
