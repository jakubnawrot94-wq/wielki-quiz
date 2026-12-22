"""Motyw „Korytarz w pociągu” (3.38.0): korytarz wagonu sypialnego w stylu dawnych ekspresów – po lewej okna, po prawej przedziały (projekt własny, bez znaków firmowych). Jednostka = 1 m.
Przejścia: wagon.npz (okna przezroczyste) i odbicie.npz (okna jako lustra). Rzut opisuje RZUT: ten sam liczy gra (AKTY.korytarz), więc las i światło latarni trafiają w okna i ścianę.
v/bin/python -W ignore grafika/pociag/korytarz.py <katalog> [-w 1600] [-s 20] [--tylko wagon]     Potem zloz_korytarz.py."""
import sys,os,argparse,time,json;H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(H_))
import kit;from kit import *;from props import *
a=argparse.ArgumentParser();a.add_argument('out');a.add_argument('-w',type=int,default=1600);a.add_argument('-s',type=int,default=20);a.add_argument('--tylko');A=a.parse_args();os.makedirs(A.out,exist_ok=True)
F=900.;VX=770.;VY=300.;OKO=1.62;SZ=1.05;WYS=2.34;KON=9.4      # ogniskowa px, punkt zbiegu, wysokość oka, pół szerokości korytarza, sufit, koniec
OKNA=[(.70,2.10),(2.50,3.60),(4.00,5.10),(5.50,6.60),(7.00,8.10)];OZ=(.94,2.05)   # okna: od–do wzdłuż wagonu, dół–góra
kit.reset(1883);c=cam((0,0,OKO),(0,10,OKO),F/1600*36);c.data.shift_x=(800-VX)/1600;c.data.shift_y=-(450-VY)/1600;c.data.clip_start=.05
MAH=wood('#80431f','#3a190b',.26,.6,(9,9,1.1),.03);MAHP=wood('#7a401f','#381809',.26,.6,(9,1.1,9),.03);CIE=wood('#5c2c14','#2a1107',.24,.6,(9,9,1.1),.03);JAS=wood('#e2b478','#b07a44',.3,.5,(9,9,1.4),.02);MOS=mat('#e2b25e',.2,1);MOSC=mat('#c08e44',.32,1);PER=mat('#f0e8d6',.25,.1,Coat_Weight=.8)
def aks(c1,c2=None,s=9):return nm([(.3,c1),(.7,c2 or c1)],s,6,.85,.25,.006,Sheen_Weight=.9,Sheen_Roughness=.35)
def P_(s,u,z,d=0):return (s*(SZ+d),u,z)
def bx(s,u0,u1,z0,z1,d0,d1,m,bevel=0,mb=None):
    q=box(abs(d1-d0),u1-u0,z1-z0,0);loc=(s*(SZ+(d0+d1)/2),(u0+u1)/2,z0)
    if mb is not None:mb.add(q,m,False,loc);return
    return one(q,m,loc,smooth=False,bevel=bevel)
def ramka(s,u0,u1,z0,z1,d,m=MOS,w=.006,mb=None):
    b=mb or MB();P=[P_(s,u0,z0,d),P_(s,u1,z0,d),P_(s,u1,z1,d),P_(s,u0,z1,d)]
    for p,q in zip(P,P[1:]+P[:1]):b.add(tube([p,q],w,8),m)
    for p in P:b.add(sph(w,10,6),m,True,p)
    return None if mb else b.obj()
def kwiat_(s,u,z,k,d):
    """intarsja: smukły kwiat z liśćmi (własny wzór art déco), wpuszczona w ścianę boczną"""
    q=MB();lsc=wood('#7c7a48','#54502c',.35,.4,(9,9,1.4),.01);pl=[wood('#ecd2a4','#c89e68',.3,.5,(9,9,1.4),.01),wood('#c88e58','#96602e',.3,.5,(9,9,1.4),.01)];q.add(tube([(0,0,-1.5*k),(0,0,.35*k)],.012*k+.001,8),MOS)
    def lisc(x,zz,a_,l,w,m,dy=0):
        P=[];n=14
        for i in range(n+1):t=i/n;P.append((l*t,w*math.sin(pi*t)**.8))
        for i in range(n-1,0,-1):t=i/n;P.append((l*t,-w*math.sin(pi*t)**.8))
        ca,sa=math.cos(a_),math.sin(a_);V=[(x+uu*ca-v*sa,-.001-dy,zz+uu*sa+v*ca) for uu,v in P];q.add((np.array(V),[tuple(range(len(V)-1,-1,-1))]),m,False)
    for i,(zz,l) in enumerate(((-1.2,.62),(-.86,.56),(-.5,.48),(-.16,.38))):
        for sg in(1,-1):lisc(0,zz*k,pi/2-sg*1.02,l*k,.085*k,lsc,.0003*i)
    for i,a_ in enumerate((-1.15,-.78,-.4,0,.4,.78,1.15)):lisc(0,.34*k,pi/2-a_,(.62-.10*abs(a_))*k,.10*k,pl[i%2],.0005+.0003*(3-abs(i-3)))
    q.add(sph(.07*k,14,8),MOS,True,(0,-.004,.36*k));return q.obj(P_(s,u,z,d),(0,0,-s*pi/2))
