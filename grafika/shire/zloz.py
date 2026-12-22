"""Shire (3.30.0): malarska kompozycja z obrazu z generatora (zrodla/shire-generator.webp): całe norki w pasach widocznych obok planszy,
światło i chmury jak w Ithilien, filtr Kuwahary (maluj.py). Wynik: zrodla/shire.webp. Użycie: python3 grafika/shire/zloz.py"""
import cv2,numpy as np,pathlib,sys
R=pathlib.Path(__file__).resolve().parent.parent;sys.path.insert(0,str(R/'shire'));from maluj import kuwahara
K=1.28;W,H=2048,1152
S=cv2.imread(str(R/'zrodla/shire-generator.webp')).astype(np.float32)
rs=np.random.RandomState(5)
def szum(sk,seed):
    r=np.random.RandomState(seed).rand(int(H/sk)+3,int(W/sk)+3).astype(np.float32);return cv2.resize(r,(W,H),interpolation=cv2.INTER_CUBIC)-.5
N=szum(60,1)*1.0+szum(22,2)*.6+szum(8,3)*.4
def warstwa(s,ox,oy,flip=False,x0=0,x1=1600):
    """obraz źródłowy w skali s, źródłowy punkt (0,0) trafia w (ox,oy) [układ 1600]; odbicie w poziomie wokół własnej osi; poza obrazem odbicie lustrzane"""
    M=np.array([[(-s if flip else s),0,(ox+(1600*s if flip else 0))*K],[0,s,oy*K]],np.float32)
    return cv2.warpAffine(S,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def maska(P,f=14,am=16):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[(np.array(P,np.float32)*K).astype(np.int32)],255)
    d=cv2.distanceTransform(m,cv2.DIST_L2,5)-cv2.distanceTransform(255-m,cv2.DIST_L2,5)
    return np.clip((d+N*am*K)/(f*K)+.5,0,1)[...,None]
def na(D,L,m):return D*(1-m)+L*m
def M_(s,ox,oy,flip=False):
    return lambda x,y:((ox+(1600-x)*s if flip else ox+x*s),oy+y*s)
