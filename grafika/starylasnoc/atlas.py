"""Arkusz „Starego Lasu nocą” (3.44.1): cały nocny obraz lasu z prześwitami na niebo (jedna siatka z kośćmi), ulistnione gałęzie i sowa; do tego noc-tlo.png (niebo + dno lasu)."""
import sys,cv2,json,math,base64,os,numpy as np
import scena as S
from swiatlo import G,ss
W,H=1600,900;K=1.2;HO=660;OC=25      # HO: dokąd sięga ruchoma część obrazu, OC: oczko siatki
KOSCI=[  # nazwa, rodzic, punkty (układ gry), promień konaru, zasięg wpływu
 ('pien',None,[(112,640),(108,480),(105,330),(108,245)],78,40),('l','pien',[(70,240),(44,120),(22,0),(18,-80)],44,40),('p','pien',[(165,228),(250,150),(345,95),(372,0),(380,-80)],42,46),
 ('pien2',None,[(1182,600),(1165,450),(1118,340),(1128,290)],62,46),('a','pien2',[(1062,270),(1038,180),(960,140),(890,92),(878,0),(870,-80)],26,50),('a2','a',[(868,84),(790,80),(745,20)],12,36),
 ('b','pien2',[(1012,240),(920,215),(830,235),(765,290)],16,44),('c','pien2',[(1120,250),(1130,120),(1108,0),(1100,-80)],26,40),('d','pien2',[(1200,282),(1252,172),(1400,120),(1500,82),(1560,0),(1590,-80)],28,50),('e','pien2',[(1252,280),(1330,222),(1450,202),(1545,242)],18,46),
 ('m1',None,[(275,500),(288,330),(318,190)],34,40),('m1a','m1',[(345,330),(450,250),(545,208)],14,34),('m2',None,[(380,480),(402,310),(455,130)],26,36),('m3',None,[(975,540),(965,410),(925,300)],26,36),('m4',None,[(1348,470),(1335,340),(1320,230)],26,36),('m5',None,[(1490,450),(1480,330),(1478,235)],28,36)]
def kosci():
    B=[];C={};sr=[]
    for n,r,P,_,_ in KOSCI:
        C[n]=[]
        for j,(x,y) in enumerate(P[:-1]):
            p=C[n][-1] if j else(-1 if r is None else min(C[r],key=lambda b:math.dist(sr[b],(x,y))));B.append([p,x,y]);C[n].append(len(B)-1);sr.append(((x+P[j+1][0])/2,(y+P[j+1][1])/2))
    return B,C
def siatka(alfa,wit,lis):
    B,C=kosci();nx,ny=W//OC,math.ceil(HO/OC);gx,gy=np.meshgrid(np.arange(nx+1)*OC*1.,np.minimum(np.arange(ny+1)*OC,HO)*1.);X,Y=gx.ravel(),gy.ravel();n=X.size;M=np.zeros((n,len(B)),np.float32);SI=np.zeros(n)
    for nm,r,P,gr,zas in KOSCI:
        L=[math.dist(P[j],P[j+1]) for j in range(len(P)-1)];d0=np.full(n,1e9);tt=np.zeros(n);jj=np.zeros(n,int)
        for j,l in enumerate(L):
            dx,dy=(P[j+1][0]-P[j][0])/l,(P[j+1][1]-P[j][1])/l;t=np.clip(((X-P[j][0])*dx+(Y-P[j][1])*dy)/l,0,1);d=np.hypot(X-P[j][0]-t*l*dx,Y-P[j][1]-t*l*dy);m=d<d0;d0=np.where(m,d,d0);tt=np.where(m,t,tt);jj=np.where(m,j,jj)
        I=np.exp(-(np.maximum(0,d0-gr*(1-.5*(jj+tt)/len(L)))/zas)**2);b=np.array(C[nm]);i=np.arange(n);u=np.zeros(n);b2=b[jj].copy()
        k=(tt>.6)&(jj<len(L)-1);b2=np.where(k,b[np.minimum(jj+1,len(L)-1)],b2);u=np.where(k,(tt-.6)/.4*.5,u);k=(tt<.4)&(jj>0);b2=np.where(k,b[np.maximum(jj-1,0)],b2);u=np.where(k,(.4-tt)/.4*.5,u)
        if r:k=(jj==0)&(tt<.6);b2=np.where(k,B[b[0]][0],b2);u=np.where(k,1-tt/.6,u)
        np.add.at(M,(i,b[jj]),I**2*(1-u));np.add.at(M,(i,b2),I**2*u);SI+=I**2
    mx=np.minimum(1,np.sqrt(SI));M=M/np.maximum(SI,1e-6)[:,None]*mx[:,None]
    M=M.reshape(ny+1,nx+1,-1)
    for _ in range(2):M=np.dstack([cv2.blur(M[...,q],(3,3),borderType=cv2.BORDER_REPLICATE) for q in range(M.shape[2])])
    pin=((1-ss(470,600,gy))*ss(-1,60,gx)*ss(-1,60,W-gx))[...,None];M=(M*pin).reshape(n,-1);o=np.argsort(-M,1)[:,:4];w=np.take_along_axis(M,o,1)
    pr=lambda a:np.array([a[int(max(0,y-12)):int(y+13),int(max(0,x-12)):int(x+13)].mean() for x,y in zip(np.minimum(X,W-1),np.minimum(Y,H-1))])
    wz=pr(wit);fl=pr(lis)*(1-ss(520,600,Y));kod=np.concatenate([o,np.round(w*255),np.round(np.clip(wz,0,1)*255)[:,None],np.round(np.clip(fl,0,1)*255)[:,None]],1).astype(np.uint8)
    return dict(k=[[int(p),x,y] for p,x,y in B],c=C,n=[nx,ny],oc=OC,h=HO,K=K,w=base64.b64encode(kod.tobytes()).decode())
