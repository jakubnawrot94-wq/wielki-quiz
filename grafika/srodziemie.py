"""Wspólny styl Śródziemia (3.30.0): obrazy z generatora (zrodla/*.webp, 2048×1152) → tło 1600×900 i maska ruchu.
Kompozycja jest rozsunięta w poziomie (DST), żeby to, co najważniejsze, stało w pasach widocznych obok planszy: x 0–150 i 1090–1283.
Użycie: python3 grafika/srodziemie.py <renders> <maski> [miejsca] [--podglad]   → potem zycie.py i wstaw.py --ren <renders> --maski <maski>
Współrzędne masek niżej: układ 1600×900 obrazu ŹRÓDŁOWEGO (przed rozsunięciem). Współrzędne w zycie.py: po rozsunięciu (pomaga funkcja dst(k,x))."""
import sys,pathlib,cv2,numpy as np
from scipy.interpolate import PchipInterpolator as PC
R=pathlib.Path(__file__).resolve().parent;W,H=1600,900
sys.path.insert(0,str(R))
DST=dict(   # (x w źródle, x w grze)
 rivendell=[(110,0),(440,330),(900,905),(1085,1125),(1230,1270),(1560,1600)],
 ithilien=[(0,0),(255,255),(560,645),(900,1070),(1130,1300),(1430,1600)],
 lorien=[(180,0),(420,240),(760,760),(980,1090),(1230,1340),(1490,1600)],
 moria=[(135,0),(290,155),(620,640),(960,1123),(1120,1283),(1437,1600)],
 mordor=[(0,0),(200,200),(900,880),(1130,1055),(1400,1325),(1600,1600)],
 bree=[(155,0),(330,175),(600,620),(880,1110),(1050,1280),(1370,1600)],
 przystanie=[(50,0),(220,170),(500,520),(781,951),(1190,1360),(1430,1600)],
 rohan=[(0,0),(190,190),(690,925),(1120,1355),(1365,1600)],
 starylas=[(150,0),(420,275),(700,660),(1000,980),(1219,1195),(1310,1290),(1600,1600)],
 isengard=[(20,0),(170,145),(800,790),(1190,1185),(1600,1600)],
 helmowy=[(35,0),(190,160),(488,650),(566,730),(785,1088),(907,1212),(1178,1440),(1400,1600)],
 puszcza=[(115,0),(400,285),(680,690),(890,1000),(1040,1172),(1130,1270),(1330,1440),(1520,1600)],
 emynmuil=[(0,0),(240,235),(630,612),(725,707),(930,905),(1230,1196),(1400,1370),(1600,1600)],
 bagna=[(30,0),(280,250),(700,650),(1000,935),(1270,1195),(1400,1335),(1600,1600)],
 gondor=[(0,0),(200,195),(690,790),(1065,1185),(1180,1300),(1480,1600)],
 shire=[(0,0),(1600,1600)])
