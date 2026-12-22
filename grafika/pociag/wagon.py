"""Motyw „Nocny pociąg” (3.37.0): wnętrze wagonu salonowego w stylu dawnych ekspresów (projekt własny, bez znaków firmowych).
Dwa przejścia: wagon.npz (szyby przezroczyste – tam zloz.py wstawia las) i odbicie.npz (szyby jako lustra: odbicie lamp i wnętrza).
v/bin/python -W ignore grafika/pociag/wagon.py <katalog> [-w 1600] [-s 16] [--maska] [--tylko wagon]"""
import sys,os,argparse,time;H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(H_))
import kit;from kit import *;from props import *
a=argparse.ArgumentParser();a.add_argument('out');a.add_argument('-w',type=int,default=1600);a.add_argument('-s',type=int,default=16);a.add_argument('--maska',action='store_true');a.add_argument('--tylko');A=a.parse_args();os.makedirs(A.out,exist_ok=True)
F=24/36*1600;HO=230.;OKO=2.5;SC=12.   # ogniskowa w px, wiersz horyzontu, wysokość oka nad stołem, odległość ściany
xp=lambda px,D=SC:(px-800)/F*D
zp=lambda py,D=SC:OKO-(py-HO)/F*D
def st(px,py):D=OKO*F/(py-HO);return xp(px,D),D       # punkt na blacie widoczny w pikselu
kit.reset(1932);c=cam((0,0,OKO),(0,10,OKO),24);c.data.shift_y=-(450-HO)/1600
MAH=wood('#7c4222','#3a1a0c',.3,.55,(5,5,.5),.05);MAHP=wood('#744020','#34170b',.3,.55,(.5,5,5),.05);JAS=wood('#e0b070','#a8703a',.35,.4,(4,4,.6),.03);MOS=mat('#e0b05c',.22,1);MOSC=mat('#b8843a',.3,1);PER=mat('#efe6d2',.25,.1,Coat_Weight=.8)
AKS=lambda c:nm([(.3,c),(.7,c)],3,6,.85,.25,.02,Sheen_Weight=.9,Sheen_Roughness=.35)
GRAN=AKS('#2c4a9c')
# ---- blat: lakierowany mahoń, przy ścianie i brzegach jasna intarsja z mosiężnym kantem
def szklo():   # cienkie szkło: prawie niewidoczne, z odblaskiem na krawędziach
    m=bpy.data.materials.new('szklo');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;w=N('ShaderNodeLayerWeight');w.inputs[0].default_value=.3;q=N('ShaderNodeMath');q.operation='POWER';q.inputs[1].default_value=2.6;L(w.outputs['Facing'],q.inputs[0]);g=N('ShaderNodeEmission');g.inputs[0].default_value=(*kit.H('#e8eefc'),1);g.inputs[1].default_value=.42;tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');L(q.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(g.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputMaterial');L(mx.outputs[0],o.inputs[0]);return m
def blat():
    v=wood('#6a3418','#2e1208',.16,.9,(.42,3.2,3.2),.02);v2=wood('#6a2a14','#2e0f08',.16,.9,(.42,3.2,3.2),.02)
    b=MB();b.add(box(40,9.6,.3,-.3),v,False,(0,SC-4.8,0));b.obj()
    for y,w,m in((SC-.55,.05,MOS),(SC-.72,.16,JAS),(SC-.88,.05,MOS)):one(box(40,w,.012,0),m,(0,y,0),smooth=False)
    # romby w pasie intarsji
    r=MB()
    for i in range(-26,27):r.add((np.array([(-.10,0,.014),(0,-.055,.014),(.10,0,.014),(0,.055,.014)],float),[(0,1,2,3)]),MAH,False,(i*.46,SC-.72,0))
    r.obj()
blat()
# ---- ściana: słupki między oknami, parapet, pas pod oknem
SL=[(318,402),(1018,1092)]
def ramka(x0,x1,z0,z1,y,m,w=.035,rz=.03):   # cienka listewka prostokątna
    P=[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)]
    b=MB()
    for p,q in zip(P,P[1:]+P[:1]):b.add(tube([p,q],w,10),m)
    for p in P:b.add(sph(w,12,8),m,True,p)
    return b.obj()
