"""Atlas żywych drzew: dąb, wierzba, trzy drzewa wędrujące, rzędy dalekiego lasu, witki wierzby, liściaste gałęzie; do każdego siatka z wagami kości."""
import numpy as np,cv2,json,math,base64
import drzewo as DR
from swiatlo import G,ss
KOSCI=dict(  # łańcuchy w jednostkach obrazu: (nazwa, rodzic, punkty, promień u nasady)
 dab=[('pien',None,[(225,655),(217,500),(215,350),(222,240)],85),
  ('l','pien',[(150,250),(85,185),(5,105),(-75,60),(-150,-20)],50),('s','pien',[(200,230),(195,110),(178,0),(172,-100),(165,-190)],48),
  ('t','pien',[(268,190),(284,90),(292,0),(302,-90),(312,-180)],36),('p','pien',[(280,232),(372,150),(470,98),(492,0),(530,-100),(565,-190)],42)],
 wie=[('pien',None,[(1205,625),(1200,490),(1190,380),(1180,315)],80),
  ('a','pien',[(1140,335),(1062,235),(1000,150),(915,100),(888,0),(872,-90),(855,-180)],40),('a2','a',[(905,78),(835,85),(790,50),(755,0),(730,-60)],14),
  ('b','pien',[(1085,295),(1010,236),(915,216),(850,225),(790,285)],24),('c','pien',[(1172,305),(1148,185),(1126,70),(1128,-20),(1118,-110),(1110,-190)],36),
  ('d','pien',[(1222,295),(1262,180),(1370,128),(1478,92),(1546,5),(1595,-80),(1640,-160)],36),('d2','d',[(1490,108),(1590,113),(1690,112)],10),
  ('e','pien',[(1250,315),(1322,262),(1372,210),(1468,200),(1535,245)],22)])
NOGI=[('n1','pien',[(1160,585),(1070,612),(985,650),(905,655)],40),('n2','pien',[(1175,600),(1130,650),(1100,685)],34),('n3','pien',[(1240,600),(1290,645),(1330,690)],38),('n4','pien',[(1265,585),(1340,620),(1400,665)],36)]
def kosci(L):
    """→ lista kości [rodzic, x, y] (głowa = oś obrotu), spis łańcuchów nazwa → numery kości"""
    K=[];C={}
    for n,r,P,_ in L:
        C[n]=[]
        for j,(x,y) in enumerate(P[:-1]):
            if j:p=C[n][-1]
            elif r is None:p=-1
            else:p=min(C[r],key=lambda b:math.hypot(*(np.array(sr[b])-(x,y))))
            K.append([p,x,y]);C[n].append(len(K)-1)
            if 'sr' not in dir():pass
            sr[len(K)-1]=((x+P[j+1][0])/2,(y+P[j+1][1])/2)
    return K,C
sr={}
def wagi(L,C,X,Y):
    """dla punktów (X,Y): dwie kości i waga drugiej; najbliższy łańcuch (odległość pomniejszona o grubość), płynne przejście wzdłuż łańcucha i przy nasadzie"""
    n=X.size;bd=np.full(n,1e9);A=np.zeros(n,int);B=np.zeros(n,int);Wg=np.zeros(n)
    for nm,r,P,gr in L:
        S=[math.dist(P[j],P[j+1]) for j in range(len(P)-1)];d0=np.full(n,1e9);tt=np.zeros(n);jj=np.zeros(n,int)
        for j,l in enumerate(S):
            dx,dy=(P[j+1][0]-P[j][0])/l,(P[j+1][1]-P[j][1])/l;a=(X-P[j][0])*dx+(Y-P[j][1])*dy;t=a/l;tc=np.clip(t,0,1)
            d=np.hypot(X-P[j][0]-tc*l*dx,Y-P[j][1]-tc*l*dy);m=d<d0;d0=np.where(m,d,d0);tt=np.where(m,tc,tt);jj=np.where(m,j,jj)
        d=d0-gr*(1-.5*(jj+tt)/len(S));m=d<bd;bd=np.where(m,d,bd);b=np.array(C[nm])
        a_=b[jj];w_=np.zeros(n);b_=a_.copy()
        kon=(tt>.6)&(jj<len(S)-1);b_=np.where(kon,b[np.minimum(jj+1,len(S)-1)],b_);w_=np.where(kon,(tt-.6)/.4*.5,w_)
        pocz=(tt<.4)&(jj>0);b_=np.where(pocz,b[np.maximum(jj-1,0)],b_);w_=np.where(pocz,(.4-tt)/.4*.5,w_)
        if r:
            pz=(jj==0)&(tt<.55);rod=KK[b[0]][0];b_=np.where(pz,rod,b_);w_=np.where(pz,ss(.55,0,tt)*1.0 if 0 else np.clip(1-tt/.55,0,1),w_)
        A=np.where(m,a_,A);B=np.where(m,b_,B);Wg=np.where(m,w_,Wg)
    return A,B,Wg
