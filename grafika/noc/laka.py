"""Motyw „Spadające gwiazdy” (3.39.0): nizina nocą – kwitnąca łąka, samotny dąb z ławką i latarenką, strumień, w oddali wieś i ściana lasu. Jednostka = 1 m.
v/bin/python -W ignore grafika/noc/laka.py <katalog> [-w 1600] [-s 16]     Potem zloz.py meteory."""
from scena import *
F,HO,OKO=900.,590.,1.30;kit.reset(812);kamera(F,HO,OKO)
KA=lambda x,y:((x-800)/F,1,(HO-y)/F);PA=(NB.biegun(KA(40,560),KA(560,0)),NB.norm(np.array(KA(150,420),np.float32)));G=[(0,'#2b4c62'),(.05,'#21405e'),(.2,'#14264c'),(.5,'#0c1836'),(1,'#080e24')]
swiat(NB.swiat(G,PA,1.3,1024,.8,5000),2.6,1.0)
sun(-112,34,2.6,'#b4ccff',5);area((-3,-5,8),(0,7,0),420,'#a2bcff',9)
def strum(Y):return -3.1+2.5*np.sin(Y*.115+.55)-.12*Y+.0011*Y*Y
def teren(X,Y):
    d=np.abs(X-strum(Y));w=.45+.030*np.maximum(Y,0);o=.10*fbm(X*.25,Y*.25,4,1)+.05*fbm(X*.9,Y*.9,3,2)
    o=o+.42*smooth(1.0,3.2,-X-.12*np.maximum(Y,0))*smooth(6.5,2.0,Y)+.40*smooth(1.0,3.0,X-.10*np.maximum(Y,0))*smooth(6.0,2.0,Y)       # wyższe brzegi po bokach kadru
    o=o+.55*np.exp(-(((X-11.2)/7)**2+((Y-26)/6.5)**2));return o+3.2*smooth(80,210,Y)-.62*smooth(w*1.9,w*.55,d)*smooth(4.5,8,Y)
tm=nm([(.35,'#1e3018'),(.65,'#3c5628')],1.6,7,.95,.6,coords='World');terrain(-14,14,.3,30,.12,teren,tm);terrain(-130,130,30,420,1.4,teren,nm([(.3,'#22341c'),(.5,'#3c5030'),(.7,'#5a5c34')],.05,5,.95,.2,coords='World',stretch=(.35,1,1)))
plane(water('#07141c',.02,1.6,.10,.02),160,-.27)
f=teren;g=lambda x,y:float(teren(np.array(float(x)),np.array(float(y))));sucho=lambda x,y:abs(x-float(strum(np.array(y))))<.42+.03*max(y,0) and y>4.5
# trawy
grass((-9,9,.75,9),15000,.34,('#33552a','#7d9a48'),f,sucho,w=.0055,blades=18);grass((-26,26,8,34),17000,.30,('#33552a','#7d9a48'),f,sucho,w=.012,blades=12);grass((-62,62,30,95),9000,.42,('#2f4c28','#66803e'),f,sucho,w=.035,blades=9)
def klos(h,seed):      # wysoka trawa z kłosem
    r=np.random.RandomState(seed);b=MB();m=leaf('#7a8448','#b8b078',.3)
    for i in range(7):
        a_=r.uniform(0,2*pi);hh=h*r.uniform(.7,1.05);be=hh*r.uniform(.05,.28);x,y=r.uniform(-.06,.06,2);P=[(x+math.cos(a_)*be*t*t,y+math.sin(a_)*be*t*t,hh*t) for t in np.linspace(0,1,7)];b.add(tube(P,[.0034,.003,.0028,.0024,.002,.0016,.001],4,False),m);e=np.array(P[-1]);d=e-np.array(P[-2]);d/=np.linalg.norm(d)
        for k in range(16):q=e+d*(.010*k-.03);w=np.array([math.cos(k*2.4),math.sin(k*2.4),.9]);w/=np.linalg.norm(w);s=.013*(1-abs(k-7)/11);b.quads(np.array([[q-w*s*.2,q+np.cross(w,d)*s*.28,q+w*s,q-np.cross(w,d)*s*.28]]),m)
    return rr(szer(b.obj()),'trawa')