b=MB();b.add(box(44,.5,zp(414),0),MAHP,False,(0,SC+.1,0));b.obj()
one(box(44,.62,.10,0),MAHP,(0,SC-.12,zp(414)-.02),smooth=False,bevel=.03);one(tube([(-20,SC-.42,zp(414)+.0),(20,SC-.42,zp(414)+.0)],.028,12),MOS)
for h_,w_ in((.10,.012),(.33,.012)):one(tube([(-20,SC-.17,h_),(20,SC-.17,h_)],w_,8),MOS)   # dwa cienkie mosiężne kanty pod parapetem
def kwinta(cx,cz,s,y):   # intarsja: smukły kwiat z liśćmi (własny wzór art déco)
    q=MB();lsc=wood('#8a9a5a','#5c6a38',.35,.4,(4,4,.6),.02);pl=[PER,JAS]
    q.add(tube([(cx,y,cz-1.5*s),(cx,y,cz+.35*s)],.014*s+.004,8),MOS)
    def lisc(x,z,a,l,w,m,dy=0):
        P=[];n=14
        for i in range(n+1):t=i/n;P.append((l*t,w*math.sin(pi*t)**.8))
        for i in range(n-1,0,-1):t=i/n;P.append((l*t,-w*math.sin(pi*t)**.8))
        ca,sa=math.cos(a),math.sin(a);V=[(x+u*ca-v*sa,y-.012-dy,z+u*sa+v*ca) for u,v in P];q.add((np.array(V),[tuple(range(len(V)-1,-1,-1))]),m,False)
    for i,(z,l) in enumerate(((-1.2,.62),(-.86,.56),(-.5,.48),(-.16,.38))):
        for sg in(1,-1):lisc(cx,cz+z*s,pi/2-sg*1.02,l*s,.085*s,lsc,.002*i)
    for i,a in enumerate((-1.15,-.78,-.4,0,.4,.78,1.15)):lisc(cx,cz+.34*s,pi/2-a,(.62-.10*abs(a))*s,.10*s,pl[i%2],.004+.002*(3-abs(i-3)))
    q.add(sph(.07*s,14,8),MOS,True,(cx,y-.03,cz+.36*s));return q.obj()
for x0,x1 in SL:
    X0,X1=xp(x0),xp(x1);W=X1-X0;m=(X0+X1)/2;z0=zp(414)+.06;z1=7.2
    one(box(W,.42,z1-z0,0),MAH,(m,SC+.02,z0),smooth=False,bevel=.05);y=SC-.20
    ramka(X0+.12,X1-.12,z0+.16,z1-.2,y,MOS,.013);kwinta(m,zp(318),.62,y-.004)
    # kinkiet: mosiężna rozeta, ramię, klosz z mlecznego szkła
    kz=zp(128);g=MB();g.add(lathe(pro([(0,0),(.17,0),(.20,.03),(.12,.07),(.06,.10),(0,.11)],5),36),MOS,True,(m,y,kz),(pi/2,0,0));g.add(tube(spl([(m,y-.05,kz),(m,y-.30,kz-.10),(m,y-.44,kz+.02),(m,y-.44,kz+.18)],10),.026,12),MOS);g.add(lathe(pro([(0,0),(.09,.0),(.10,.05),(.05,.09)],5),28),MOS,True,(m,y-.44,kz+.16));g.obj()
    kl=lathe(pro([(.055,0),(.13,.08),(.165,.20),(.15,.33),(.20,.44)],7),48);kl=(kl[0]*np.array([1,1,1]),kl[1]);one(kl,mat('#ffe6c0',.35,0,Emission_Color='#ffb060',Emission_Strength=2.6,Subsurface_Weight=.3),(m,y-.44,kz+.22));pt((m,y-.46,kz+.50),26,'#ffb464',.12)