KK=None
def siatka(L,al,k,org,oczko):
    """siatka co „oczko” pikseli atlasu; kody wag: a,b,w (0–255) na wierzchołek, a=255 – pusty"""
    global KK
    sr.clear();KK,C=kosci(L);h,w=al.shape;nx,ny=int(math.ceil(w/oczko)),int(math.ceil(h/oczko));gx,gy=np.meshgrid(np.minimum(np.arange(nx+1)*oczko,w),np.minimum(np.arange(ny+1)*oczko,h))
    A,B,W=wagi(L,C,gx.ravel()/k+org[0],gy.ravel()/k+org[1])
    # wygładzenie: wektor wag na wszystkich kościach, kilka przejść uśredniania, potem dwie największe
    M=np.zeros((A.size,len(KK)),np.float32);i=np.arange(A.size);M[i,A]+=1-W;np.add.at(M,(i,B),W);M=M.reshape(ny+1,nx+1,-1)
    for _ in range(3):M=cv2.blur(M.reshape(ny+1,nx+1,-1),(3,3)) if M.shape[2]<=4 else np.dstack([cv2.blur(M[...,q],(3,3)) for q in range(M.shape[2])])
    M=M.reshape(A.size,-1);o=np.argsort(-M,1);A=o[:,0];B=o[:,1];W=M[i,B]/(M[i,A]+M[i,B]+1e-6)
    kom=cv2.dilate((al>.02).astype(np.uint8),np.ones((3,3)));uz=np.zeros((ny,nx),bool)
    for y in range(ny):
        for x in range(nx):uz[y,x]=kom[y*oczko:(y+1)*oczko,x*oczko:(x+1)*oczko].any()
    kod=np.dstack([A,B,np.round(W*255)]).astype(np.uint8).reshape(-1,3)
    return dict(k=[[int(p),round(x,1),round(y,1)] for p,x,y in KK],c=C,n=[nx,ny],o=oczko,w=base64.b64encode(kod.tobytes()).decode(),u=base64.b64encode(np.packbits(uz.ravel()).tobytes()).decode())