def dst(k,x):p=np.array(DST[k],float);return float(PC(p[:,0],p[:,1])(x))
def rozsun(k,a,w=W,h=H):
    p=np.array(DST[k],float);X=PC(p[:,1],p[:,0])((np.arange(w)+.5)*W/w).astype(np.float32)*a.shape[1]/W-.5;Y=((np.arange(h)+.5)*a.shape[0]/h-.5).astype(np.float32);X=np.repeat(X[None],h,0);Y=np.repeat(Y[:,None],w,1)
    a=cv2.GaussianBlur(a,(0,0),.45) if a.shape[1]>w else a
    return cv2.remap(a,X,Y,cv2.INTER_CUBIC if a.ndim==3 and a.dtype==np.uint8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def E(x,y,rx,ry,m=.4):d=np.sqrt(((XX-x)/rx)**2+((YY-y)/ry)**2);return np.clip((1-d)/m,0,1)
def PL(*q):
    a=np.zeros((H,W),np.float32);cv2.fillPoly(a,[np.array(p,np.int32) for p in q],1.0);return a
GB=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def wiel(im,*P,m=0):a=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(a,[np.array(p,np.int32) for p in P],255);return cv2.dilate(a,np.ones((m,m),np.uint8)) if m else a
def klon(im,maska,zrodlo):   # wklejenie z dopasowaniem światła; zrodlo: obraz tej samej wielkości
    ys,xs=np.nonzero(maska);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;pad=cv2.copyMakeBorder(im,40,40,40,40,cv2.BORDER_REFLECT);c=((x0+x1)//2+40,(y0+y1)//2+40)
    return cv2.seamlessClone(zrodlo[y0:y1,x0:x1].copy(),pad,maska[y0:y1,x0:x1].copy(),c,cv2.NORMAL_CLONE)[40:-40,40:-40]
def przes(im,dx,dy=0):return cv2.warpAffine(im,np.float32([[1,0,-dx],[0,1,-dy]]),(im.shape[1],im.shape[0]),borderMode=cv2.BORDER_REFLECT)   # punkt (x,y) bierze się z (x+dx,y+dy)
def miek(a,s):return cv2.GaussianBlur(cv2.erode(a,np.ones((int(s*2)|1,)*2,np.uint8)).astype(np.float32)/255,(0,0),s)[...,None]
def isengard_uklad(im):
    """wieża z generatora stoi na środku (zasłoniłaby ją plansza): przesunięta w prawo, bez dźwigów; doły z ogniem wklejone nierozciągnięte"""
    o=im.copy();im=cv2.inpaint(im,wiel(im,[(320,508),(515,520),(515,534),(320,528)],[(362,488),(388,488),(388,618),(362,618)],m=5),7,cv2.INPAINT_TELEA)
    x=np.arange(2048);t=(x-480)%560;t=np.where(t<280,t,560-t)+940;q=im.copy();q[:,:]=im[np.minimum(np.arange(1152)+16,1151)][:,t]
    b=klon(im,wiel(im,[(470,752),(960,752),(975,810),(960,872),(470,872),(450,810)]),q);b=klon(b,wiel(im,[(455,694),(635,694),(640,765),(455,765)]),przes(b,190,8))
    p=PC([0,310,860,1330,1585],[0,310,1323,1793,2048]);X=np.interp(np.arange(2048),p(np.arange(1586)),np.arange(1586)).astype(np.float32);X=np.repeat(X[None],1152,0);Y=np.repeat(np.arange(1152,dtype=np.float32)[:,None],2048,1);w=cv2.remap(b,X,Y,cv2.INTER_CUBIC).astype(np.float32)
    for P,dx in(([(478,735),(700,735),(745,735),(965,770),(985,820),(960,868),(478,868),(455,810)],150),([(450,690),(640,690),(645,768),(450,768)],70)):
        a=miek(wiel(im,P),6);M=np.float32([[1,0,dx],[0,1,0]]);a=cv2.warpAffine(a,M,(2048,1152))[...,None];w=w*(1-a)+cv2.warpAffine(o,M,(2048,1152)).astype(np.float32)*a
    a=miek(wiel(im,[(1420,250),(1455,40),(1575,40),(1620,250),(1600,400),(1640,690),(1700,760),(1330,760),(1400,690),(1450,400)]),16);l=w.mean(2,keepdims=True);zar=np.clip((w[...,2:]-w[...,:1]-60)/60,0,1);c=(w*.88+l*np.array([.03,0,-.03],np.float32))*(1-zar)+w*zar;a=a*GB(np.clip((92-l[...,0])/26,0,1),1.2)[...,None];w=w*(1-a)+c*a
    return np.clip(w,0,255).astype(np.uint8)
def czytaj(k):
    im=cv2.imread(str(R/f"zrodla/{k}.webp"));sys.path.insert(0,str(R/"shire"))
    if k=="bree":     # drobiazgi z naszych czasów: kratka ściekowa i tabliczka
        m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([(318,1002),(428,1002),(432,1036),(314,1036)])],255);cv2.rectangle(m,(1338,738),(1378,786),255,-1);im=cv2.inpaint(im,m,7,cv2.INPAINT_TELEA)
    if k=="przystanie":   # zastygła mewa i jej cień (ptaki latają w grze)
        m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([(1638,240),(1672,190),(1722,190),(1722,308),(1640,280)])],255);m=cv2.dilate(m,np.ones((9,9)));im=cv2.inpaint(im,m,9,cv2.INPAINT_TELEA)
        m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([(292,886),(432,886),(432,948),(292,948)])],255);d=np.zeros_like(im);d[:]=im;pat=im[950:1012,440:580];d[886:948,292:432]=pat;a=GB(cv2.erode((m>0).astype(np.uint8),np.ones((15,15))),7)[...,None];im=np.clip(im*(1-a)+d*a,0,255).astype(np.uint8)
    if k=="isengard":im=isengard_uklad(im)
    if k=="bagna":im=klon(im,wiel(im,[(670,365),(775,365),(790,415),(775,465),(670,465),(655,415)]),przes(im,130))   # za duży ognik na niebie
    if k=="emynmuil":im=klon(im,wiel(im,[(128,720),(128,690),(165,636),(228,634),(262,700),(262,722)]),im[:,np.clip(np.arange(2048)+470,0,2047)])   # schodkowa piramida z generatora
    if k=="helmowy":   # krople deszczu w nieruchomym obrazie: jasne pionowe kreski (deszcz pada w grze)
        n=wiel(im,[(0,0),(2047,0),(2047,560),(1735,560),(1735,500),(1530,480),(1510,230),(1165,230),(1160,120),(1000,120),(975,440),(800,560),(560,540),(430,540),(400,660),(200,740),(200,420),(60,420),(60,740),(0,740)]);a=miek(n,4);g=im.astype(np.float32);b=cv2.erode(im,np.ones((1,7),np.uint8));b=cv2.dilate(b,np.ones((1,7),np.uint8)).astype(np.float32);b=GB(b,1.2)+(g-GB(g,1.2))*.15;im=np.clip(g*(1-a)+b*a,0,255).astype(np.uint8)
    if k=="starylas":  # liście zastygłe w powietrzu (spadają w grze)
        J=im.astype(np.int32);y=((J[...,2]>150)&(J[...,1]>120)&(J[...,2]-J[...,0]>70)).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(cv2.dilate(y,np.ones((3,3))),8);ob=wiel(im,[(450,330),(690,330),(700,420),(860,440),(880,680),(450,680)],[(1080,30),(1140,30),(1140,70),(1080,70)],[(1640,240),(1720,240),(1720,300),(1640,300)],[(1260,380),(1460,380),(1460,640),(1260,640)],[(1020,590),(1070,590),(1070,630),(1020,630)],[(580,350),(630,350),(630,390),(580,390)],[(670,150),(720,150),(720,215),(670,215)],[(560,240),(640,240),(640,330),(560,330)],[(1320,55),(1370,55),(1370,95),(1320,95)])
        m=np.zeros(im.shape[:2],np.uint8)
        for i in range(1,n):
            if st[i,4]<520:m[l==i]=255
        im=cv2.inpaint(im,cv2.dilate(m&ob,np.ones((5,5),np.uint8)),4,cv2.INPAINT_TELEA)
    if k=="rohan":
        m=np.zeros(im.shape[:2],np.uint8);cv2.rectangle(m,(1650,512),(2047,533),255,-1);im=cv2.inpaint(im,m,7,cv2.INPAINT_TELEA)
        from maluj import kuwahara
        J=im.astype(np.float32);P=kuwahara(J,5.2,.02);P=P*.92+J*.08;P=P+(P-GB(P,1.5))*.6;l=P.mean(2,keepdims=True)/255;P=P*(1+(l-.45)*np.array([-.12,.02,.12],np.float32));im=np.clip(P+(P-128)*.05,0,255).astype(np.uint8)
    return im