# ramy okien: mosiężny kant dookoła szyb i cienka poprzeczka u góry
for x0,x1 in((-330,318),(402,1018),(1092,1760)):
    X0,X1=xp(x0),xp(x1);z0=zp(410);b=MB()
    for x in(X0+.035,X1-.035):b.add(box(.09,.16,7,0),MAH,False,(x,SC+.16,z0))
    b.add(box(X1-X0,.16,.09,0),MAH,False,((X0+X1)/2,SC+.16,z0));b.obj(bevel=.02);ramka(X0+.10,X1-.10,z0+.11,7.4,SC+.09,MOS,.016)
# ---- zasłony: granatowy aksamit, upięte mosiężnym kółkiem, złota lamówka i frędzel
def zaslona(px,sg,zw=300):
    """px – krawędź przy słupku, sg=+1 zasłona idzie w prawo"""
    n=110;h=64;X=xp(px);zt,zb=6.6,zp(406);zw=zp(zw);V=[];sz=lambda z:(.50+.60*smooth(zw,zw+3.4,z)+.16*smooth(zw,zb,z))*1.0
    for j in range(h+1):
        v=j/h;z=zt+(zb-zt)*v;w=float(sz(np.array(z)))-.20*math.exp(-((z-zw)/.26)**2);
        for i in range(n+1):u=i/n;f=u*pi*2*5.5+.5*math.sin(z*.8+sg);V.append((X+sg*(w*u-.03),SC-.13-.10*(1-.45*math.exp(-((z-zw)/.3)**2))*math.sin(f)-.03*math.sin(f*2+1)-.05*u,z))
    F_=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(h) for i in range(n)];one((np.array(V),F_),GRAN)
    P=[V[j*(n+1)+n] for j in range(h+1)];one(tube([(p[0],p[1]-.01,p[2]) for p in P],.022,8),mat('#d8a648',.45,.6))
    w=float(sz(np.array(zw)))-.20;cx=X+sg*w*.5;t=MB();zl=mat('#d8a648',.45,.6,Sheen_Weight=.5)
    t.add(tube(spl([(X-sg*.02,SC-.15,zw+.10),(cx,SC-.34,zw-.02),(X+sg*(w+.02),SC-.16,zw+.03)],10),.045,10),zl)
    t.add(sph(.075,18,12),zl,True,(cx-sg*.04,SC-.38,zw-.12));t.add(cyl(.05,.075,.10,20),zl,True,(cx-sg*.04,SC-.38,zw-.26))
    for i in range(34):q=i*2.4;r=.062*math.sqrt((i+.5)/34);t.add(tube([(cx-sg*.04+r*math.cos(q),SC-.38+r*math.sin(q),zw-.25),(cx-sg*.04+r*1.25*math.cos(q),SC-.38+r*1.25*math.sin(q),zw-.60-.02*(i%3))],.0085,5),zl)
    t.obj()
for x0,x1 in SL:zaslona(x0,-1);zaslona(x1,1)
# ---- lampa stołowa: mosiądz i plisowany różowy abażur
def lampa(px,py,s=1.0,en=62):
    x,y=st(px,py);g=MB();g.add(lathe(pro([(0,0),(.30,0),(.31,.035),(.26,.07),(.12,.10),(.065,.16),(.05,.30),(.075,.36),(.05,.42),(.042,.80),(.07,.84),(.03,.90),(.03,1.02)],6),56),MOS);g.obj((x,y,0),sc=s)
    n=72;h=22;V=[];r0,r1,H=.24,.52,.60;SM=bpy.data.materials.new('abazur');SM.use_nodes=True;t=SM.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;tr=N('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(*kit.H('#ffc4a4'),1);d=N('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(*kit.H('#f6c8b4'),1);e=N('ShaderNodeEmission');e.inputs[0].default_value=(*kit.H('#ff9a70'),1);e.inputs[1].default_value=.22;m1=N('ShaderNodeMixShader');m1.inputs[0].default_value=.72;L(d.outputs[0],m1.inputs[1]);L(tr.outputs[0],m1.inputs[2]);ad=N('ShaderNodeAddShader');L(m1.outputs[0],ad.inputs[0]);L(e.outputs[0],ad.inputs[1]);o=N('ShaderNodeOutputMaterial');L(ad.outputs[0],o.inputs[0])
    for j in range(h+1):
        v=j/h;R_=(r1+(r0-r1)*v**.82);
        for i in range(n*4):a_=2*pi*i/(n*4);rr_=R_*(1+.030*math.cos(a_*n));V.append((rr_*math.cos(a_),rr_*math.sin(a_),.92+H*v))
    k=n*4;Fc=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(h) for i in range(k)];one((np.array(V),Fc),SM,(x,y,0),sc=s)
    q=MB();zl=mat('#e0b060',.4,.7);q.add(torus(r1*1.01,.014,90,8),zl,True,(0,0,.92));q.add(torus(r0*1.01,.012,70,8),zl,True,(0,0,.92+H));q.add(sph(.035,14,10),MOS,True,(0,0,.92+H+.09));q.add(cyl(.012,.012,.10,8),MOS,True,(0,0,.92+H))
    for i in range(96):a_=2*pi*i/96;q.add(tube([(r1*math.cos(a_),r1*math.sin(a_),.915),(r1*1.004*math.cos(a_),r1*1.004*math.sin(a_),.835-.012*(i%2))],.0065,5),zl)
    q.obj((x,y,0),sc=s);l=pt((x,y,1.16*s),en,'#ffca90',.09*s);pt((x,y-.1,.80*s),en*.42,'#ffcf98',.12*s);return x,y
