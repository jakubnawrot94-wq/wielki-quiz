"""Motyw „Pustka pod gwiazdami” (pustynia): wydmy po horyzont, namiot z ogniskiem, samotna akacja; karawana (osobne obrazki) idzie w grze grzbietem dalekiej wydmy. Jednostka = 1 m.
v/bin/python -W ignore grafika/pustka/wydmy.py <katalog> [-w 1600] [-s 16]     Potem zloz.py wydmy."""
import sys,os,json;P_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[P_,os.path.dirname(P_)+'/noc']
from scena import *;from zwierz import *
R=json.load(open(P_+'/uklad.json'))['wydmy'];F,HO,OKO=R['f'],R['ho'],R['oko'];kit.reset(1218);kamera(F,HO,OKO)
KA=lambda x,y:((x-800)/F,1,(HO-y)/F);PA=(NB.biegun(KA(1262,590),KA(1080,-40)),NB.norm(np.array(KA(1225,440),np.float32)))
swiat(NB.swiat([(0,'#4a4a62'),(.06,'#33385c'),(.22,'#1c2348'),(.5,'#111836'),(1,'#0b1026')],PA,1.6,1024,.9,6000),1.25,1.0)
sun(-76,19,2.7,'#b4c6f2',1.2)
def X_(px,Y):return (px-800)/F*Y
def grzb(X):return 53+3.2*np.sin(X*.045+.6)+1.6*np.sin(X*.11)      # którędy biegnie grzbiet z karawaną
def grzbz(X):return 4.5+1.35*np.sin(X*.058+1.9)+.55*np.sin(X*.145+.3)
def wydma(u):u=u%1;return np.where(u<.74,(u/.74)**1.45,np.clip(1-(u-.74)/.26,0,1)**1.12)      # łagodny stok nawietrzny, stromy zawietrzny, ostra krawędź
def teren(X,Y):
    a=X*.92-Y*.40+9*fbm(X*.018,Y*.018,3,2)+2.2*fbm(X*.07,Y*.07,2,4);z=wydma(a/31+.18)*(3.4+3.0*fbm(X*.012,Y*.014,3,8))*smooth(30,70,np.abs(Y-10)+.25*np.maximum(0,-Y))
    z=np.maximum(z,0)*smooth(58,95,Y)*1.9+.35*fbm(X*.05,Y*.05,3,6)*smooth(4,20,Y)
    d=Y-grzb(X);G=grzbz(X);z=z*smooth(3,26,np.abs(d)+6*(d>0))+G*np.where(d<0,np.exp(-(np.abs(d)/11.5)**1.55),np.clip(1-d/7.5,0,1)**1.25)*(1.)      # długa wydma z karawaną
    for xc,H,w1,w2 in((-15-.42*(Y-24)+2.7*np.sin(.21*(Y-24)),5.0*smooth(17,35,Y)*smooth(66,50,Y),15.,5.6),(-1.0+.12*(Y-28)+2.4*np.sin(.23*(Y-25)),3.9*smooth(21,38,Y)*smooth(64,50,Y),12.,4.6),(21+.75*(Y-30)+2.*np.sin(.2*(Y-26)),4.4*smooth(26,44,Y)*smooth(66,52,Y),13.,5.)):
        q=X-xc;z=np.maximum(z,H*np.where(q<0,np.clip(1+q/w1,0,1)**1.35,np.clip(1-q/w2,0,1)**1.12)+.12*fbm(X*.12,Y*.12,3,7))      # wydmy z ostrą, krętą granią: jasny stok i cień
    z=z+1.25*smooth(3.2,13,X-2-.18*Y)*smooth(18,9,Y)*(1-.5*smooth(9,2,Y))+1.0*smooth(1.8,9,-X-1.2-.10*Y)*smooth(15.5,8,Y)
    far=smooth(110,190,Y);b=X*.95+Y*.30+26*fbm(X*.006,Y*.006,3,12);z=z*(1-far)+far*(wydma(b/92+.33)*(22+12*fbm(X*.004,Y*.005,2,15))+wydma(-(X*.8-Y*.5)/70)*8)
    return z
