import numpy as np,cv2,sys
from scipy.interpolate import PchipInterpolator as PC
H='/home/claude/render/hf/';OUT='/home/claude/render/maski/';F='/home/claude/render/full/'
def zap(n,R,G,B):
    a=np.stack([R,G,B],-1).astype(np.float32);a=cv2.resize(a,(480,270),interpolation=cv2.INTER_AREA);np.save(OUT+n+'.npy',np.clip(a,0,1))
def elipsa(sh,x,y,rx,ry,v):
    m=np.zeros(sh,np.float32);cv2.ellipse(m,(x,y),(rx,ry),0,0,360,float(v),-1);return m
def shire():
    im=cv2.imread(H+'shire.webp');h,w=im.shape[:2];b,g,r=[im[...,i].astype(np.float32) for i in range(3)];Y,X=np.mgrid[0:h,0:w]/np.array([h,w]).reshape(2,1,1)
    sky=((Y<.345)&(b>g*.97)&(b>120)).astype(np.float32);sky=cv2.erode(sky,np.ones((9,9)));sky=cv2.GaussianBlur(sky,(0,0),5)*(Y<.36)
    gr=((g>r*1.03)&(g>b*1.12)).astype(np.float32);gr=cv2.GaussianBlur(cv2.morphologyEx(gr,cv2.MORPH_CLOSE,np.ones((7,7))),(0,0),3)
    R=np.zeros((h,w),np.float32)
    for x,y,rx,ry,v in((85,250,155,150,.42),(1060,335,64,55,.25),(1565,190,235,160,.5),(1975,320,140,140,.42),(255,385,48,36,.15)):
        e=elipsa((h,w),x,y,rx,ry,1);R=np.maximum(R,e*v*np.clip(1.15-(np.arange(h)[:,None]-y+ry)/(2*ry)*.6,0,1)*(gr>.2))
    tr=np.clip((Y-.40)/.6,0,1);R=np.maximum(R,gr*(.05+.22*tr)*(Y>.36));dol=np.clip((Y-.80)/.16,0,1);R=np.maximum(R,dol*.62)
    for x,y,rx,ry in((360,800,130,150),(1570,760,180,190),(95,875,80,60)):R*=1-cv2.GaussianBlur(elipsa((h,w),x,y,rx,ry,1),(0,0),8)*np.clip(1.2-dol*1.2,0,1)
    zap('shire',cv2.GaussianBlur(R,(0,0),7),0*R,sky);cv2.imwrite(F+'shire.png',cv2.resize(im,(1600,900),interpolation=cv2.INTER_AREA))
def rohan():
    im=cv2.imread(H+'rohan.webp');h,w=im.shape[:2];m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(1650,512),(2047,533),255,-1);im=cv2.inpaint(im,m,7,cv2.INPAINT_TELEA);Y,X=np.mgrid[0:h,0:w].astype(np.float32);b=im[...,0].astype(np.float32);r=im[...,2].astype(np.float32)
    sky=((Y<300)&(b>r*.93)&(b>150)).astype(np.float32);sky*=((Y<150)|((Y<250)&((X>880)&(X<1100)))|((Y<170)&(X>1500))).astype(np.float32);sky[:,70:260]=0;sky=cv2.GaussianBlur(cv2.erode(sky,np.ones((15,15))),(0,0),10)
    R=np.clip((Y-590)/420,0,1)**1.2*.72;kam=np.zeros((h,w),np.float32)
    for x,y,rx,ry in((200,920,215,115),(510,975,90,50),(1735,1060,210,110),(470,1115,95,35),(1130,632,45,14),(1425,622,35,10)):kam=np.maximum(kam,elipsa((h,w),x,y,rx,ry,1))
    R*=1-cv2.GaussianBlur(kam,(0,0),9)
    ban=np.zeros((h,w),np.float32);cv2.fillPoly(ban,[np.array([(98,185),(242,200),(222,680),(86,668)])],1.0);ban*=(X>93);ban=cv2.GaussianBlur(ban,(0,0),5);R=np.maximum(R*(1-ban),ban*(.10+.55*np.clip((Y-200)/470,0,1)));pal=((X>55)&(X<94)&(Y>110)&(Y<870)).astype(np.float32);R*=1-pal
    zap('rohan',cv2.GaussianBlur(R,(0,0),4),0*R,sky);cv2.imwrite(F+'rohan.png',cv2.resize(im,(1600,900),interpolation=cv2.INTER_AREA))
def biblioteka():
    R=np.zeros((900,1600),np.float32)
    for x,y in((107,132),(60,205),(1099,155)):R=np.maximum(R,elipsa(R.shape,x,y,12,24,.22))
    zap('biblioteka',cv2.GaussianBlur(R,(0,0),4),0*R,0*R)