lampa(1214,588,.86);lampa(70,588,.86)
# ---- herbata w szklance, w srebrnym koszyczku
def herbata(px,py,s=1.0):
    x,y=st(px,py);SR=mat('#c9ced6',.18,1);p=MB();p.add(lathe(pro([(0,0),(.42,0),(.60,.05),(.66,.085),(.60,.075),(.40,.045),(0,.04)],5),64),mat('#f7f2e8',.2,0,Coat_Weight=.8),True);p.add(torus(.63,.012,80,8),MOS,True,(0,0,.082));p.obj((x,y,0),sc=s)
    k=MB();k.add(lathe([(.232,.05),(.262,.06),(.262,.09),(.246,.10),(.246,.52),(.262,.53),(.262,.56),(.240,.57)],56),SR,True)
    for i in range(14):
        a_=2*pi*i/14
        for sg in(1,-1):k.add(tube([(.256*math.cos(a_+sg*t*.42),.256*math.sin(a_+sg*t*.42),.10+.42*t) for t in np.linspace(0,1,9)],.010,6),SR)
    k.add(tube(spl([(.25,0,.50),(.44,0,.52),(.48,0,.32),(.34,0,.16),(.25,0,.17)],8),.022,10),SR);k.obj((x,y,0),(0,0,-.5),s)
    one(lathe([(0,.075),(.222,.075),(.226,.62),(0,.62)],56),mat('#b4560f',.08,0,Coat_Weight=.6,Subsurface_Weight=.35,Subsurface_Scale=.2,Emission_Color='#d86a16',Emission_Strength=.22),(x,y,0),sc=s);gl=szklo();one(lathe([(.236,.06),(.240,.80),(.228,.80),(.225,.07)],56),gl,(x,y,0),sc=s)
    c_=MB();c_.add(lathe([(0,0),(.150,0),(.165,.012),(.165,.034),(.15,.045),(0,.045)],40),mat('#f2c62a',.45,Subsurface_Weight=.2),True);c_.add(lathe([(0,.0455),(.138,.0455),(0,.047)],40),mat('#ffe67a',.3,Subsurface_Weight=.3),True)
    for i in range(9):a_=2*pi*i/9;c_.add(tube([(.02*math.cos(a_),.02*math.sin(a_),.049),(.135*math.cos(a_),.135*math.sin(a_),.049)],.005,5),mat('#fff6c8',.4))
    c_.obj((x-.03*s,y-.05*s,.605*s),(.12,.05,.4),s*.95);one(tube([(.10,.06,.12),(.20,.14,1.12)],.012,8),SR,(x,y,0),sc=s);one(sph(.05,16,10,.4),SR,(x+.21*s,y+.145*s,1.15*s),(0,1.2,.6),s)
    for i,(u,v,r_) in enumerate(((-.42,-.24,.3),(-.30,-.40,1.1))):one(box(.15,.15,.12,0),nm([(.3,'#f4efe6'),(.7,'#ffffff')],14,4,.8,.5,.02),(x+u*s,y+v*s,.07*s),(0,0,r_),s,smooth=False,bevel=.012)
    return x,y