def plyc(s,u0,u1,z0,z1,d=0,kw=None):   # płycina: ciemniejsze pole, mosiężny kant, ewentualnie intarsja
    bx(s,u0,u1,z0,z1,d-.004,d+.01,CIE);ramka(s,u0+.02,u1-.02,z0+.02,z1-.02,d-.006,w=.0045)
    if kw:kwiat_(s,(u0+u1)/2,(z0+z1)/2+(z1-z0)*.08,min((z1-z0)*.30,(u1-u0)*.62),d-.008)
# ================= lewa ściana: okna, pod nimi płyciny, poręcz
s=-1;b=MB();bx(s,-.6,KON,0,OZ[0],.0,.10,MAHP,mb=b);bx(s,-.6,KON,OZ[1],WYS+.2,.0,.10,MAHP,mb=b);ks=[-.6]+[v for w in OKNA for v in w]+[KON]
for i in range(0,len(ks),2):bx(s,ks[i],ks[i+1],OZ[0]-.02,OZ[1]+.02,.0,.10,MAH,mb=b)
b.obj()
bx(s,-.6,KON,OZ[0]-.05,OZ[0]+.005,-.055,.02,MAHP,.012);bx(s,-.6,KON,0,.11,-.02,.02,CIE,.008);bx(s,-.6,KON,OZ[1]+.03,OZ[1]+.06,-.03,.02,MAHP,.008)
for z in(.125,OZ[0]-.062,OZ[1]+.075):one(tube([P_(s,-.6,z,-.012),P_(s,KON,z,-.012)],.006,8),MOS)
for (u0,u1) in OKNA:
    r=MB()
    for z0,z1 in((OZ[0],OZ[0]+.045),(OZ[1]-.045,OZ[1])):bx(s,u0+.04,u1-.04,z0,z1,.014,.068,MAH,mb=r)
    bx(s,u0+.04,u1-.04,1.76,1.785,.02,.06,MAH,mb=r);r.obj(bevel=.003,seg=2);r=MB()
    for q0,q1 in((u0,u0+.045),(u1-.045,u1)):bx(s,q0,q1,OZ[0],OZ[1],.012,.07,MAH,mb=r)
    r.obj(bevel=.003,seg=2);ramka(s,u0+.052,u1-.052,OZ[0]+.052,OZ[1]-.052,.03,w=.005)
    n=3
    for k in range(n):plyc(s,u0+.02+(u1-u0-.04)*k/n+.02,u0+.02+(u1-u0-.04)*(k+1)/n-.02,.17,OZ[0]-.09,0,1)
# filary między oknami: płycina z kwiatem i kinkiet
def kinkiet(s,u,z,en=9):
    d=0;g=MB();bz=P_(s,u,z,d);n=-s   # n – kierunek do środka korytarza
    g.add(lathe(pro([(0,0),(.034,0),(.040,.006),(.024,.014),(.012,.02),(0,.022)],5),30),MOS,True,bz,(0,n*pi/2,0));g.add(tube(spl([bz,(bz[0]+n*.05,u,z-.02),(bz[0]+n*.085,u,z+.004),(bz[0]+n*.085,u,z+.034)],10),.0052,10),MOS);g.obj()
    one(lathe(pro([(.011,0),(.026,.016),(.033,.040),(.030,.066),(.040,.088)],7),40),mat('#ffdcb0',.35,0,Emission_Color='#ffa64c',Emission_Strength=2.6,Subsurface_Weight=.2,Subsurface_Scale=.02),(bz[0]+n*.085,u,z+.042));pt((bz[0]+n*.10,u,z+.11),en,'#ffb870',.03)