def kolory(im):q=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32);return q[...,0],q[...,1],q[...,2]
# --- maski: R wychylenie roślin i tkanin, G woda, B niebo
def rivendell(b,g,r):
    sky=PL([(170,40),(262,0),(1118,0),(1118,105),(1070,150),(985,222),(890,252),(835,272),(765,262),(662,222),(560,272),(505,205),(330,122),(170,96)])*(r-b<45)*(b>120);sky=GB(cv2.erode(sky,np.ones((17,17))),7)
    l=GB(((r-b>62)&(r>120)).astype(np.float32),2);Rm=np.zeros_like(b)
    for x,y,rx,ry,v in((130,85,170,140,.5),(385,185,110,75,.3),(505,240,60,45,.28),(450,528,85,65,.3),(932,220,70,60,.28),(1010,215,50,50,.24),(1265,410,70,55,.28),(1190,550,60,50,.24),(1480,90,240,120,.55),(1300,85,60,45,.3)):Rm=np.maximum(Rm,E(x,y,rx,ry)*v*l)
    d=np.clip((YY-690)/120,0,1);Rm=np.maximum(Rm,(GB(PL([(0,690),(230,740),(330,810),(330,900),(0,900)]),14)*d)*.45);Rm=np.maximum(Rm,GB(PL([(1500,680),(1600,600),(1600,900),(1520,900)]),12)*.35)
    w=GB(PL([(620,600),(700,602),(800,640),(990,655),(1100,660),(1110,700),(860,690),(680,668),(610,640)],[(975,655),(1320,655),(1330,706),(1110,700)]),4)*.55;return Rm,w,sky