herbata(1478,668,1.0)
# ---- wazonik z różą
def roza(px,py,s=1.0):
    x,y=st(px,py);one(lathe(pro([(0,0),(.17,0),(.19,.03),(.10,.10),(.15,.26),(.17,.42),(.09,.62),(.10,.74),(.085,.74),(.075,.62),(0,.55)],6),48),mat('#cfd4da',.12,1),(x,y,0),sc=s)
    g=MB();zi=leaf('#1f4a22','#3f7a34',.2);g.add(tube(spl([(0,0,.5),(.02,0,1.0),(.06,-.02,1.42)],8),.016,8),mat('#2f5a28',.6))
    for z,a_,l in((.92,.3,.34),(1.05,2.6,.32),(1.2,4.4,.26)):
        d=np.array([math.cos(a_),math.sin(a_),.35]);w=np.array([-math.sin(a_),math.cos(a_),0]);c0=np.array([.03,0,z]);g.quads(np.array([[c0,c0+d*l*.5+w*l*.26,c0+d*l,c0+d*l*.5-w*l*.26]]),zi)
    g.obj((x,y,0),sc=s);r=MB();mr=nm([(.3,'#8a0f1c'),(.7,'#d0263a')],3,3,.55,.1,.01,Sheen_Weight=.8,Subsurface_Weight=.15)
    for k in range(26):
        t=k/26;a_=k*2.4;R_=.035+.135*t**.8;hh=.23*(1-.25*t);n=9;m=5;V=[]
        for j in range(m+1):
            v=j/m
            for i in range(n+1):u=(i/n-.5)*(2.2-.6*t);q=R_*(.55+.55*v**.7+.22*t*v**3);V.append((q*math.cos(a_+u*(1-.25*v)),q*math.sin(a_+u*(1-.25*v)),hh*v*(1-.35*(2*abs(i/n-.5))**2.5)-.05*t*v**3))
        r.add((np.array(V),[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)]),mr)
    r.obj((x+.06*s,y-.02*s,1.38*s),(.22,.10,0),s*1.05)
roza(1372,556,1.0)
# ---- książka, okulary, bilety, mapa, pióro, zegarek
def ksiazka(px,py,s,rz,c='#4a1420'):
    x,y=st(px,py);b=MB();ok=nm([(.3,c),(.7,c)],5,8,.5,.35,.012,Coat_Weight=.25);b.add(box(1.5,2.1,.05,0),ok,False);b.add(box(1.5,2.1,.05,.30),ok,False);b.add(box(.06,2.1,.35,0),ok,False,(-.75,0,0));b.add(box(1.42,2.0,.25,.05),nm([(.4,'#e8dcc0'),(.6,'#cdbd98')],1,3,.9,.6,.02,0,(1,1,60)),False,(-.02,0,0));b.obj((x,y,0),(0,0,rz),s,bevel=.018,seg=2)
    g=MB();[g.add(tube([(u0,v0,.356),(u1,v1,.356)],.010,6),MOS) for u0,v0,u1,v1 in((-.6,-.92,.62,-.92),(.62,-.92,.62,.92),(.62,.92,-.6,.92),(-.6,.92,-.6,-.92))];g.add(torus(.26,.012,40,6),MOS,True,(0,.1,.356));g.add(prism([(.20*math.sin(k*pi/4)*(1 if k%2==0 else .42),.20*math.cos(k*pi/4)*(1 if k%2==0 else .42)) for k in range(8)],.012,.35),MOS,False,(0,.1,0));g.add(box(.12,.6,.01,.03),mat('#c0252e',.6),False,(.3,-1.2,0));g.obj((x,y,0),(0,0,rz),s);return x,y