def witka(R,W=104,H=520,k=1.):
    """pojedyncza witka wierzby: cienka łodyga z bocznymi gałązkami, wąskie, zwisające liście, część srebrna od księżyca"""
    im=np.zeros((H,W,4),np.float32);kol=np.array([(.085,.108,.075),(.135,.168,.115),(.225,.265,.195),(.42,.46,.36)],np.float32);f=R.uniform(0,6);xs=lambda y:W/2+6*math.sin(y*.012+f)+2.4*math.sin(y*.037+f*2)
    def klad(q,c,al=1.):
        m=q.astype(np.float32)/255*al;im[...,:3]=im[...,:3]*(1-m[...,None])+np.array(c,np.float32)*m[...,None];im[...,3]=np.maximum(im[...,3],m)
    def lisc(x,y,a,l,w,c):
        u=np.linspace(0,1,9);g=w*np.sin(np.pi*np.clip(u*.95+.03,0,1))**.75;ka=a*(1-.55*u);px=x+np.cumsum(np.sin(ka))*l/9;py=y+np.cumsum(np.cos(ka))*l/9;Q=np.concatenate([np.stack([px-g,py],1),np.stack([px+g,py],1)[::-1]])
        y0,y1=max(0,int(Q[:,1].min())-2),min(H,int(Q[:,1].max())+3)
        if y1<=y0:return
        q=np.zeros((y1-y0,W),np.uint8);cv2.fillPoly(q,[((Q-[0,y0])*16).astype(np.int32)],255,cv2.LINE_AA,4);m=q.astype(np.float32)/255;b=im[y0:y1];b[...,:3]=b[...,:3]*(1-m[...,None])+np.array(c,np.float32)*m[...,None];b[...,3]=np.maximum(b[...,3],m)
    T=[(xs,0,H-20)]
    for _ in range(int(R.integers(2,5))):
        y0=R.uniform(.04,.6)*H;d=R.uniform(.22,.5)*H;z=R.choice([-1,1])*R.uniform(8,24);T.append(((lambda y0,d,z:lambda y:xs(y)+z*(1-math.exp(-(y-y0)/d*3)))(y0,d,z),y0,min(H-24,y0+d)))
    for g,(fx,ya,yb) in enumerate(T):
        q=np.zeros((H,W),np.uint8);P=np.array([(fx(y)*16,y*16) for y in np.arange(ya,yb,4)],np.int32);cv2.polylines(q,[P],False,255,1,cv2.LINE_AA,4);klad(q,(.09,.115,.085),.9)
    for g,(fx,ya,yb) in sorted(enumerate(T),key=lambda q:-q[0]):
        y=ya+R.uniform(0,8)
        while y<yb:
            t=(y-ya)/max(1,yb-ya);s_=1 if R.random()<.5 else -1;l=R.uniform(20,42)*(1-.4*t**2);jas=R.uniform(.72,1.12)*(.85 if g else 1);c=kol[int(R.choice(4,p=[.42,.34,.18,.06]))]*jas;lisc(fx(y),y,s_*abs(R.normal(.16,.16)),l,R.uniform(1.05,1.85),c);y+=R.uniform(2.6,7.5)
    a=im[...,3]*np.clip((H-np.arange(H,dtype=np.float32))/26,0,1)[:,None];return im[...,:3],a
OK=dict(dab=1.22,wie=1.18)
def kadr(c,a,o,k,x0,y0,x1,y1):
    """wycięcie do prostokąta w jednostkach obrazu"""
    X0,Y0=max(0,int((x0-o[0])*k)),max(0,int((y0-o[1])*k));X1,Y1=min(a.shape[1],int((x1-o[0])*k)),min(a.shape[0],int((y1-o[1])*k));return c[Y0:Y1,X0:X1],a[Y0:Y1,X0:X1],(o[0]+X0/k,o[1]+Y0/k)
