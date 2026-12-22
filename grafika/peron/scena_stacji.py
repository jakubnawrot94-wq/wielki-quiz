"""Motyw „Stacyjka w lesie”: zimowa noc, mała drewniana stacja, peron z latarniami, wieża wodna, semafor, ośnieżony las. Jednostka = 1 m, z=0 – poziom toru (Y=26). Projekt własny.
v/bin/python -W ignore grafika/peron/scena_stacji.py <katalog> [-w 1600] [-s 16] [--maska]     Potem zloz.py."""
import sys,os,json;P_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[P_,os.path.dirname(P_)+'/noc']
from scena import *
R=json.load(open(P_+'/uklad.json'));F,HO,OKO=R['f'],R['ho'],R['oko'];kit.reset(2212);kamera(F,HO,OKO)
KA=lambda x,y:((x-800)/F,1,(HO-y)/F)
PA=(NB.biegun(KA(40,500),KA(420,-60)),NB.norm(np.array(KA(120,330),np.float32)));G=[(0,'#38627a'),(.06,'#284e6e'),(.22,'#173455'),(.5,'#0f2440'),(1,'#0a182c')]
swiat(NB.swiat(G,PA,1.3,1024,.8,5000),1.9,1.0)
sun(-118,33,1.05,'#bcd4f6',5);area((-14,-4,16),(2,16,0),1300,'#a4c4f4',14)
def X_(px,Y):return (px-800)/F*Y
def pz(py,Y):return OKO-(py-HO)/F*Y
SN=nm([(.3,'#dce8fa'),(.7,'#f4f8ff')],1.1,9,.78,.35,.05,coords='World',Subsurface_Weight=.12,Subsurface_Scale=.15);SC=mat('#eef4ff',.8,Subsurface_Weight=.15,Subsurface_Scale=.08)
# ================= teren: nasyp z torem, peron, polana na pierwszym planie, wzgórza w głębi
r=np.random.RandomState(9);SL=[]
def slad(P,krok=.62):
    Q=spl([(x,y,0) for x,y in P],24);L=0;k=0;last=np.array(Q[0])
    for p,q in zip(Q,Q[1:]):
        p,q=np.array(p),np.array(q);L+=np.linalg.norm(q-p)
        if L>=krok:L=0;d=(q-p)/np.linalg.norm(q-p);n=np.array([-d[1],d[0],0]);k+=1;c=q+n*(.13 if k%2 else -.13);SL.append((c[0],c[1],math.atan2(d[1],d[0])))
slad([(X_(1452,11.4),11.4),(X_(1440,13),13),(X_(1400,16),16),(X_(1405,19),19),(X_(1375,22),22),(X_(1372,24.6),24.6)]);slad([(X_(1500,9.),9.),(X_(1470,10.),10.),(X_(1452,11.2),11.2)]);slad([(X_(1452,11.6),11.6),(X_(1425,13.2),13.2),(X_(1378,16.2),16.2),(X_(1380,19.2),19.2),(X_(1352,22),22),(X_(1350,24.6),24.6)],.55)
ZA=[]      # trop zająca: po dwa małe odciski obok siebie i dwa jeden za drugim
Q_=spl([(X_(x,y),y,0) for x,y in((-60,14.5),(420,11.6),(640,12.4),(860,10.6),(1080,11.2),(1230,14.),(1160,18.),(1010,21.8))],40);L_=0;last=0
for p,q in zip(Q_,Q_[1:]):
    p,q=np.array(p),np.array(q);L_+=np.linalg.norm(q-p)
    if L_-last>.95+.25*math.sin(L_*1.7):
        last=L_;d=(q-p)/np.linalg.norm(q-p);n_=np.array([-d[1],d[0],0]);an_=math.atan2(d[1],d[0]);ZA+=[(*(q+d*u+n_*v)[:2],an_,s_) for u,v,s_ in((.20,.085,1.),(.22,-.085,1.),(-.02,.02,.7),(-.20,-.02,.7))]
def teren(X,Y):
    z=-1.35*smooth(23.0,17.6,Y)+.10*fbm(X*.22,Y*.22,5,1)*smooth(23.4,20,Y)+.05*fbm(X*.8,Y*.8,4,2)*smooth(23.4,21,Y)
    z=z+.75*smooth(5.0,13,-X-1.4)*smooth(17.5,9,Y)+.60*smooth(6,14,X-.6)*smooth(16.5,9,Y)+.035*fbm(X*1.3,Y*1.3,3,5)
    z=z+.22*np.maximum(0,fbm(X*.16+Y*.05,Y*.42,4,31)+.05)*smooth(21,17,Y)
    z=z+smooth(42,75,Y)*1.2+smooth(60,210,Y)*(9+14*fbm(X*.012,Y*.010,4,3)+9*np.exp(-((X-95)/60)**2))
    return z
