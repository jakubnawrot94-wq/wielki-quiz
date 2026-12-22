"""Pociąg do motywu „Stacyjka w lesie”: parowóz z tendrem, wagon osobowy i bagażowy, koła, wiązary, ramię semafora – każdy element osobno, w rzucie z boku. Projekt własny (bez wzorów i znaków prawdziwych kolei).
v/bin/python -W ignore grafika/peron/sklad.py <katalog> [-s 48]     Potem arkusz.py. Jednostka = 1 m, x do przodu (w prawo), z=0 – główka szyny; bliższa strona to -Y."""
import sys,os,json;P_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[P_,os.path.dirname(P_)+'/noc']
from scena import *
PPM=52;TYL=[k for k in os.environ.get('TYLKO','').split(',') if k]
def start():
    kit.reset(77);G=[(0,'#38627a'),(.06,'#284e6e'),(.22,'#173455'),(.5,'#0f2440'),(1,'#0a182c')];swiat(NB.swiat(G,None,0,512,.8,2000),2.3,1.4);sun(-128,36,1.3,'#c4d8f8',5);area((-6,-14,9),(-2,0,1.5),1500,'#a8c4f0',7);area((3,-9,1.2),(0,0,1.0),160,'#c0d4f4',5);area((6,6,7),(0,0,3),900,'#ffb46a',5)
def rend(n,x0,x1,z0,z1,gora=0,PPM=PPM):
    """rzut równoległy: prostokąt x0–x1 × z0–z1"""
    import OpenEXR;S=kit.S;w,h=x1-x0,z1-z0;W,Hh=round(w*PPM),round(h*PPM);c=cam(((x0+x1)/2,-40,(z0+z1)/2),((x0+x1)/2,0,(z0+z1)/2),50);c.data.type='ORTHO'
    if gora:c.location=((x0+x1)/2,(z0+z1)/2,30);c.rotation_euler=(0,0,0)
    c.data.type='ORTHO';c.data.ortho_scale=max(w,h);kit.render(16,9,1,A.out+'/_p',dict(bloom=0));S.render.film_transparent=True;S.cycles.samples=A.s*3;S.cycles.max_bounces=5;S.render.resolution_x=W;S.render.resolution_y=Hh;p=A.out+f'/{n}.exr';S.render.filepath=p;fd=os.dup(1);dn=os.open('/dev/null',os.O_WRONLY);os.dup2(dn,1)
    try:bpy.ops.render.render(write_still=True)
    finally:os.dup2(fd,1)
    with OpenEXR.File(p,separate_channels=True) as f:ch={k:np.array(c.pixels) for k,c in f.channels().items()}
    g=lambda s:next(v for k,v in ch.items() if k.endswith(s));np.save(A.out+f'/{n}.npy',np.stack([g('Combined.R'),g('Combined.G'),g('Combined.B'),g('Combined.A')],-1).astype(np.float16));os.remove(p);print(n,W,Hh,flush=True)
MAT_={}
def ma():
    global ZI,CZ_,CR,MO,ST,ZL,SC,OK_,KR,BO,WE,DR
    ZI=nm([(.3,'#1c3a2e'),(.7,'#264c3c')],2,5,.32,.05,.01,Coat_Weight=.35,Coat_Roughness=.15);CZ_=nm([(.3,'#16181c'),(.7,'#24272d')],3,6,.45,.12,.01);CR=mat('#a01e1a',.42,Coat_Weight=.3);MO=BRASS('#d8a24a',.20);ST=mat('#aab2be',.26,.95);ZL=mat('#d8b060',.35,.6);SC=mat('#eef4ff',.8,Subsurface_Weight=.15,Subsurface_Scale=.08);OK_=em('#ffac50',2.6);KR=mat('#e8dcc0',.5,Coat_Weight=.2);BO=nm([(.3,'#5a1820'),(.7,'#6e222a')],2,5,.32,.05,.01,Coat_Weight=.35,Coat_Roughness=.15);WE=nm([(.35,'#0a0a0c'),(.7,'#1e1e24')],9,5,.8,1,.12);DR=mat('#20140e',.8)