for i in range(len(OKNA)-1):
    u0,u1=OKNA[i][1],OKNA[i+1][0];plyc(s,u0+.06,u1-.06,1.0,1.98,0,1);kinkiet(s,(u0+u1)/2,1.70)
plyc(s,OKNA[-1][1]+.06,KON-.1,1.0,1.98,0,1);plyc(s,OKNA[-1][1]+.06,KON-.1,.17,OZ[0]-.09,0,0)
# poręcz
for z,w in((1.03,.013),):
    one(tube([P_(s,-.6,z,-.075),P_(s,KON-.1,z,-.075)],w,14),MOS)
    for u in np.arange(.4,KON,.75):q=MB();q.add(tube([P_(s,u,z,-.075),P_(s,u,z-.03,-.02),P_(s,u,z-.04,.0)],.007,8),MOS);q.add(sph(.018,14,8),MOS,True,P_(s,u,z,-.075));q.obj()
# zasłonki przy oknach: granatowy aksamit na mosiężnym drążku
GRAN=aks('#2a4696','#24408c')
def zaslonka(s,uk,sg,m=GRAN,sz=.21,z0=OZ[0]+.0,z1=OZ[1]-.02,zw=1.26,d=-.022,fald=5.5,up=1):
    """uk – krawędź okna, sg – w którą stronę zasłona zachodzi na szybę"""
    n=90;h=50;V=[]
    for j in range(h+1):
        v=j/h;z=z1+(z0-z1)*v;w=sz*(.42+.58*float(smooth(zw,zw+.6,np.array(z)))+.18*float(smooth(zw,z0,np.array(z))))-(.045*math.exp(-((z-zw)/.05)**2)) if up else sz
        for i in range(n+1):u=i/n;f=u*2*pi*fald+.4*math.sin(z*5+sg);V.append((s*(SZ+d-.018*(1-.4*up*math.exp(-((z-zw)/.06)**2))*math.sin(f)-.006*math.sin(2*f+1)),uk+sg*(w*u-.012),z))
    one((np.array(V),[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(h) for i in range(n)]),m)
    zl=mat('#d8a648',.45,.6,Sheen_Weight=.5)
    if up:
        t=MB();w=sz*.42-.045;t.add(tube(spl([P_(s,uk-sg*.01,zw+.02,d+.01),P_(s,uk+sg*w*.5,zw-.004,d-.05),P_(s,uk+sg*(w+.012),zw+.006,d+.0)],10),.0085,10),zl);cu=uk+sg*w*.42;t.add(sph(.014,16,10),zl,True,P_(s,cu,zw-.026,d-.056));t.add(cyl(.009,.014,.02,16),zl,True,P_(s,cu,zw-.054,d-.056))
        for i in range(24):q=i*2.4;r=.012*math.sqrt((i+.5)/24);x0,y0,z_=P_(s,cu,zw-.052,d-.056);t.add(tube([(x0+r*math.cos(q),y0+r*math.sin(q),z_),(x0+r*1.3*math.cos(q),y0+r*1.3*math.sin(q),z_-.066-.004*(i%3))],.0017,5),zl)
        t.obj()
for u0,u1 in OKNA:
    zaslonka(-1,u0,1);zaslonka(-1,u1,-1);one(tube([P_(-1,u0-.03,OZ[1]-.012,-.022),P_(-1,u1+.03,OZ[1]-.012,-.022)],.0065,8),MOS)