def popraw_fantasy(im):
    """retusz i lekkie przeksztalcenie: smok mniejszy i przy krawedzi (widac go obok planszy), skala wyzsza"""
    h,w=im.shape[:2];m=np.zeros((h,w),np.uint8)
    for x,y,rx,ry in((1226,667,9,17),(1322,700,6,10),(1346,712,15,22),(1591,727,8,14),(1638,724,15,20),(1425,123,21,13),(1550,505,13,6),(1439,321,5,5)):cv2.ellipse(m,(x,y),(rx,ry),0,0,360,255,-1)
    im=cv2.inpaint(im,m,6,cv2.INPAINT_TELEA)
    # drugie skrzydlo bylo blade i przezroczyste
    s=np.zeros((h,w),np.float32);P=lambda q:np.array([[(a/2.5,130+b/2.5) for a,b in q]],np.float32)
    cv2.fillPoly(s,np.round(P([(600,384),(640,348),(700,308),(770,268),(856,224),(846,262),(820,322),(812,318),(786,306),(775,318),(760,300),(735,305),(745,325),(690,295),(655,290),(690,330),(690,375),(680,400),(668,500),(640,520),(612,470),(616,410),(640,384)])).astype(np.int32),1.0);s=cv2.GaussianBlur(s,(0,0),1.1)[...,None]
    f=im.astype(np.float32)/255;l=f.mean(2,keepdims=True);jas=np.clip((l-.42)/.2,0,1);f=f*(1-s*jas)+(f**1.5*np.array([.22,.43,.86]))*s*jas
    f=np.clip(f,0,1)
    # drzewo obok smoka: wycinamy je przed przeksztalceniem i wstawiamy proste
    x0,y0,x1,y1=330,600,560,830;wyc=(f[y0:y1,x0:x1]*255).astype(np.uint8);g=np.full(wyc.shape[:2],cv2.GC_BGD,np.uint8);E=lambda cx,cy,rx,ry,v:cv2.ellipse(g,(cx-x0,cy-y0),(rx,ry),0,0,360,v,-1)
    E(441,692,92,68,cv2.GC_PR_BGD);E(441,692,84,60,cv2.GC_PR_FGD);E(441,690,62,44,cv2.GC_FGD);cv2.rectangle(g,(420-x0,745-y0),(462-x0,812-y0),cv2.GC_PR_FGD,-1);cv2.line(g,(441-x0,740-y0),(441-x0,806-y0),cv2.GC_FGD,9)
    cv2.grabCut(wyc,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);al=((g==1)|(g==3)).astype(np.uint8);al=cv2.morphologyEx(al,cv2.MORPH_OPEN,np.ones((3,3)));n,lab,st,_=cv2.connectedComponentsWithStats(al);al=(lab==1+np.argmax(st[1:,4])).astype(np.float32)
    dz=np.zeros((h,w),np.uint8);dz[y0:y1,x0:x1]=cv2.dilate(al.astype(np.uint8),np.ones((13,13)))*255;q=cv2.inpaint((f*255).astype(np.uint8),dz,9,cv2.INPAINT_TELEA).astype(np.float32);sz=np.random.RandomState(3).normal(0,1,(h,w)).astype(np.float32);sz=cv2.GaussianBlur(sz,(0,0),5,sigmaY=2);sz/=sz.std()
    k=cv2.GaussianBlur((dz>0).astype(np.float32),(0,0),5)[...,None];f=np.clip((cv2.GaussianBlur(q,(0,0),7)*k+q*(1-k)+(sz*3.2)[...,None]*k)/255,0,1)
    Yi=PC([0,150,348,438,600,760,900,h],[0,150,460,600,718,812,900,h]);Xi=PC([0,223,560,1000,w],[0,360,650,1000,w])
    v,u=np.mgrid[0:h,0:w].astype(np.float32);S=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
    a=S(900,430,np.arange(h));W=S(600,235,np.arange(w));X=u+(Xi(np.arange(w))[None,:]-u)*a[:,None];Y=v+(Yi(np.arange(h))[:,None]-v)*W[None,:]
    o=np.clip(cv2.remap((f*255).astype(np.float32),X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)+.5,0,255).astype(np.uint8)
    sk=.95;t=cv2.resize(wyc,None,fx=sk,fy=sk,interpolation=cv2.INTER_AREA).astype(np.float32);al=cv2.GaussianBlur(cv2.resize(cv2.erode(al,np.ones((2,2))),t.shape[1::-1],interpolation=cv2.INTER_AREA),(0,0),.7)[...,None];X0=425-round((441-x0)*sk);Y0=797-round((808-y0)*sk);r=o[Y0:Y0+t.shape[0],X0:X0+t.shape[1]];r[:]=(t*al+r*(1-al)+.5).astype(np.uint8)
    return o