def ithilien(b,g,r):
    sky=PL([(200,0),(1160,0),(1130,140),(1110,255),(1050,265),(935,170),(860,180),(750,190),(664,265),(440,300),(392,280),(372,160),(336,280),(268,262),(262,176),(190,100)])*(b>118)*(b>g*.93);sky=GB(cv2.erode(sky,np.ones((15,15))),7);z=GB(((g>b*1.12)&(g>40)).astype(np.float32),3);Rm=np.zeros_like(b)
    for x,y,rx,ry,v in((375,330,42,175,.34),(300,360,60,80,.3),(440,380,55,80,.3),(612,350,24,85,.3),(735,300,130,120,.36),(912,225,110,80,.34),(668,400,90,70,.28),(1290,150,190,170,.52),(1480,130,140,150,.5),(1150,250,50,120,.36)):Rm=np.maximum(Rm,E(x,y,rx,ry)*v*np.clip(1.15-(YY-y+ry)/(2*ry)*.7,0,1)*np.maximum(z,.6*(YY<y)))
    t=np.clip((YY-560)/330,0,1);Rm=np.maximum(Rm,z*t*.42);Rm=np.maximum(Rm,np.clip((YY-760)/110,0,1)*.58);kam=GB(np.maximum.reduce([E(1200,612,105,55,.1),E(1000,628,52,30,.1),E(1390,820,120,70,.1),E(340,545,40,35,.1)]),5);Rm*=1-kam
    return Rm,GB(PL([(655,575),(900,560),(1100,572),(1125,600),(1060,640),(900,646),(690,628),(640,600)]),5)*.6,sky
def lorien(b,g,r):
    l=GB(((r-b>38)&(r>70)&(YY<470)).astype(np.float32),4);Rm=l*(.16+.30*np.clip((260-YY)/260,0,1));pni=GB(PL([(1150,0),(1290,0),(1330,420),(1380,720),(1040,740),(1130,420)],[(120,0),(230,0),(250,560),(110,700),(70,560)]),6);Rm*=1-pni*.7
    tr=np.clip((YY-600)/250,0,1);Rm=np.maximum(Rm,tr*.40);kor=GB(PL([(1030,760),(1090,640),(1400,640),(1480,740)],[(0,700),(90,560),(320,560),(330,720)]),8);Rm*=1-kor*.8;return Rm,0*b,0*b
def moria(b,g,r):return 0*b,GB(PL([(0,720),(1600,720),(1600,900),(0,900)]),20)*.0,0*b
def mordor(b,g,r):
    sky=PL([(0,0),(1205,0),(1200,150),(1215,350),(1130,400),(900,400),(790,330),(560,290),(470,320),(300,440),(190,400),(180,260),(100,250),(60,330),(0,380)])+PL([(1345,0),(1600,0),(1600,380),(1430,400),(1390,300),(1360,330),(1330,150)]);sky=GB(cv2.erode(np.clip(sky,0,1),np.ones((29,29))),12);return 0*b,0*b,sky*.9
def bree(b,g,r):
    sky=PL([(190,0),(1235,0),(1130,90),(960,150),(890,120),(820,320),(700,290),(560,340),(480,330),(270,330),(200,120)]);sky=GB(cv2.erode(sky,np.ones((41,41))),12)*.8;Rm=np.zeros_like(b)
    for x,y,rx,ry,v in((250,545,75,70,.34),(690,560,55,60,.30),(1590,210,130,170,.22),(270,690,45,45,.3),(345,330,80,60,.14),(480,340,60,50,.14),(40,820,110,110,.4)):Rm=np.maximum(Rm,E(x,y,rx,ry)*v)
    return Rm,GB(PL([(370,650),(520,660),(1120,760),(1600,820),(1600,900),(360,900)]),14)*.22,sky