def terenS(X,Y):      # z odciskami butów i śladami płóz
    z=teren(X,Y)
    for x,y,a_ in SL:
        dx,dy=X-x,Y-y;u=dx*math.cos(a_)+dy*math.sin(a_);v=-dx*math.sin(a_)+dy*math.cos(a_);q=(u/.17)**2+(v/.075)**2;z=z-.10*np.exp(-q**1.5)+.022*np.exp(-((np.sqrt(q)-1.45)/.35)**2)
    for x,y,a_,k_ in ZA:
        m_=(np.abs(X-x)<.35)&(np.abs(Y-y)<.35)
        if m_.any():dx,dy=X[m_]-x,Y[m_]-y;u=dx*math.cos(a_)+dy*math.sin(a_);v=-dx*math.sin(a_)+dy*math.cos(a_);z[m_]-=.10*k_*np.exp(-((u/(.14*k_))**2+(v/.065)**2)**1.3)
    return z
g=lambda x,y:float(teren(np.array(float(x)),np.array(float(y))))
terrain(-17,17,6.5,24.3,.055,terenS,SN);terrain(-60,60,24.2,48,.35,teren,SN);terrain(-60,-16.9,8,24.4,.3,teren,SN);terrain(16.9,60,8,24.4,.3,teren,SN);terrain(-260,260,47,330,2.2,teren,SN)
# ================= tor
zel=mat('#6a6e78',.32,.9);rdz=mat('#4a3024',.75,.3);pod=nm([(.3,'#2e241c'),(.7,'#54443a')],1.5,8,.9,.5,.03,0,(6,1,6));b=MB()
for i in range(210):x=-64+i*.61;b.add(box(.24,2.5,.16,-.09),pod,False,(x+r.uniform(-.02,.02),26,0),(0,0,r.normal(0,.012)))
b.obj(bevel=.02);b=MB()
for y in(25.27,26.73):b.add(box(130,.075,.03,.150),zel,False,(0,y,0));b.add(box(130,.03,.12,.04),rdz,False,(0,y,0));b.add(box(130,.13,.03,.04),rdz,False,(0,y,0))
b.obj();terrain(-60,60,24.25,27.75,.12,lambda X,Y:.055+.045*fbm(X*.9,Y*1.6,4,12)-.05*np.exp(-((np.abs(Y-26)-.73)/.13)**2)+.06*smooth(1.25,1.7,np.abs(Y-26)),SN)
# ================= peron
kam=nm([(.3,'#5a5650'),(.7,'#8c867c')],2.2,8,.85,.5,.03);PZ=.52;b=MB();b.add(box(46,4.6,PZ,-.3),kam,False,(12.5,30.5,0));b.add(box(46.2,.35,.10,PZ-.02),mat('#a49c90',.7),False,(12.5,28.3,0))
for i in range(48):b.add(box(.05,.10,PZ-.10,-.0),mat('#3e3a36',.9),False,(-10+i*.96,28.19,0))
b.obj(bevel=.02);terrain(-10.4,35.4,28.42,33.3,.10,lambda X,Y:PZ+.03+.05*fbm(X*.5,Y*.7,4,21)+.10*smooth(.5,1.,fbm(X*.22,Y*.5,3,8)+.35)*smooth(28.4,28.9,Y)-.03*np.exp(-((Y-30.4-.3*np.sin(X*.4))/.7)**2),SN)
# ================= budynek stacji
BX,BY=X_(1226,33.6),33.6;W,D,HS=11.4,6.4,3.25;b=MB();sn=MB()
des=nm([(.25,'#7a4e2a'),(.5,'#a87040'),(.8,'#c08a54')],1.3,8,.7,.35,.02,0,(.6,1,9),.4);ram=mat('#2f4a3c',.6);kre=mat('#efe4cc',.6);cie=nm([(.3,'#4a2e1c'),(.7,'#6e4629')],1.5,8,.75,.35,.02,0,(6,6,.7));z0=PZ
b.add(box(W+.25,D+.25,.45,0),kam,False,(0,D/2,0))
for i in range(15):h_=.45+i*.2;b.add(box(W,.05,.205,0),des,False,(0,.0,h_),(.10,0,0));b.add(box(.05,D,.205,0),des,False,(-W/2,D/2,h_));b.add(box(.05,D,.205,0),des,False,(W/2,D/2,h_))
b.add(box(W-.1,D-.1,3.0,.45),cie,False,(0,D/2+.03,0));[b.add(box(.22,.22,3.05,.42),ram,False,(q*W/2,.0,0)) for q in(-1,1)];b.add(box(W+.1,.12,.16,.40),ram,False,(0,-.04,0));b.add(box(W+.1,.12,.18,3.2),ram,False,(0,-.04,0))
SZ=em('#ffa648',2.5);SZ2=em('#ffb45c',2.7)
def okno(x,z,w=1.15,h=1.45,y=-.06,okn=True):
    b.add(box(w,.04,h,0),SZ,False,(x,y,z));[b.add(box(.07,.09,h+.08,-.04),kre,False,(x+q*w/2,y-.03,z)) for q in(-1,0,1)];[b.add(box(w+.1,.09,.07,0),kre,False,(x,y-.03,z+q)) for q in(-.05,h*.62,h-.02)]
    b.add(box(w+.40,.16,.12,0),ram,False,(x,y-.05,z+h+.03));b.add(box(w+.30,.22,.07,0),kre,False,(x,y-.09,z-.12));sn.add(sph(.5,18,10),SC,True,(x,y-.11,z-.05),sc=(w+.16,.24,.15))
    if okn:[b.add(box(.36,.05,h+.04,0),ram,False,(x+q*(w/2+.24),y-.02,z-.02)) for q in(-1,1)]