def fantasy():
    im=popraw_fantasy(cv2.imread(H+'fantasy.webp'));h,w=im.shape[:2];b,g,r=[im[...,i].astype(np.float32) for i in range(3)];Y,X=np.mgrid[0:h,0:w].astype(np.float32);PL=lambda q,v=1.:cv2.fillPoly(np.zeros((h,w),np.float32),[np.array(q,np.int32)],v);GB=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
    sky=PL([(0,0),(1480,0),(1430,30),(1380,70),(1345,200),(1260,200),(1180,240),(1160,370),(1088,405),(1000,420),(800,420),(670,400),(600,405),(500,325),(430,290),(300,285),(262,180),(245,120),(0,95)])+PL([(1640,0),(2048,0),(2048,310),(1990,315),(1890,330),(1860,270),(1790,215),(1740,145),(1690,135),(1640,105)]);sky=GB(cv2.erode(sky,np.ones((25,25))),9)
    gr=((g>r*1.02)&(g>b*1.15)).astype(np.float32);gr=GB(cv2.morphologyEx(gr,cv2.MORPH_CLOSE,np.ones((7,7))),3);R=np.zeros((h,w),np.float32)
    for x,y,rx,ry,v in((425,685,84,64,.34),(1018,620,56,46,.26),(1111,540,32,68,.22),(1482,576,58,48,.28),(1766,680,68,60,.34),(1946,722,118,122,.46),(8,275,40,34,.2)):
        e=GB(elipsa((h,w),x,y,rx,ry,1),5);R=np.maximum(R,e*v*np.clip(1.15-(Y-y+ry)/(2*ry)*.6,0,1)*(gr>.2))
    tr=np.clip((Y/h-.62)/.38,0,1);dol=np.clip((Y/h-.80)/.16,0,1);t=np.maximum(gr*(.04+.22*tr)*(Y>h*.62),dol*.6)
    bez=PL([(0,470),(300,470),(330,700),(460,900),(440,915),(0,880)]);bez=np.maximum(bez,PL([(1325,960),(1470,845),(1650,815),(1735,850),(1735,960),(1705,1152),(1325,1152)]))   # skala smoka, skrzynia
    for x,y,rx,ry in((600,918,95,36),(1840,955,125,48),(900,920,80,28),(1120,990,100,24),(980,1020,70,22),(1245,1105,150,50),(1315,820,62,36)):bez=np.maximum(bez,elipsa((h,w),x,y,rx,ry,1))
    R=np.maximum(R,t*(1-GB(bez,9)))
    for x0,x1,y0,y1 in((1552,1596,58,168),(1178,1212,366,460),(1322,1352,396,505),(1668,1704,400,515),(1844,1872,378,464)):   # choragwie
        e=((X>x0)&(X<x1)&(Y>y0)&(Y<y1)&(r>g*1.35)).astype(np.float32);R=np.maximum(R,GB(cv2.dilate(e,np.ones((5,5))),3)*(.05+.42*np.clip((Y-y0)/(y1-y0),0,1)))
    Z=lambda q:PL([(a*1.28,c*1.28) for a,c in q]);wo=Z([(592,612),(645,582),(690,604),(775,614),(900,630),(985,640),(1060,660),(1160,680),(1150,755),(1040,748),(960,738),(860,712),(700,688),(640,662),(597,652)])+Z([(1345,682),(1470,692),(1500,702),(1385,734),(1345,730)])+Z([(424,590),(432,562),(530,538),(600,522),(684,526),(692,533),(600,558),(470,598)])+Z([(500,506),(560,502),(630,480),(690,489),(640,498),(570,516)])
    wo*=(b>r*1.12)*(b>g*.86)
    for x,y,rx,ry in((1315,820,66,36),(1408,853,34,18),(1070,922,64,14)):wo*=1-elipsa((h,w),x,y,rx,ry,1)
    wo=GB(cv2.erode(cv2.morphologyEx(wo.astype(np.float32),cv2.MORPH_CLOSE,np.ones((11,11))),np.ones((7,7))),4)
    R*=1-wo;zap('fantasy',GB(R,5),wo,sky);cv2.imwrite(F+'fantasy.png',cv2.resize(im,(1600,900),interpolation=cv2.INTER_AREA))
for f in(shire,rohan,biblioteka,fantasy):
    if len(sys.argv)<2 or f.__name__ in sys.argv:f()   # z nazwami: tylko wybrane