# ================= prawa ściana: przedziały po 2 m (szyba – drzwi – szyba)
s=1;NR=[7,8,9,10];VEL=aks('#24408c','#1c3478',14);KOR=nm([(.35,'#f4eee0'),(.65,'#e4dac4')],40,6,.9,.5,.004)
bx(s,-.6,KON,2.06,WYS+.2,0,.05,MAHP);bx(s,-.6,KON,2.075,2.10,-.03,.02,MAHP,.008);one(tube([P_(s,-.6,2.115,-.012),P_(s,KON,2.115,-.012)],.006,8),MOS)
def szyba(s,u0,u1,z0,z1,d=.025,m=[None]):
    if m[0] is None:
        q=bpy.data.materials.new('szyba');q.use_nodes=True;t=q.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;w=N('ShaderNodeLayerWeight');w.inputs[0].default_value=.12;g=N('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.015;tr=N('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.93,.95,.95,1);mx=N('ShaderNodeMixShader');L(w.outputs['Fresnel'],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(g.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputMaterial');L(mx.outputs[0],o.inputs[0]);m[0]=q
    one((np.array([P_(s,u0,z0,d),P_(s,u1,z0,d),P_(s,u1,z1,d),P_(s,u0,z1,d)]),[(0,1,2,3)]),m[0],smooth=False)
SZYBY=[]
def rama_szyby(s,u0,u1,z0,z1,d0=.0,d1=.045,w=.045):
    r=MB()
    for a_,b_ in((z0,z0+w),(z1-w,z1)):bx(s,u0+w*.9,u1-w*.9,a_,b_,d0+.002,d1-.002,MAH,mb=r)
    r.obj(bevel=.003,seg=2);r=MB()
    for a_,b_ in((u0,u0+w),(u1-w,u1)):bx(s,a_,b_,z0,z1,d0,d1,MAH,mb=r)
    r.obj(bevel=.003,seg=2);ramka(s,u0+w+.004,u1-w-.004,z0+w+.004,z1-w-.004,d0+.006,w=.0042);szyba(s,u0+w,u1-w,z0+w,z1-w,(d0+d1)/2);SZYBY.append((u0+w,u1-w,z0+w,z1-w))
def tabliczka(s,u,z,t,d=-.012):
    e=MB();e.add(lathe(pro([(0,0),(.040,0),(.043,.003),(.040,.008),(0,.010)],5),44),mat('#f6f1e4',.15,Coat_Weight=1),True);e.add(torus(.0425,.0035,44,8),MOS,True,(0,0,.004));o=e.obj(P_(s,u,z,d+.010),(0,-s*pi/2,0))
    q=text(str(t),mat('#14224a',.4),(0,0,0),(0,0,0),.050 if t<10 else .042,.0006,0);q.rotation_euler=(pi/2,0,-s*pi/2);q.location=P_(s,u,z-.017,d-.0045)
def szyld(u,z,t):   # numer przedziału na mosiężnym wysięgniku, prostopadle do ściany (czytelny z głębi korytarza)
    x=SZ-.115;e=MB();e.add(lathe(pro([(0,0),(.064,0),(.068,.004),(.064,.010),(0,.012)],5),56),mat('#f6f1e4',.18,Coat_Weight=1),True,(0,0,0),(pi/2,0,0));e.add(torus(.067,.0065,56,10),mat('#d8a648',.35,.6),True,(0,-.006,0),(pi/2,0,0));e.add(torus(.054,.0016,48,6),mat('#1c3070',.4),True,(0,-.012,0),(pi/2,0,0))
    e.add(tube([(0,0,.066),(0,0,.092)],.004,8),MOS);e.add(tube(spl([(.115,0,.112),(.05,0,.112),(0,0,.096),(-.035,0,.098),(-.046,0,.112),(-.036,0,.122),(-.026,0,.114)],10),.0052,10),MOS);e.add(tube(spl([(.115,0,.03),(.095,0,.07),(.060,0,.108)],8),.004,8),MOS);e.obj((x,u,z))
    text(str(t),mat('#14224a',.4),(x,u-.0125,z),(pi/2,0,0),.098 if t<10 else .078,.0008,0)
def lampka(x,y,z,k=1.,en=5):   # lampka z plisowanym kloszem
    g=MB();g.add(tube([(x,y,z-.05*k),(x,y,z)],.004,8),MOS);g.obj();n=40;V=[]
    for j in range(9):
        v=j/8;R_=(.052+(.026-.052)*v**.85)*k
        for i in range(n*4):a_=2*pi*i/(n*4);r_=R_*(1+.03*math.cos(a_*n));V.append((x+r_*math.cos(a_),y+r_*math.sin(a_),z+.062*k*v))
    m=mat('#ffd8b0',.6,0,Emission_Color='#ff9c54',Emission_Strength=1.9);kk=n*4;one((np.array(V),[(j*kk+i,j*kk+(i+1)%kk,(j+1)*kk+(i+1)%kk,(j+1)*kk+i) for j in range(8) for i in range(kk)]),m);pt((x,y-.06*k,z-.01),en,'#ffb870',.03)
def walizka(x,y,z,w,h,d,rz=0,c='#7a4a24',c2='#4e2a12',rot=(0,0,0)):
    """skórzana walizka z okuciami, paskami i rączką; stoi szerokością w osi x"""
    k=nm([(.3,c2),(.7,c)],14,7,.5,.35,.003,Coat_Weight=.25);o=MB();o.add(rboxv(w,d,h,.022),k);q=MB()
    for u in(-w*.27,w*.27):q.add(box(w*.075,d+.012,h+.012,-.006),nm([(.3,'#3a1e0e'),(.7,'#5a3018')],18,6,.55,.3,.002),False,(u,0,0));q.add(box(w*.10,.008,.05,h*.62),MOS,False,(u,-d/2-.009,0))
    for sx in(-1,1):
        for zz in(0,h):q.add(sph(.030,16,10),MOSC,True,(sx*(w/2-.014),-d/2+.014,zz+(.016 if zz==0 else -.016)),(0,0,0),(1,1,1))
    q.add(tube(spl([(-.07,-d/2-.004,h*.80),(-.06,-d/2-.045,h*.83),(.06,-d/2-.045,h*.83),(.07,-d/2-.004,h*.80)],8),.011,10),k)
    for ob in(o.obj((x,y,z),(rot[0],rot[1],rz)),q.obj((x,y,z),(rot[0],rot[1],rz),bevel=.002,seg=1)):pass
def rboxv(w,d,h,r):
    n=7;P=[]
    for cx,cy,a0 in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,pi/2),(-w/2+r,-d/2+r,pi),(w/2-r,-d/2+r,1.5*pi)):P+=[(cx+r*math.cos(a0+pi/2*i/n),cy+r*math.sin(a0+pi/2*i/n)) for i in range(n+1)]
    L=[];m=len(P);Z=[(0,.55),(r*.3,.85),(r,1.),(h-r,1.),(h-r*.3,.85),(h,.55)];V=[]
    for z,q in Z:
        ins=r*(1-q)*1.2;V+=[(x*(1-2*ins/w),y*(1-2*ins/d),z) for x,y in P]
    Fc=[(j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i) for j in range(len(Z)-1) for i in range(m)]+[tuple(range(m-1,-1,-1)),tuple(range((len(Z)-1)*m,len(Z)*m))];return np.array(V),Fc