ksiazka(214,690,.92,.32)
def okulary(px,py,s,rz):
    x,y=st(px,py);g=MB();m=MOS
    for u in(-.27,.27):g.add(torus(.21,.013,48,8),m,True,(u,0,.215),(pi/2,0,0))
    g.add(tube(spl([(-.07,0,.25),(0,-.02,.29),(.07,0,.25)],6),.012,8),m)
    for u in(-.48,.48):g.add(tube(spl([(u,0,.24),(u*1.0,.5,.22),(u*.98,.95,.17),(u*.97,1.1,.03)],6),.011,8),m)
    g.obj((x,y,.36*.92+.0),(0,0,rz),s)
okulary(196,668,.62,.62)
BIL=[]
def bilet(px,py,s,rz,T_,c='#efe0bc',z=0.):
    x,y=st(px,py);o=MB();p=[];w,h=1.5,.78
    for k in range(9):o.add(cyl(.035,.035,.03,12),mat('#2a120a',.9),True,(-w/2+.01,-h/2+.06+k*(h-.12)/8,.0))
    b=MB();b.add(box(w,h,.012,0),nm([(.35,c),(.65,'#d8c496')],2.5,8,.9,.1,.006),False);b.obj((x,y,z),(0,0,rz),s,bevel=.004);n=mat('#5a1a18',.7);l=MB()
    for a_,b_,c_,d_ in((-.66,-.32,.66,-.32),(.66,-.32,.66,.32),(.66,.32,-.66,.32),(-.66,.32,-.66,-.32),(.30,-.32,.30,.32)):l.add(tube([(a_,b_,.013),(c_,d_,.013)],.006,4),n)
    l.obj((x,y,z),(0,0,rz),s)
    for i,(t,sz,u,v) in enumerate(T_):
        o=text(t,n,(0,0,0),(0,0,0),sz,.0005,0);o.location=(x+s*(u*math.cos(rz)-v*math.sin(rz)),y+s*(u*math.sin(rz)+v*math.cos(rz)),z+.0135*s+.001);o.rotation_euler=(0,0,rz);o.scale=(s,s,s)
bilet(790,840,.86,.10,(('EKSPRES NOCNY',.115,-.18,.13),('wagon 3 · miejsce 12',.078,-.18,-.02),('ważny do rana',.066,-.18,-.17),('12',.20,.48,-.07)),z=.03);bilet(690,800,.80,-.16,(('EKSPRES NOCNY',.115,-.18,.13),('wagon 3 · miejsce 14',.078,-.18,-.02),('ważny do rana',.066,-.18,-.17),('14',.20,.48,-.07)),'#e9d3a6')
def pioro(px,py,s,rz):
    x,y=st(px,py);b=MB();k=mat('#101a34',.12,.1,Coat_Weight=1);b.add(lathe(pro([(0,0),(.05,.02),(.075,.15),(.082,.75),(.078,1.0)],6),28),k);b.add(cyl(.088,.088,.05,28),MOS,True,(0,0,.98));b.add(lathe(pro([(.078,1.03),(.074,1.3),(.05,1.52),(.045,1.56)],6),28),k);b.add(lathe([(.042,1.56),(.034,1.66),(.010,1.82),(0,1.84)],16),MOS,True);b.add(tube([(.09,0,.62),(.10,0,.12)],.014,8),MOS);b.add(cyl(.086,.086,.03,28),MOS,True,(0,0,.60));b.obj((x,y,.085*s),(0,pi/2,rz),s)