def przystanie(b,g,r):
    sky=PL([(215,0),(990,0),(900,180),(780,260),(790,400),(690,410),(640,540),(450,540),(420,330),(330,330),(225,240)])+PL([(1090,0),(1480,0),(1390,190),(1250,280),(1130,330),(1105,230)]);sky=GB(cv2.erode(np.clip(sky,0,1),np.ones((21,21))),10);Rm=np.zeros_like(b)
    for x,y,rx,ry,v in((20,300,60,75,.3),(245,360,60,35,.22),(1540,130,70,70,.24),(70,830,110,90,.45),(165,810,40,55,.4),(35,560,60,40,.3)):Rm=np.maximum(Rm,E(x,y,rx,ry)*v)
    zag=GB(PL([(925,205),(1100,240),(1100,360),(905,350)],[(840,265),(930,265),(925,360),(820,372)],[(900,360),(1130,382),(1118,480),(925,498)],[(800,385),(900,380),(900,460),(795,475)]),9);Rm=np.maximum(Rm,zag*.30)
    w=PL([(470,560),(620,530),(790,530),(800,600),(1130,612),(1180,560),(1600,560),(1600,700),(1240,655),(980,615),(640,612),(360,570)]);return Rm,GB(cv2.erode(w,np.ones((7,7))),5)*.8,sky
def starylas(b,g,r):
    z=GB(((g>b*1.10)&(g>38)).astype(np.float32),3);Rm=np.zeros_like(b);wis=GB(PL([(665,190),(950,60),(1100,90),(1040,250),(935,290),(925,570),(840,590),(780,640),(720,640),(690,470),(660,330)]),10);Rm=wis*.62*np.clip((YY-60)/420,.25,1)
    for x,y,rx,ry,v in((620,70,130,110,.24),(600,330,80,60,.24),(1500,60,130,110,.26),(1080,90,120,70,.30),(120,190,70,80,.18),(420,170,60,60,.18)):Rm=np.maximum(Rm,E(x,y,rx,ry)*v*z)
    dol=np.clip((YY-640)/200,0,1);kep=np.maximum.reduce([GB(PL([(0,640),(330,650),(420,760),(400,900),(0,900)]),14),GB(PL([(1140,600),(1600,560),(1600,740),(1300,720),(1150,690)]),12),GB(PL([(930,800),(1180,760),(1390,860),(1390,900),(930,900)]),12)*.7]);Rm=np.maximum(Rm,kep*z*(.18+.42*dol));dr=GB(PL([(1100,130),(1240,130),(1260,560),(1100,560)],[(170,120),(350,120),(350,640),(170,640)]),8);Rm*=1-dr*.85
    w=PL([(690,628),(770,585),(880,592),(905,640),(1060,655),(1230,712),(1600,735),(1600,900),(1390,860),(1180,790),(960,740),(780,690)]);return Rm,GB(cv2.erode(w,np.ones((9,9))),5)*.62,0*b
def isengard(b,g,r):
    sky=PL([(0,0),(1130,0),(1120,60),(1108,210),(1128,300),(1130,400),(900,440),(760,430),(560,400),(430,330),(330,320),(170,350),(160,280),(0,290)],[(1240,0),(1600,0),(1600,390),(1420,400),(1300,440),(1256,400),(1262,210),(1245,150)]);return 0*b,0*b,GB(cv2.erode(sky,np.ones((25,25))),11)*.9
def helmowy(b,g,r):
    sky=PL([(0,0),(780,0),(780,300),(700,330),(690,360),(560,340),(440,250),(330,232),(150,320),(0,315)],[(915,0),(1600,0),(1600,225),(1420,285),(1190,350),(1180,190),(912,180)]);sky=GB(cv2.erode(sky,np.ones((21,21))),9)*(1-E(527,152,60,60,.45));w=GB(PL([(380,700),(800,690),(1180,680),(1600,800),(1600,900),(60,900),(280,760)]),16)*.16;Rm=np.zeros_like(b)
    for x,y,rx,ry,v in((330,700,40,40,.30),(30,770,40,60,.34),(1510,740,45,90,.30),(1240,680,50,40,.24),(1460,540,60,60,.18)):Rm=np.maximum(Rm,E(x,y,rx,ry)*v)
    return Rm,w,sky