def zapis(bl):
    bl.sort(key=lambda q:-q[2].shape[0]);WA=2048;x=y=hp=0;PR={}
    for nm,c,a in bl:
        h,w=a.shape
        if x+w+6>WA:x=0;y+=hp+6;hp=0
        PR[nm]=[x,y,w,h];x+=w+6;hp=max(hp,h)
    HA=y+hp;AT=np.zeros((HA,WA,4),np.uint8)
    for nm,c,a in bl:
        X,Y,w,h=PR[nm];q=(np.clip(c,0,1)*255);p=(a>.3).astype(np.float32);t=G(q*p[...,None],6)/np.maximum(G(p,6),1e-3)[...,None];q=np.where((a<.02)[...,None],np.clip(t,0,255),q) if nm!='obr' else q;AT[Y:Y+h,X:X+w,:3]=q.astype(np.uint8);AT[Y:Y+h,X:X+w,3]=(np.clip(a,0,1)*255+.5).astype(np.uint8)
    return PR,WA,HA,AT
if __name__=='__main__':
    noc=S.noc2.obraz().astype(np.float32)
    n1=S.roz((noc*255).astype(np.uint8)).astype(np.float32)/255;g=S.przeswit(n1);n1,dod=S.zagesc(S.popraw(n1),noc);g=g*(1-dod);zie0=n1;n1=S.mrok(n1);f=int(W*K);nk=S.mrok(S.zagesc(S.popraw(S.roz((noc*255).astype(np.uint8),f,int(H*K)).astype(np.float32)/255),noc)[0])[:int(HO*K)]
    a=cv2.resize(1-g,(f,int(H*K)),interpolation=cv2.INTER_CUBIC)[:int(HO*K)];yy=np.arange(a.shape[0])[:,None]/K;a=np.clip(a,0,1)*(1-ss(592,652,yy))
    A=np.load('alfy.npz');wit=S.roz(A['zas']).astype(np.float32)/255*(1-S.roz(A['w']).astype(np.float32)/255);wit=G(wit*ss(170,330,S.YY)*(S.XX<930),7)
    zie=zie0[...,1]-np.maximum(zie0[...,0],zie0[...,2]);lis=G(ss(.03,.10,zie),9)
    bl=[('obr',nk,a)]+[('g'+k,*S.galaz(k)) for k in sorted({q[0] for q in S.GALEZIE})]
    import sowa
    for i in range(3):bl.append((f's{i}',*sowa.sowa(i)))
    PR,WA,HA,AT=zapis(bl);from PIL import Image
    Image.fromarray(cv2.cvtColor(AT,cv2.COLOR_BGRA2RGBA)).save('kraj-starylasnoc.webp',quality=82,method=6,alpha_quality=85);J=dict(r=PR,w=[WA,HA],o=siatka(a,wit,lis),g=[(*q[:6],round(q[6]*S.MROK,3),*q[7:]) for q in S.GALEZIE]);json.dump(J,open('las.json','w'),separators=(',',':'));print(WA,HA,os.path.getsize('kraj-starylasnoc.webp')//1024,'KB, dane',os.path.getsize('las.json')//1024,'KB')
    t=S.niebo();m=ss(430,520,S.YY)[...,None];cv2.imwrite('noc-tlo.png',(np.clip(S.grzybki(t*(1-m)+n1*m),0,1)*255+.5).astype(np.uint8))