for x in(-4.35,-2.45,2.45,4.35):okno(x,1.25)
b.add(box(1.7,.06,2.35,.45),SZ2,False,(0,-.32,0));[b.add(box(.10,.10,2.45,.42),kre,False,(q,-.36,0)) for q in(-.88,0,.88)];[b.add(box(1.8,.10,.10,0),kre,False,(0,-.36,q)) for q in(2.18,2.82)];[b.add(box(.70,.08,.85,.45),ram,False,(q*.44,-.355,0)) for q in(-1,1)]
b.add(box(2.2,.5,2.7,.42),cie,False,(0,-.02,0));b.add(box(2.0,1.3,.12,.32),kam,False,(0,-.9,0))
# wianek na drzwiach
b.add(torus(.24,.07,24,8),leaf('#1e4426','#3a6a3a',.1),True,(.44,-.42,1.92),(pi/2,0,0));b.add(sph(.06,10,6),mat('#c8202a',.4),True,(.44,-.49,1.70))
# ryzalit z zegarem i nazwą
GW,GZ,GS=2.55,4.05,7.35;y=-.42
b.add((np.array([(-GW,y,3.35),(GW,y,3.35),(GW,y,GZ),(0,y,GS),(-GW,y,GZ)],float),[(0,1,2,3,4)]),cie,False)
for i in range(26):
    x=-GW+.10+i*.2;t=GZ+(GS-GZ)*(1-abs(x)/GW)-.05;b.add(box(.165,.05,t-3.35,3.35),des,False,(x,y-.03,0))
b.add(box(2*GW+.1,.14,.16,3.28),ram,False,(0,y-.05,0));dl=math.hypot(GW+.55,GS-GZ);an=math.atan2(GS-GZ,GW)
for q in(-1,1):
    L=math.hypot(GW,GS-GZ)+.75;cx=q*(GW/2+.24);cz=(GZ+GS)/2-.30;b.add(box(L,.10,.24,-.12),ram,False,(cx,y-.42,cz+.06),(0,q*an,0));b.add(box(L,D/2+1.0,.10,-.02),cie,False,(cx,y-.45+(D/2+1.0)/2,cz+.24),(0,q*an,0))
    sn.add(box(L+.06,D/2+1.15,.30,0),SC,False,(cx+q*.0,y-.56+(D/2+1.15)/2,cz+.30),(0,q*an,0))
    b.add(tube(spl([(q*1.75,y-.38,GZ+.28),(q*1.0,y-.38,GZ+1.1),(q*.45,y-.38,GS-1.05),(0,y-.38,GS-.75)],6),.055,6),ram)      # rzeźbiony kratownik