def zmarszczki(X,Y):      # drobne fale wiatru na piasku
    u=(X*.35+Y*.94)/.165+1.5*fbm(X*.55,Y*.55,3,20)*3.2+.8*fbm(X*2.2,Y*2.2,2,22);f=u%1;return .017*np.where(f<.68,(f/.68)**1.3,1-(f-.68)/.32)*smooth(17,9,Y)*(.55+.9*np.clip(fbm(X*.3,Y*.3,2,25)+.35,0,1))
r=np.random.RandomState(3);SL=[]
def trop(P,rozst,krok,wi):
    Q=spl([(x,y,0) for x,y in P],26);L=0;k=0
    for p,q in zip(Q,Q[1:]):
        p,q=np.array(p),np.array(q);L+=np.linalg.norm(q-p)
        if L>=krok:L=0;d=(q-p)/np.linalg.norm(q-p);n=np.array([-d[1],d[0],0]);k+=1;c=q+n*(rozst if k%2 else -rozst)+r.normal(0,.02,3);SL.append((c[0],c[1],math.atan2(d[1],d[0]),wi))
for o in(0,.55):trop([(-3.2+o,5.4),(-1.2+o,8.2),(1.4+o,11.2),(4.6+o,14.2),(8.0+o,17.2),(10.2+o,18.8)],.16,.46,1.)
trop([(.9,5.6),(1.9,8.),(3.8,10.8),(6.4,13.8),(9.2,17.0)],.10,.40,.62)
def terenS(X,Y):
    z=teren(X,Y);w=np.ones_like(z);dz=np.zeros_like(z)
    for x,y,a_,k in SL:
        m=(np.abs(X-x)<.4)&(np.abs(Y-y)<.4)
        if m.any():dx,dy=X[m]-x,Y[m]-y;u=dx*math.cos(a_)+dy*math.sin(a_);v=-dx*math.sin(a_)+dy*math.cos(a_);q=(u/(.15*k))**2+(v/(.11*k))**2;dz[m]+=-.032*k*np.exp(-q**1.6)+.016*k*np.exp(-((np.sqrt(q)-1.4)/.4)**2);w[m]*=1-np.exp(-q*.5)
    return z+zmarszczki(X,Y)*w+dz
g=lambda x,y:float(teren(np.array(float(x)),np.array(float(y))))
PI_=nm([(.25,'#b08254'),(.5,'#c39466'),(.78,'#d1a678')],1.1,9,.95,.30,.010,coords='World');PD=nm([(.25,'#b28658'),(.5,'#bf9264'),(.78,'#ca9e70')],.10,6,.95,.10,.02,coords='World');terrain(-13,13,3.7,18.5,.028,terenS,PI_);terrain(-24,24,18.45,34,.09,teren,PD);terrain(-60,60,33.9,76,.24,teren,PD);terrain(-40,-12.9,7,18.6,.12,teren,PD);terrain(12.9,40,7,18.6,.12,teren,PD);terrain(-60,-23.9,18.4,34,.2,teren,PD);terrain(23.9,60,18.4,34,.2,teren,PD);terrain(-240,240,75,420,.95,teren,PD)
# ================= namiot: czarna wełna w pasy na żerdziach, w środku dywany i lampa
TX,TY=X_(1282,23.),23.;TZ=g(TX,TY)-.05;cz=nm([(.35,'#17110e'),(.6,'#2a1f1a'),(.8,'#3a2c24')],1.2,8,.98,.5,.03,0,(.5,5,5));pa=nm([(.3,'#c8b896'),(.7,'#e8dcc0')],3,6,.95,.4,.02);L,W=3.55,2.1
ZP=lambda u:1.55+1.35*sum(np.exp(-((u-c)/.62)**2) for c in(-2.1,0,2.1));b=MB();NX,NY=61,25;V=[];U_=np.linspace(-L,L,NX);T_=np.linspace(-1,1,NY)
for u in U_:
    for t in T_:kr=abs(t);top=ZP(u)*(1-.05*abs(u));e=1.18+.10*math.sin(u*3.);z=top-(top-e)*(kr**1.35)-.10*math.sin(pi*kr)*(1-.4*math.cos(u*3));V.append((u*(1+.02*kr),t*W+(-.25 if t<0 else .1)*kr,z+.02*math.sin(u*7+t*5)))