def podstawa(a,k,o,sr_,lewa,prawa,y0,y1):
    """miękkie zniknięcie dołu pnia w poszyciu: dalej od pnia wyżej"""
    h,w=a.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);x=xx/k+o[0];y=yy/k+o[1];d=np.where(x<sr_,(sr_-x)/lewa,(x-sr_)/prawa);g=y1-(y1-y0)*np.clip(d,0,1.6)**1.5;n=cv2.resize(np.random.default_rng(3).random((h//9+2,w//9+2),np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*22-11;return a*(1-ss(-26,10,y-g+n))
def odb(L,s):return [(n,r,[(2*s-x,y) for x,y in P],g) for n,r,P,g in L]
if __name__=='__main__':
    import tlo
    A_=dict(DR._A);z=A_['zas'].astype(np.float32);A_['wieb']=np.maximum(A_['w'],np.where(z>0,0,A_['wie'])).astype(np.uint8);DR._A=A_;DR.PNIE['wie']['a']='wieb'
    R=np.random.default_rng(9);S=[]   # (nazwa, rgb, alfa, k, początek, łańcuchy, oczko)
    c,a,o,d=DR.zywe('dab',4,OK['dab'],gora=210);a=podstawa(a,OK['dab'],o,215,330,330,655,712);S.append(('dab',*kadr(c,a,o,OK['dab'],-70,-95,700,712),OK['dab'],KOSCI['dab'],34))
    c,a,o,d=DR.zywe('wie',5,OK['wie'],gora=210);a=podstawa(a,OK['wie'],o,1200,330,260,640,695);S.append(('wie',*kadr(c,a,o,OK['wie'],780,-95,1700,700),OK['wie'],KOSCI['wie'],34))
    ND=[('n1','pien',[(120,590),(70,640),(10,690)],40),('n2','pien',[(200,610),(195,650),(190,695)],36),('n3','pien',[(300,600),(350,650),(430,690)],40)]
    for nm,kt,z,k,og in(('w1','wie',12,.60,(0,0)),('w2','dab',17,.60,(0,0)),('w3','wie',31,.56,(1,0))):
        c,a,o,d=DR.zywe(kt,z,k,gora=470,lisc=1.35,marg=190);sx=1200 if kt=='wie' else 215;a=podstawa(a,k,o,sx,215 if kt=='wie' else 190,205 if kt=='wie' else 215,585 if kt=='wie' else 600,690)
        if kt=='dab':a=a*ss(0,46,np.arange(a.shape[1],dtype=np.float32)[None]/k+o[0]+np.where(np.arange(a.shape[0])[:,None]/k+o[1]<330,400,0))
        L=KOSCI[kt]+(NOGI if kt=='wie' else ND)
        if og[0]:c=c[:,::-1].copy();a=a[:,::-1].copy();o=(2*sx-(o[0]+a.shape[1]/k),o[1]);L=odb(L,sx)
        ys,xs=np.nonzero(a>.03);c,a=c[ys.min():ys.max()+1,xs.min():xs.max()+1],a[ys.min():ys.max()+1,xs.min():xs.max()+1];o=(o[0]+xs.min()/k,o[1]+ys.min()/k);S.append((nm,c,a,o,k,L,22))
    M={}
    for nm,c,a,o,k,L,oc in S:M[nm]=siatka(L,a,k,o,oc);M[nm].update(k_=k,o=[round(o[0],1),round(o[1],1)],oc=oc)
    bl=[(nm,c,a) for nm,c,a,*_ in S]
    for i in range(7):c,a=witka(np.random.default_rng(40+i),H=[470,520,430,500,380,540,450][i]);bl.append((f't{i}',c,a))
    import sowa
    for i in range(3):c,a=sowa.sowa(i);bl.append((f's{i}',c,a))
    for i,(z,n,w) in enumerate(((11,26,330),(12,20,430),(13,15,470))):a=cv2.resize(tlo.rzad(z,n,w),(1960,490),interpolation=cv2.INTER_AREA);bl.append((f'r{i}',np.ones((*a.shape,3),np.float32),a))
    # układanie na półkach
    bl.sort(key=lambda q:-q[2].shape[0]);WA=2048;x=y=hp=0;PR={}
    for nm,c,a in bl:
        h,w=a.shape
        if x+w+6>WA:x=0;y+=hp+6;hp=0
        PR[nm]=[x,y,w,h];x+=w+6;hp=max(hp,h)
    HA=y+hp;AT=np.zeros((HA,WA,4),np.uint8)
    for nm,c,a in bl:
        X,Y,w,h=PR[nm];m=(a<.02).astype(np.uint8);q=(np.clip(c,0,1)*255).astype(np.uint8);t=G(q*(a>.3)[...,None],6)/np.maximum(G((a>.3),6),1e-3)[...,None];q=np.where(m[...,None]>0,np.clip(t,0,255),q).astype(np.uint8);AT[Y:Y+h,X:X+w,:3]=q;AT[Y:Y+h,X:X+w,3]=(np.clip(a,0,1)*255+.5).astype(np.uint8)
    from PIL import Image
    Image.fromarray(cv2.cvtColor(AT,cv2.COLOR_BGRA2RGBA)).save('kraj-starylasnoc.webp',quality=80,method=6,alpha_quality=82);cv2.imwrite('atlas.png',AT);J=dict(r=PR,w=[WA,HA],s=M);json.dump(J,open('las.json','w'),separators=(',',':'));import os
    print(PR,WA,HA,os.path.getsize('kraj-starylasnoc.webp')//1024,'KB json',os.path.getsize('las.json')//1024)
    cv2.imwrite('/tmp/at.jpg',cv2.resize((AT[...,:3]*(AT[...,3:]/255.)+np.array([90,55,30])*(1-AT[...,3:]/255.)).astype(np.uint8),None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA))