def puszcza(b,g,r):
    z=GB(((g>r*1.15)&(g>34)).astype(np.float32),3);Rm=np.zeros_like(b)
    for x,y,rx,ry,v in((640,330,90,70,.24),(620,110,90,60,.2),(870,60,90,70,.24),(1200,30,80,50,.24),(1520,230,70,70,.24)):Rm=np.maximum(Rm,E(x,y,rx,ry)*v*z)
    for x,y,rad in((262,246,118),(890,283,88),(462,442,40)):Rm=np.maximum(Rm,E(x,y,rad,rad,.8)*.13)
    kep=np.maximum.reduce([GB(PL([(0,660),(110,680),(310,730),(360,900),(0,900)]),12),GB(PL([(1150,650),(1330,620),(1600,600),(1600,900),(1200,900)]),14),GB(PL([(260,560),(350,560),(350,660),(260,660)]),8)*.6]);Rm=np.maximum(Rm,kep*z*(.16+.34*np.clip((YY-600)/280,0,1)));return Rm,0*b,0*b
def emynmuil(b,g,r):
    sky=PL([(195,0),(1600,0),(1600,280),(1400,340),(1240,360),(1200,300),(1130,310),(1000,330),(930,260),(960,140),(880,240),(860,400),(720,392),(650,362),(560,360),(530,330),(480,290),(400,200),(340,200),(300,280),(240,290),(195,160)]);kor=PL([(925,240),(980,190),(1050,120),(1220,115),(1330,160),(1400,290),(1310,340),(1130,320),(1000,340),(925,280)]);sky=GB(cv2.erode(sky,np.ones((17,17))),8)*(1-GB(kor,8))*(1-E(677,169,95,95,.4));Rm=GB(kor,10)*.34
    zl=GB(((r-b>-12)&(r>50)).astype(np.float32),3)*np.clip((YY-560)/60,0,1);Rm=np.maximum(Rm,zl*.40);Rm=np.maximum(Rm,E(1125,460,22,110)*.30);return Rm,0*b,sky
def bagna(b,g,r):
    sky=PL([(0,0),(1600,0),(1600,180),(1410,150),(1290,45),(1180,45),(1100,120),(1030,180),(950,200),(960,330),(800,360),(600,350),(380,330),(260,330),(270,190),(200,110),(120,110),(70,170),(130,230),(110,280),(0,290)]);sky=GB(cv2.erode(sky,np.ones((21,21))),10);Rm=np.zeros_like(b)
    kor=GB(PL([(960,190),(1080,140),(1160,60),(1330,70),(1420,140),(1340,210),(1590,180),(1600,260),(1500,360),(1340,370),(1240,330),(1120,390),(1100,320),(1000,300)]),9);Rm=kor*.30
    trz=GB(PL([(0,440),(200,460),(420,440),(560,500),(560,590),(0,600)]),12)*.42+GB(PL([(800,440),(1100,440),(1100,540),(790,520)]),10)*.40;Rm=np.maximum(Rm,trz*np.clip((600-YY)/110,0,1));Rm=np.maximum(Rm,GB(PL([(0,640),(260,700),(420,900),(0,900)],[(1100,640),(1600,520),(1600,900),(1050,900)]),16)*(.22+.36*np.clip((YY-650)/220,0,1)));Rm=np.maximum(Rm,GB(PL([(380,640),(1100,620),(1100,900),(380,900)]),16)*.16)
    w=PL([(560,520),(640,480),(690,470),(800,520),(1080,530),(1180,560),(1100,600),(760,600),(560,605)],[(0,610),(330,560),(540,580),(500,665),(240,670),(0,670)],[(430,450),(560,455),(560,470),(430,465)]);w=np.maximum(GB(cv2.erode(w,np.ones((9,9))),6)*.62,GB(((b>r*1.12)&(YY>650)&(b>50)).astype(np.float32),3)*.35);return Rm,w,sky