pioro(868,874,.66,.22)
def zegarek(px,py,s,rz):
    """zegarek kieszonkowy; wskazówki rysuje gra (prawdziwa godzina), na obrazie nieruchomym ich nie ma – dokłada je zloz.py"""
    x,y=st(px,py);g=MB();g.add(lathe(pro([(0,0),(.34,0),(.44,.03),(.47,.08),(.44,.135),(.40,.145),(.385,.12)],6),72),MOS);g.add(torus(.425,.022,80,10),MOS,True,(0,0,.128));g.add(cyl(.05,.05,.10,18),MOS,True,(0,.50,.075),(-pi/2,0,0));g.add(torus(.11,.018,36,8),MOS,True,(0,.70,.05),(.12,0,0));g.obj((x,y,0),(0,0,rz),s)
    one(cyl(.392,.392,.012,72),nm([(.4,'#fbf5e6'),(.6,'#f3ead4')],3,4,.5,0),(x,y,.105*s),sc=s);c_=MB();n=mat('#1a1612',.5)
    for i in range(60):a_=2*pi*i/60;L_=.05 if i%5==0 else .022;c_.add(T(box(.012 if i%5==0 else .005,L_,.002,0),(0,.355-L_/2,0)),n,False,(0,0,.118),(0,0,a_))
    c_.obj((x,y,0),(0,0,rz),s)
    for i,t in enumerate(('XII','III','VI','IX')):
        a_=-i*pi/2;o=text(t,n,(0,0,0),(0,0,0),.105,.0004,0);u,v=.255*math.sin(-a_),.255*math.cos(a_)-.0;o.location=(x+s*(u*math.cos(rz)-(v-.035)*math.sin(rz)),y+s*(u*math.sin(rz)+(v-.035)*math.cos(rz)),.119*s);o.rotation_euler=(0,0,rz);o.scale=(s,)*3
    P=[(0,.80,.03)]
    for i in range(1,26):P.append((.12*math.sin(i*.55)+i*.028,.80+i*.062,.03))
    l=MB()
    for i,(p,q) in enumerate(zip(P,P[1:])):l.add(torus(.036,.011,14,6),MOS,True,p,(0 if i%2 else pi/2*.9,0,math.atan2(q[1]-p[1],q[0]-p[0])),(1.25,1,1))
    l.obj((x,y,0),(0,0,rz),s);return x,y,s,rz
