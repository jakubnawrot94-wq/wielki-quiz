"""Motyw „Jezioro o północy” (3.39.0): pomost z latarnią, łódka, trzciny, grążele, las na drugim brzegu i chatka. Jednostka = 1 m, lustro wody z=0.
v/bin/python -W ignore grafika/noc/jezioro.py <katalog> [-w 1600] [-s 16]     Potem zloz.py jezioro."""
from scena import *
F,HO,OKO=900.,335.,2.2;kit.reset(2412);kamera(F,HO,OKO);KS=((105-800)/F,1,(335-128)/F)     # kierunek księżyca (na obrazie 105,128)
G=[(0,'#2f5a74'),(.05,'#234a6c'),(.18,'#13284e'),(.5,'#0a1636'),(1,'#060d24')];swiat(NB.swiat(G,None,0,1024,.8,5000),1.5,1.0)
def px(x,y,z=0.):Y=F*(OKO-z)/(y-HO);return ((x-800)/F*Y,Y,z)      # piksel → punkt na wysokości z
# księżyc: światło i tarcza do odbić (na obrazie dorysowuje ją zloz.py)
az=math.degrees(math.atan2(KS[0],KS[1]));el=math.degrees(math.atan2(KS[2],math.hypot(KS[0],KS[1])));sun(az,el,1.5,'#bcd2ff',1.2)
d=Vector(KS).normalized()*700;m=one(sph(11.5,32,16),em('#fff0cf',26),tuple(Vector((0,0,OKO))+d));m.visible_camera=False;m.visible_diffuse=False;m.visible_shadow=False
area((3,-3,7),(1,9,0),230,'#8fb2ff',6)                       # chłodne światło zza kamery, żeby pomost i trzciny nie były czarne
# woda
def tafla():
    m=bpy.data.materials.new('tafla');m.use_nodes=True;t=m.node_tree;b=kit._bsdf(m);b.inputs['Base Color'].default_value=(*H('#04141c'),1);b.inputs['Roughness'].default_value=.022;b.inputs['IOR'].default_value=1.33;b.inputs['Specular IOR Level'].default_value=.62
    N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');prev=None
    for sc,st,di in((.55,(.40,1.,1),.075),(2.1,(.42,1.,1),.022),(7.,(.55,1.,1),.0040)):
        mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=sc;no.inputs['Detail'].default_value=2;bu=N('ShaderNodeBump');bu.inputs['Strength'].default_value=1;bu.inputs['Distance'].default_value=di;L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],no.inputs['Vector']);L(no.outputs[0],bu.inputs['Height'])
        if prev:L(prev.outputs[0],bu.inputs['Normal'])
        prev=bu
    L(prev.outputs[0],b.inputs['Normal']);m['ruch']='woda';return m
one((np.array([(-500,-6,0),(500,-6,0),(500,420,0),(-500,420,0)],float),[(0,1,2,3)]),tafla(),smooth=False)
# drugi brzeg: wzgórza z lasem
def brzeg(x):return 118+16*np.sin(x*.021+1.1)+9*np.sin(x*.053+.4)
def teren(X,Y):b=brzeg(X);q=Y-b;return np.where(q<0,-.6,.25+np.minimum(q,14)*.05+smooth(10,130,q)*(9+11*fbm(X*.011,Y*.010,4,3)+15*np.exp(-((X-55)/70)**2)+11*np.exp(-((X+95)/60)**2)))
terrain(-260,260,95,330,2.2,teren,nm([(.35,'#16241c'),(.7,'#27382a')],.4,6,.95,.5,coords='World'))
SW=[szer(swierk(h,20+i,1.2,.04,leaf('#1c3430','#2e4a3c',.1),szer=.20)) for i,h in enumerate((13,16,11))];LI=[szer(sosna_cala(h,30+i)) for i,h in enumerate((14,12))]
rs=np.random.RandomState(6)
for i in range(900):
    x=rs.uniform(-190,190);q=abs(rs.normal(0,1))*38*(i%4!=0)+rs.uniform(1.5,6);y=float(brzeg(np.array(x))+q);z=float(teren(np.array(x),np.array(y)))
    if 46<x<62 and q<13:continue
    inst((SW+LI)[int(rs.randint(0,5)) if fbm(np.array(x*.03),np.array(y*.03),3,8)>-.05 else int(rs.randint(0,3))],(x,y,z-.2),rs.uniform(0,6),rs.uniform(.55,1.05))