KL=[klos(h,i) for i,h in enumerate((.72,.9,.62))]
# kwiaty łąkowe z bliska: maki, chabry, rumianki, dzwonki, koniczyna
def platek(b,m,c0,a_,L,w,un,zw=0,n=5,ko=1.):
    P=[];ca,sa=math.cos(a_),math.sin(a_)
    for i in range(n+1):t=i/n;r_=L*t;z_=un*L*t-zw*L*t*t;W=w*math.sin(pi*(.10+.80*t*ko))**.8;P.append((r_,z_,W))
    Q=[]
    for i in range(n):
        (r0,z0,w0),(r1,z1,w1)=P[i],P[i+1]
        for u0,u1 in((-1,0),(0,1)):Q.append([(c0[0]+r*ca-u*W*sa,c0[1]+r*sa+u*W*ca,c0[2]+z+abs(u)*W*.22) for r,z,W,u in((r0,z0,w0,u0),(r0,z0,w0,u1),(r1,z1,w1,u1),(r1,z1,w1,u0))])
    b.quads(np.array(Q),m,True)
def kwiat(k,h,seed):
    r=np.random.RandomState(seed);b=MB();zi=leaf('#3c6a30','#6a9444',.3);le=(r.uniform(-.09,.09),r.uniform(-.09,.09));P=[(0,0,0),(le[0]*.3,le[1]*.3,h*.5),(le[0],le[1],h)];b.add(tube(spl(P,5),.0042,6),zi);c=(le[0],le[1],h)
    for i in range(5):a_=r.uniform(0,6.28);platek(b,zi,(le[0]*.1,le[1]*.1,h*r.uniform(.04,.5)),a_,r.uniform(.07,.13),.013,1.0,.7)
    n0=len(b.V);c0=c;c=(0,0,0)
    if k=='mak':
        m=leaf('#e0301c','#c81e14',.45)
        for i in range(4):platek(b,m,c,i*pi/2+.3,.052,.044,.95 if i%2 else .75,.45,6,1.05)
        b.add(sph(.010,12,8,1.2),mat('#1c1a16',.8),True,(c[0],c[1],c[2]+.010))
        for i in range(14):q=i*2.4;b.add(tube([(c[0],c[1],c[2]+.006),(c[0]+.017*math.cos(q),c[1]+.017*math.sin(q),c[2]+.022)],.0009,4),mat('#1a1622',.8))
    elif k=='chaber':
        m=leaf('#3a5cf0','#5a7cff',.4)
        for i in range(10):
            a_=i*pi/5;platek(b,m,c,a_,.036,.010,.75,.3,4,1.15)
            for d in(-.32,.32):platek(b,m,(c[0]+.016*math.cos(a_),c[1]+.016*math.sin(a_),c[2]+.010),a_+d,.024,.007,.6,.2,3,1.2)
        b.add(sph(.012,12,8,.8),mat('#5a2c8a',.7),True,(c[0],c[1],c[2]+.006));b.add(lathe(pro([(0,-.026),(.010,-.022),(.012,-.010),(.008,0),(0,0)],4),12),zi,True,c)
    elif k=='rumianek':
        m=leaf('#f8f8f4','#e8ecf4',.35)
        for i in range(17):platek(b,m,c,2*pi*i/17+r.uniform(-.05,.05),.034,.0072,.12,.25,4,1.1)
        b.add(sph(.0125,14,8,.75),mat('#ffc21e',.7),True,(c[0],c[1],c[2]+.003))
    elif k=='dzwonek':
        c=c0;m=leaf('#8a62e0','#a67cf0',.45)
        for q in range(5):
            z=h*(1-.11*q);a_=q*2.2;e=(c[0]*z/h+.026*math.cos(a_),c[1]*z/h+.026*math.sin(a_),z-.004)
            for i in range(5):platek(b,m,e,i*2*pi/5+q,.030,.011,-.9,-.35,4,1.1)
    elif k=='jaskier':
        m=leaf('#ffd022','#ffbe10',.35)
        for i in range(5):platek(b,m,c,i*2*pi/5,.020,.013,.7,.5,4,1.05)
        b.add(sph(.006,10,6),mat('#c89a10',.7),True,(c[0],c[1],c[2]+.004))
    if k!='dzwonek':
        q=r.uniform(.45,1.05);M_=np.array(Euler((q,r.uniform(-.3,.3),0)).to_matrix());b.V[n0:]=[np.asarray(v)@M_.T+np.array(c0) for v in b.V[n0:]]
    return rr(szer(b.obj()),'trawa')