ZG=zegarek(1232,782,.60,-.28)
def mapa(px,py,s,rz):
    import cv2
    x,y=st(px,py);w,h=1024,720;r=np.random.RandomState(8);im=np.zeros((h,w,3),np.float32);Y_,X_=np.mgrid[0:h,0:w].astype(np.float32);n=fbm(X_/170,Y_/170,5,3).astype(np.float32);lad=n>-.10
    im[:]=kit.H('#b9cbb8');im[lad]=kit.H('#eadcae');las=(fbm(X_/70,Y_/70,4,21)>.12)&lad;im[las]=kit.H('#a9b878');im*=(1+.05*fbm(X_/20,Y_/20,3,5).astype(np.float32))[...,None];br=cv2.morphologyEx(lad.astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))>0;im[br]=kit.H('#6a7a6a')
    P=[(70,600),(220,520),(330,430),(470,410),(600,300),(730,290),(860,170),(960,110)];S_=np.array(spl([(p[0],p[1],0) for p in P],12))[:,:2];R_=tuple(float(v) for v in kit.H('#a81c1c'))
    for i in range(0,len(S_)-1):cv2.line(im,tuple(int(v) for v in S_[i]),tuple(int(v) for v in S_[i+1]),R_,5 if i%4<3 else 2,cv2.LINE_AA)
    for p in P:cv2.circle(im,p,11,R_,-1,cv2.LINE_AA);cv2.circle(im,p,5,(1,.95,.85),-1,cv2.LINE_AA)
    for k in range(1,4):cv2.line(im,(w*k//4,0),(w*k//4,h),tuple(float(v) for v in kit.H('#c4b284')),2)
    cv2.rectangle(im,(14,14),(w-15,h-15),tuple(float(v) for v in kit.H('#7a5a34')),4);I=bpy.data.images.new('mapa',w,h,float_buffer=True);I.colorspace_settings.name='Linear Rec.709';I.pixels.foreach_set(np.concatenate([im[::-1],np.ones((h,w,1),np.float32)],-1).ravel().astype(np.float32));I.pack()
    m=bpy.data.materials.new('mapa');m.use_nodes=True;t=m.node_tree;b=kit._bsdf(m);ti=t.nodes.new('ShaderNodeTexImage');ti.image=I;tc=t.nodes.new('ShaderNodeTexCoord');t.links.new(tc.outputs['UV'],ti.inputs[0]);t.links.new(ti.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85
    nx,ny=48,30;V=[];UV=[]
    for j in range(ny+1):
        for i in range(nx+1):u,v=i/nx,j/ny;fz=abs((u*4)%2-1);V.append(((u-.5)*3.2,(v-.5)*2.25,.045+.09*(1-fz)*(.6+.4*math.sin(v*3))+.02*math.sin(u*7+v*5)));UV.append((u,v))
    o=one((np.array(V),[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]),m,(x,y,0),(0,0,rz),s);uv=o.data.uv_layers.new()
    for l in o.data.loops:uv.data[l.index].uv=UV[l.vertex_index]
mapa(120,838,.74,-.14)
one(sph(.0001,4,3),MOS)
# ---- światło: ciepłe z sufitu (poza kadrem), chłodny księżyc przez szyby
sky([(0,'#0a1020'),(1,'#04060e')],.5,1);area((0,4.5,8.5),(0,10,.5),330,'#ffd2a0',7);area((-6,3,7),(-5,11,2),150,'#ffd8b0',4);area((7,3,7),(6,11,2),150,'#ffd8b0',4)
s_=sun(-24,30,.55,'#9db8f0',3)
# tylna ściana (widać ją tylko w odbiciu szyb)
tyl=MB();tyl.add(box(44,.3,14,-2),MAH,False,(0,-6,0));T_=tyl.obj();TL=[T_]
for x in(-9,-3,3,9):
    o=one(sph(.26,24,14,1.3),em('#ffc27a',9),(x,-5.6,4.4));TL.append(o);o.visible_glossy=True;TL.append(one(box(.9,.05,3.6,1.4),JAS,(x+3,-5.8,0),smooth=False))
for o in TL:o.visible_camera=False
if A.maska:
    for o in TL:o.hide_render=True
    kit.maska(A.out+'/maska');print('maska');sys.exit()
def rzut(p):return 800+F*p[0]/p[1],HO+F*(OKO-p[2])/p[1]
x,y,s,rz=ZG;zz=.121*s;C=rzut((x,y,zz));U_=rzut((x+math.cos(rz)*s*.39,y+math.sin(rz)*s*.39,zz));V_=rzut((x-math.sin(rz)*s*.39,y+math.cos(rz)*s*.39,zz));import json
json.dump([round(v,2) for v in(C[0],C[1],U_[0]-C[0],U_[1]-C[1],V_[0]-C[0],V_[1]-C[1])],open(A.out+'/zegarek.json','w'));print('zegarek',open(A.out+'/zegarek.json').read())
def renderuj(n):
    import OpenEXR;S=kit.S;kit.render(16,9,1,A.out+'/_p',dict(bloom=0));S.render.film_transparent=True;S.cycles.samples=A.s;S.cycles.max_bounces=7;S.cycles.transmission_bounces=8;S.render.resolution_x=A.w;S.render.resolution_y=A.w*9//16;p=A.out+f'/{n}.exr';S.render.filepath=p;fd=os.dup(1);dn=os.open('/dev/null',os.O_WRONLY);os.dup2(dn,1)
    try:bpy.ops.render.render(write_still=True)
    finally:os.dup2(fd,1)
    with OpenEXR.File(p,separate_channels=True) as f:ch={k:np.array(c.pixels) for k,c in f.channels().items()}
    g=lambda s:next(v for k,v in ch.items() if k.endswith(s));np.savez_compressed(A.out+f'/{n}.npz',a=np.stack([g('Combined.R'),g('Combined.G'),g('Combined.B'),g('Combined.A')],-1).astype(np.float16));os.remove(p)
CO=(A.tylko or 'wagon,odbicie').split(',')
if 'wagon' in CO:t=time.time();renderuj('wagon');print('wagon',round(time.time()-t),'s',flush=True)
if 'odbicie' in CO:
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.data.type=='AREA':o.visible_glossy=False   # lampy studyjne nie mogą odbijać się w szybie
    # szyba = lustro; widać w niej lampy, zasłony i tylną ścianę
    g=bpy.data.materials.new('lustro');g.use_nodes=True;t=g.node_tree;t.nodes.clear();gl=t.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.01;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(gl.outputs[0],o.inputs[0]);one(box(60,.01,12,0),g,(0,SC+.20,0),smooth=False);t=time.time();renderuj('odbicie');print('odbicie',round(time.time()-t),'s',flush=True)