def walec(b,m,x0,x1,z,r,y=0,n=48):b.add(cyl(r,r,x1-x0,n),m,True,(x0,y,z),(0,pi/2,0))
def pierscien(b,m,x,z,r,w=.05,g=.018,y=0):b.add(lathe([(r,-w/2),(r+g,-w/2),(r+g,w/2),(r,w/2)],56),m,False,(x,y,z),(0,pi/2,0))
def pas_(b,m,x0,x1,z,h,y,g=.012):b.add(box(x1-x0,g,h,-h/2),m,False,((x0+x1)/2,y,z))
OSD=(-2.55,-.70,1.15);OSM=(2.75,3.95);RD,RM,RT=.80,.44,.50;OST=(-6.65,-8.25,-9.85);KZ=2.62;KR_=.80;PM=1.70
def parowoz():
    b=MB();y=-.95
    # ostoja, pomost z czerwonym obrzeżem
    b.add(box(9.9,1.5,.42,.86),CZ_,False,(-.25,0,0));b.add(box(.9,2.3,.36,1.30),CZ_,False,(4.2,0,0));b.add(box(10.3,2.5,.07,PM),CZ_,False,(-.55,0,0));pas_(b,CR,-5.65,4.62,PM-.02,.13,-1.262,.02);pas_(b,ZL,-5.65,4.62,PM+.055,.022,-1.264,.02)
    b.add(box(.10,2.5,.42,.86),CR,False,(4.66,0,0));[b.add(cyl(.09,.09,.42,16),CZ_,True,(4.7,q,1.06),(0,pi/2,0)) or b.add(lathe(pro([(0,0),(.19,.0),(.21,.03),(.16,.08),(0,.10)],4),28),ST,True,(5.08,q,1.06),(0,pi/2,0)) for q in(-.88,.88)]
    b.add((np.array([(4.62,-1.2,.90),(4.62,-1.2,.12),(5.20,-.6,.06),(5.02,-.55,.70),(4.62,1.2,.90),(4.62,1.2,.12)],float),[(0,1,2,3),(3,2,5,4)]),CR,False)      # pług śnieżny
    # kocioł, dymnica, stojak
    walec(b,ZI,-2.35,3.05,KZ,KR_,n=72);walec(b,CZ_,3.05,4.42,KZ,KR_+.03,n=72);b.add(lathe(pro([(0,.26),(.30,.24),(.60,.14),(.76,.0),(.80,-.04)],5),56),CZ_,True,(4.42,0,KZ),(0,pi/2,0));b.add(torus(.70,.022,48,8),ST,True,(4.52,0,KZ),(0,pi/2,0));[b.add(box(.05,.09,.07,0),ST,False,(4.60,-.58,KZ+q)) for q in(-.3,.3)]
    for x in(-2.30,-1.25,-.15,.95,2.05,3.03):pierscien(b,MO,x,KZ,KR_,.05,.014)
    b.add(prism([(-.86,-1.0),(.86,-1.0),(.90,.35),(.84,.62),(.60,.80),(-.60,.80),(-.84,.62),(-.90,.35)],1.35),ZI,False,(-3.65,0,KZ),(pi/2,0,pi/2));[b.add(prism([(-.88,-1.0),(.88,-1.0),(.92,.36),(.855,.635),(.61,.815),(-.61,.815),(-.855,.635),(-.92,.36)],.05),MO,False,(x,0,KZ),(pi/2,0,pi/2)) for x in(-2.36,-3.0)]
    b.add(box(1.05,1.5,.55,PM-.3),CZ_,False,(3.75,0,0));b.add(box(3.6,1.3,.35,PM),CZ_,False,(.3,0,0))
    # komin, zbieralnik pary, piasecznica, zawory, gwizdawka
    b.add(lathe(pro([(0,0),(.44,-.12),(.40,.0),(.27,.10),(.235,.22),(.25,.70),(.27,.78),(.34,.84),(.35,.93),(.30,.97),(.22,.97),(.20,.6)],4),40),CZ_,True,(3.72,0,KZ+KR_-.02));b.add(lathe([(.335,.835),(.365,.85),(.365,.92),(.335,.935)],40),MO,True,(3.72,0,KZ+KR_-.02))
    b.add(lathe(pro([(.50,-.12),(.42,.02),(.37,.10),(.36,.42),(.33,.58),(.20,.70),(0,.74)],6),44),MO,True,(1.50,0,KZ+KR_-.04));b.add(lathe(pro([(.40,-.12),(.33,.02),(.30,.10),(.30,.30),(.24,.44),(0,.50)],6),40),ZI,True,(-.15,0,KZ+KR_-.04));pierscien_=lambda x,r,z:b.add(torus(r,.018,36,8),MO,True,(x,0,z));pierscien_(-.15,.31,KZ+KR_+.10)
    for q in(-.14,.14):b.add(lathe(pro([(0,0),(.07,0),(.06,.18),(.085,.20),(.07,.28),(0,.30)],3),16),MO,True,(-1.85+q,0,KZ+KR_-.03))
    b.add(tube([(-2.65,-.25,KZ+.78),(-2.65,-.25,KZ+1.12)],.022,8),MO);b.add(lathe(pro([(0,0),(.05,0),(.055,.16),(.02,.18),(.05,.20),(0,.26)],3),14),MO,True,(-2.65,-.25,KZ+1.10))
    # poręcze, rury, pompa, zbiornik powietrza
    b.add(tube(spl([(-3.55,-.98,KZ+.34),(2.9,-.90,KZ+.34),(4.1,-.90,KZ+.36),(4.50,-.60,KZ+.62)],8),.017,8),ST);[b.add(sph(.032,10,6),MO,True,(x,-.89,KZ+.34)) for x in(-2.2,-.9,.4,1.7,2.95)]
    b.add(tube(spl([(1.50,-.36,KZ+1.0),(1.9,-.62,KZ+.72),(2.6,-.80,KZ+.36),(3.35,-.98,KZ-.35),(3.45,-1.02,1.5)],8),.075,12),ZI);b.add(tube(spl([(-2.4,-.88,KZ-.25),(0,-.88,KZ-.28),(2.4,-.88,KZ-.25),(3.0,-.88,KZ+.0)],6),.022,8),MO)
    b.add(cyl(.15,.15,.50,20),CZ_,True,(-.55,-1.02,PM+.08));b.add(cyl(.17,.17,.05,20),MO,True,(-.55,-1.02,PM+.32));b.add(cyl(.12,.12,.34,20),CZ_,True,(-.55,-1.02,PM+.58));walec(b,ZI,.55,2.1,PM+.27,.20,-1.0,28);[pierscien(b,MO,x,PM+.27,.20,.03,.01,-1.0) for x in(.75,1.9)]
    # budka maszynisty
    X0,X1=-5.55,-3.62;ZB,ZT=PM,3.62;[b.add(box(X1-X0,.05,ZB2-ZB1,ZB1),ZI,False,((X0+X1)/2,q,0)) for q in(-1.22,1.22) for ZB1,ZB2 in((ZB-.55,2.62),(3.34,ZT))];[b.add(box(.13,.05,.74,2.61),ZI,False,(x,q,0)) for x in(X0+.065,(X0+X1)/2,X1-.065) for q in(-1.22,1.22)];b.add(box(.05,2.4,ZT-ZB,ZB),ZI,False,(X1,0,0))
    [b.add(box(.80,.02,.78,2.59),em('#ff9a3c',1.9),False,(x,.35,0)) for x in(-5.05,-4.12)];b.add(box(1.9,.02,1.2,2.4),em('#c8601c',.55),False,(-4.6,.9,0))
    # maszynista w oknie
    b.add(sph(.15,18,12,1.1),mat('#2a1a14',.8),True,(-4.10,-.55,3.02));b.add(sph(.30,18,12,.8),mat('#141a26',.8),True,(-4.14,-.5,2.62));b.add(cyl(.165,.17,.09,20),mat('#10131a',.7),True,(-4.10,-.55,3.09));b.add(box(.14,.16,.02,0),mat('#10131a',.7),False,(-3.95,-.55,3.10))
    [b.add(tube([(x0,-1.255,z),(x1,-1.255,z)],.014,6),ZL) for x0,x1,z in((X0+.10,X1-.10,2.52),(X0+.10,X1-.10,1.36))];[b.add(tube([(x,-1.255,1.36),(x,-1.255,2.52)],.014,6),ZL) for x in(X0+.10,X1-.10)];b.add(box(.62,.02,.26,1.80),MO,False,(-4.58,-1.262,0));text('1927',mat('#5a1614',.5),(-4.58,-1.276,1.845),size=.20,ext=.004,bev=0)
    dach=[(-1.42,-.02),(-1.40,.05),(-1.0,.22),(-.5,.32),(0,.35),(.5,.32),(1.0,.22),(1.40,.05),(1.42,-.02),(0,.24)];b.add(prism(dach,2.35),CZ_,True,(-5.80,0,ZT),(pi/2,0,pi/2))
    b.add(tube([(X0+.02,-1.27,1.2),(X0+.02,-1.27,2.5)],.018,8),MO);b.add(tube([(X1+.05,-1.27,1.75),(X1+.05,-1.27,2.6)],.018,8),MO);[b.add(box(.42,.30,.04,0),CZ_,False,(-5.35,-1.2,z)) for z in(.45,.80,1.12)];[b.add(tube([(-5.35+q*.2,-1.2,.42),(-5.35+q*.2,-1.2,1.2)],.016,6),CZ_) for q in(-1,1)]
    # cylinder i prowadnica
    walec(b,CZ_,3.0,3.98,.86,.33,-1.12,36);[walec(b,ST,x-.03,x+.03,.86,.345,-1.12,36) for x in(3.02,3.96)];walec(b,CZ_,2.95,4.02,1.36,.17,-1.10,28);b.add(box(1.0,.5,.7,.9),CZ_,False,(3.5,-.95,0));[b.add(box(1.35,.07,.05,0),ST,False,(2.32,-1.12,z)) for z in(.98,.70)]
    # światła czołowe
    lamp=lambda x,y,z,r=.15:(b.add(lathe(pro([(0,-.20),(r*.7,-.18),(r*.95,-.05),(r,.06),(r*.9,.07)],4),24),MO,True,(x,y,z),(0,pi/2,0)),b.add(lathe(pro([(0,.12),(r*.6,.10),(r*.9,.055),(0,.04)],4),24),em('#fff0c4',16),True,(x,y,z),(0,pi/2,0)))
    lamp(4.62,-.78,1.98);lamp(4.62,.78,1.98);lamp(4.40,0,KZ+KR_+.20,.18);b.add(box(.2,.2,.16,0),CZ_,False,(4.32,0,KZ+KR_-.04))
    # tender
    TX0,TX1=-10.95,-5.95;b.add(box(TX1-TX0,2.2,.36,.92),CZ_,False,((TX0+TX1)/2,0,0));b.add(box(TX1-TX0,2.44,1.45,1.28),ZI,False,((TX0+TX1)/2,0,0));pas_(b,CR,TX0,TX1,1.24,.10,-1.235,.02)
    [b.add(tube([(x0,-1.235,z),(x1,-1.235,z)],.014,6),ZL) for x0,x1,z in((TX0+.14,TX1-.14,1.46),(TX0+.14,TX1-.14,2.56))];[b.add(tube([(x,-1.235,1.46),(x,-1.235,2.56)],.014,6),ZL) for x in(TX0+.14,TX1-.14)];b.add((np.array([(TX0+.9,-1.22,2.73),(TX1,-1.22,2.73),(TX1,-1.22,3.12),(TX0+1.15,-1.22,3.12)],float),[(0,1,2,3)]),ZI,False);b.add(tube([(TX0+1.15,-1.22,3.12),(TX1,-1.22,3.12)],.025,8),CZ_)
    r_=np.random.RandomState(3)
    for i in range(150):x=r_.uniform(TX0+1.3,TX1-.15);yy=r_.uniform(-1.05,1.0);h=2.85+.62*max(0,1-((x+7.7)/2.2)**2)*(1-.35*yy*yy);b.add(rockvf(i%9,1,.4,(1,1,.8)),WE,False,(x,yy,h),(0,0,i),.17+.09*r_.rand())
    b.add(box(.9,2.2,.10,2.73),SC,False,(TX0+.5,0,0));b.add(sph(.5,24,12),SC,True,(TX0+.48,0,2.82),sc=(.95,2.2,.30));[b.add(sph(.5,16,8),SC,True,(x,-1.0,z),sc=(w,.35,.10)) for x,z,w in((-9.0,3.12,.7),(-7.2,3.14,.9),(-6.35,3.13,.4))]
    b.add(torus(.22,.02,20,6),MO,True,(TX0-.06,-.9,2.3),(0,pi/2,0));b.add(box(.10,2.4,.40,.86),CR,False,(TX0-.04,0,0));b.add(tube([(TX0+.02,-1.27,1.35),(TX0+.02,-1.27,2.7)],.018,8),MO);[b.add(box(1.10,.10,.34,.46),CZ_,False,(x,-1.02,0)) for x in OST];b.add(tube([(-5.6,0,1.05),(-5.95,0,1.05)],.08,8),CZ_)
    # śnieg na budce i pomoście
    b.add(prism([(-1.42,.04),(-1.0,.28),(-.5,.39),(0,.42),(.5,.39),(1.0,.28),(1.42,.04),(1.0,.21),(0,.34),(-1.0,.21)],2.25),SC,True,(-5.75,0,ZT+.01),(pi/2,0,pi/2));[b.add(sph(.5,18,8),SC,True,(x,-1.15,PM+.075),sc=(w,.2,.07)) for x,w in((-3.1,.7),(-1.7,1.1),(2.6,.5),(4.35,.4))]
    b.obj(bevel=.006,seg=2);rend('parowoz',-11.3,5.4,-.02,4.62)