V=np.array(V);
for i0,i1,m in((0,NX-1,cz),):
    pasy=lambda j:NY*.16<j<NY*.21 or NY*.79<j<NY*.84 or NY*.30<j<NY*.335 or NY*.665<j<NY*.70
    for mm,ok in((cz,False),(pa,True)):b.add((V,[(i*NY+j,(i+1)*NY+j,(i+1)*NY+j+1,i*NY+j+1) for i in range(NX-1) for j in range(NY-1) if bool(pasy(j))==ok]),mm,True)
o=b.obj((TX,TY,TZ),(0,0,.20));s=o.modifiers.new('g','SOLIDIFY');s.thickness=.03
b=MB();ze=wood('#7a5a3a','#4a3420',.7);[b.add(tube([(x,-W-.25,-.1),(x,-W-.22,1.24)],.035,8),ze) for x in(-3.4,-2.1,-.7,.7,2.1,3.4)];[b.add(tube([(x,0,-.1),(x,0,ZP(x)+.12)],.045,8),ze) for x in(-2.1,0,2.1)];li=mat('#b8a888',.9);[b.add(tube([(x,-W-.22,1.22),(x*1.18,-W-1.75,-.02)],.012,5),li) for x in(-3.4,-2.1,2.1,3.4)];[b.add(tube([(q*L,y,1.2),(q*(L+1.5),y*1.3,0)],.012,5),li) for q in(-1,1) for y in(-1.6,0,1.6)]
dyw=lambda c1,c2,c3:nm([(.40,c1),(.47,c2),(.53,c1),(.60,c3)],3.2,1,.95,.5,.015,0,(1.,3.2,1.));D1,D2,D3=dyw('#8a1e22','#e0b060','#1e3a5c'),dyw('#1e4a5c','#e8c888','#a03020'),dyw('#a8641e','#3a1a14','#e8d0a0')
n=40;ty=[(x,1.95+.05*math.sin(x*9),z) for x in np.linspace(-3.45,3.45,n) for z in(0,1.35)];b.add((np.array(ty),[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]),D1,True);[b.add((np.array([(q*3.45,y,z) for y in np.linspace(-1.2,1.95,12) for z in(0,1.3)]),[(2*i,2*i+2,2*i+3,2*i+1) for i in range(11)]),D1,True) for q in(-1,1)]
b.add(box(6.6,3.6,.03,.0),D3,False,(0,.1,.02));b.add(box(2.2,1.5,.03,.04),D1,False,(-1.6,-1.9,.0),(0,0,.12));b.add(box(1.8,1.3,.03,.04),D2,False,(1.0,-2.2,.0),(0,0,-.10))
for x,y,m,s in((-2.7,1.3,D2,1),(-1.9,1.45,D1,1.1),(.4,1.45,D3,1),(1.3,1.35,D1,1.),(2.4,1.2,D2,1.1),(-2.9,.2,D1,.9)):b.add(sph(1,20,12,1),m,True,(x,y,.24),(0,0,x),(.42*s,.20*s,.24*s))
ku=mat('#7a4a26',.45);b.add(rboxz:=box(.95,.52,.46,.03),ku,False,(-.8,1.3,0));[b.add(box(.04,.54,.48,.02),mat('#d8a848',.35,.8),False,(-.8+q*.34,1.3,0)) for q in(-1,1)];mo=BRASS('#e0aa54',.18);b.add(cyl(.42,.42,.02,36),mo,True,(.2,-.5,.28));b.add(cyl(.06,.10,.24,14),mo,True,(.2,-.5,.03));b.add(lathe(pro([(0,0),(.10,.01),(.13,.09),(.07,.19),(.045,.24),(.06,.27),(.02,.33),(0,.36)],5),24),mo,True,(.10,-.5,.30))
b.obj((TX,TY,TZ),(0,0,.20),bevel=.006)
def lampion(x,y,z,s=1.,en=160):      # ażurowa mosiężna lampa na łańcuszku
    b=MB();b.add(lathe(pro([(0,.0),(.05,0),(.06,.02),(0,.03)],3),16),mo,True);b.add(lathe(pro([(0,.30),(.09,.29),(.06,.36),(.02,.44),(0,.46)],4),16),mo,True);b.add(tube([(0,0,.45),(0,0,.78)],.006,5),mo)
    for i in range(10):q=i*pi/5;b.add(tube(spl([(.055*math.cos(q),.055*math.sin(q),.02),(.125*math.cos(q+.3),.125*math.sin(q+.3),.14),(.085*math.cos(q+.6),.085*math.sin(q+.6),.29)],5),.007,5),mo)
    b.obj((x,y,z),(0,0,0),s);one(sph(.07,16,10,1.3),em('#ffbe6a',22),(x,y,z+.14*s),sc=s);pt((x,y,z+.14*s),en,'#ffa652',.10)