b.add(box(.12,.12,1.6,0),ram,False,(0,y-.40,GS-1.5));b.add(lathe(pro([(0,0),(.09,.03),(.05,.12),(.07,.24),(0,.42)],4),12),ram,True,(0,y-.40,GS+.16))
ZG=(0,y-.10,5.20);b.add(cyl(.66,.66,.12,40),mat('#2a221c',.4,.5),False,ZG,(pi/2,0,0));b.add(torus(.64,.07,40,10),BRASS('#c89a50'),True,(0,y-.22,5.20),(pi/2,0,0));b.add(cyl(.58,.58,.02,40),em('#ffe9bc',1.15),False,(0,y-.225,5.20),(pi/2,0,0));cz_=mat('#16120e',.6)
for i in range(12):q=i*pi/6;b.add(box(.045 if i%3 else .07,.02,.09 if i%3 else .13,-.05),cz_,False,(.48*math.sin(q),y-.25,5.20+.48*math.cos(q)),(0,q,0))
b.add(box(2.9,.09,.50,3.72),mat('#1f3a5c',.5),False,(0,y-.10,0));b.add(box(3.02,.06,.60,3.67),kre,False,(0,y-.07,0));text('GWIEZDNA',em('#fff2d8',1.2),(BX,BY+y-.17,z0+3.83),size=.46,ext=.01,bev=.0)
# dach główny z czapą śniegu, daszek nad peronem, sople
RZ=6.35;ex=.75
def polac(b_,x0,x1,y0,z0_,y1,z1,gr,m,sm=False):
    d=np.array([0,y1-y0,z1-z0_]);L=np.linalg.norm(d);n=np.array([0,-(z1-z0_),y1-y0])/L;V=[]
    for x in(x0,x1):
        for p in((y0,z0_),(y1,z1)):V+=[(x,p[0],p[1]),(x,p[0]+n[1]*gr,p[1]+n[2]*gr)]
    b_.add((np.array(V,float),[(0,2,6,4),(1,5,7,3),(0,4,5,1),(2,3,7,6),(0,1,3,2),(4,6,7,5)]),m,sm)
polac(b,-W/2-ex,W/2+ex,-.75,3.00,D/2,RZ,.12,cie);polac(b,-W/2-ex,W/2+ex,D+.75,3.00,D/2,RZ,-.12,cie);polac(sn,-W/2-ex-.05,W/2+ex+.05,-.84,3.06,D/2+.05,RZ+.10,.34,SC);polac(sn,-W/2-ex-.05,W/2+ex+.05,D+.84,3.06,D/2-.05,RZ+.10,-.34,SC)
for q in(-1,1):b.add((np.array([(q*W/2,0,3.3),(q*W/2,D,3.3),(q*W/2,D/2,RZ-.1)],float),[(0,1,2)]),des,False)
for sg in(-1,1):
    x0,x1=(sg*2.0,sg*(W/2+.5));x0,x1=min(x0,x1),max(x0,x1);polac(b,x0,x1,-2.35,2.72,-.02,3.22,.08,cie);polac(sn,x0-.04,x1+.04,-2.42,2.78,-.3,3.24,.24,SC);b.add(box(x1-x0,.10,.18,2.62),ram,False,((x0+x1)/2,-2.32,0))
    for x in(sg*2.15,sg*4.1,sg*(W/2+.35)):b.add(box(.15,.15,2.7,0),ram,False,(x,-2.25,0));[b.add(tube(spl([(x,-2.25,2.05),(x+k*.18,-2.25,2.42),(x+k*.55,-2.25,2.64)],5),.045,6),ram) for k in(-1,1)]
for k in(-3.6,3.7):b.add(box(.72,.72,2.3,0),nm([(.3,'#6a3a2a'),(.7,'#94553c')],6,6,.9,.5,.03),False,(k,D/2+.5,5.1));b.add(box(.92,.92,.16,0),kam,False,(k,D/2+.5,7.35));sn.add(sph(.5,20,12),SC,True,(k,D/2+.5,7.52),sc=(1.0,1.0,.42))
b.obj((BX,BY,z0),bevel=.012);o=sn.obj((BX,BY,z0),bevel=.10,seg=4)
lod=mat('#dcecff',.08,0,Transmission_Weight=.85,IOR=1.31);b=MB();rr_=np.random.RandomState(5)
def sople(x0,x1,y,z,n,mx=.55):
    for i in range(n):l=mx*rr_.uniform(.18,1)**1.5+.05;x=rr_.uniform(x0,x1);b.add(lathe([(0,0),(.028+.02*l,0),(.018,-l*.5),(0,-l)],7),lod,True,(x,y+rr_.uniform(-.03,.03),z))