for k,nr in enumerate(NR):
    u=1.0+2.0*k
    if k==0:bx(s,-.6,u-.05,0,2.07,0,.05,MAH)
    bx(s,u-.05,u+.05,0,2.07,-.012,.055,MAH,.006);plyc(s,u-.036,u+.036,.2,1.98,-.014,0)
    bx(s,u-.05,u+2.05,0,.11,-.02,.03,CIE,.006)
    # szyby stałe z drewnianym dołem
    for q0,q1 in((u+.05,u+.62),(u+1.42,u+1.95)):bx(s,q0,q1,.0,.86,0,.045,MAHP);plyc(s,q0+.03,q1-.03,.17,.80,0,1);rama_szyby(s,q0,q1,.86,2.06)
    # drzwi przesuwne: w pierwszym przedziale rozsunięte (widać wnętrze)
    dz=.60 if k==0 else 0.;d0=.052 if k==0 else .004;q0,q1=u+.62+dz,u+1.42+dz;bx(s,q0,q1,.02,.86,d0,d0+.04,MAHP);plyc(s,q0+.05,q1-.05,.17,.80,d0,1) if k else None;rama_szyby(s,q0,q1,.86,2.04,d0,d0+.04,.06)
    g=MB();hx=q0+.035;g.add(box(.012,.028,.16,1.0),MOS,False,(s*(SZ+d0-.006),hx,0));g.add(tube(spl([(s*(SZ+d0-.012),hx,1.13),(s*(SZ+d0-.05),hx,1.12),(s*(SZ+d0-.05),hx,1.05),(s*(SZ+d0-.012),hx,1.04)],8),.007,10),MOS);g.obj(bevel=.002,seg=1)
    szyld(u+1.44,1.985,nr)
    # wnętrze przedziału: ścianka z kanapą (widać ją od strony korytarza), półka na bagaż, lampki, lustro
    X0,X1=SZ+.06,3.0;ys=u+1.95;w=MB();w.add(box(X1-X0,.05,2.35,0),MAH,False,((X0+X1)/2,ys+.03,0));w.add(box(.05,2.0,2.35,0),MAH,False,(X1,u+1.0,0));w.add(box(X1-X0,2.0,.03,0),nm([(.3,'#2a2030'),(.7,'#3a2c40')],20,4,.95,.3,.004),False,((X0+X1)/2,u+1.0,-.03));w.add(box(X1-X0,2.0,.04,2.32),mat('#efe2c8',.6),False,((X0+X1)/2,u+1.0,0));w.add(box(X1-X0,.05,2.35,0),MAH,False,((X0+X1)/2,u+.0,0));w.obj()
    pt(((X0+X1)/2-.2,u+1.05,2.12),30 if k==0 else 24,'#ffcf98',.12)
    one(box(X1-X0-.04,.50,.17,.29),VEL,((X0+X1)/2,ys-.27,0),bevel=.05);one(box(X1-X0-.04,.46,.28,.0),MAHP,((X0+X1)/2,ys-.27,0),smooth=False)
    nq=3;wq=(X1-X0-.06)/nq
    for i in range(nq):
        cx=X0+.03+wq*(i+.5);p=rboxv(wq-.012,.13,.82,.05);one(p,VEL,(cx,ys-.075,.46),(-.10,0,0));t=MB()
        for a_ in range(3):
            for b_ in range(3):t.add(sph(.011,12,8,.6),MOS,True,(cx+(a_-1)*wq*.28,ys-.165+.022*b_,.62+.17*b_))
        t.obj();one(rboxv(wq*.62,.030,.20,.012),KOR,(cx,ys-.128,1.075),(-.10,0,0))
        f=MB()
        for i_ in range(26):f.add(torus(.0085,.0022,12,5),KOR,True,(cx-wq*.30+wq*.60*i_/25,ys-.168,1.070),(pi/2,0,0))
        f.obj()
    for z in(.0,):[one(rboxv(.07,.48,.10,.03),VEL,(X0+.05,ys-.26,.60)),one(rboxv(.05,.46,.16,.015),MAH,(X0+.05,ys-.26,.45))]
    # obraz w ramie i lampki do czytania
    im=MB();im.add(box(.42,.02,.27,0),MOSC,False,(X0+.92,ys-.005,1.42));im.obj(bevel=.006);one(box(.36,.004,.21,0),nm([(.25,'#27406a'),(.45,'#5a7a98'),(.55,'#8aa07a'),(.75,'#4a6a44')],3.2,7,.6,.1,.004,0,(1,1,2.6)),(X0+.92,ys-.017,1.45),smooth=False)
    for cx in(X0+.45,X0+1.38):lampka(cx,ys-.10,1.50,1.15,4.5)
    r=MB()
    for y_,z_ in((ys-.02,1.88),(ys-.34,1.92),(ys-.34,1.99)):r.add(tube([(X0+.03,y_,z_),(X1-.05,y_,z_)],.008,8),MOS)
    for i in range(24):cx=X0+.05+(X1-X0-.12)*i/23;r.add(tube([(cx,ys-.02,1.88),(cx,ys-.34,1.92),(cx,ys-.34,1.99)],.0028,5),MOS)
    r.obj();walizka(X0+.42,ys-.18,1.925,.52,.27,.26,0,'#8a5a2c','#5a3416');walizka(X0+1.12,ys-.18,1.925,.58,.24,.27,0,'#5a2a22','#34140e')
    # zasłony wewnątrz szyb (w dalszych przedziałach bardziej zasunięte)
    BOR=aks('#7a1c2c','#6a1624')
    for q0,q1 in((u+.05,u+.62),(u+1.42,u+1.95)):zaslonka(1,q0+.05,1,BOR,.13,.92,2.0,1.26,.085,3.5,0);zaslonka(1,q1-.05,-1,BOR,.13,.92,2.0,1.26,.085,3.5,0)
    if k:zaslonka(1,u+.70,1,BOR,.16+.08*(k==2),.92,1.98,1.26,.085,4,0);zaslonka(1,u+1.36,-1,BOR,.16+.08*(k==2),.92,1.98,1.26,.085,4,0)