c_,s_=math.cos(.2),math.sin(.2);tl=lambda x,y,z:(TX+x*c_-y*s_,TY+x*s_+y*c_,TZ+z);lampion(*tl(-1.35,-.9,.72),1.5,260);lampion(*tl(1.45,-.9,.72),1.5,220)
# ================= ognisko
OX,OY=X_(1238,18.4),18.4;OZ=g(OX,OY);bonfire(OX,OY,OZ,.52,620,True,17);b=MB();[b.add(tube([(OX+.62*math.cos(q),OY+.62*math.sin(q),OZ-.1),(OX+.03*math.cos(q),OY+.03*math.sin(q),OZ+1.55)],.022,7),ze) for q in(.4,2.5,4.6)];b.add(tube([(OX,OY,OZ+1.52),(OX,OY,OZ+1.10)],.007,5),mat('#30343a',.4,.8));b.add(lathe(pro([(0,0),(.12,.01),(.16,.10),(.13,.20),(.05,.24),(.03,.28),(0,.29)],5),24),mat('#2a2622',.5,.6),True,(OX,OY,OZ+.82));b.add(tube(spl([(OX+.13,OY,OZ+.92),(OX+.24,OY,OZ+1.0),(OX+.28,OY,OZ+1.07)],5),.022,8),mat('#2a2622',.5,.6));b.obj()
b=MB();[b.add(tube([(OX-1.6+.1*i,OY+.6+.05*i,OZ+.07+.09*(i%2)),(OX-.8+.1*i,OY+.9-.1*i,OZ+.09+.09*(i%2))],.045,8),ze) for i in range(5)];b.add(sph(1,18,12),D1,True,(OX+1.35,OY-.1,OZ+.16),(0,0,.4),(.42,.26,.17));b.add(sph(1,18,12),D2,True,(OX-1.35,OY-.35,OZ+.16),(0,0,-.3),(.42,.26,.17));b.obj()
# leżący i stojący wielbłąd przy namiocie, dzbany
o=razem(wielblad(0,0,True));x,y=X_(1462,21.),21.;o.location=(x,y,g(x,y)-.02);o.rotation_euler=(0,0,2.75);o=razem(wielblad(0,0,True,nm([(.3,'#9a7a56'),(.7,'#d0b48c')],3,8,.95,.4,.03)));x,y=X_(1548,24.),24.;o.location=(x,y,g(x,y)-.02);o.rotation_euler=(0,0,2.9)
b=MB();gl=nm([(.3,'#8a4e30'),(.7,'#b87850')],4,7,.8,.35,.02)
for px,Y,s in((1392,19.6,1.),(1408,19.9,.8),(1372,20.,.72)):x=X_(px,Y);b.add(lathe(pro([(0,0),(.14,.0),(.25,.22),(.24,.42),(.10,.60),(.085,.72),(.13,.78),(.10,.78),(.07,.70),(0,.6)],6),28),gl,True,(x,Y,g(x,Y)-.03),(0,0,0),s)
b.obj()
# ================= akacja: płaska, parasolowata korona
def akacja(h=4.6,R_=3.0,seed=0):
    r=np.random.RandomState(seed);b=MB();ko=nm([(.3,'#2c221c'),(.7,'#5e4c3e')],4,8,.95,.9,.05,0,(3,3,.6));P=spl([(0,0,-.2),(.12,.0,h*.22),(-.05,.05,h*.40)],8);b.add(tube(P,list(np.linspace(.21,.13,len(P))),12),ko);T=[]
    for i in range(9):
        a_=i*2*pi/9+r.uniform(-.25,.25);rr_=R_*r.uniform(.45,.98);e=np.array([rr_*math.cos(a_),rr_*math.sin(a_),h*r.uniform(.84,.95)-.10*(rr_/R_)**2*h*.5]);p0=np.array([-.05,.05,h*(.36+.05*(i%3)*.5)]);mi=p0+(e-p0)*[.42,.42,.55]+[0,0,.12*h*.2];S=spl([tuple(p0),tuple(mi),tuple(e)],8);b.add(tube(S,list(np.linspace(.085,.022,len(S))),8),ko)
        for j in range(9):
            t=r.uniform(.45,1.);k=min(len(S)-1,int(t*(len(S)-1)));p=np.array(S[k]);d=r.uniform(-1,1,3)*[1.05,1.05,.0];q=p+d*R_*.30;q[2]=h*(1.0-.055*(np.hypot(q[0],q[1])/R_)**2)+r.uniform(-.16,.05);m_=(p+q)/2+[0,0,-.12];b.add(tube(spl([tuple(p),tuple(m_),tuple(q)],5),list(np.linspace(.022,.006,11)),5),ko);T.append(q)
    T=np.array(T);n=230;c=np.repeat(T,n,0)+r.normal(0,1,(len(T)*n,3))*[.30,.30,.085];a=r.normal(0,1,(len(c),3));d,u,v=basis(a);s=.026*r.uniform(.6,1.4,(len(c),1));b.quads(np.stack([c-u*s*.6,c-v*s*1.6,c+u*s*.6,c+v*s*1.6],1),leaf('#33402a','#5c6a40',.25));return b.obj()