def drzwi(L,s,ox,oy,flip,c,r,hue,sat=1.0,val=1.0):
    """przemalowuje okrągłe drzwi (środek c i promień r w układzie źródła 1600)"""
    x,y=M_(s,ox,oy,flip)(*c);m=np.zeros((H,W),np.float32);cv2.ellipse(m,(int(x*K),int(y*K)),(int(r[0]*s*K),int(r[1]*s*K)),0,0,360,1,-1,cv2.LINE_AA);m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]
    h=cv2.cvtColor(np.clip(L,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);h[...,0]=hue;h[...,1]=np.clip(h[...,1]*sat,0,235);h[...,2]*=val
    return na(L,cv2.cvtColor(np.clip(h,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32),m)
s=.56
c=(.62,35,-14)
D=warstwa(*c)
D=drzwi(D,*c,False,(655,388),(35,37),106,.80,.72)
D=drzwi(D,*c,False,(1205,592),(92,104),4,1.05,.80)
l=(s,-96,20);Ll=warstwa(*l)
r=(s,537,20);Lp=warstwa(*r);Lp=drzwi(Lp,*r,False,(868,425),(48,50),62,.62,.62)
q=(.5,1246,34,True);D=na(D,warstwa(*q),maska([(1180,-90),(1700,-90),(1700,950),(1180,950)],60,20))
p=(.5,1130,34,True);Lr=warstwa(*p);Lr=drzwi(Lr,*p,(655,388),(35,37),22,.9,1.0)
D=na(D,Lr,maska([(1180,206),(1334,206),(1334,150),(1384,150),(1384,196),(1396,192),(1410,180),(1444,166),(1445,152),(1464,152),(1466,165),(1500,174),(1526,192),(1540,204),(1700,206),(1700,950),(1180,950)],5,3))
D=na(D,Lp,maska([(908,-90),(1320,-90),(1320,168),(908,168)],46,4));D=na(D,Lp,maska([(934,-90),(1700,-90),(1700,950),(925,950),(935,470),(975,420),(998,370),(1003,320),(996,262),(978,216),(946,186),(934,165)],12,10)*maska([(700,-90),(1326,-90),(1326,130),(1328,192),(1362,210),(1390,238),(1411,275),(1420,320),(1427,370),(1430,430),(1431,960),(700,960)],6,4))
D=na(D,Ll,maska([(-90,-90),(424,-90),(424,120),(430,300),(430,1050),(-90,1050)],90,10)*maska([(-90,-90),(900,-90),(900,100),(418,100),(410,196),(372,206),(362,240),(330,300),(360,360),(400,470),(400,950),(-90,950)],22,14))
G=warstwa(1.0,0,0)
CZ=(565,885)
def czysta(x0,y0,s=1.0,flip=False,h=230,f=40,am=34):
    global D
    ox=x0-(1600-CZ[1])*s if flip else x0-CZ[0]*s;oy=y0-470*s;w=(CZ[1]-CZ[0])*s;h*=s
    D=na(D,warstwa(s,ox,oy,flip),maska([(x0+22,y0+24),(x0+w-22,y0+24),(x0+w-22,y0+h-16),(x0+22,y0+h-16)],f,am))
for j,y in enumerate((492,640)):
    for i in range(8):czysta(-120-60*j+i*240,y,1.0,(i+j)%2==1,f=16,am=8)
D=na(D,G,maska([(500,470),(900,470),(960,560),(1080,700),(1700,590),(1700,980),(-90,980),(-90,740),(420,740),(560,690),(545,560)],40,30))
for a in((-90,452,1.0),(180,458,1.05,True),(330,560,1.0),(20,590,1.0,True),(-180,600,1.0),(300,474,1.0),
         (860,456,1.0,True),(1120,450,1.0),(1370,452,1.0,True),(960,560,1.05),(1210,556,1.0,True)):czysta(*a)
D=na(D,G,maska([(-90,735),(120,745),(215,752),(330,748),(520,770),(700,740),(900,740),(1090,760),(1240,735),(1325,690),(1350,640),(1480,610),(1700,590),(1700,980),(-90,980)],22,30))
D=np.clip(D,0,255).astype(np.uint8).astype(np.float32)
def low(sk,seed):r=np.random.RandomState(seed).rand(int(H/sk)+4,int(W/sk)+4).astype(np.float32);return cv2.resize(r,(W+0,H+0),interpolation=cv2.INTER_CUBIC)-.5
Y,X=np.mgrid[0:H,0:W].astype(np.float32);y6=Y/K;x6=X/K
# niebo: maska (niebieskie lub białe powyżej linii wzgórz)
def niebo(D):
    b,g,r=D[...,0],D[...,1],D[...,2];m=((b>g+4)&(b>150)|((np.minimum(np.minimum(b,g),r)>205)&(y6<150)))&(y6<175);m=m.astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));return cv2.GaussianBlur(m,(0,0),1.5).astype(np.float32)/255
N=niebo(D)
# spokojniejsze niebo i kłębiaste, malowane chmury jak w Ithilien
gr=np.clip(y6/175,0,1)[...,None];sk=(1-gr)*np.array([232,176,112],np.float32)+gr*np.array([242,222,190],np.float32)
ch=np.clip((D[...,2]-150)/95,0,1);ch=cv2.GaussianBlur(ch,(0,0),1.2)[...,None]*np.clip((y6-20)/30,0,1)[...,None]
nb=sk*(1-ch*.75)+np.array([246,248,252],np.float32)*ch*.75
Q=cv2.imread(str(R/'zrodla/ithilien.webp')).astype(np.float32)[14:372,345:842]
cy=np.zeros(Q.shape[:2],np.uint8);cv2.fillPoly(cy,[np.array([(135,185),(100,250),(86,360),(192,360),(178,250)])],255)
Q=cv2.inpaint(Q.astype(np.uint8),cy,9,cv2.INPAINT_TELEA).astype(np.float32);al=np.clip((Q[...,2]-150)/80,0,1);dr=((Q.min(2)<112)|((Q[...,1]>Q[...,0]+10)&(Q[...,1]>Q[...,2]+4))).astype(np.uint8);dr=cv2.dilate(dr,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)));al*=1-dr
h,w=al.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);ed=np.clip(np.minimum(np.minimum(xx,w-xx)/70,np.minimum(yy+40,(h-yy))/60),0,1);al=cv2.GaussianBlur(al,(0,0),1.6)*ed
def chmura(x,y,sx,sy,fl,moc=1.0):
    global nb
    q=Q[:,::-1] if fl else Q;a=al[:,::-1] if fl else al
    M=np.array([[sx,0,x*K],[0,sy,y*K]],np.float32);q=cv2.warpAffine(np.ascontiguousarray(q),M,(W,H),borderMode=cv2.BORDER_REPLICATE);a=cv2.warpAffine(np.ascontiguousarray(a),M,(W,H));nb=nb*(1-a[...,None]*moc)+q*a[...,None]*moc