def kolo(n,r,sp,prz):
    b=MB();b.add(lathe([(r-.085,-.05),(r,-.05),(r+.0,.05),(r-.085,.05),(r-.085,-.05)],72),ST,False,(0,0,r),(pi/2,0,0));b.add(lathe([(r-.15,-.04),(r-.083,-.04),(r-.083,.04),(r-.15,.04),(r-.15,-.04)],72),CR,False,(0,0,r),(pi/2,0,0));b.add(cyl(.15 if r>.6 else .10,.12 if r>.6 else .08,.16,32),CR,True,(0,.02,r),(pi/2,0,0));b.add(cyl(.06,.06,.22,20),ST,True,(0,-.02,r),(pi/2,0,0))
    for i in range(sp):q=i*2*pi/sp;b.add(tube([(.10*math.cos(q),0,r+.10*math.sin(q)),((r-.12)*math.cos(q),0,r+(r-.12)*math.sin(q))],[.036,.026],8),CR)
    if prz:      # przeciwciężar i czop korbowy (czop w kierunku +x)
        P=[((r-.13)*math.cos(q),(r-.13)*math.sin(q)) for q in np.linspace(pi-.85,pi+.85,20)];b.add(prism(P,.07),CR,False,(0,.035,r),(pi/2,0,0));b.add(cyl(.10,.10,.10,24),CR,True,(.36,-.02,r),(pi/2,0,0));b.add(cyl(.05,.05,.12,16),ST,True,(.36,-.10,r),(pi/2,0,0))
    b.add(box(4,.05,4,-1),mat('#050608',1),False,(0,2,0)) if 0 else None;b.obj(bevel=.004);rend(n,-r-.02,r+.02,-.02,2*r+.02)