r=np.random.RandomState(11);KW={k:[kwiat(k,h*q,i*7+j) for j,q in enumerate((.85,1.,1.15))] for i,(k,h) in enumerate((('mak',.62),('chaber',.66),('rumianek',.50),('dzwonek',.58),('jaskier',.40)))};UD=(('mak',.27),('chaber',.23),('rumianek',.28),('dzwonek',.10),('jaskier',.12))
def losk():
    q=r.rand();
    for k,p in UD:
        q-=p
        if q<0:return k
    return 'rumianek'
for n,y0,y1,s0,s1,pot in((460,.95,2.6,.85,1.15,1.),(1100,2.4,7.,.9,1.25,1.2),(2300,6.,20.,1.05,1.4,1.3),(1700,17,46,1.25,1.7,1.2)):
    k=0
    while k<n:
        y=y0+(y1-y0)*r.rand()**pot;hw=.98*y+.5;x=r.uniform(-hw,hw);k+=1
        if sucho(x,y) or fbm(np.array(x*.5/(1+y*.05)),np.array(y*.4/(1+y*.05)),3,5)<(-.34 if y<9 else -.12):continue
        if y<1.5 and abs(x)<.42*y:continue            # środek z bliska niższy
        inst(KW[losk()][r.randint(0,3)],(x,y,g(x,y)-.02),r.uniform(-.9,.9),r.uniform(s0,s1))
        if r.rand()<.55:inst(KL[r.randint(0,3)],(x+r.uniform(-.1,.1),y+r.uniform(-.1,.1),g(x,y)-.02),r.uniform(0,6),r.uniform(s0,s1)*.95)
# ================= dąb z ławką i latarenką
DX,DY=11.2,26.;DZ=g(DX,DY)
def dab(h=9.6,seed=3):
    r=np.random.RandomState(seed);b=MB();ko=nm([(.3,'#2c241c'),(.55,'#54463a'),(.75,'#76685a')],2.6,9,.95,1.,.10,0,(2.2,2.2,.5),.5);K=[]
    def gal(p,d,l,ra,lv):
        P=[np.array(p,float)];d=np.array(d,float);n=6
        for i in range(n):d=d+r.normal(0,.16,3)+np.array([0,0,.05 if lv else 0]);d/=np.linalg.norm(d);P.append(P[-1]+d*l/n)
        b.add(tube(spl([tuple(q) for q in P],3),[ra*(1-.52*i/(3*n)) for i in range(3*n+1)],12 if lv<2 else 7),ko)
        if lv>=3:K.append((P[-1],l));K.append((P[-3],l));return
        m=(6,5,4,3)[lv]
        for i in range(m):
            t=.45+.55*(i+.6)/m if lv else .72+.28*(i+1)/m;q=P[min(n,int(round(t*n)))];a_=2*pi*i/m+r.uniform(-.5,.5)+lv;u=np.array([math.cos(a_),math.sin(a_),r.uniform(.05,.75) if lv<2 else r.uniform(-.25,.7)]);v=u*.85+d*(.38 if lv else .30);gal(q,v/np.linalg.norm(v),l*r.uniform(.55,.78)*(1.18 if lv==0 else 1),ra*.52,lv+1)
    gal((0,0,-.2),(0.02,0,1),h*.36,.50,0)
    for i in range(7):a_=i*.9+.2;b.add(tube(spl([(.30*math.cos(a_),.30*math.sin(a_),.75),(.62*math.cos(a_),.62*math.sin(a_),.18),(1.35*math.cos(a_),1.35*math.sin(a_),-.12)],6),[.20*(1-i_/14)+.03 for i_ in range(13)],8),ko)
    for i in range(430):
        v=r.normal(0,1,3);v/=np.linalg.norm(v);v[2]=v[2] if v[2]>-.45 else -v[2]*.5;gu=1+.30*float(fbm(np.array(v[0]*2.3+4),np.array(v[2]*2.6+v[1]*1.7),3,9))/.5;K.append((np.array([0,0,h*.62])+v*np.array([4.7,4.7,3.45])*gu*r.uniform(.55,1.)**.6,1.))
    lm=leaf('#2c4a26','#5c7c38',.4);Q=[]
    for p,l in K:
        n=95;c=p+r.normal(0,1,(n,3))*np.array([.50,.50,.36]);v=r.normal(0,1,(n,3));v/=np.linalg.norm(v,axis=1)[:,None];w=np.cross(v,r.normal(0,1,(n,3)));w/=np.linalg.norm(w,axis=1)[:,None]+1e-6;s=r.uniform(.055,.105,n)[:,None];Q.append(np.stack([c-v*s,c+w*s*.6,c+v*s,c-w*s*.6],1))
    b.quads(np.concatenate(Q),lm);print('dąb: kępek',len(K),flush=True);return rr(b.obj((DX,DY,DZ),(0,0,.4)),'drzewo')