for sg in(-1,1):x0,x1=sorted((sg*2.1,sg*(W/2+.5)));sople(x0,x1,-2.44,2.80,34)
sople(-W/2-.7,-2.7,-.86,3.10,16,.4);sople(2.7,W/2+.7,-.86,3.10,16,.4);b.obj((BX,BY,z0))
KOM=[(BX+k,BY+D/2+.5,z0+7.6) for k in(-3.6,3.7)]
# światło z wnętrza na peron i śnieg
for x in(-4.35,-2.45,0,2.45,4.35):area((BX+x,BY-.55,z0+1.9),(BX+x,BY-5.5,z0-1.2),80,'#ffa24a',1.2)
pt((BX,BY-1.6,z0+3.0),60,'#ffb45e',.10);b=MB();b.add(lathe(pro([(0,0),(.05,0),(.16,-.12),(.17,-.15),(0,-.15)],4),20),ram,True);b.obj((BX,BY-1.55,z0+3.25));one(sph(.075,14,8,1.2),em('#ffd08a',30),(BX,BY-1.55,z0+3.02));area((BX,BY-1.3,z0+3.35),(BX,BY+y,z0+4.9),26,'#ffd9a0',.5)
# latarnie peronowe
zla=mat('#1c2622',.45,.6);LAT=[]
def latarnia(x,y,z,h=4.2,en=520):
    b=MB();b.add(lathe(pro([(0,0),(.20,0),(.20,.10),(.13,.20),(.10,.55),(.075,.62),(.06,1.2),(.048,h-.55),(.07,h-.50),(.05,h-.42),(0,h-.42)],3),18),zla,True);b.add(lathe(pro([(0,h-.44),(.13,h-.42),(.16,h-.38),(0,h-.36)],3),6),zla,False)
    for i in range(6):q=i*pi/3;b.add(tube([(.14*math.cos(q),.14*math.sin(q),h-.40),(.20*math.cos(q),.20*math.sin(q),h+.10)],.011,5),zla)
    b.add(lathe([(0,h+.10),(.25,h+.10),(.24,h+.13),(.09,h+.32),(.05,h+.40),(0,h+.46)],6),zla,False);b.add(lathe(pro([(0,h+.15),(.255,h+.14),(.22,h+.24),(.10,h+.41),(0,h+.50)],4),16),SC,True);b.obj((x,y,z));one(lathe(pro([(0,h-.34),(.07,h-.32),(.09,h-.18),(.06,h-.02),(0,h+.05)],5),16),em('#ffcf86',26),(x,y,z));pt((x,y,z+h-.15),en,'#ffa850',.12);LAT.append((x,y,z+h-.15))