# chatka na drugim brzegu z ciepłymi oknami
x,y=53.,float(brzeg(np.array(53.)))+4.5;z=float(teren(np.array(x),np.array(y)));b=MB();sc=wood('#6a4a30','#3a2616');b.add(box(7,5,3.0,0),sc,False);V=np.array([(-4.1,-3.2,2.8),(4.1,-3.2,2.8),(4.1,3.2,2.8),(-4.1,3.2,2.8),(-4.1,0,5.6),(4.1,0,5.6)],float);b.add((V,[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)]),mat('#2a2420',.9),False);b.add(box(.8,.8,2.2,4.2),mat('#4a4038',.9),False,(2.0,.8,0));b.add(box(2.0,.1,1.15,1.05),em('#ffb050',5),False,(-1.6,-2.52,0));b.add(box(.10,.14,1.15,1.05),mat('#2a2018',.8),False,(-1.6,-2.54,0));b.add(box(1.0,.1,2.0,.1),mat('#3a2416',.8),False,(1.5,-2.52,0));b.add(sph(.16,12,8),em('#ffc070',14),True,(2.5,-2.75,2.2));b.obj((x,y,z-.2),(0,0,.10),1.75);pt((x+3.6,y-6.5,z+3.2),420,'#ffa850',.4)
# ================= pomost
P0,P1=np.array([1.12,2.0]),np.array([6.75,15.2]);dv=(P1-P0)/np.linalg.norm(P1-P0);nv=np.array([dv[1],-dv[0]]);DL=np.linalg.norm(P1-P0);ZD=.46;SP=.70
des=nm([(.25,'#3a332c'),(.5,'#6a5e50'),(.8,'#8c7e6c')],1.5,10,.72,.5,.02,0,(7,.7,7),.5);bel=nm([(.3,'#2c2620'),(.7,'#54483c')],1.6,9,.85,.6,.03,0,(6,6,.8))
rz=-math.atan2(dv[0],dv[1]);r=np.random.RandomState(4);n=int(DL/.185);b=MB()
for i in range(n):
    t=i*.185;p=P0+dv*t;b.add(box(2*SP+r.uniform(-.05,.07),.165,.045,0),des,False,(p[0]+nv[0]*r.uniform(-.02,.02),p[1],ZD-.045+r.uniform(-.006,.006)),(r.normal(0,.006),r.normal(0,.006),rz+r.normal(0,.012)))
b.obj(bevel=.006,seg=2);b=MB()
for sg in(-1,1):p=(P0+P1)/2+nv*sg*(SP-.14);b.add(box(.12,DL,.15,0),bel,False,(p[0],p[1],ZD-.21),(0,0,rz))
b.obj(bevel=.01,seg=2);pal=[]
def pal_(t,sg,h=.42,ra=.085):
    p=P0+dv*t+nv*sg*(SP+.07);b=MB();b.add(tube([(p[0],p[1],-1.4),(p[0]+r.uniform(-.015,.015),p[1],ZD+h)],[ra*1.08,ra],20),bel);b.add(sph(ra,20,8,.35),bel,True,(p[0],p[1],ZD+h));b.obj();pal.append((p[0],p[1],ZD+h));return p
for t in(1.7,5.0,8.4,11.6,DL-.25):
    for sg in(-1,1):pal_(t,sg)
lina=nm([(.3,'#6a5a40'),(.7,'#a89470')],30,5,.9,.6,.01)
def zwoj(p,z,ra=.10,k=4):
    b=MB()
    for i in range(k):b.add(torus(ra+.004*(i%2),.014,28,8),lina,True,(p[0],p[1],z+i*.026))
    b.obj()