chmura(930,-28,.82,.62,True);chmura(120,-22,.80,.60,False,.95);chmura(1300,-10,.7,.5,False,.9);chmura(545,-20,.62,.5,True,.9)
D=D*(1-N[...,None])+nb*N[...,None]
# mniej równe kształty: łagodne odkształcenie całego krajobrazu
w=np.clip((y6-120)/60,0,1);dx=(low(210,3)*15+low(90,4)*6)*w;dy=(low(230,5)*30+low(90,6)*8)*w
D=cv2.remap(D,X+dx.astype(np.float32),Y+dy.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);N=cv2.remap(N,X+dx.astype(np.float32),Y+dy.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
# zieleń: mniej „cukierkowa”, głębsza
hsv=cv2.cvtColor(np.clip(D,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);hh=hsv[...,0];z=np.clip(1-np.abs(hh-40)/16,0,1)*np.clip(hsv[...,1]/90,0,1)*(1-N)
hsv[...,0]=np.where(z>0,hh+z*1.5,hh);hsv[...,1]*=1-.10*z;hsv[...,2]*=1-.05*z;D=cv2.cvtColor(np.clip(hsv,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
# plamy światła i cienia (cienie chmur i drzew), poza niebem
c=low(260,11)*1.0+low(110,12)*.55+low(46,13)*.28+low(18,14)*.12
t=np.clip((c-.02)/.16+.5,0,1);t=t*t*(3-2*t);t=cv2.GaussianBlur(t,(0,0),2.5);sila=np.clip((y6-250)/200,0,1)*.9+.1
cien=(1-t)*sila*(1-N);cien=cien[...,None]
D=D*(1-cien)+(D*np.array([.74,.68,.58],np.float32))*cien
sl=(t*sila*(1-N))[...,None];D=D*(1+sl*np.array([-.06,.05,.09],np.float32))
# kontrast i ciepłe światło z lewej u góry
D=np.clip(D,0,255)/255;D=D+(D-.5)*.10*(1-np.abs(2*D-1));L=D.mean(2,keepdims=True)
D=D*(1+(L-.45)*np.array([-.10,.02,.12],np.float32)*1.2)
g=np.exp(-(((x6+80)/900)**2+((y6+60)/420)**2))[...,None];D=1-(1-D)*(1-g*np.array([.10,.17,.24],np.float32))
v=1-.15*np.clip(((x6-800)/980)**2+((y6-420)/640)**2-.35,0,1)[...,None];D=np.clip(D*v,0,1)*255
P=kuwahara(D,4.6,.02);P=P*.88+D*.12
# delikatne ślady pędzla
b=cv2.GaussianBlur(np.random.RandomState(2).randn(H,W).astype(np.float32),(0,0),sigmaX=5,sigmaY=1.1);b/=b.std();P=P*(1+.009*(b*(1-.85*N))[...,None])
b=P-cv2.GaussianBlur(P,(0,0),1.4);P=np.clip(P+b*.55,0,255).astype(np.uint8)
cv2.imwrite(sys.argv[1] if len(sys.argv)>1 else str(R/'zrodla/shire.webp'),P,[cv2.IMWRITE_WEBP_QUALITY,93])