def drag(n,L,g1,k=()):
    b=MB();b.add(box(L,.05,.11,-.055),ST,False,(L/2,0,.2));b.add(box(L-.5,.02,.05,-.025),mat('#5a6270',.4,.8),False,(L/2,-.03,.2))
    for x in(0,L,*k):b.add(cyl(g1,g1,.09,28),ST,True,(x,.04,.2),(pi/2,0,0));b.add(cyl(.05,.05,.12,16),MO,True,(x,.03,.2),(pi/2,0,0))
    b.obj(bevel=.01);rend(n,-.2,L+.2,0,.4)
def krzyzulec():
    b=MB();b.add(box(.34,.10,.26,-.13),ST,False,(0,0,.2));b.add(cyl(.07,.07,.14,18),MO,True,(0,.0,.2),(pi/2,0,0));walec(b,ST,.1,1.35,.2,.035);b.obj(bevel=.015);rend('krzyzulec',-.3,1.4,0,.4)
OSW=(-5.35,-4.05,4.05,5.35)
def wagon(n,kol,bag):
    b=MB();L=12.5;b.add(box(L,2.1,.30,.82),CZ_,False);b.add(box(L,2.5,1.02,1.10),kol,False);b.add(box(L,2.44,1.12,2.12),kol if bag else KR,False);b.add(box(L,2.52,.16,3.16),kol,False);[pas_(b,ZL,-L/2+.05,L/2-.05,z,.026,-1.262,.016) for z in(1.20,2.02,2.14,3.18)];pas_(b,CZ_,-L/2,L/2,1.06,.08,-1.262,.02)
    dach=[(-1.36,0),(-1.34,.06),(-1.0,.26),(-.62,.36),(-.60,.60),(-.4,.70),(0,.74),(.4,.70),(.60,.60),(.62,.36),(1.0,.26),(1.34,.06),(1.36,0)];b.add(prism(dach,L+.3),mat('#3a3f48',.6),False,(-L/2-.15,0,3.30),(pi/2,0,pi/2));sn=[(-1.40,.02),(-1.38,.13),(-1.02,.35),(-.70,.44),(-.64,.44),(-.60,.42),(-.62,.36),(-1.0,.26),(-1.34,.06)];b.add(prism(sn,L+.34),SC,True,(-L/2-.17,0,3.30),(pi/2,0,pi/2));sn=[(-.66,.60),(-.62,.72),(-.4,.82),(0,.86),(.4,.82),(.62,.72),(.66,.60),(.4,.69),(0,.73),(-.4,.69)];b.add(prism(sn,L+.34),SC,True,(-L/2-.17,0,3.30),(pi/2,0,pi/2))
    r_=np.random.RandomState(5 if bag else 8);sy=mat('#2a1a18',.9)
    [b.add(box(.62,.03,.15,3.70),em('#ffb45c',1.5),False,(x,-.61,0)) for x in np.linspace(-L/2+.9,L/2-.9,12)]
    def okn(x,w=.92,h=.86,z=2.22,kto=0):
        b.add(box(w,.03,h,z),OK_ if (kto or r_.rand()<.88) else em('#e08838',1.1),False,(x,-1.215,0));[b.add(box(.055,.05,h+.10,z-.05),kol if bag else mat('#7a4a28',.5),False,(x+q*(w/2+.02),-1.245,0)) for q in(-1,1)];[b.add(box(w+.10,.05,.05,z+q),kol if bag else mat('#7a4a28',.5),False,(x,-1.245,0)) for q in(-.04,h-.01)];b.add(box(w,.03,.03,z+h*.74),mat('#7a4a28',.5),False,(x,-1.24,0));za=mat('#b8402c',.8)
        [b.add(prism([(0,0),(.17,0),(.10,-h*.45),(.15,-h),(0,-h)],.012) if q<0 else prism([(0,0),(-.17,0),(-.10,-h*.45),(-.15,-h),(0,-h)],.012),za,False,(x+q*w/2,-1.232,z+h),(pi/2,0,0)) for q in(-1,1)] if not bag else None
        if kto:
            xx=x+r_.uniform(-.16,.16);s=r_.uniform(.88,1.05)*(.72 if kto==3 else 1);b.add(sph(.115*s,16,10,1.12),sy,True,(xx,-1.238,z+.40*s),sc=(1,.12,1));b.add(sph(.20*s,18,10,1.2),sy,True,(xx-.02,-1.236,z+.02*s),sc=(1,.08,1));b.add(cyl(.05*s,.06*s,.12*s,10),sy,True,(xx,-1.236,z+.22*s),sc=(1,.12,1))
            if kto==2:b.add(cyl(.17,.17,.02,20),sy,True,(xx,-1.238,z+.47*s),sc=(1,.12,1));b.add(cyl(.10,.09,.12,20),sy,True,(xx,-1.238,z+.48*s),sc=(1,.12,1))
    drzwi=lambda x,w=.74:(b.add(box(w,.05,1.98,1.14),mat('#4a1218' if not bag else '#1c3428',.4,Coat_Weight=.3),False,(x,-1.25,0)),b.add(box(w-.28,.03,.72,2.26),OK_,False,(x,-1.28,0)),b.add(tube([(x-w/2-.07,-1.30,1.5),(x-w/2-.07,-1.30,2.5)],.018,8),MO),[b.add(box(w,.34,.04,z),CZ_,False,(x,-1.2,0)) for z in(.42,.76)])
    if not bag:
        for i,x in enumerate(np.linspace(-4.35,4.35,8)):okn(x,kto=(0,1,0,2,3,0,1,0)[i] if n=='wagon' else 0)
        [drzwi(q*5.55) for q in(-1,1)]
    else:
        [okn(x,.8,kto=k) for x,k in((-4.4,1),(-3.3,0),(4.3,0))];[drzwi(q*5.55) for q in(-1,1)];[b.add(box(1.9,.05,1.95,1.16),mat('#24443a',.45,Coat_Weight=.2),False,(x,-1.28,0)) for x in(-.95,2.2)];[b.add(box(.05,.03,1.9,1.18),ZL,False,(x+q*.55,-1.31,0)) for x in(-.95,2.2) for q in(-1,1)];[b.add(box(.9,.03,.34,2.55),em('#ffac50',1.6),False,(x,-1.31,0)) for x in(-.95,2.2)]
    for q in(-1,1):b.add(cyl(.07,.07,.34,14),CZ_,True,(q*(L/2),-.85,1.02),(0,q*pi/2,0));b.add(cyl(.19,.19,.05,24),ST,True,(q*(L/2+.32),-.85,1.02),(0,q*pi/2,0));b.add(box(.22,1.2,2.1,1.15),CZ_,False,(q*(L/2+.10),0,0));b.add(box(2.3,.10,.26,.44),CZ_,False,(q*4.70,-1.0,0));[b.add(box(.26,.12,.26,.36),CZ_,False,(q*4.70+k*.65,-1.04,0)) for k in(-1,1)]
    b.add(box(4.2,.05,.05,.52),CZ_,False,(0,-.9,0));[b.add(tube([(q*2.9,-.9,.84),(q*1.6,-.9,.54)],.03,6),CZ_) for q in(-1,1)];walec(b,CZ_,-.9,.7,.62,.17,-.6,20)
    for i in range(22):x=r_.uniform(-L/2,L/2);l=.05+.22*r_.rand()**1.6;b.add(lathe([(0,0),(.022,0),(0,-l)],6),mat('#dcecff',.1,0,Transmission_Weight=.8),True,(x,-1.38,3.33))
    b.obj(bevel=.006,seg=2);rend(n,-6.65,6.65,-.02,4.24)