dab()
dr=wood('#7a5a38','#46301c');b=MB();lx,ly=DX-2.3,DY-2.0;lz=g(lx,ly)
for i in range(3):b.add(box(1.9,.115,.045,.44),dr,False,(0,-.13+.13*i,0))
for i in range(2):b.add(box(1.9,.04,.12,.66+.17*i),dr,False,(0,.26,0),(-.16,0,0))
for x in(-.75,.75):b.add(box(.09,.42,.44,0),dr,False,(x,0,0));b.add(box(.08,.06,.9,0),dr,False,(x,.25,0),(-.12,0,0))
b.obj((lx,ly,lz),(0,0,-.25),1.15,bevel=.012,seg=2)
CZ=mat('#24211e',.45,.8)
def latarenka(x,y,z,s=1.,en=60):     # latarenka z rączką
    b=MB();b.add(lathe(pro([(0,0),(.075,0),(.080,.02),(.06,.03),(0,.03)],4),24),CZ,True);b.add(lathe(pro([(0,.21),(.075,.21),(.06,.235),(.03,.26),(0,.262)],4),24),CZ,True)
    for i in range(4):q=i*pi/2+.4;b.add(tube([(.064*math.cos(q),.064*math.sin(q),.02),(.064*math.cos(q),.064*math.sin(q),.215)],.004,6),CZ)
    b.add(tube([(.05*math.cos(q),0,.255+.07*math.sin(q)) for q in np.linspace(0,pi,14)],.004,6),CZ);b.obj((x,y,z),(0,0,.3),s);one(lathe(pro([(0,.03),(.030,.05),(.036,.10),(.018,.16),(0,.185)],6),20),em('#ffbe6a',12),(x,y,z),sc=s);pt((x,y-.12*s,z+.13*s),en,'#ffa654',.06)