for k in(2,3,7):zwoj(pal[k],pal[k][2]-.22)
# latarnia na słupie (bliżej) i mała na końcu pomostu
MOS=mat('#b98a44',.3,1);CZ=mat('#24211e',.45,.8)
def latarnia(p,h,s=1.,en=60):
    x,y=p[0],p[1];b=MB();b.add(tube([(x,y,-1.),(x,y,ZD+h)],[.075,.055],18),bel);ax,ay=-nv[0]*.36,-nv[1]*.36;zz=ZD+h-.12;b.add(tube(spl([(x,y,zz),(x+ax*.6,y+ay*.6,zz+.10),(x+ax,y+ay,zz+.02)],8),.016,8),CZ);b.obj();lx,ly,lz=x+ax,y+ay,zz-.06;b=MB();b.add(tube([(lx,ly,lz+.08),(lx,ly,lz-.02)],.006,6),CZ)
    b.add(lathe(pro([(.0,.0),(.05,-.012),(.115,-.06),(.12,-.075),(.0,-.075)],5),28),CZ,True,(lx,ly,lz),sc=s);b.add(lathe(pro([(.0,-.36),(.10,-.36),(.105,-.335),(.0,-.325)],5),28),CZ,True,(lx,ly,lz),sc=s)
    for i in range(4):q=i*pi/2+.5;b.add(tube([(lx+.092*s*math.cos(q),ly+.092*s*math.sin(q),lz-.07*s),(lx+.092*s*math.cos(q),ly+.092*s*math.sin(q),lz-.345*s)],.006*s,6),CZ)
    b.obj();one(lathe(pro([(.0,-.325),(.055,-.30),(.070,-.20),(.045,-.10),(0,-.078)],7),28),em('#ffc070',7),(lx,ly,lz),sc=s);pt((lx,ly-.02,lz-.2*s),en,'#ffa654',.07);return (lx,ly,lz-.2*s)
L1=latarnia(P0+dv*7.5+nv*(SP+.07),2.12,1.55,130)
# wiadro, wędka i czapka zostawione na pomoście
p=P0+dv*3.1+nv*.42;b=MB();b.add(lathe([(0,0),(.115,0),(.150,.26),(.158,.265),(.148,.27),(.112,.02),(0,.02)],32),mat('#8a98a4',.35,.9),True);b.add(tube([(.15*math.cos(q),.0+.02,.26+.16*math.sin(q)) for q in np.linspace(0,pi,18)],.005,6),CZ);b.obj((p[0],p[1],ZD),(0,0,.5))
p=P0+dv*4.6-nv*.52;e=P0+dv*7.4-nv*2.3;b=MB();b.add(tube(spl([(p[0],p[1],ZD+.10),((p[0]*.6+e[0]*.4),(p[1]*.6+e[1]*.4),ZD+.62),(e[0],e[1],ZD+.98)],10),[.018*(1-i/21)+.004 for i in range(21)],8),mat('#a8763c',.35,Coat_Weight=.5));b.add(cyl(.045,.045,.03,20),MOS,True,(p[0]+.03,p[1]+.12,ZD+.10),(0,pi/2,0));b.obj()
# ================= łódka po prawej stronie pomostu
def lodka(loc,rz,L=3.3,W=.62):
    n=34;k=13;V=[];b=MB();dn=nm([(.3,'#274a4e'),(.7,'#3c6a6a')],3,8,.5,.4,.012,Coat_Weight=.2);wn=nm([(.3,'#5a4630'),(.7,'#8a6e4a')],1.6,9,.6,.45,.02,0,(6,.8,6))
    def pr(u,sc_=1.,dz=0.):      # u – wzdłuż (-1 rufa … 1 dziób)
        w=W*sc_*(1-max(0,(u+.05)/1.05)**2.6)*(1-.28*max(0,-u)**2);gl=.40+.20*max(0,u)**2.2+.05*u*u;ki=-.10+.30*max(0,u)**3.2;P=[]
        for i in range(k):q=pi*i/(k-1);c_,s_=math.cos(q),math.sin(q);P.append((w*np.sign(c_)*abs(c_)**.62,u*L/2,ki+dz+(gl-ki-dz)*(1-abs(s_)**.75)))
        return P
    for sc_,m,dz in((1.,dn,0),(.93,wn,.05)):
        V=[p for i in range(n) for p in pr(-1+2*i/(n-1),sc_,dz)];b.add((np.array(V),[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n-1) for j in range(k-1)]),m)
    b.add((np.array(pr(-1)),[tuple(range(k))]),dn,False)
    for sd in(0,k-1):b.add(tube([tuple(np.array(pr(-1+2*i/(n-1))[sd])+[0,0,.012]) for i in range(n)],.026,10),wn)
    for u in(-.55,.02,.52):w=pr(u)[0][0]*.93;b.add(box(2*w,.23,.035,0),wn,False,(0,u*L/2,.24))
    for sg in(-1,1):b.add(tube([(sg*.16,-1.1,.31),(sg*.20,1.35,.36)],.020,10),wn);b.add(box(.13,.55,.016,0),wn,False,(sg*.155,-1.32,.30))
    b.add(torus(.045,.010,20,8),CZ,True,(0,L/2-.10,.60),(pi/2,0,0));return b.obj(loc,(.02,.03,rz))