def gondor(b,g,r):
    sky=PL([(110,0),(1600,0),(1600,290),(1430,262),(1330,280),(1210,205),(1195,180),(1145,180),(1112,195),(1110,60),(1020,60),(1015,185),(960,180),(890,212),(820,252),(740,266),(500,370),(300,400),(170,400),(150,330),(60,260),(60,0)]);sky=GB(cv2.erode(sky,np.ones((19,19))),9);Rm=np.zeros_like(b)
    kw=GB(PL([(0,270),(90,255),(150,330),(195,400),(185,520),(90,560),(0,560)]),10);Rm=kw*.40;ch=GB(PL([(168,500),(210,500),(206,640),(172,640)]),5);Rm=np.maximum(Rm,ch*.34*np.clip((YY-505)/110,0,1))
    for x,y,rx,ry,v in((260,600,60,60,.2),(395,620,50,40,.2),(760,600,40,45,.12),(1020,620,40,45,.12),(1540,660,80,110,.42),(1230,660,60,40,.2)):Rm=np.maximum(Rm,E(x,y,rx,ry)*v)
    zl=np.clip((r-b-40)/50,0,1)*((YY>500)&(YY<650)&(XX<700));Rm=np.maximum(Rm,GB(zl,4)*.12);w=PL([(130,548),(330,515),(450,525),(440,545),(330,555),(150,565)],[(220,575),(360,565),(360,580),(220,590)],[(5,742),(60,715),(120,745),(170,735),(245,730),(230,750),(130,752)]);return Rm,GB(w,3)*.6,sky
def rohan(b,g,r):
    f=lambda a:cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA);import maski_reczne_rohan as q
    return q.maska(f)
def shire(b,g,r):
    mn=np.minimum(np.minimum(b,g),r);sky=((YY<150)&((b>g)&(b>150)|(mn>165))).astype(np.uint8);sky=cv2.morphologyEx(sky,cv2.MORPH_OPEN,np.ones((9,9),np.uint8));sky=GB(cv2.erode(sky,np.ones((9,9))),6)*np.clip((150-YY)/18,0,1)
    z=GB(((g>r*1.02)&(g>b*1.12)).astype(np.float32),3);Rm=np.zeros_like(b)
    for x,y,rx,ry,v in((793,95,115,95,.46),(1222,115,105,82,.48),(1436,112,95,68,.42),(370,165,32,25,.16),(548,150,32,30,.18),(1002,168,30,28,.16)):Rm=np.maximum(Rm,E(x,y,rx,ry)*v*np.clip(1.15-(YY-y+ry)/(2*ry)*.6,0,1))
    t=np.clip((YY-185)/500,0,1);Rm=np.maximum(Rm,z*(.05+.22*t)*(YY>185));dol=np.clip((YY-740)/120,0,1);Rm=np.maximum(Rm,dol*.6)
    dr=np.maximum.reduce([E(72,370,66,66,.1),E(1212,342,78,82,.1),E(785,350,86,88,.1),E(1390,297,26,24,.1),E(978,290,28,24,.1),E(137,332,18,22,.1),E(1138,308,18,28,.1),E(695,298,18,26,.1)]);return Rm*(1-GB(dr,3)),0*b,sky
if __name__=="__main__":
    a=[x for x in sys.argv[1:] if x[0]!="-"];ren,mas=map(pathlib.Path,a[:2]);T=a[2:] or list(DST)
    for k in T:
        im=czytaj(k);o=rozsun(k,im);cv2.imwrite(str(ren/f"{k}.png"),o);f=globals()[k](*kolory(im));m=rozsun(k,np.clip(np.dstack(f),0,1).astype(np.float32));np.save(mas/f"{k}.npy",cv2.resize(m,(480,270),interpolation=cv2.INTER_AREA))
        if "--podglad" in sys.argv:
            q=o.astype(np.float32)*.6;q[...,2]+=m[...,0]*230;q[...,0]+=m[...,1]*230;q[...,1]+=m[...,2]*90;v=o.copy();cv2.polylines(v,[np.array([(205,80),(1080,80),(1265,850),(15,850)])],True,(0,0,255),2);cv2.rectangle(v,(1283,75),(1588,887),(0,0,255),2);cv2.imwrite(str(ren/f"{k}-p.jpg"),np.hstack([v,np.clip(q,0,255).astype(np.uint8)]))
        print(k,flush=True)