def mini(ktory):      # kolejka jeżdżąca po torze wokół planszy, widok z góry; jednostki planszy, przód w prawo
    b=MB();rd=mat('#7a2028',.45,Coat_Weight=.4);rd2=mat('#5a1820',.5,Coat_Weight=.4)
    if ktory=='mini0':
        b.add(rboxm(4.7,1.10,.22,.1),CZ_,False,(0,0,.1));b.add(box(4.75,1.16,.05,.30),CR,False);b.add(box(4.6,1.02,.08,.32),CZ_,False);b.add(rboxm(1.35,1.06,.85,.08),ZI,False,(-1.62,0,.3));b.add(box(1.15,.84,.1,1.1),CZ_,False,(-1.62,0,0));r_=np.random.RandomState(2)
        for i in range(46):b.add(rockvf(i%7,1,.4,(1,1,.8)),WE,False,(-1.62+r_.uniform(-.5,.5),r_.uniform(-.36,.36),1.2),(0,0,i),.11)
        b.add(rboxm(.98,1.18,1.1,.10),ZI,False,(-.40,0,.3));b.add(sph(.5,24,10),mat('#2a3038',.5),True,(-.40,0,1.38),sc=(1.02,1.2,.22));b.add(sph(.5,20,8),SC,True,(-.50,.10,1.44),sc=(.62,.8,.18))
        walec(b,ZI,.05,1.55,.82,.42,0,40);walec(b,CZ_,1.55,2.16,.82,.44,0,40);[pierscien(b,MO,x,.82,.42,.05,.02) for x in(.1,.55,1.05,1.53)];b.add(lathe(pro([(0,0),(.17,0),(.14,.3),(.20,.44),(.12,.46),(.10,.2)],3),24),CZ_,True,(1.86,0,1.2));b.add(torus(.17,.03,24,8),MO,True,(1.86,0,1.64));b.add(sph(.22,20,12),MO,True,(1.18,0,1.24));b.add(sph(.18,20,12),ZI,True,(.55,0,1.22))
        [b.add(cyl(.10,.10,.14,14),MO,True,(2.22,q,.55),(0,pi/2,0)) for q in(-.36,.36)];b.add(box(.10,1.16,.3,.15),CR,False,(2.36,0,0));w=2.55
    else:
        k,k2=(ZI,mat('#2f5a48',.4,Coat_Weight=.4)) if ktory=='mini2' else (rd,mat('#8e2a32',.4,Coat_Weight=.4));b.add(rboxm(3.74,1.10,.9,.10),k,False,(0,0,.15));b.add(prism([(-.56,0),(-.44,.14),(-.2,.20),(.2,.20),(.44,.14),(.56,0)],3.72),k2,True,(-1.86,0,1.02),(pi/2,0,pi/2));[b.add(box(3.6,.025,.02,1.09),MO,False,(0,q*.47,0)) for q in(-1,1)]
        b.add(rboxm(3.4,.34,.20,.06),mat('#e8dcc0',.5),False,(0,0,1.18));[b.add(box(.30,.05,.02,1.24),em('#ffb45c',3.2),False,(x,q*.20,0)) for q in(-1,1) for x in np.linspace(-1.45,1.45,7)];[b.add(cyl(.05,.05,.1,12),CZ_,True,(x,0,1.36)) for x in(-.9,.9)];b.add(sph(.5,18,8),SC,True,(-1.35,-.36,1.16),sc=(.8,.20,.07));b.add(sph(.5,18,8),SC,True,(.75,.36,1.16),sc=(1.1,.18,.07))
        w=1.98
    b.obj(bevel=.015,seg=2);rend(ktory,-w,w,-.66,.66,1,34)