latarenka(lx+.55,ly-.05,lz+.555,1.7,150);LT=(lx+.55,ly-.05,lz+.555+.17)
latarenka(1.98,2.55,g(1.98,2.55)-.02,1.05,7) if 0 else None
# płot z żerdzi, bele siana
pl_=nm([(.3,'#4a4238'),(.7,'#8a7e6c')],2,8,.9,.5,.02,0,(1,6,6));b=MB();PP=[]
for i in range(12):x=17.5-i*2.1;y=36+.5*math.sin(i);PP.append((x,y,g(x,y)))
b=MB();[b.add(tube([(x,y,z-.2),(x+U(-.04,.04),y,z+1.12)],.055,8),pl_) for x,y,z in PP];[b.add(tube([(p[0]+.15,p[1]-.06,p[2]+h),(q[0]-.15,q[1]-.06,q[2]+h+U(-.05,.05))],.036,7),pl_) for p,q in zip(PP,PP[1:]) for h in(.48,.88)];b.obj()
si=nm([(.3,'#8a7434'),(.7,'#d0b464')],9,6,.95,.8,.03,0,(1,5,5))
for x,y,rz,s in((-17.5,34,.5,1.),(-11.,47,-.3,1.),(19.5,31,.9,1.),(26,45,.2,1.),(5,58,.7,1.)):b=MB();b.add(lathe(pro([(0,0),(.70,0),(.76,.06),(.76,1.14),(.70,1.2),(0,1.2)],3),44),si,True,(0,0,0),(0,pi/2,0));b.obj((x-.6,y,g(x,y)+.70),(0,0,rz),s*1.05)
# ================= dal: kępy drzew na miedzach, wieś z kościołem, ściana lasu
SW=[szer(swierk(h,20+i,1.1,.04,leaf('#1c3430','#2e4a3c',.1),szer=.20)) for i,h in enumerate((15,18))];LI=[szer(tree(h,('#22382a','#3a5236'),seed=30+i,n=70,ls=.24,tr=.5)) for i,h in enumerate((10,12,9))]
rs=np.random.RandomState(3)
for i in range(330):x=rs.uniform(-330,330);y=rs.uniform(330,372)+18*math.sin(x*.02);inst((SW+LI)[rs.randint(0,5)],(x,y,2.6),rs.uniform(0,6),rs.uniform(.8,1.25))
for x0,x1,y0,n in((-118,-52,150,26),(38,120,175,30),(-30,10,230,18),(60,86,98,9),(-78,-60,92,7)):
    for i in range(n):t=(i+rs.uniform(-.4,.4))/n;x=x0+(x1-x0)*t;inst(LI[rs.randint(0,3)],(x,y0+rs.uniform(-3,3)+.1*(x-x0),g(x,y0)-.3),rs.uniform(0,6),rs.uniform(.6,1.05))
def dom(x,y,w,rz,ok=2):
    b=MB();b.add(box(w,6,3.2,0),mat('#b8ac98',.9),False);V=np.array([(-w/2-.4,-3.5,3.0),(w/2+.4,-3.5,3.0),(w/2+.4,3.5,3.0),(-w/2-.4,3.5,3.0),(-w/2-.4,0,6.4),(w/2+.4,0,6.4)],float);b.add((V,[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)]),mat('#4a2c24',.9),False)
    for i in range(ok):b.add(box(1.1,.1,1.3,1.1),em('#ffb454',7),False,(-w/2+w*(i+.7)/(ok+.4),-3.05,0))
    b.obj((x,y,g(x,y)-.3),(0,0,rz))
for x,y,w,rz,ok in((-104,206,10,.2,2),(-90,214,9,-.3,1),(-74,205,11,.1,2),(-60,216,9,.4,1),(-46,208,10,-.15,2),(-118,216,9,.1,1)):dom(x,y,w,rz,ok)
b=MB();b.add(box(9,16,8,0),mat('#cfc6b6',.9),False,(6.5,6,0));V=np.array([(1.6,-2.4,7.8),(11.4,-2.4,7.8),(11.4,14.4,7.8),(1.6,14.4,7.8),(6.5,-2.4,13.),(6.5,14.4,13.)],float);b.add((V,[(0,4,5,3),(1,2,5,4),(0,1,4),(3,5,2)]),mat('#54302a',.9),False);b.add(box(5,5,15,0),mat('#d4ccbc',.9),False);b.add(lathe([(0,15),(3.4,15),(2.6,16.6),(1.2,18.8),(1.5,20.),(.3,23.5),(0,26)],8),mat('#3c4a48',.5,.5),False,(0,0,0),(0,0,pi/8));b.add(box(1.,.1,2.2,9.6),em('#ffc070',4),False,(0,-2.55,0));b.obj((-82,232,2.9),(0,0,.1))
rzut=lambda p:[round(800+F*p[0]/p[1],1),round(HO+F*(OKO-p[2])/p[1],1)]
import json;json.dump(dict(f=F,ho=HO,oko=OKO,lampa=rzut(LT),dab=rzut((DX,DY,DZ+4)),wies=[rzut((x,208,1.5)) for x in(-104,-74,-46)]),open(A.out+'/rzut.json','w'))
renderuj('meteory')