for px in(250,560,870,1118,1372,1590):latarnia(X_(px,29.0),29.0,PZ if -10<X_(px,29.)<35 else g(X_(px,29.),29.),4.2,900)
# drobiazgi na peronie: ławka, wózek z walizkami, bańki na mleko, sanki
b=MB();lx=X_(1040,32.0);[b.add(box(1.9,.11,.05,0),cie,False,(lx,32.0+i*.14,PZ+.50)) for i in range(3)];[b.add(box(1.9,.05,.12,0),cie,False,(lx,32.45,PZ+.68+i*.17)) for i in range(2)];[b.add(tube(spl([(lx+q*.8,31.95,PZ),(lx+q*.8,32.0,PZ+.48),(lx+q*.8,32.42,PZ+.52),(lx+q*.8,32.5,PZ+1.0)],5),.03,6),zla) for q in(-1,1)];b.add(sph(.5,20,10),SC,True,(lx,32.1,PZ+.56),sc=(1.8,.42,.16))
wx=X_(1322,31.2);b.add(box(1.7,.9,.08,.42),cie,False,(wx,31.2,PZ));[b.add(torus(.24,.035,24,8),zla,True,(wx+q*.55,30.72,PZ+.26),(pi/2,0,0)) for q in(-1,1)];[b.add(box(.035,.03,.44,-.22),zla,False,(wx+q*.55,30.72,PZ+.26),(0,k,0)) for q in(-1,1) for k in(0,pi/3,-pi/3)]
for (x,w,d_,h_,c),z in zip(((-.35,.85,.5,.42,'#6e3f22'),(.45,.6,.5,.34,'#2f4a5c'),(-.30,.62,.42,.30,'#8a5a30')),(.50,.50,.93)):b.add(box(w,d_,h_,0),mat(c,.5),False,(wx+x,31.2,PZ+z));[b.add(box(.05,d_+.02,h_+.02,-.01),mat('#c8a060',.4,.4),False,(wx+x+q*w*.3,31.2,PZ+z)) for q in(-1,1)]
b.add(sph(.5,16,8),SC,True,(wx-.30,31.2,PZ+1.23),sc=(.62,.42,.12))
for i,x in enumerate((X_(1168,31.6),X_(1168,31.6)+.42,X_(1168,31.6)+.20)):b.add(lathe(pro([(0,0),(.17,0),(.18,.05),(.18,.42),(.10,.54),(.10,.64),(.13,.66),(.13,.70),(0,.72)],3),20),mat('#9aa6b0',.35,.85),True,(x,31.6+(.3 if i==2 else 0),PZ));b.add(sph(.13,12,6,.5),SC,True,(x,31.6+(.3 if i==2 else 0),PZ+.72))
b.obj(bevel=.008)
# ================= wieża wodna
wx,wy=X_(1452,37.),37.;ceg=nm([(.3,'#6a3828'),(.7,'#9a5a40')],5,7,.9,.6,.04);b=MB();b.add(lathe([(0,-.3),(1.75,-.3),(1.75,.3),(1.6,.4),(1.42,5.2),(1.75,5.4),(1.75,5.6),(0,5.6)],8),ceg,False);b.add(lathe([(0,5.6),(2.15,5.6),(2.15,8.4),(0,8.4)],28),des,False)
for i in range(28):q=i*2*pi/28;b.add(box(.10,.05,2.8,5.6),cie,False,(2.16*math.cos(q),2.16*math.sin(q),0),(0,0,q+pi/2))
[b.add(torus(2.18,.045,48,6),zla,True,(0,0,z)) for z in(5.95,7.0,8.05)];b.add(lathe([(0,8.35),(2.6,8.35),(2.55,8.45),(.25,9.9),(0,10.0)],16),cie,False)
for i in range(8):q=i*pi/4+.2;b.add(tube([(1.45*math.cos(q),1.45*math.sin(q),4.6),(2.05*math.cos(q),2.05*math.sin(q),5.62)],.07,6),cie)
b.add(box(.7,.1,1.0,2.4),SZ,False,(-.2,-1.48,0),(.03,0,0));b.add(box(.95,.12,.12,3.4),kam,False,(-.2,-1.50,0));b.obj((wx,wy,.1));one(lathe(pro([(2.45,8.30),(2.72,8.40),(2.62,8.72),(1.3,9.65),(.35,10.22),(0,10.35)],5),32),SC,(wx,wy,.1))
# żuraw wodny przy torze
b=MB();x=X_(1500,28.6);b.add(tube([(x,28.6,.3),(x,28.6,3.7)],.13,14),zla);b.add(tube(spl([(x,28.6,3.5),(x,28.6,4.1),(x-.4,28.3,4.3),(x-1.3,27.6,4.2),(x-1.5,27.4,3.9),(x-1.52,27.4,3.2)],6),.095,12),zla);b.add(sph(.2,14,8),SC,True,(x-.5,28.2,4.38),sc=(3.4,1.6,.55));b.obj()
# ================= semafor (bez ramienia – ramię rusza się w grze)
sx,sy=X_(138,28.4),28.4;b=MB();mz=mat('#d8dce4',.5,.2);[b.add(tube([(sx+q*.17,sy+k*.1,-.1),(sx+q*.07,sy+k*.05,9.3)],.028,6),mz) for q in(-1,1) for k in(-1,1)]
for i in range(22):z=.2+i*.41;w=.17-.10*z/9.3;w2=.17-.10*(z+.41)/9.3;s_=1 if i%2 else -1;b.add(tube([(sx-s_*w,sy-.09,z),(sx+s_*w2,sy-.09,z+.41)],.012,5),mz);b.add(tube([(sx-w,sy-.09,z),(sx+w,sy-.09,z)],.010,5),mz)
b.add(lathe(pro([(0,0),(.10,.02),(.05,.12),(.08,.22),(0,.42)],4),12),mz,True,(sx,sy,9.3));b.add(box(.26,.22,.34,0),zla,False,(sx-.34,sy-.05,8.45));b.add(box(.16,.05,.05,0),zla,False,(sx-.18,sy,8.60));b.add(sph(.16,12,6,.5),SC,True,(sx-.34,sy-.05,8.80));b.obj();SEM=(sx,sy-.2,8.72);LS=(sx-.34,sy-.18,8.62)
# słupy telegraficzne z drutami
b=MB();dr=mat('#9aa6ba',.6,.3);IS=mat('#dfe9f2',.2);T_=[(X_(px,43.),43.) for px in(-180,130,452,770,1085,1660,1960)]
for x,y in T_:
    b.add(tube([(x,y,-.3),(x,y,7.3)],[.13,.09],10),cie);[b.add(box(1.7,.09,.10,0),cie,False,(x,y,z)) for z in(6.4,6.95)];b.add(sph(.11,10,6,.8),SC,True,(x,y,7.32));[b.add(sph(.5,14,6),SC,True,(x,y,z+.11),sc=(1.66,.14,.10)) for z in(6.4,6.95)]
    for z in(6.5,7.05):[b.add(lathe([(0,0),(.05,0),(.055,.06),(.03,.16),(0,.17)],8),IS,True,(x+q,y-.0,z)) for q in(-.72,-.32,.32,.72)]