def rboxm(x,y,z,r):
    P=[];h,k=x/2-r,y/2-r
    for cx,cy,a0 in((h,k,0),(-h,k,90),(-h,-k,180),(h,-k,270)):P+=[(cx+r*math.cos(math.radians(a0+t)),cy+r*math.sin(math.radians(a0+t))) for t in(0,30,60,90)]
    return prism(P,z)
def ramie():      # ramię semafora: oś obrotu w (0,0)
    b=MB();b.add(box(1.62,.05,.30,-.15),mat('#c8241c',.45),False,(.96,0,0));b.add(cyl(.27,.27,.05,40),mat('#c8241c',.45),False,(1.78,.025,0),(pi/2,0,0));b.add(box(1.05,.02,.10,-.05),mat('#f4f4f0',.5),False,(.85,-.03,0));b.add(cyl(.14,.14,.02,32),mat('#f4f4f0',.5),False,(1.78,-.03,0),(pi/2,0,0));b.add(cyl(.09,.09,.12,20),mat('#30343a',.4,.6),True,(0,.03,0),(pi/2,0,0));b.add(sph(.5,18,8),SC,True,(1.0,0,.155),sc=(1.5,.09,.05));b.obj(bevel=.006);rend('ramie',-.2,2.1,-.32,.32)