lodka((5.15,7.15,-.02),-.62);Q=pal[5];dz=(5.15+1.55*math.sin(.62),7.15+1.55*math.cos(.62),.52);one(tube(spl([(Q[0],Q[1],Q[2]-.12),((Q[0]+dz[0])/2,(Q[1]+dz[1])/2,.10),dz],12),.014,8),lina)
# ================= brzeg po lewej: trawa, trzciny, pałki, kamienie, brzoza
def lad(X,Y):return .42*smooth(.55,-.55,X+3.35+.55*np.sin(Y*.9)+.10*Y-.9*smooth(7.5,3.0,Y))*smooth(6.4,4.6,Y)-.30+.07*fbm(X*1.1,Y*1.1,4,2)
terrain(-12,-1,1.4,13,.09,lad,nm([(.35,'#1c2a18'),(.65,'#38482a')],2.5,7,.95,.6,coords='World'));f1=lambda x,y:float(lad(np.array(float(x)),np.array(float(y))))
grass((-9,-1.4,1.8,11.5),5200,.30,('#2c4a2a','#64803e'),lad,lambda x,y:f1(x,y)<.05 or (y>4.4 and 30<800+900*x/y<230),w=.010)
def trzcina(h,seed,palka=True):
    r=np.random.RandomState(seed);b=MB();g=leaf('#4a6236','#8a9450',.25);Q=[]
    for i in range(9):
        a_=r.uniform(0,2*pi);x,y=r.uniform(-.14,.14,2);hh=h*r.uniform(.7,1.05);be=r.uniform(.05,.24)*hh;P=np.array([(x+math.cos(a_)*be*t**2.2,y+math.sin(a_)*be*t**2.2,hh*t-(.16*hh*t**5 if i%3 else 0)) for t in np.linspace(0,1,9)]);w=np.array([-math.sin(a_),math.cos(a_),0])*.013;t=np.linspace(0,1,9)[:,None];W_=w[None]*(1-t**2.5)+1e-4;Q.append(np.stack([P[:-1]-W_[:-1],P[:-1]+W_[:-1],P[1:]+W_[1:],P[1:]-W_[1:]],1))
    b.quads(np.concatenate(Q),g)
    if palka:
        for i in range(2):x,y=r.uniform(-.10,.10,2);hh=h*r.uniform(.86,1.1);b.add(tube([(x,y,0),(x+.02,y,hh)],[.008,.005],6),g);b.add(lathe(pro([(0,0),(.020,.01),(.024,.05),(.024,.16),(.018,.20),(0,.21)],4),14),nm([(.3,'#3a2010'),(.7,'#6a4022')],40,4,.95,.3,.003),True,(x+.02,y,hh-.10));b.add(tube([(x+.02,y,hh+.10),(x+.022,y,hh+.22)],[.004,.001],5),g)
    o=b.obj();return rr(szer(o),'trawa')
TZ=[trzcina(h,60+i,i!=2) for i,h in enumerate((1.55,1.85,1.35))]
for i in range(230):
    y=r.uniform(2.6,12.5);x=-3.35-.55*math.sin(y*.9)-.10*y+.9*float(smooth(7.5,3.0,np.array(y)))+r.normal(.25,.34)
    q=800+900*x/y
    if 38<q<215:continue
    inst(TZ[i%3],(x,y,min(0,f1(x,y))-.05),r.uniform(0,6),r.uniform(.72,1.0)*(.62 if q<38 else 1))