for (x0,y0),(x1,y1) in zip(T_,T_[1:]):
    for z in(6.64,7.19):
        for q in(-.72,-.32,.32,.72):t=np.linspace(0,1,26);s_=(.75+.1*abs(q))*(x1-x0)/15.;b.add(tube([(x0+q+(x1-x0)*u,y0,z-s_*4*u*(1-u)*.62) for u in t],.0075,4),dr)
b.obj()
# ================= las
LS_=leaf('#16302c','#2a4a3e',.08);SW=[szer(swierk(h,40+i,1.25,.03,LS_,szer=w,snieg=SC)) for i,(h,w) in enumerate(((12,.20),(15,.165),(18,.18),(10,.235)))];rs=np.random.RandomState(12)
def gora(px):return np.interp(px,(-400,60,300,640,900,1180,1420,1700,2100),(300,332,408,418,392,352,250,190,190))      # do jakiej wysokości obrazu sięga las
for i in range(760):
    Y=float(rs.choice([rs.uniform(46,62),rs.uniform(60,95),rs.uniform(90,190)],p=[.24,.34,.42]));px=rs.uniform(-160,1760);x=X_(px,Y);k=int(rs.randint(0,4));z=g(x,Y);h0=(12,15,18,10)[k];cel=float(gora(px))+rs.uniform(-14,46);h=pz(cel,Y)-z;s=h/h0
    if not .38<s<1.5:continue
    if Y<50 and 1090<px<1540:continue
    inst(SW[k],(x,Y,z-.25),rs.uniform(0,6.28),s)
# bliżej: drzewa po bokach i małe świerki na polanie
BL=[szer(swierk(h,60+i,1.35,.02,LS_,szer=.23,dr=1.6,snieg=SC)) for i,h in enumerate((8.,5.5,2.6,1.9,1.4))]
for k,px,Y,s in((0,-18,13.,1.02),(1,1622,14.6,1.25),(1,-70,19,1.3),(0,1700,20,1.2),(2,196,15.4,1.05),(3,300,12.9,.95),(4,92,10.6,1.0),(3,1548,12.2,1.05),(4,1318,11.0,1.05),(4,1580,9.6,.9),(3,700,18.2,.9),(4,640,16.4,.95),(2,905,19.,.8),(4,470,15,.8),(3,664,9.7,.92),(4,612,10.6,.72),(4,1004,10.4,.95),(4,528,8.9,.62)):x=X_(px,Y);inst(BL[k],(x,Y,g(x,Y)-.08),k*1.7+px,s)
# ================= pierwszy plan: płot, sanki z latarenką
pl=nm([(.3,'#3e342a'),(.7,'#7a6a58')],2,8,.9,.5,.02,0,(1,6,6));b=MB();PP=[]
for i in range(7):px=30+i*66;Y=13.4+i*.42;x=X_(px,Y);PP.append((x,Y,g(x,Y)))
for i,(x,y,z) in enumerate(PP):h=1.02+.06*math.sin(i*2.3);b.add(tube([(x,y,z-.2),(x+.03*math.sin(i*1.7),y,z+h)],.055,9),pl);b.add(sph(.085,12,7,.9),SC,True,(x+.03*math.sin(i*1.7),y,z+h+.01))
for i,(p,q) in enumerate(zip(PP,PP[1:])):
    for h in(.42,.80):A_=(p[0]-.1,p[1]-.06,p[2]+h);B_=(q[0]+.1,q[1]-.06,q[2]+h+.05*math.sin(i*3+h));b.add(tube([A_,B_],.036,7),pl);c=np.linspace(A_,B_,14)+[0,0,.03];poducha(b,c,np.array([0,1.,0]),.045*np.interp(range(14),[0,4,8,13],[.5,1,.8,.4]),.055*np.interp(range(14),[0,3,9,13],[.4,1,.7,.3]),SC)
