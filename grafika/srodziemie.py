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
def czytaj(k):
    im=cv2.imread(str(R/f"zrodla/{k}.webp"));sys.path.insert(0,str(R/"shire"))
    if k=="bree":     # drobiazgi z naszych czasów: kratka ściekowa i tabliczka
        m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([(318,1002),(428,1002),(432,1036),(314,1036)])],255);cv2.rectangle(m,(1338,738),(1378,786),255,-1);im=cv2.inpaint(im,m,7,cv2.INPAINT_TELEA)
    if k=="przystanie":   # zastygła mewa i jej cień (ptaki latają w grze)
        m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([(1638,240),(1672,190),(1722,190),(1722,308),(1640,280)])],255);m=cv2.dilate(m,np.ones((9,9)));im=cv2.inpaint(im,m,9,cv2.INPAINT_TELEA)
        m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([(292,886),(432,886),(432,948),(292,948)])],255);d=np.zeros_like(im);d[:]=im;pat=im[950:1012,440:580];d[886:948,292:432]=pat;a=GB(cv2.erode((m>0).astype(np.uint8),np.ones((15,15))),7)[...,None];im=np.clip(im*(1-a)+d*a,0,255).astype(np.uint8)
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