bx(s,8.95,KON,0,2.07,0,.05,MAH)
for k in range(1,4):kinkiet(1,1.0+2.0*k,1.74,6)
# ================= sufit, podłoga, koniec korytarza
n=40;V=[];KR=nm([(.3,'#ece0c6'),(.7,'#f6ecd6')],3,5,.45,.06,.004,Coat_Weight=.3)
for y in(-.6,KON):
    for i in range(n+1):t=i/n*2-1;V.append((t*(SZ+.03),y,WYS-.17*abs(t)**2.6-.0))
one((np.array(V),[(i,i+1,n+2+i,n+1+i) for i in range(n)]),KR)
q=MB()
for t in(-.80,-.74,.74,.80):q.add(tube([(t*SZ,-.6,WYS-.17*abs(t)**2.6-.004),(t*SZ,KON,WYS-.17*abs(t)**2.6-.004)],.0045,8),MOS)
for y in np.arange(.8,KON,1.6):
    q.add(tube([(t*SZ,y,WYS-.17*abs(t)**2.6-.004) for t in np.linspace(-.74,.74,30)],.0045,8),MOS);q.add(tube([(t*SZ,y+.10,WYS-.17*abs(t)**2.6-.004) for t in np.linspace(-.74,.74,30)],.0045,8),MOS)