o=akacja(4.7,3.1,4);x,y=X_(40,25.),25.;o.location=(x,y,g(x,y));o=akacja(3.4,2.2,9);x,y=X_(-52,34.),34.;o.location=(x,y,g(x,y))
# suche krzewy i kamienie
KR=[]
for i in range(3):
    b=MB();rk=np.random.RandomState(i);w=mat('#6e5a46',.95)
    for j in range(46):a_=rk.uniform(0,6.28);l=rk.uniform(.25,.62);e=np.array([math.cos(a_)*l*.8,math.sin(a_)*l*.8,l*rk.uniform(.5,1.)]);b.add(tube(spl([(0,0,0),tuple(e*.5+[0,0,.05]),tuple(e)],4),[.008,.007,.006,.005,.004,.004,.003,.002,.002],4),w)
    KR.append(szer(b.obj()))
for i,(px,Y,s) in enumerate(((180,9.2,1.0),(236,10.4,.75),(118,12.,.9),(330,8.2,.8),(1502,9.4,1.05),(1440,11.6,.7),(700,9.4,.62),(1040,12.4,.7),(560,14.2,.8),(90,16.5,1.1),(980,7.8,.55))):x=X_(px,Y);inst(KR[i%3],(x,Y,g(x,Y)-.02),i*1.3,s)
for i,(px,Y,s) in enumerate(((210,9.8,.16),(152,9.5,.10),(1530,9.9,.17),(1480,9.2,.09),(860,8.6,.10),(885,8.75,.06),(420,9.4,.08))):x=X_(px,Y);rock((x,Y,g(x,Y)),s,i,nm([(.3,'#5a4838'),(.7,'#94785c')],4,7,.9,.6,.03))
rzut=lambda p:[round(800+F*p[0]/p[1],1),round(HO+F*(OKO-p[2])/p[1],1)]
# droga karawany: najwyższy punkt grzbietu widziany z kamery
DR=[]
for px in range(-260,1861,20):
    Y=np.linspace(44,60,321);X=(px-800)/F*Y;z=teren(X,Y);s=(z-OKO)/Y;i=int(np.argmax(s));DR.append([px,round(float(HO-F*s[i]),1),round(F/float(Y[i]),2)])
json.dump(dict(droga=DR,ognisko=rzut((OX,OY,OZ+.5)),lampy=[rzut(tl(-1.35,-.9,.93)),rzut(tl(1.45,-.9,.93))],grzbiet=49),open(A.out+'/rzut-wydmy.json','w'))
renderuj('wydmy')