for i in range(34):x,y=(r.uniform(8.2,13),r.uniform(5.2,14));inst(TZ[i%3],(x,y,-.05),r.uniform(0,6),r.uniform(.8,1.1))
kam=nm([(.35,'#4c5458'),(.65,'#808a8c')],3,7,.75,.6)
for x,y,s in((-2.05,3.6,.24),(-2.5,4.3,.17),(-1.75,3.1,.13),(-2.7,5.6,.26),(-1.55,3.9,.10),(-3.2,7.2,.3)):rock((x,y,-.02),s,int(s*90),kam,(1,1,.62))
o=brzoza(8.4,5);o.location=(-4.98,5.5,.0);o.rotation_euler=(0,.06,1.2);rr(o,'drzewo');o=brzoza(7.4,9);o.location=(-6.4,7.4,.1);o.rotation_euler=(0,-.03,2.);rr(o,'drzewo')
# ================= grążele i grzybienie
def lisc(s,seed):
    r=np.random.RandomState(seed);n=40;V=[(0,0,.006)];g=[]
    for i in range(n+1):q=.16+(2*pi-.32)*i/n;rr_=s*(1+.03*math.sin(3*q+seed));V.append((rr_*math.cos(q),rr_*math.sin(q),.008+.012*s*(1+math.sin(5*q+seed))))
    return (np.array(V),[(0,i+1,i+2) for i in range(n)])
LM=[nm([(.3,'#2c5434'),(.7,'#4e7a42')],6,6,.35,.2,.004,Coat_Weight=.4),nm([(.3,'#3a4e2c'),(.7,'#6a6e38')],6,6,.4,.2,.004,Coat_Weight=.3)]
def nenufar(x,y,s=.09,c='#f6f0fa'):
    b=MB();pm=mat(c,.4,0,Subsurface_Weight=.25,Subsurface_Scale=.02,Emission_Color=c,Emission_Strength=.05)
    for k,(m,L_,w,up) in enumerate(((9,1.,.34,.28),(8,.82,.31,.62),(6,.58,.26,1.0))):
        for i in range(m):
            a_=2*pi*(i+.5*(k%2))/m;P=[]
            for t in np.linspace(0,1,7):r_=s*L_*(t*math.cos(up*t*.9));z_=s*L_*t*math.sin(up*(.35+t*.75))+.012;P.append((r_,s*w*math.sin(pi*(.08+.92*t))**.8*L_,z_))
            Q=[]
            for q in range(6):
                (r0,w0,z0),(r1,w1,z1)=P[q],P[q+1];C_,S_=math.cos(a_),math.sin(a_);Q.append([(r0*C_+w0*S_,r0*S_-w0*C_,z0),(r0*C_-w0*S_,r0*S_+w0*C_,z0),(r1*C_-w1*S_,r1*S_+w1*C_,z1),(r1*C_+w1*S_,r1*S_-w1*C_,z1)])
            b.quads(np.array(Q),pm,True)
    b.add(sph(s*.16,14,8,.7),mat('#ffcc40',.6,0,Emission_Color='#ffb020',Emission_Strength=.25),True,(0,0,s*.18));b.obj((x,y,.005),(0,0,x*7))
b=MB();pl=[]
for cx_,cy_,n,rx,ry in((520,800,26,170,60),(330,870,10,90,30),(1500,800,15,110,55),(860,760,7,70,18),(230,640,7,46,16)):
    k=0;tr=0
    while k<n and tr<600:
        tr+=1;x,y,_=px(cx_+rx*r.normal(0,.55),min(896,cy_+ry*r.normal(0,.55)));s=r.uniform(.09,.20)
        if any(math.hypot(x-u,y-v)<(s+w)*.93 for u,v,w in pl) or f1(x,y)>-.04 and x<-1.2:continue
        q=np.array([x,y])-P0
        if abs(q@nv)<SP+s and -1<q@dv<DL:continue
        pl.append((x,y,s));b.add(lisc(s,k+tr),LM[0 if r.rand()<.75 else 1],True,(x,y,0),(0,0,r.uniform(0,6)));k+=1
b.obj()
for i,(x,y,s) in enumerate(pl):
    if i%5==1:nenufar(x+s*.3,y+s*.2,r.uniform(.075,.10),'#f8f2ff' if i%2 else '#ffdfe8')
import json;S=kit.S
def rzut(p):return [round(800+F*p[0]/p[1],1),round(HO+F*(OKO-p[2])/p[1],1)]
json.dump(dict(f=F,ho=HO,oko=OKO,latarnie=[rzut(L1)],odbicia=[rzut((q[0],q[1],-q[2])) for q in(L1,)],chata=rzut((x if 0 else 53.,float(brzeg(np.array(53.)))+2,float(teren(np.array(53.),np.array(float(brzeg(np.array(53.)))+4.5)))+1.4))),open(A.out+'/rzut.json','w'))
renderuj('jezioro')