q.obj()
for y in np.arange(1.65,KON,1.6):
    g=MB();g.add(lathe(pro([(0,0),(.115,0),(.125,-.012),(.105,-.03),(.09,-.034)],5),56),MOS);g.add(torus(.094,.006,56,8),MOS,True,(0,0,-.036));g.add(sph(.010,12,8),MOS,True,(0,0,-.112));g.obj((0,y,WYS-.002));one(lathe(pro([(.092,-.034),(.088,-.062),(.060,-.092),(.018,-.106),(0,-.107)],7),56),mat('#ffe8c8',.3,0,Emission_Color='#ffc078',Emission_Strength=3.4),(0,y,WYS-.002));pt((0,y,WYS-.20),17,'#ffc88c',.09)
pd=wood('#6a3a1c','#33180a',.3,.5,(9,.9,9),.02);b=MB()
for i in range(15):b.add(box(.146,KON+.8,.02,-.02),pd,False,(-1.05+.075+i*.15,KON/2-.2,0))
b.obj(bevel=.002,seg=1)
def dywan():
    import cv2
    w,h=832,640;im=np.zeros((h,w,3),np.float32);gr=kit.H('#1c3070');bo=kit.H('#8a1c2c');zl=kit.H('#d8a648');kr=kit.H('#efe0c0');T=lambda c,k=1.:tuple(float(v*k) for v in c);im[:]=gr
    for x0,x1,c_ in((0,20,zl),(20,96,bo),(96,108,zl),(108,120,gr),(120,126,zl)):
        for u0,u1 in((x0,x1),(w-x1,w-x0)):im[:,u0:u1]=c_
    for sx in(58,w-58):
        for j in range(4):
            cy=j*160+80;cv2.ellipse(im,(sx,cy),(22,46),0,0,360,T(zl),3,cv2.LINE_AA);cv2.ellipse(im,(sx,cy),(9,26),0,0,360,T(kr),-1,cv2.LINE_AA)
            for dy in(-80,80):cv2.circle(im,(sx,cy+dy),9,T(zl),-1,cv2.LINE_AA)
    def romb(cx,cy,a_,b_,c_,g):cv2.polylines(im,[np.array([(cx-a_,cy),(cx,cy-b_),(cx+a_,cy),(cx,cy+b_)],np.int32)],True,T(c_),g,cv2.LINE_AA)
    for i in range(-1,5):
        for j in range(-1,3):
            for ox,oy in((0,0),(.5,.5)):
                cx=int(w/2+(i-1.5+ox)*193);cy=int((j+oy)*320)
                if not 126<cx<w-126:continue
                romb(cx,cy,82,136,zl,3);romb(cx,cy,56,94,bo,7)
                for a_ in range(8):p=(int(cx+30*math.cos(a_*pi/4)),int(cy+36*math.sin(a_*pi/4)));cv2.ellipse(im,p,(15,7),a_*45,0,360,T(kr if a_%2 else zl),-1,cv2.LINE_AA)
                cv2.circle(im,(cx,cy),10,T(bo),-1,cv2.LINE_AA)
    im*=(1+.16*np.random.RandomState(3).normal(0,1,(h,w,1)).astype(np.float32)).clip(.5,1.5);I=bpy.data.images.new('dywan',w,h,float_buffer=True);I.colorspace_settings.name='Linear Rec.709';I.pixels.foreach_set(np.concatenate([im[::-1],np.ones((h,w,1),np.float32)],-1).ravel().astype(np.float32));I.pack()
    m=bpy.data.materials.new('dywan');m.use_nodes=True;t=m.node_tree;b=kit._bsdf(m);ti=t.nodes.new('ShaderNodeTexImage');ti.image=I;ti.extension='REPEAT';tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Location'].default_value=(.5,0,0);mp.inputs['Scale'].default_value=(1/1.36,1/1.05,1);t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],ti.inputs[0]);t.links.new(ti.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.5
    no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=220;bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.4;bp.inputs['Distance'].default_value=.004;t.links.new(tc.outputs['Object'],no.inputs['Vector']);t.links.new(no.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal']);return m
one(box(1.36,KON+.7,.014,0),dywan(),(0,KON/2-.2,.001),smooth=False)
one(box(2.3,.06,2.5,0),MAH,(0,KON,0),smooth=False);d=MB()
for x in(-.40,.40):d.add(box(.07,.05,2.02,0),CIE,False,(x,KON-.05,0))
d.add(box(.87,.05,.08,1.98),CIE,False,(0,KON-.05,0));d.obj(bevel=.006);one(box(.50,.01,.86,1.0),nm([(.3,'#e8b878'),(.7,'#ffdca6')],5,3,.6,.1,.002,Emission_Color='#ffc27a',Emission_Strength=.55),(0,KON-.045,0),smooth=False);r=MB()
for x in(-.25,0,.25):r.add(box(.014,.02,.86,1.0),MOS,False,(x,KON-.055,0))
for z in(1.0,1.43,1.86):r.add(box(.51,.02,.014,z),MOS,False,(0,KON-.055,0))
r.obj();plq=MB();plq.add(box(.44,.008,.62,.2),CIE,False,(0,KON-.04,0));plq.obj()
# bagaż pasażera przy ścianie (widać go w menu na dole) i składane siedzenie pod oknem
walizka(.70,2.95,.015,.56,.42,.21,-.22);walizka(.62,2.60,.015,.44,.30,.18,.16,'#5e2620','#34120e')
for o in bpy.data.objects:
    if o.type=='LIGHT':o.visible_glossy=False      # bez białych zajączków na lakierze i w szybach (świecą klosze)
# ================= światło księżyca przez okna (chłodne plamy na dywanie i ścianie przedziałów)
sky([(0,'#101a30'),(1,'#060a16')],.6,1);ks_=sun(-74,33,1.5,'#9fbcf6',1.2);area((0,3.2,2.18),(0,3.2,0),16,'#ffe0b8',1.3);area((0,.35,2.1),(0,2.4,1.0),16,'#ffe2bc',1.2)
def rzut(p):return VX+F*p[0]/p[1],VY+F*(OKO-p[2])/p[1]
json.dump(dict(f=F,vx=VX,vy=VY,oko=OKO,sz=SZ,okna=OKNA,oz=OZ,kon=KON,szyby=[[round(v,3) for v in q] for q in SZYBY]),open(A.out+'/rzut.json','w'))
def renderuj(n):
    import OpenEXR;S=kit.S;kit.render(16,9,1,A.out+'/_p',dict(bloom=0));S.render.film_transparent=True;S.cycles.samples=A.s;S.cycles.max_bounces=7;S.cycles.diffuse_bounces=3;S.cycles.transparent_max_bounces=20;S.render.resolution_x=A.w;S.render.resolution_y=A.w*9//16;p=A.out+f'/{n}.exr';S.render.filepath=p;fd=os.dup(1);dn=os.open('/dev/null',os.O_WRONLY);os.dup2(dn,1)
    try:bpy.ops.render.render(write_still=True)
    finally:os.dup2(fd,1)
    with OpenEXR.File(p,separate_channels=True) as f:ch={k:np.array(c.pixels) for k,c in f.channels().items()}
    g=lambda s:next(v for k,v in ch.items() if k.endswith(s));np.savez_compressed(A.out+f'/{n}.npz',a=np.stack([g('Combined.R'),g('Combined.G'),g('Combined.B'),g('Combined.A')],-1).astype(np.float16));os.remove(p)
CO=(A.tylko or 'wagon,odbicie').split(',')
if 'wagon' in CO:t=time.time();renderuj('wagon');print('wagon',round(time.time()-t),'s',flush=True)
if 'odbicie' in CO:
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.data.type=='AREA':o.visible_glossy=False
    g=bpy.data.materials.new('lustro');g.use_nodes=True;t=g.node_tree;t.nodes.clear();gl=t.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.01;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(gl.outputs[0],o.inputs[0]);bx(-1,-.6,KON,OZ[0]-.1,OZ[1]+.1,.045,.05,g);t=time.time();renderuj('odbicie');print('odbicie',round(time.time()-t),'s',flush=True)