b.obj()
b=MB();kx_,ky_=X_(840,9.6),9.6;kz_=g(kx_,ky_)+.10;ko=nm([(.3,'#3a2c22'),(.55,'#6a5644'),(.75,'#8c7862')],2.5,9,.95,.9,.05,0,(.6,3,3));P=spl([(-1.15,.05,0),(-.4,-.03,.02),(.5,.02,.03),(1.2,-.06,.09)],10);b.add(tube(P,[.21-.0018*i for i in range(len(P))],18),ko);[b.add(tube([(x,y,.10),(x+.10*q,y-.10,.10+l)],[.045,.02],8),ko) for x,y,l,q in((-.35,-.03,.34,1),(.62,0,.40,-1))]
for q,n_ in((-1.155,-1),(1.205,1)):b.add(cyl(.185 if q<0 else .145,.185 if q<0 else .145,.012,24),nm([(.3,'#a8844e'),(.7,'#d0ac74')],9,5,.8,.3,.01,0,(1,1,1)),False,(q,.05 if q<0 else -.06,0 if q<0 else .09),(0,pi/2,0))
c=np.array([p for p in P])[2:-2]+[0,.02,.13];poducha(b,c,np.array([0,1.,0]),.19*np.interp(range(len(c)),[0,5,14,20,len(c)-1],[.45,1,.85,1,.4]),.17*np.interp(range(len(c)),[0,5,14,20,len(c)-1],[.4,1,.7,.95,.35]),SC);b.obj((kx_,ky_,kz_),(0,0,.32))
sx_,sy_=X_(1452,10.9),10.9;sz_=g(sx_,sy_);dw=wood('#a8703a','#7a4a22',.45);b=MB()
for q in(-1,1):b.add(tube(spl([(-.62,q*.19,.03),(.35,q*.19,.03),(.58,q*.19,.10),(.70,q*.19,.26),(.62,q*.19,.38)],7),.018,8),dw);[b.add(tube([(x,q*.19,.03),(x,q*.17,.25)],.014,6),dw) for x in(-.45,0,.38)]
[b.add(box(1.12,.062,.022,.25),dw,False,(-.02,-.17+i*.085,0)) for i in range(5)];[b.add(box(.03,.42,.03,.22),dw,False,(x,0,0)) for x in(-.45,0,.38)];b.add(tube(spl([(.62,-.18,.36),(.95,-.10,.16),(1.25,.05,.03),(1.5,-.2,.03)],8),.007,5),mat('#b0352a',.8))
koc=nm([(.4,'#8e2430'),(.6,'#b8404a')],8,4,.95,.4,.01);b.add(box(.52,.36,.05,.272),koc,False,(-.28,0,0));b.obj((sx_,sy_,sz_+.0),(0,0,2.5),1.25,bevel=.006)
def latarenka(x,y,z,s=1.,en=60):
    b=MB();b.add(lathe(pro([(0,0),(.075,0),(.080,.02),(.06,.03),(0,.03)],4),24),zla,True);b.add(lathe(pro([(0,.21),(.075,.21),(.06,.235),(.03,.26),(0,.262)],4),24),zla,True)
    for i in range(4):q=i*pi/2+.4;b.add(tube([(.064*math.cos(q),.064*math.sin(q),.02),(.064*math.cos(q),.064*math.sin(q),.215)],.004,6),zla)
    b.add(tube([(.05*math.cos(q),0,.255+.07*math.sin(q)) for q in np.linspace(0,pi,14)],.004,6),zla);b.obj((x,y,z),(0,0,.3),s);one(lathe(pro([(0,.03),(.030,.05),(.036,.10),(.018,.16),(0,.185)],6),20),em('#ffbe6a',16),(x,y,z),sc=s);pt((x,y-.02,z+.13*s),en,'#ffa654',.05)
LT=(sx_-.62,sy_-.42,g(sx_-.62,sy_-.42)-.02);latarenka(*LT,1.9,95)
rzut=lambda p:[round(800+F*p[0]/p[1],1),round(HO+F*(OKO-p[2])/p[1],1)]
json.dump(dict(f=F,ho=HO,oko=OKO,kominy=[rzut(k) for k in KOM],semafor=rzut(SEM),swiatlo=rzut(LS),latarnie=[rzut(l) for l in LAT],latarenka=rzut((LT[0],LT[1],LT[2]+.25)),zegar=rzut((BX,BY-.65,z0+5.2)),okna=[rzut((BX+x,BY,z0+1.95)) for x in(-4.35,-2.45,0,2.45,4.35)]),open(A.out+'/rzut.json','w'))
renderuj('peron')