for n,f in dict(parowoz=parowoz,kolod=lambda:kolo('kolod',RD,14,True),kolom=lambda:kolo('kolom',RM,10,False),kolot=lambda:kolo('kolot',RT,10,False),wiazar=lambda:drag('wiazar',OSD[2]-OSD[0],.115,(OSD[1]-OSD[0],)),korbowod=lambda:drag('korbowod',2.55,.12),krzyzulec=krzyzulec,wagon=lambda:wagon('wagon',BO,False),wagon2=lambda:wagon('wagon2',BO,False),bagazowy=lambda:wagon('bagazowy',ZI,True),ramie=ramie,mini0=lambda:mini('mini0'),mini1=lambda:mini('mini1'),mini2=lambda:mini('mini2')).items():
    if TYL and n not in TYL:continue
    start();ma();f()
json.dump(dict(ppm=PPM,parowoz=dict(x0=-11.3,z1=4.62,przod=5.3,tyl=-11.05,osD=OSD,osM=OSM,osT=OST,komin=[3.72,KZ+KR_+.95],lampy=[[4.74,1.98],[4.52,KZ+KR_+.20]],cyl=[3.95,.55],gwizd=[-2.65,KZ+1.36],zawor=[-1.85,KZ+KR_+.28],budka=[-4.6,3.0]),wagon=dict(x0=-6.65,z1=4.24,pol=6.62,osie=OSW),r=dict(kolod=RD,kolom=RM,kolot=RT),korba=.36,korbowod=2.55,krz=.86),open(A.out+'/sklad.json','w'))
