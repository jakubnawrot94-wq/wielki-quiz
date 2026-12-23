"""Plansza 3D: podkład, rama i ozdoby narożników dla każdego motywu (bez pól – te są we wspólnej warstwie z plansza_pola.py).
Użycie: python plansza_motywy.py -o <katalog> [-w px] [-s próbek] [motywy…]   (3.28.0)"""
from plansza_kit import *
from sc_b import branch
BOK=59.0;W_=26.95     # W_ = wewnętrzna krawędź ramy
# ---------------------------------------------------------------- podkład
def grunt(rodz,c1,c2,c3,moc=1.0,wzor=None):
    """faktura + łagodne przejście barw od środka (c1) do brzegu (c3)"""
    m=bpy.data.materials.new('g');m.use_nodes=True;t=m.node_tree;b=K._bsdf(m);N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');O=tc.outputs['Object']
    g=N('ShaderNodeVectorMath');g.operation='LENGTH';L(O,g.inputs[0]);q=N('ShaderNodeMapRange');q.inputs[1].default_value=2;q.inputs[2].default_value=36;L(g.outputs['Value'],q.inputs[0])
    r=ramp(t,[(0,c1),(.55,c2),(1,c3)]);L(q.outputs[0],r.inputs[0]);kol=r.outputs[0]
    def szum(sc,det=6,dist=0,st=(1,1,1),rough=.55):
        mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;L(O,mp.inputs[0]);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;n.inputs['Distortion'].default_value=dist;n.inputs['Roughness'].default_value=rough;L(mp.outputs[0],n.inputs['Vector']);return n.outputs[0]
    def razy(f,a,b_):
        global_=N('ShaderNodeMapRange');global_.inputs[1].default_value=.3;global_.inputs[2].default_value=.7;global_.inputs[3].default_value=a;global_.inputs[4].default_value=b_;L(f,global_.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;mx.clamp_result=False;L(kol,mx.inputs[6]);L(global_.outputs[0],mx.inputs[7]);return mx.outputs[2]
    def wyp(h,s,d,nor=None,inv=False):
        bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=s;bp.inputs['Distance'].default_value=d;bp.invert=inv;L(h,bp.inputs['Height'])
        if nor:L(nor,bp.inputs['Normal'])
        return bp.outputs[0]
    ro=.6;no=None
    if rodz=='sukno':
        f=szum(9,8,0,(1,1,1),.8);kol=razy(f,1-.22*moc,1+.2*moc);no=wyp(f,.5,.12);f2=szum(.12,3);kol=razy(f2,.9,1.1);ro=.95;b.inputs['Sheen Weight'].default_value=.35;b.inputs['Sheen Roughness'].default_value=.4
    elif rodz=='skora':
        v=N('ShaderNodeTexVoronoi');v.feature='SMOOTH_F1';v.inputs['Scale'].default_value=3.0;L(O,v.inputs['Vector']);f=szum(.3,7);kol=razy(f,.84,1.12);no=wyp(v.outputs['Distance'],.2,.1,None,True);ro=.42;b.inputs['Coat Weight'].default_value=.18;b.inputs['Coat Roughness'].default_value=.35
    elif rodz=='drewno':
        f=szum(.28,10,1.1,(.32,3.2,3.2));kol=razy(f,.55,1.28);f2=szum(2.2,6,.4,(.12,5,5));kol=razy(f2,.86,1.1);no=wyp(f2,.22,.08);ro=.4;b.inputs['Coat Weight'].default_value=.3;b.inputs['Coat Roughness'].default_value=.18
    elif rodz=='marmur':
        f=szum(.085,12,2.4,(1,1,1),.6);z=ramp(t,[(.40,(1,1,1)),(.478,(.93,.93,.94)),(.5,(.60,.60,.64)),(.522,(.93,.93,.94)),(.62,(1.04,1.04,1.04))]);L(f,z.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=moc;L(kol,mx.inputs[6]);L(z.outputs[0],mx.inputs[7]);kol=mx.outputs[2];ro=.22;b.inputs['Coat Weight'].default_value=.5;b.inputs['Coat Roughness'].default_value=.08
    elif rodz=='lupek':
        f=szum(.22,13,.3,(1,1,1),.62);kol=razy(f,.62,1.35);no=wyp(f,.75,.9);v=N('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=.075;L(O,v.inputs['Vector']);no=wyp(v.outputs['Distance'],.0,.1,no);ro=.72
    elif rodz=='metal':
        f=szum(1.2,6,0,(.03,9,1));kol=razy(f,.84,1.16);no=wyp(f,.05,.05);jas=sum(H(c1))>2;ro=.6 if jas else .34;b.inputs['Metallic'].default_value=.2 if jas else .55
    elif rodz=='piasek':
        f=szum(4.5,10,0,(1,1,1),.85);kol=razy(f,.84,1.13);w=N('ShaderNodeTexWave');w.inputs['Scale'].default_value=.19;w.inputs['Distortion'].default_value=5.5;w.inputs['Detail'].default_value=2;w.inputs['Detail Scale'].default_value=.5;L(O,w.inputs['Vector']);no=wyp(w.outputs[0],.38,.55,wyp(f,.45,.1));ro=.9
    elif rodz=='len':
        a=[]
        for d in('X','Y'):w=N('ShaderNodeTexWave');w.bands_direction=d;w.inputs['Scale'].default_value=2.1;w.inputs['Distortion'].default_value=.9;w.inputs['Detail Scale'].default_value=2;L(O,w.inputs['Vector']);a.append(w.outputs[0])
        mu=N('ShaderNodeMath');mu.operation='MULTIPLY';L(a[0],mu.inputs[0]);L(a[1],mu.inputs[1]);f=szum(.25,8);kol=razy(f,.9,1.08);no=wyp(mu.outputs[0],.32,.1);ro=.88
    elif rodz=='snieg':
        f=szum(.35,10,0,(1,1,1),.6);kol=razy(f,.95,1.05);no=wyp(f,.5,.9,wyp(szum(6,4),.3,.05));ro=.55;b.inputs['Subsurface Weight'].default_value=.15
    elif rodz=='lod':
        f=szum(.07,13,1.8,(1,1,1),.6);z=ramp(t,[(.42,(.92,.95,1)),(.492,(.95,.98,1)),(.5,(1.25,1.25,1.25)),(.508,(.95,.98,1)),(.6,(.82,.9,.97))]);L(f,z.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;mx.clamp_result=False;L(kol,mx.inputs[6]);L(z.outputs[0],mx.inputs[7]);kol=mx.outputs[2];no=wyp(szum(.4,8),.12,.4);ro=.12;b.inputs['Coat Weight'].default_value=.6
    if wzor:kol=wzor(t,N,L,O,kol,b) or kol
    L(kol,b.inputs['Base Color']);b.inputs['Roughness'].default_value=ro
    if no:L(no,b.inputs['Normal'])
    return m
def gwiazdki(kol='#ffffff',gest=.5,moc=1.2):
    def f(t,N,L,O,k,b):
        v=N('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=gest;L(O,v.inputs['Vector']);sp=N('ShaderNodeSeparateColor');L(v.outputs['Color'],sp.inputs[0]);a=N('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=.09;L(sp.outputs[0],a.inputs[0]);l=N('ShaderNodeMath');l.operation='LESS_THAN';L(v.outputs['Distance'],l.inputs[0]);L(a.outputs[0],l.inputs[1]);mu=N('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=moc;L(l.outputs[0],mu.inputs[0]);b.inputs['Emission Color'].default_value=(*col(kol),1);L(mu.outputs[0],b.inputs['Emission Strength'])
    return f
def zyly(kol='#ff5a14',moc=3.0,sc=.11,gr=.03):
    """świecące pęknięcia (lawa, lód, neon)"""
    def f(t,N,L,O,k,b):
        n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.28;n.inputs['Detail'].default_value=5;L(O,n.inputs['Vector']);mx=N('ShaderNodeMix');mx.data_type='VECTOR';mx.inputs[0].default_value=.045;L(O,mx.inputs[4]);sc_=N('ShaderNodeVectorMath');sc_.operation='SCALE';sc_.inputs['Scale'].default_value=26;L(n.outputs['Color'],sc_.inputs[0]);L(sc_.outputs[0],mx.inputs[5])
        v=N('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=sc;L(mx.outputs[1],v.inputs['Vector']);q=N('ShaderNodeMapRange');q.inputs[1].default_value=gr;q.inputs[2].default_value=0;L(v.outputs[0],q.inputs[0]);p=N('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=1.8;L(q.outputs[0],p.inputs[0]);mu=N('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=moc;L(p.outputs[0],mu.inputs[0]);le=N('ShaderNodeVectorMath');le.operation='LENGTH';L(O,le.inputs[0]);mr=N('ShaderNodeMapRange');mr.inputs[1].default_value=5;mr.inputs[2].default_value=25;mr.inputs[3].default_value=.22;L(le.outputs['Value'],mr.inputs[0]);m2=N('ShaderNodeMath');m2.operation='MULTIPLY';L(mu.outputs[0],m2.inputs[0]);L(mr.outputs[0],m2.inputs[1]);mu=m2;b.inputs['Emission Color'].default_value=(*col(kol),1);L(mu.outputs[0],b.inputs['Emission Strength'])
    return f
def szachownica(c,bok=6.4):
    def f(t,N,L,O,k,b):
        ch=N('ShaderNodeTexChecker');ch.inputs['Scale'].default_value=1/bok;L(O,ch.inputs['Vector']);mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';L(ch.outputs[1],mx.inputs[0]);L(k,mx.inputs[6]);mx.inputs[7].default_value=(*col(c),1);return mx.outputs[2]
    return f
def siatka(c,bok=3.0,gr=.02,moc=.8):
    def f(t,N,L,O,k,b):
        s=N('ShaderNodeSeparateXYZ');L(O,s.inputs[0]);o=[]
        for i in(0,1):
            a=N('ShaderNodeMath');a.operation='PINGPONG';a.inputs[1].default_value=bok/2;L(s.outputs[i],a.inputs[0]);l=N('ShaderNodeMath');l.operation='LESS_THAN';l.inputs[1].default_value=gr;L(a.outputs[0],l.inputs[0]);o.append(l.outputs[0])
        m=N('ShaderNodeMath');m.operation='MAXIMUM';L(o[0],m.inputs[0]);L(o[1],m.inputs[1]);mu=N('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=moc;L(m.outputs[0],mu.inputs[0]);b.inputs['Emission Color'].default_value=(*col(c),1);L(mu.outputs[0],b.inputs['Emission Strength'])
    return f
# ---------------------------------------------------------------- rama
def bok_ramy(prof,mt,R0=1.6,seg=60,fal=None):
    """jeden bok ramy (z połówkami narożników); profil [(na zewnątrz, wysokość)]"""
    pts=[];h=W_-R0
    for i in range(9):a=math.radians(135-45*i/8);pts.append((-h+R0*math.cos(a),h+R0*math.sin(a),math.cos(a),math.sin(a)))
    for i in range(1,seg):pts.append((-h+2*h*i/seg,W_,0,1))
    for i in range(9):a=math.radians(90-45*i/8);pts.append((h+R0*math.cos(a),h+R0*math.sin(a),math.cos(a),math.sin(a)))
    k=len(prof);V=[]
    for i,(x,y,nx,ny) in enumerate(pts):
        for j,(u,z) in enumerate(prof):
            du,dz=fal(x,j) if fal else (0,0);V.append((x+nx*(u+du),y+ny*(u+du),z+dz))
    F=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(len(pts)-1) for j in range(k-1)];return np.array(V,float),F
def rama(prof,mt,R0=1.6,fal=None,gladko=True):
    for q in range(4):o=one(bok_ramy(prof,mt,R0,fal=fal),mt,(0,0,0),(0,0,q*pi/2),1,gladko)
def lista(p,s=6): return [(u,z) for u,z in spl(p,s)]
PROF=lista([(0,0),(0,.45),(.14,.62),(.34,.62),(.5,.85),(.85,1.25),(1.3,1.42),(1.75,1.25),(2.0,.8),(2.12,.3),(2.12,0)],5)
def listwa(m,u0=.02,w=.26,z=.62,h=.2): rama([(u0,z-.3),(u0,z+h*.6),(u0+w*.25,z+h),(u0+w*.75,z+h),(u0+w,z+h*.6),(u0+w,z-.3)],m)
def r_drewno(c1,c2,m2=None,coat=.3):
    rama(PROF,nm([(.3,c2),(.7,c1)],.42,10,.38,.12,.08,0,(.22,3.0,3.0),1.0,3.0,Coat_Weight=coat,Coat_Roughness=.15));listwa(m2 or zloto('#ffd27a',.24))
def r_metal(m,m2=None): rama(PROF,m);listwa(m2 or m,.02,.24,.62,.16)
def r_kamien(stops,rough=.8,bloki=9):
    ms=[nm([(p_,tuple(v*k_ for v in H(c_))) for p_,c_ in stops],.5,10,rough,.9,.35) for k_ in(.8,1.0,1.22)];n=bloki;m=mat('#0a0a0c',1);rama([(0,0),(0,.35),(2.0,.35),(2.0,0)],m)
    L_=2*W_;d=L_/n;y=W_+1.03
    for q in range(4):
        c,s_=math.cos(q*pi/2),math.sin(q*pi/2)
        for i in range(n):x=-W_+d*(i+.5);b=MB();b.add(rbox(d-.16,2.05,1.15+U(-.12,.15),.2),RC(ms),False);b.obj((x*c-y*s_,x*s_+y*c,0),(0,0,q*pi/2+U(-.004,.004)),bevel=.16,seg=3)
        b=MB();b.add(rbox(2.3,2.3,1.5,.3),ms[1],False);b.obj((y*c-y*s_,y*s_+y*c,0),(0,0,0),bevel=.22,seg=4);b=MB();b.add(rbox(1.2,1.2,.3,.2,z=1.35),ms[2],False);b.obj((y*c-y*s_,y*s_+y*c,0),(0,0,pi/4),bevel=.12,seg=3)
def r_lod():
    r_drewno('#8a6a4a','#4a3220',zloto('#dfe8f2',.25));m=nm([(.3,'#eef4fb'),(.7,'#ffffff')],1.5,6,.55,.4,.12,Subsurface_Weight=.2)
    f=lambda x,j:(.22*float(fbm(np.array([x*.35+7]),np.array([j*.13]),4)[0]),.18*float(fbm(np.array([x*.6]),np.array([j*.2+3]),3)[0]))
    rama(lista([(.62,1.0),(.6,1.5),(.95,1.85),(1.4,1.95),(1.9,1.75),(2.2,1.2),(2.25,.6)],5),m,fal=f)
def r_neon(c1,c2,baza='#0a0a14'):
    rama(PROF,mat(baza,.18,.2,Coat_Weight=1,Coat_Roughness=.03))
    for u,z,c in((.24,.86,c1),(1.3,1.62,c2)):rama([(u+.11*math.cos(a),z+.11*math.sin(a)) for a in np.linspace(0,2*pi,11)],em(c,2.6))
def r_tech(c='#5a6478',led='#6fc0ff',akc=None):
    m=nm([(.3,c),(.7,tuple(v*1.35 for v in H(c)))],.6,6,.3,.05,.03,.85,(.08,4,4));rama([(0,0),(0,.7),(.12,.82),(.62,.82),(.74,1.15),(1.75,1.15),(2.12,.7),(2.12,0)],m,R0=1.0,gladko=False);rama([(.22,.84),(.22,.93),(.5,.93),(.5,.84)],em(led,2.2),R0=1.0)
    q=mat('#1c222c',.35,.8);a=mat(akc or '#d8a03a',.35,.4)
    for k in range(4):
        for i in range(-4,5):
            x=i*6.0;z=1.15;B=MB();B.add(rbox(1.5 if i%2 else 2.6,.44,.12,.08,3),q if i%2 else a,False);B.obj((x*math.cos(k*pi/2)-(W_+1.25)*math.sin(k*pi/2),x*math.sin(k*pi/2)+(W_+1.25)*math.cos(k*pi/2),z),(0,0,k*pi/2),bevel=.03)
def r_pnacze(c1='#6a4a2c',c2='#3a2616',lisc=('#2c5a24','#6a9a3a'),n=420,kw=None,ls=.55):
    m=nm([(.3,c2),(.7,c1)],1.4,8,.8,.7,.12,0,(.3,2,2));rama([(0,0),(0,.4),(2.1,.4),(2.1,0)],m)
    for q in range(4):
        for k in range(3):
            ph=k*2.1;P=[(x,W_+1.05+.62*math.sin(x*.42+ph)+.12*math.sin(x*1.3+k),.75+.42*math.cos(x*.42+ph)) for x in np.linspace(-W_-1.0,W_+1.0,90)];one(tube(P,[.42-.06*k+.05*math.sin(i*.9+k) for i in range(90)],9),m,(0,0,0),(0,0,q*pi/2))
    rs=np.random.RandomState(5);C_=[]
    for i in range(n):
        q=i%4;x=rs.uniform(-W_-1.2,W_+1.2);y=W_+1.0+rs.normal(0,.62);a=q*pi/2;C_.append((x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),1.35+rs.uniform(0,.5)))
    liscie(C_,ls,lisc)
def liscie(C_,s,kol,seed=3,plask=.35):
    rs=np.random.RandomState(seed);c0=np.array(C_,float);N=len(c0);d=np.stack([rs.normal(0,plask,N),rs.normal(0,plask,N),np.ones(N)],-1);d,u,v=basis(d);a=rs.uniform(0,2*pi,(N,1));p=u*np.cos(a)+v*np.sin(a);r=np.cross(d,p);S_=s*rs.uniform(.65,1.3,(N,1));B=MB();up=d*S_*.14
    for sg in(-1,1):
        B.quads(np.stack([c0-p*S_,c0-p*S_*.25+r*S_*.46*sg+up,c0+p*S_*.45+r*S_*.36*sg+up,c0+p*S_*1.05],1)[:, ::sg],leaf(*kol,tr=.2),True)
    return B.obj()
def galaz(x,y,rz,s=5.0,jag=True):
    o=branch(x,y,rz,s,jag);return o
def r_girlanda(c1='#7a4a2a',c2='#3a2010',sw='#ffc860',bom=('#c01826','#e8b040','#c01826','#f4f0e6')):
    r_drewno(c1,c2);rs=np.random.RandomState(4);Q=[];m=leaf('#0f3a1a','#2f6e34',.1)
    for q in range(4):
        for i in range(5200):
            x=rs.uniform(-W_-1.4,W_+1.4);a=rs.uniform(0,2*pi);y=W_+1.0+.22*math.sin(x*.9);d=np.array([.75*rs.choice([-1,1])*rs.uniform(.2,1),math.cos(a),abs(math.sin(a))*.75+.05]);d=d/np.linalg.norm(d)*rs.uniform(.55,1.05);c=np.array([x,y,1.15+.25*rs.rand()]);w=np.cross(d,[0,0,1.]);w=w/(np.linalg.norm(w)+1e-6)*.045;g=np.array([c-w,c+w,c+d+w*.3,c+d-w*.3]);t=q*pi/2;M=np.array([[math.cos(t),-math.sin(t),0],[math.sin(t),math.cos(t),0],[0,0,1]]);Q.append(g@M.T)
    MB().quads(np.array(Q),m).obj();L_=MB();B={}
    for q in range(4):
        t=q*pi/2
        for i in range(17):
            x=-W_-.6+(2*W_+1.2)*(i+.5)/17;y=W_+1.05+.4*math.sin(i*2.4);z=1.75;X,Y=x*math.cos(t)-y*math.sin(t),x*math.sin(t)+y*math.cos(t);L_.add(sph(.2,14,10),em(sw,4.2),True,(X,Y,z+.15))
            if i%3==1:c=bom[(i//3+q)%len(bom)];B.setdefault(c,MB()).add(sph(.62,32,20),mat(c,.12,.55 if c!='#f4f0e6' else .1,Coat_Weight=1),True,(X+.9*math.cos(t),Y+.9*math.sin(t),z))
    L_.obj();[b.obj() for b in B.values()]
def r_zarowki(c1,c2,sw='#ffd880'):
    r_metal(zloto(c1,.2),zloto(c2,.24));L_=MB();G=MB();n=22
    for q in range(4):
        for i in range(n):
            x=-W_-.7+(2*W_+1.4)*(i+.5)/n;t=q*pi/2;y=W_+1.28;p=(x*math.cos(t)-y*math.sin(t),x*math.sin(t)+y*math.cos(t),1.45);L_.add(sph(.36,18,12),em(sw,3.4),True,(p[0],p[1],p[2]+.2));G.add(torus(.44,.1,22,8),zloto('#ffd070',.2),True,p)
    L_.obj();G.obj()
def r_bambus():
    m=nm([(.3,'#8e6a26'),(.7,'#c89a48')],.5,6,.35,.1,.05,0,(.1,3,3),Coat_Weight=.4);w=mat('#fbf6e8',.8);d=mat('#8a5a24',.7)
    for q in range(4):
        for y,z,r in((W_+.52,.55,.52),(W_+1.55,.62,.6)):
            P=np.linspace(-W_-2.1,W_+2.1,120);one(tube([(x,y,z) for x in P],[r*(1.0+.12*max(0,1-abs(((x+30+y)%7.3)-3.6)*3)) for x in P],16),m,(0,0,0),(0,0,q*pi/2))
        for x in(-18,-6,6,18):
            for k in range(5):one(tube([(x-.5+k*.25,W_-.1,.2),(x-.5+k*.25,W_+.1,1.1),(x-.5+k*.25,W_+1.05,1.36),(x-.5+k*.25,W_+2.1,1.2),(x-.5+k*.25,W_+2.25,.2)],.12,8),w,(0,0,0),(0,0,q*pi/2))
def r_lina(): pass
# ---------------------------------------------------------------- ozdoby narożników: f(x,y,kąt do rogu,nr)
def naroza(f,r=22.6):
    for i,(a,b) in enumerate(((-1,1),(1,1),(1,-1),(-1,-1))):f(a*r,b*r,math.atan2(b,a),i)
def filigran(m=None,k='#c01826',s=1.0,m2=None):
    m=m or zloto('#ffd27a',.22)
    def f(x,y,a,i):
        # układ lokalny: róg planszy w (0,0), ramiona wzdłuż +x i +y
        q={0:-pi/2,1:pi,2:pi/2,3:0}[i];X=26.6*(-1 if i in(0,3) else 1);Y=26.6*(1 if i<2 else -1);b=MB()
        for od in(0,1):
            Z=lambda P:[((u,v,z) if not od else (v,u,z)) for u,v,z in P]
            def spir(cx,cy,r0,obr,start,kier,rt):
                return [(cx+r0*(1-t)**.8*math.cos(start+kier*obr*2*pi*t),cy+r0*(1-t)**.8*math.sin(start+kier*obr*2*pi*t),.12) for t in np.linspace(0,.93,46)]
            A=spl([(1.2,1.2,.12),(3.2,1.0,.12),(5.6,1.9,.12),(7.4,1.6,.12)],10);S1=spir(7.4,2.9*s,1.3,1.35,-pi/2,1,0);b.add(tube(Z(A[:-1]+S1),[.12+.13*math.sin(pi*min(1,j/(len(A)+len(S1)-2)))**.7 for j in range(len(A)-1+len(S1))],10),m)
            A=spl([(2.2,1.3,.12),(3.6,2.3,.12),(4.6,3.9,.12)],8);S1=spir(3.75,3.95,.85,1.1,0,1,0);b.add(tube(Z(A[:-1]+S1),[.1+.1*math.sin(pi*min(1,j/(len(A)+len(S1)-2)))**.7 for j in range(len(A)-1+len(S1))],10),m)
            for u,v,r in((8.95,1.1,.26),(9.7,.95,.19),(10.3,.85,.13),(5.35,3.1,.2)):b.add(sph(r,14,10,.7),m,True,tuple(Z([(u,v,.1)])[0]))
        b.add(sph(.98,36,20,.5),m,True,(1.55,1.55,.05));b.obj((X,Y,0),(0,0,q));c=MB();c.add(sph(.72,36,20,.62),mat(k,.08,Coat_Weight=1,Coat_Roughness=.02),True,(1.55,1.55,.28));c.obj((X,Y,0),(0,0,q))
    return lambda:naroza(f)
def bombki(k=('#c01826','#e8b040','#f4f0e6','#1f6a3a')):
    def f(x,y,a,i):
        for d,s in((-1.15,4.6),(-.5,5.4),(.1,5.6),(.75,4.8)):galaz(x+1.6*math.cos(a),y+1.6*math.sin(a),a+pi+d+.05*i,s,d==.1)
        for j,(r,t,R_) in enumerate(((.6,.5,1.25),(1.5,2.3,.95),(1.75,-1.5,.8))):
            c=k[(i+j)%len(k)];X,Y=x+1.3*math.cos(a)+r*math.cos(a+t),y+1.3*math.sin(a)+r*math.sin(a+t);one(sph(R_,48,28),mat(c,.1,.45 if c!='#f4f0e6' else .05,Coat_Weight=1),(X,Y,R_+.35));one(cyl(R_*.2,R_*.17,R_*.25,16),zloto('#ffe09a',.25),(X-.5*R_,Y+.55*R_,R_*1.75),(-.6,-.5,0))
        if i%2:
            st=star2d(1.1,.28,nm([(.35,'#8a4a20'),(.65,'#b46c32')],1.2,5,.75,.3,.05),5,.55);st.location=(x-2.6*math.cos(a-.75),y-2.6*math.sin(a-.75),.5);[one(sph(.09,8,6),mat('#fffaf0',.6),(x-2.6*math.cos(a-.75)+.72*math.cos(j*2*pi/5+pi/2),y-2.6*math.sin(a-.75)+.72*math.sin(j*2*pi/5+pi/2),.84)) for j in range(5)]
        else:
            for j in(0,1):one(tube([(-1.2,0,0),(1.2,0,0)],.2,12),nm([(.3,'#6a3418'),(.7,'#9a5a2c')],2,5,.8,.4),(x-2.7*math.cos(a+.7)+.25*j,y-2.7*math.sin(a+.7)+.35*j,.5+.1*j),(0,0,a+.9+.25*j))
    return lambda:naroza(f)
def prezenty(k=(('#c01826','#ffe0a0'),('#1f6a3a','#d8202c'),('#2a4a9a','#f0e0c0'),('#f0ece0','#c01826'))):
    g=bombki()
    def f(x,y,a,i):
        c,r=k[i];giftbox(x+.7*math.cos(a),y+.7*math.sin(a),2.9,1.6,c,r,a+.4,.1);c,r=k[(i+1)%4];giftbox(x-2.4*math.cos(a+.75),y-2.4*math.sin(a+.75),1.8,1.1,c,r,a+.9,.05)
        for d,s in((-1.3,3.6),(1.35,3.6),(0,3.8)):galaz(x+.6*math.cos(a),y+.6*math.sin(a),a+pi+d,s,True)
        X,Y=x-2.5*math.cos(a-.8),y-2.5*math.sin(a-.8);one(sph(.75,40,24),mat(['#e8b040','#c01826'][i%2],.1,.45,Coat_Weight=1),(X,Y,.8))
    return lambda:naroza(f)
def kwiat(x,y,z,r,rodz,c,c2='#f2b705',a0=0):
    """kwiat widziany z góry"""
    b=MB();m=mat(c,.5,Subsurface_Weight=.12,Sheen_Weight=.25) if isinstance(c,str) else c
    def platek(a,L,w,z0,z1,wk=.5,pod=0):
        n=7;V=[];
        for i in range(n+1):
            t=i/n;ww=w*math.sin(pi*(t*.82+.12))**.8;zz=z0+(z1-z0)*t+.18*L*math.sin(pi*t)*wk
            for u in(-1,-.5,0,.5,1):V.append((t*L*math.cos(a)-u*ww*math.sin(a),t*L*math.sin(a)+u*ww*math.cos(a),zz+pod*abs(u)**2*w*.6))
        F=[(i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1) for i in range(n) for j in range(4)];b.add((np.array(V),F),m,True)
    if rodz=='stokrotka':
        for i in range(15):platek(a0+i*2*pi/15,r,r*.15,.05,.12 if i%2 else .2,.4)
        b.add(sph(r*.3,20,12,.6),mat(c2,.8),True,(0,0,.18))
    elif rodz=='roza':
        for k in range(6):
            n=[7,6,5,4,3,3][k];q=1-k*.16
            for i in range(n):platek(a0+k*.55+i*2*pi/n,r*q,r*.42*q,.05+k*.12*r,.12*r+k*.24*r,.9,.6)
        b.add(sph(r*.16,14,10),m,True,(0,0,r*.9))
    elif rodz=='tulipan':
        for i in range(6):platek(a0+i*pi/3,r*(.95 if i%2 else .8),r*.42,.05,r*(.5 if i%2 else .9),1.1,.5)
        b.add(sph(r*.14,12,8),mat(c2,.7),True,(0,0,.3*r))
    elif rodz=='krokus':
        for i in range(6):platek(a0+i*pi/3,r*(1 if i%2 else .85),r*.3,.05,r*(.35 if i%2 else .6),.8,.4)
        for i in range(3):b.add(tube([(0,0,.1),(.12*r*math.cos(i*2.1),.12*r*math.sin(i*2.1),r*.7)],r*.05,6),mat('#ff9a1e',.6))
    elif rodz=='chryzantema':
        for k in range(5):
            n=20-3*k
            for i in range(n):platek(a0+k*.2+i*2*pi/n,r*(1-k*.17),r*.1,.05+k*.13*r,.1*r+k*.17*r,.9,.3)
    elif rodz=='mak':
        for i in range(4):platek(a0+i*pi/2,r,r*.72,.05+.05*(i%2),.35*r,.8,.5)
        b.add(sph(r*.2,16,10,.8),mat('#1a1a12',.7),True,(0,0,.28*r));
        for i in range(16):b.add(sph(r*.045,6,5),mat('#14140c',.8),True,(r*.34*math.cos(i*.39),r*.34*math.sin(i*.39),.34*r))
    elif rodz=='niezapominajka':
        for i in range(5):platek(a0+i*2*pi/5,r,r*.42,.05,.12,.3)
        b.add(sph(r*.2,12,8,.6),mat(c2,.6),True,(0,0,.12))
    return b.obj((x,y,z))
def bukiet(kw,lisc=('#2c6a2a','#6aa83c'),n=11,rozrz=3.0,r0=1.2,ls=1.0):
    """kw: lista (rodzaj,kolor[,środek])"""
    def f(x,y,a,i):
        rs=random.Random(i*7+3);C_=[]
        for j in range(70):t=rs.uniform(0,6.28);d=rs.random()**.6*4.0;C_.append((x+.9*math.cos(a)+d*math.cos(t),y+.9*math.sin(a)+d*math.sin(t),.15+rs.random()*.35))
        C_=[c for c in C_ if abs(c[0])<26.6 and abs(c[1])<26.6];liscie(C_,ls,lisc,i)
        for j in range(n):
            t=j*2.399+i;d=rozrz*((j+.3)/n)**.62;q=kw[(j+i)%len(kw)];r=r0*(1.12-.35*j/n);X,Y=x+.9*math.cos(a)+d*math.cos(t),y+.9*math.sin(a)+d*math.sin(t)
            if abs(X)<26.9-r*.7 and abs(Y)<26.9-r*.7:kwiat(X,Y,.55+.35*(1-j/n),r,q[0],q[1],q[2] if len(q)>2 else '#f2b705',t)
    return lambda:naroza(f)
def muszle():
    def f(x,y,a,i):
        rs=random.Random(i);starfish(x+.6*math.cos(a),y+.6*math.sin(a),2.5,['#e0662c','#d8483a'][i%2],a+.3)
        for j,(d,t,s,c) in enumerate(((2.9,2.3,1.5,'#f0b8a0'),(3.0,-2.2,1.35,'#e8c9a6'),(3.6,pi,1.05,'#f6d8c8'))):shell(x+d*math.cos(a+t),y+d*math.sin(a+t),s,c,rs.uniform(0,6))
        for j in range(12):t=rs.uniform(0,6.28);d=rs.uniform(2,4.4);X,Y=x+d*math.cos(t),y+d*math.sin(t);(abs(X)<26 and abs(Y)<26) and one(sph(rs.uniform(.14,.3),16,10,.8),mat(rs.choice(['#fffaf2','#f4e8e0','#cfe8ea']),.15,Coat_Weight=1),(X,Y,.15))
    return lambda:naroza(f)
def dynie():
    def f(x,y,a,i):
        C_=[]
        for j in range(26):t=U(0,6.28);d=U(1.5,4.4);C_.append((x+d*math.cos(t),y+d*math.sin(t),.2))
        liscie([c for c in C_ if abs(c[0])<26.4 and abs(c[1])<26.4],1.0,('#a8401a','#e08a24'),i);pumpkin(x+.7*math.cos(a),y+.7*math.sin(a),2.15,'#d2601a',a);pumpkin(x-2.6*math.cos(a+.7),y-2.6*math.sin(a+.7),1.2,'#e08a2a',a+1);pumpkin(x-2.5*math.cos(a-.75),y-2.5*math.sin(a-.75),.95,'#f0e4c8' if i%2 else '#c8501a',a+2)
    return lambda:naroza(f)
def lisc_klonu(x,y,z,s,a,c):
    P=[];n=5
    for k,(t,r) in enumerate(((-90,.18),(-62,.62),(-40,.36),(-12,1.0),(8,.5),(38,.98),(58,.52),(90,1.15),(122,.52),(142,.98),(172,.5),(192,1.0),(220,.36),(242,.62))):q=math.radians(t);P.append((r*math.cos(q),r*math.sin(q)))
    V=[(0,0,.12)]+[(u,v,.0 if math.hypot(u,v)>.7 else .1) for u,v in P];F=[(0,i+1,(i+1)%len(P)+1) for i in range(len(P))];b=MB();b.add((np.array(V),F),c,False);b.add(tube([(0,-.1,.05),(.03,-.75,.02)],.035,5),c);return b.obj((x,y,z),(U(-.2,.2),U(-.2,.2),a),s)
def klony(k=('#c8381a','#e07a1e','#e8b02a','#a82a14','#8a4a1e'),n=13,zol=True):
    def f(x,y,a,i):
        for j in range(n):t=j*2.4+i;d=3.6*((j+.2)/n)**.6;X,Y=x+.6*math.cos(a)+d*math.cos(t),y+.6*math.sin(a)+d*math.sin(t);(abs(X)<25.8 and abs(Y)<25.8) and lisc_klonu(X,Y,.12+.09*(n-j)*.6,U(1.25,1.75),U(0,6.28),mat(k[(j+i)%len(k)],.55,Subsurface_Weight=.1))
        if zol:
            for j in range(3):
                t=a+pi+(j-1)*.55;X,Y=x+2.6*math.cos(t),y+2.6*math.sin(t);one(sph(.62,28,18,1.25),mat('#a8682c',.3,Coat_Weight=.4),(X,Y,.9),(pi/2,0,t));one(sph(.66,28,18,.62),nm([(.3,'#5a3a1c'),(.7,'#8a6030')],3,4,.9,.6,.08),(X+.5*math.cos(t+pi/2),Y+.5*math.sin(t+pi/2),.95),(pi/2,0,t))
    return lambda:naroza(f)
def zebatki():
    def f(x,y,a,i):
        M=[zloto('#e8a850',.25),zloto('#c8703a',.28),zloto('#d8c090',.3)]
        for (d,t,r,n,z,k) in((.3,0,2.5,18,.15,0),(3.3,2.4,1.45,12,.4,1),(3.2,-2.35,1.55,13,.3,2)):
            o=gear(r,.42,n,M[(k+i)%3]);o.location=(x+d*math.cos(a+t),y+d*math.sin(a+t),z);o.rotation_euler=(0,0,U(0,1))
        one(sph(.55,24,14,.6),mat('#3ad0b0',.06,Coat_Weight=1),(x+.3*math.cos(a),y+.3*math.sin(a),.7))
    return lambda:naroza(f)
def krysztaly(k=('#7fd8ff','#c8f0ff'),sw=.35,s=1.0):
    def f(x,y,a,i):
        for j in range(9):
            t=a+pi+(j-4)*.62;d=[.2,1.6,1.7,1.4,2.7,1.5,1.8,1.6,2.6][j];h=[3.0,2.1,1.7,1.4,1.3,1.5,1.9,2.2,1.2][j]*s;r=.34*h**.6*s;V=[(r*math.cos(q*pi/3),r*math.sin(q*pi/3),0) for q in range(6)]+[(r*.86*math.cos(q*pi/3),r*.86*math.sin(q*pi/3),h*.72) for q in range(6)]+[(0,0,h)];F=[(q,(q+1)%6,6+(q+1)%6,6+q) for q in range(6)]+[(6+q,6+(q+1)%6,12) for q in range(6)];c=k[j%2]
            one((np.array(V),F),mat(c,.08,0,Transmission_Weight=.45,Emission_Color=c,Emission_Strength=sw,Coat_Weight=1),(x+.8*math.cos(a)+d*math.cos(t),y+.8*math.sin(a)+d*math.sin(t),0),(.55*math.sin(-t),.55*math.cos(t),0),1,False)
    return lambda:naroza(f)
def grzyb(x,y,s,ob,tr,kr,blaszki,lean=0,z=.0,wys=1.0,ks=0):
    """jeden grzyb położony na planszy tak, że patrzący od góry widzi go z boku: trzon na dole, kapelusz u góry"""
    b=MB();h=1.9*wys
    b.add(lathe(pro([(0,-.12),(.42,-.08),(.46,.12),(.34,.5*wys),(.27,1.1*wys),(.25,h)],6),26),tr,True)
    b.add(lathe(pro([(.24,h-.62),(.52,h-.56),(.50,h-.50),(.25,h-.40)],5),30),tr,True)                       # pierścień
    b.add(lathe(pro([(.22,h+.06),(.8,h-.02),(1.18,h-.10)],6),44),blaszki,True)                                # spód kapelusza
    b.add(lathe(pro([(1.18,h-.10),(1.30,h-.02),(1.27,h+.22),(1.02,h+.66),(.58,h+.98),(0,h+1.10)],8),52),ob,True)
    # kropki na widocznej stronie kapelusza (kąt liczony od patrzącego)
    for q,(th,u,r) in enumerate(((.05,.50,.21),(-.75,.62,.16),(.82,.66,.17),(-.38,.22,.15),(.48,.24,.16),(-1.15,.30,.11),(1.18,.32,.12),(-.12,.86,.13),(2.2,.6,.15),(-2.3,.6,.15))):
        th+=ks;f=u*pi/2;R=1.22*math.cos(f)**.9;Z_=h+.10+.98*math.sin(f);b.add(sph(r*.92,14,10,.9),kr,True,(R*math.sin(th),-R*math.cos(th),Z_))
    o=b.obj((x,y,z+.42*s),(0,0,0),s);o.rotation_euler=Euler((-1.27,0,lean));return o
def grzyby(k=('#58ff9a','#58ffd8'),sw=1.6,rogi=(0,1,2,3)):
    """świecące grzyby: kępka trzech, stoją „pionowo” dla patrzącego (kapeluszem do góry planszy), u podstawy mech i liście"""
    def f(x,y,a,i):
        if i not in rogi:return
        C_=[];y0=y-2.3
        for j in range(54):t=U(0,6.28);d=U(.2,1)**.6;C_.append((x+4.1*d*math.cos(t),y0+1.3*d*math.sin(t)-.15,.12+U(0,.35)))
        liscie([c for c in C_ if abs(c[0])<26.3 and abs(c[1])<26.3],.85,('#17431f','#3f7a3a'),i)
        g=1 if i in(1,2) else -1
        for j,(dx,dy,s,le,w) in enumerate(((0,0,1.75,.04,1.0),(-2.15*g,-.25,1.15,.34*g,.86),(2.0*g,-.1,1.3,-.30*g,.72))):
            c=k[(i+j)%2];h=H(c);ob=mat(tuple(v*.55+.02 for v in h),.32,Emission_Color=c,Emission_Strength=.1*sw,Coat_Weight=.7);tr=mat('#eefbe8',.6,Emission_Color=c,Emission_Strength=.12*sw,Subsurface_Weight=.2);kr=mat('#f4fff4',.6,Emission_Color=c,Emission_Strength=.16*sw)
            grzyb(x+dx,y0+dy,s,ob,tr,kr,mat(tuple(v*.28+.02 for v in h),.7,Emission_Color=c,Emission_Strength=.12*sw),le,.1+.25*(j==0),w,.2*j)
    return lambda:naroza(f)
def serca():
    def f(x,y,a,i):
        for j,(d,t,s,c) in enumerate(((.4,0,2.2,'#c8143c'),(2.9,2.3,1.3,'#f06a90'),(2.9,-2.3,1.2,'#e02a58'))):
            o=heart(s,.7*s**.6,c,.15);o.location=(x+d*math.cos(a+t),y+d*math.sin(a+t),.1+.1*j);o.rotation_euler=(0,0,a-pi/2+pi*(1 if i in(2,3) else 0)*0+(.25*(j-1)))
    g=bukiet([('roza','#c8143c'),('roza','#f07a98'),('roza','#fff0f2')],('#2a5a2c','#4a8a44'),9,3.1,1.45)
    return g
def pisanki():
    K_=[('#e87fa8','#fff0f6'),('#58b0e8','#f0faff'),('#f2c23a','#fffbe8'),('#7ac86a','#f4ffe8'),('#b07ae0','#f8f0ff'),('#f08a4a','#fff4e8')];b0=bukiet([('stokrotka','#ffffff'),('niezapominajka','#7ab0f0','#ffe060')],('#4a9a3a','#8ac850'),7,3.9,.8)
    def f(x,y,a,i):
        for j,(d,t,s) in enumerate(((.6,.2,2.0),(2.6,2.35,1.75),(2.5,-2.2,1.7))):c,c2=K_[(i*3+j)%6];egg(x+d*math.cos(a+t),y+d*math.sin(a+t),c,c2,s,j%3,a+t+.6,True,.35)
    def g():b0();naroza(f)
    return g
def pajeczyna(c='#d8e0e8'):
    def f(x,y,a,i):
        X,Y=26.7*(1 if i in(1,2) else -1),26.7*(1 if i<2 else -1);m=mat(c,.4,.2);n=6;b=MB();A0={0:-pi/2,1:pi,2:pi/2,3:0}[i];R_=[2.2,4,5.8,7.6,9.2]
        for j in range(n):t=A0+j*pi/2/(n-1);b.add(tube([(0,0,.3),(10*math.cos(t),10*math.sin(t),.12)],.055,6),m)
        for r in R_:
            for j in range(n-1):t0,t1=A0+j*pi/2/(n-1),A0+(j+1)*pi/2/(n-1);tm=(t0+t1)/2;b.add(tube(spl([(r*math.cos(t0),r*math.sin(t0),.2),(r*.86*math.cos(tm),r*.86*math.sin(tm),.15),(r*math.cos(t1),r*math.sin(t1),.2)],5),.045,5),m)
        b.obj((X,Y,0))
    return f
def halloween():
    p=pajeczyna()
    def f(x,y,a,i):
        if i in(0,1):p(x,y,a,i)
    d=dynie()
    def g():
        naroza(f)
        for i,(x,y) in enumerate(((22.7,-22.7),(-22.7,-22.7),(-23.6,23.6),(23.6,23.6))):
            a=math.atan2(y,x)
            if i<2:pumpkin(x+.4*math.cos(a),y+.4*math.sin(a),2.6,'#e0641a',a);pumpkin(x-3.0*math.cos(a+.7),y-3.0*math.sin(a+.7),1.3,'#c84a14',a+1);pumpkin(x-2.9*math.cos(a-.7),y-2.9*math.sin(a-.7),1.1,'#e8a040',a+2)
            else:
                s=MB();q=mat('#120c18',.3,Coat_Weight=.6);s.add(sph(.9,24,16,.8),q,True,(0,0,.8));s.add(sph(.5,20,12),q,True,(.95,0,.7));[s.add(tube(spl([(0,0,.8),(1.2*math.cos(t),1.2*math.sin(t),1.5),(2.3*math.cos(t),2.3*math.sin(t),.1)],6),.09,6),q) for t in(.5,1.1,1.8,2.5,-.5,-1.1,-1.8,-2.5)];s.obj((x-2.8*math.cos(a),y-2.8*math.sin(a),0),(0,0,a+pi))
    return g
def gwiazdy(m=None,ks=('#ffd27a',)):
    def f(x,y,a,i):
        o=star2d(2.6,.5,m or zloto('#ffd27a',.2),5,.42);o.location=(x+.4*math.cos(a),y+.4*math.sin(a),.05);o.rotation_euler=(0,0,a-pi/2)
        for j,(d,t,s) in enumerate(((3.4,2.4,.95),(3.4,-2.4,.95),(4.6,2.75,.55),(4.6,-2.75,.55),(3.3,pi,.6))):q=star2d(s,.3,m or zloto('#ffd27a',.2),5,.42);q.location=(x+d*math.cos(a+t),y+d*math.sin(a+t),.05);q.rotation_euler=(0,0,U(0,1))
    return lambda:naroza(f)
def planety(z=(('#d8a060','#f0d0a0',1),('#4a90d8','#a8e0ff',0),('#c8502c','#f0905a',0),('#7a58c8','#d0a8f8',1))):
    def f(x,y,a,i):
        c,c2,p=z[i];one(sph(2.3,64,36),nm([(.3,c),(.5,c2),(.7,c)],.35,8,.5,.15,.1,0,(.25,2.6,1),.5),(x+.5*math.cos(a),y+.5*math.sin(a),2.2),(.3,.2,.5))
        if p:
            for r,w in((3.1,.28),(3.7,.2)):V=[];n=96;[V.extend([((r-w)*math.cos(q*2*pi/n),(r-w)*math.sin(q*2*pi/n),0),((r+w)*math.cos(q*2*pi/n),(r+w)*math.sin(q*2*pi/n),0)]) for q in range(n)];F=[(2*q,2*q+1,2*((q+1)%n)+1,2*((q+1)%n)) for q in range(n)];one((np.array(V),F),mat('#e8d0a0',.5,.2),(x+.5*math.cos(a),y+.5*math.sin(a),2.3),(.95,.25,a+.8))
        one(sph(.62,32,20),nm([(.3,'#8a8a90'),(.7,'#c8c8cc')],1.2,6,.8,.8,.15),(x-3.1*math.cos(a+.75),y-3.1*math.sin(a+.75),.8))
        for j in range(9):t=U(0,6.28);d=U(3,4.6);X,Y=x+d*math.cos(t),y+d*math.sin(t);(abs(X)<26.2 and abs(Y)<26.2) and one(sph(U(.07,.15),8,6),em('#fff6e0',2.5),(X,Y,.2))
    return lambda:naroza(f)
def pady(kol=('#ff3f9a','#3fe0ff','#ffe04a','#5aff8a'),ks=None):
    """neonowe kształty z rurek"""
    ks=ks or ('kolo','trojkat','kwadrat','krzyz')
    def f(x,y,a,i):
        c=kol[i%len(kol)];k=ks[i%len(ks)];P={'kolo':[(2.3*math.cos(t),2.3*math.sin(t)) for t in np.linspace(0,2*pi,41)[:-1]],'trojkat':[(2.6*math.cos(t),2.6*math.sin(t)-.4) for t in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3)],'kwadrat':[(-1.9,-1.9),(1.9,-1.9),(1.9,1.9),(-1.9,1.9)],'krzyz':[(-.75,-2.2),(.75,-2.2),(.75,-.75),(2.2,-.75),(2.2,.75),(.75,.75),(.75,2.2),(-.75,2.2),(-.75,.75),(-2.2,.75),(-2.2,-.75),(-.75,-.75)],'serce':[(16*math.sin(t)**3/6.6,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/6.6) for t in np.linspace(0,2*pi,40)[:-1]],'piorun':[(.5,2.7),(-1.6,-.35),(-.1,-.35),(-.7,-2.7),(1.6,.35),(.15,.35)],'gwiazda':[((2.6 if q%2==0 else 1.1)*math.cos(pi/2+q*pi/5),(2.6 if q%2==0 else 1.1)*math.sin(pi/2+q*pi/5)) for q in range(10)],'romb':[(0,2.7),(1.7,0),(0,-2.7),(-1.7,0)]}[k]
        Q=[(u,v,.55) for u,v in P];Q+=[Q[0],Q[1]];one(tube(Q,.17,10),em(c,3.2),(x+.4*math.cos(a),y+.4*math.sin(a),0));Q=[(u*.66,v*.66,.45) for u,v,_ in Q];one(tube(Q,.08,8),em(kol[(i+1)%len(kol)],2.4),(x+.4*math.cos(a),y+.4*math.sin(a),0))
    return lambda:naroza(f)
PIKS={'serce':(".rr.rr.","rwrrrrr","rwrrrrr","rrrrrrd",".rrrrd.","..rrd..","...d..."),'moneta':("..yyy..",".ywyyy.","ywyoyyd","yyyoyyd","yyyoyyd",".yyyyd.","..ddd.."),
 'klejnot':(".cwccc.","cwccccb","cccbccb","cccbccb",".ccbcb.","..cbb..","...b..."),'gwiazda':("...g...","...g...","ggwgggg",".gwggg.","..ggg..",".gg.gg.","gg...gg")}
def piksele(ks=('serce','moneta','klejnot','gwiazda')):
    """obrazki z gier 8-bitowych ułożone z małych, zaokrąglonych, błyszczących kostek"""
    P={'r':'#ff2f6a','d':'#b8860a','w':'#ffffff','y':'#ffc81e','o':'#d88a00','c':'#2fc8ff','b':'#1a6ad0','g':'#3cff78'}
    def f(x,y,a,i):
        q=.82;R_=PIKS[ks[i]];m={}
        for j,w in enumerate(R_):
            for k,z in enumerate(w):
                if z=='.':continue
                c=P[z] if not(z=='d' and ks[i]=='serce') else '#b0123f'
                m.setdefault(c,[]).append((x+.35*math.cos(a)+(k-3)*q,y+.35*math.sin(a)+(3-j)*q))
        for c,L in m.items():
            b=MB();mt=mat(c,.22,0,Coat_Weight=1.0,Coat_Roughness=.05)
            for X,Y in L:b.add(T(rbox(q*.95,q*.95,.62,.12),(X,Y,.02)),mt,False)
            b.obj(bevel=.09,seg=3)
    return lambda:naroza(f)
def r_pixel(k1=('#ff3cac','#d42a8c'),led='#3cff78',n=27):
    """rama z rzędu błyszczących klocków i świecącej zielonej listwy (motyw retro, 3.34.0)"""
    rama([(0,0),(0,.35),(2.1,.35),(2.1,0)],mat('#07060f',.4));ms=[mat(c,.25,0,Coat_Weight=1.0,Coat_Roughness=.05) for c in k1];d=2*(W_+2.1)/(n+1)*1.0;y=W_+1.28;d=2*y/n
    b=MB();nar=mat('#ffc81e',.22,0,Coat_Weight=1.0,Coat_Roughness=.05)
    for q in range(4):
        c,s_=math.cos(q*pi/2),math.sin(q*pi/2)
        for i in range(1,n):x=-y+d*i;b.add(T(rbox(d*.94,1.62,1.35,.2),(x*c-y*s_,x*s_+y*c,0)) if q%2==0 else T(rbox(1.62,d*.94,1.35,.2),(x*c-y*s_,x*s_+y*c,0)),ms[(i+q*(n%2))%2],False)
        b.add(T(rbox(2.0,2.0,1.6,.25),(-y*c-y*s_,-y*s_+y*c,0)),nar,False)
    b.obj(bevel=.14,seg=3);rama([(.02,.3),(.02,.62),(.12,.72),(.3,.72),(.4,.62),(.4,.3)],em(led,1.9))
def runy(c='#8ab8ff',sw=2.0,m=None):
    def f(x,y,a,i):
        o=one(rockvf(i+3,4,.16,(1,1,.4)),m or nm([(.3,'#4a5060'),(.7,'#7a8294')],.8,9,.7,.6,.12),(x+.5*math.cos(a),y+.5*math.sin(a),.3),(0,0,U(0,6)),3.0);R_=[[(0,-1.4),(0,1.4),(1,.6)],[(-.8,-1.3),(0,1.3),(.8,-1.3)],[(-.7,1.3),(-.7,-1.3),(.8,0),(-.7,1.3)],[(.8,1.3),(-.6,0),(.8,-1.3)]][i]
        one(tube([(u*1.1,v*1.1,1.5) for u,v in R_],.13,8),em(c,sw),(x+.5*math.cos(a),y+.5*math.sin(a),0))
        for j in range(4):t=a+pi+(j-1.5)*.7;rock((x+3.4*math.cos(t),y+3.4*math.sin(t),.1),U(.4,.8),j+i*4,m or nm([(.3,'#4a5060'),(.7,'#7a8294')],.8,9,.7,.6,.12))
    return lambda:naroza(f)
def glazy(m,lawa=None,mech=None):
    def f(x,y,a,i):
        for j,(d,t,s) in enumerate(((.6,0,2.5),(3.0,2.3,1.35),(3.0,-2.3,1.25),(4.1,2.9,.6),(4.2,-2.9,.55))):one(rockvf(i*5+j,4,.4,(1,1,.62)),m,(x+d*math.cos(a+t),y+d*math.sin(a+t),.1),(0,0,U(0,6)),s)
        if mech:
            C_=[(x+U(0,3.6)*math.cos(t),y+U(0,3.6)*math.sin(t),U(.4,1.6)) for t in np.linspace(0,6.2,30)];liscie([c for c in C_ if abs(c[0])<26.2 and abs(c[1])<26.2],.6,mech,i)
        if lawa:
            for j in range(16):t=U(0,6.28);d=U(2.6,4.6);X,Y=x+d*math.cos(t),y+d*math.sin(t);(abs(X)<26.2 and abs(Y)<26.2) and one(rockvf(j,2,.4),em(lawa,U(1.5,4)),(X,Y,.1),(0,0,U(0,6)),U(.12,.26))
    return lambda:naroza(f)
def zetony():
    def f(x,y,a,i):
        for j,(d,t,c,n) in enumerate(((.2,0,'#b3202c',5),(2.9,2.35,'#1f4a9a',3),(2.9,-2.35,'#1a1a1e',3))):
            for q in range(n):
                X,Y=x+d*math.cos(a+t)+U(-.06,.06),y+d*math.sin(a+t)+U(-.06,.06);b=MB();b.add(cyl(1.45,1.45,.3,48),mat(c,.35,Coat_Weight=.4),True);[b.add(box(.34,.5,.31,0),mat('#f6f1e4',.4),False,(1.24*math.cos(w*pi/4),1.24*math.sin(w*pi/4),0),(0,0,w*pi/4)) for w in range(8)];b.add(torus(.92,.05,48,8),mat('#f6f1e4',.4),True,(0,0,.3));b.obj((X,Y,q*.32),(0,0,U(0,6)),bevel=.03,seg=2)
    return lambda:naroza(f)
def flagi():
    def f(x,y,a,i):
        for k,c in((1,'#f8f6f0'),(0,'#d0142c')):one(torus(2.0-.75*(1-k),.42,64,14),mat(c,.6,Sheen_Weight=.4),(x+.4*math.cos(a),y+.4*math.sin(a),.4+.2*(1-k)))
        n=26;b=MB()
        for q in range(n):t=q*2*pi/n;b.add(T(sph(.42,12,8,.5),(0,0,0)),mat('#f8f6f0' ,.6,Sheen_Weight=.4),True,(2.55*math.cos(t),2.55*math.sin(t),.3))
        b.obj((x+.4*math.cos(a),y+.4*math.sin(a),0));one(sph(.95,40,20,.45),zloto('#ffd27a',.2),(x+.4*math.cos(a),y+.4*math.sin(a),.75));o=star2d(.6,.12,mat('#c0142c',.2,Coat_Weight=1),5,.42);o.location=(x+.4*math.cos(a),y+.4*math.sin(a),1.12)
        for s in(-1,1):
            t=a+pi+s*.42
            for w,c in((-.32,'#f8f6f0'),(.32,'#d0142c')):P=np.array([(x+(1.2+1.0*q)*math.cos(t)-w*math.sin(t),y+(1.2+1.0*q)*math.sin(t)+w*math.cos(t),.35+.1*math.sin(q*1.5)) for q in np.linspace(0,3.6,14)]);n_=np.array([-math.sin(t),math.cos(t),0])*.3;one((np.concatenate([P-n_,P+n_]),[(j,j+1,j+15,j+14) for j in range(13)]),mat(c,.55,Sheen_Weight=.4))
    return lambda:naroza(f)
def maski():
    def f(x,y,a,i):
        cs=['#d81e6a','#1e9ad8','#e8b01e','#6a2ad0'];V=[];F=[];n=40;c=cs[i];x0,y0=x+.4*math.cos(a),y+.4*math.sin(a)
        # maska: półksiężycowa bryła z otworami jako ciemne elipsy
        o=one(prism([(2.9*math.cos(t)*(1+.08*math.cos(4*t)),(1.35+.35*math.cos(2*t))*math.sin(t)+(.35*math.cos(2*t))) for t in np.linspace(0,2*pi,49)[:-1]],.7),mat(c,.25,.2,Coat_Weight=1),(x0,y0,.2),(0,0,[.7,-.7,.7,-.7][i]),bevel=.28,seg=5,smooth=False)
        R_=[.7,-.7,.7,-.7][i]
        for s in(-1,1):one(sph(.62,28,14,.3),mat('#120414',.5),(x0+1.2*s*math.cos(R_)-.12*math.sin(R_),y0+1.2*s*math.sin(R_)+.12*math.cos(R_),.9),(0,0,R_+s*.2),(1,.72,1));one(torus(.72,.07,36,8),zloto('#ffd27a',.2),(x0+1.2*s*math.cos(R_)-.12*math.sin(R_),y0+1.2*s*math.sin(R_)+.12*math.cos(R_),.92),(0,0,R_+s*.2),(1,.76,1))
        for j in range(7):t=R_+pi/2+(j-3)*.26;L_=2.6-.25*abs(j-3);C_=[(x0+(1.1+L_*q)*math.cos(t),y0+(1.1+L_*q)*math.sin(t),.25+.1*j) for q in np.linspace(0,1,2)];p=np.array([-math.sin(t),math.cos(t),0])*.42;A,B=map(np.array,C_);one((np.array([A-p*.3,A+p*.3,(A+B)/2+p,B+p*.4,B-p*.4,(A+B)/2-p]),[(0,1,2,5),(5,2,3,4)]),mat(cs[(i+j)%4],.5,Sheen_Weight=.6))
        for j in range(22):t=U(0,6.28);d=U(2.5,4.8);X,Y=x+d*math.cos(t),y+d*math.sin(t);(abs(X)<26.2 and abs(Y)<26.2) and one(box(.34,.22,.03),mat(RC(['#ff3a6a','#ffc21e','#22c8e8','#58d050','#ff7a1e']),.4),(X,Y,.12),(U(-.4,.4),U(-.4,.4),U(0,6)))
    return lambda:naroza(f)
def krazki(): return pady(('#ffe04a','#4a8aff','#ffe04a','#4a8aff'),('gwiazda','romb','gwiazda','romb'))
def ksiezyc(m=None):
    def f(x,y,a,i):
        u0=math.acos((2.4**2+1.0-1.85**2)/(2*2.4));u1=math.atan2(2.4*math.sin(u0),2.4*math.cos(u0)-1.0);q=[(2.4*math.cos(t),2.4*math.sin(t)) for t in np.linspace(u0,2*pi-u0,40)]+[(1.0+1.85*math.cos(t),1.85*math.sin(t)) for t in np.linspace(2*pi-u1,u1,34)[1:-1]];one(prism(q,.55),m or zloto('#fff0c0',.2),(x+.3*math.cos(a),y+.3*math.sin(a),.05),(0,0,a+pi+.3),bevel=.18,seg=4,smooth=False)
        for j,(d,t,s) in enumerate(((1.3,pi,.8),(3.6,2.4,.7),(3.6,-2.4,.7),(4.7,2.8,.4),(4.7,-2.8,.4))):o=star2d(s,.25,m or zloto('#fff0c0',.2),5,.42);o.location=(x+d*math.cos(a+t),y+d*math.sin(a+t),.05);o.rotation_euler=(0,0,U(0,1))
    return lambda:naroza(f)
def znicze():
    b=bukiet([('chryzantema','#f4f0e6'),('chryzantema','#e8b030'),('chryzantema','#a83a6a')],('#24401f','#48702e'),4,3.4,1.75)
    def f(x,y,a,i):
        for j,(d,t) in enumerate(((2.7,2.6),(2.7,-2.6))):
            c=['#c8182a','#f0b03a'][(i+j)%2];X,Y=x+d*math.cos(a+t),y+d*math.sin(a+t);one(lathe(pro([(0,0),(.95,0),(1.05,.4),(.9,1.4),(.8,1.7)],5),28),mat(c,.12,Transmission_Weight=.4,Emission_Color=c,Emission_Strength=.9),(X,Y,.1));one(torus(.82,.13,32,10),zloto('#e8b860',.25),(X,Y,1.8));one(sph(.5,16,10),em('#ffc060',5),(X,Y,1.5))
    def g():b();naroza(f)
    return g
def monety():
    def f(x,y,a,i):
        rs=random.Random(i)
        for j in range(26):t=rs.uniform(0,6.28);d=3.7*rs.random()**.7;X,Y=x+.4*math.cos(a)+d*math.cos(t),y+.4*math.sin(a)+d*math.sin(t);(abs(X)<25.8 and abs(Y)<25.8) and one(cyl(.78,.78,.16,30),zloto(rs.choice(['#ffd27a','#ffc850','#f0e0b8']),.22),(X,Y,.1+1.3*max(0,1-d/3.4)*rs.random()),(rs.uniform(-.3,.3),rs.uniform(-.3,.3),0),bevel=.04,seg=2)
        for j,(d,t,c) in enumerate(((.4,.4,'#d0142c'),(2.1,2.6,'#1e8a4a'),(2.1,-2.5,'#2a5ad0'))):V=[(.85*math.cos(q*pi/4),.85*math.sin(q*pi/4),.5) for q in range(8)]+[(.5*math.cos(q*pi/4),.5*math.sin(q*pi/4),.85) for q in range(8)]+[(0,0,0)];F=[(q,(q+1)%8,8+(q+1)%8,8+q) for q in range(8)]+[tuple(range(8,16))]+[((q+1)%8,q,16) for q in range(8)];one((np.array(V),F),mat(c,.05,Coat_Weight=1,Transmission_Weight=.2),(x+d*math.cos(a+t),y+d*math.sin(a+t),1.1),(U(-.2,.2),U(-.2,.2),0),1.1,False)
    return lambda:naroza(f)
def tarcze(k=(('#2a6a3a','#ffd76a'),)*4):
    def f(x,y,a,i):
        c,z=k[i];b=MB();x0,y0=x+.4*math.cos(a),y+.4*math.sin(a)
        for s in(-1,1):t=a+s*.0+pi/2*s+0;q=MB();q.add(prism([(-.3,-2.9),(.3,-2.9),(.3,3.2),(0,4.3),(-.3,3.2)],.2),mat('#f0f4fa',.2,1),False);q.add(box(1.9,.36,.36,0),zloto('#ffd27a',.22),False,(0,-2.7,0));q.add(box(.42,1.2,.36,0),mat('#5a2e14',.5),False,(0,-3.4,0));q.add(sph(.4,14,9),zloto('#ffd27a',.22),True,(0,-4.1,.15));q.obj((x0,y0,.15+.1*(s+1)),(0,0,a+s*.72+pi/2),bevel=.05,seg=2)
        b.add(lathe(pro([(0,1.15),(.6,1.1),(1.6,.85),(2.2,.55),(2.35,.3)],7),64),mat(c,.4,.1,Coat_Weight=.5));b.add(torus(2.3,.2,72,12),zloto(z,.22),True,(0,0,.45));b.add(sph(.55,28,16,.8),zloto(z,.2),True,(0,0,1.15));[b.add(sph(.15,12,8,.7),zloto(z,.2),True,(1.75*math.cos(q*pi/4),1.75*math.sin(q*pi/4),.85)) for q in range(8)];b.obj((x0,y0,.35),(0,0,0),.8)
    return lambda:naroza(f)
def konfetti_serp():
    def f(x,y,a,i):
        c=['#ffd27a','#e8eef8','#ffd27a','#e8eef8'][i];o=star2d(2.0,.5,zloto(c,.18),5,.42);o.location=(x+.7*math.cos(a),y+.7*math.sin(a),.15);o.rotation_euler=(0,0,a-pi/2)
        for j in range(5):
            t=a+pi+(j-2)*.5;P=[];L=3.2;ph=U(0,6)
            for q in range(40):u=q/39;P.append((x+(1.0+L*u)*math.cos(t)+.5*math.cos(ph+u*16)*-math.sin(t),y+(1.0+L*u)*math.sin(t)+.5*math.cos(ph+u*16)*math.cos(t),.45+.42*math.sin(ph+u*16)))
            P=np.array(P);n_=np.array([math.cos(t),math.sin(t),0])*.22;one((np.concatenate([P-n_,P+n_]),[(k,k+1,k+41,k+40) for k in range(39)]),mat(['#ffd27a','#c8a0ff','#7fd8ff','#ff9ac0','#ffffff'][j],.22,.6))
        for j in range(26):t=U(0,6.28);d=U(1.5,4.8);X,Y=x+d*math.cos(t),y+d*math.sin(t);(abs(X)<26.2 and abs(Y)<26.2) and one(cyl(.17,.17,.03,12),zloto(RC(['#ffd27a','#f4f4ff','#ffb8d0']),.2),(X,Y,.1),(U(-.4,.4),U(-.4,.4),0))
    return lambda:naroza(f)
def lisc_mal(k=('#e8b020','#ffe07a')):
    m=zloto('#eef2f4',.18)
    def f(x,y,a,i):
        C_=[(x+.8*math.cos(a)+d*math.cos(t),y+.8*math.sin(a)+d*math.sin(t),.3+U(0,.4)) for t,d in((U(0,6.28),U(.3,3.8)) for _ in range(46))];liscie([c for c in C_ if abs(c[0])<26.2 and abs(c[1])<26.2],1.0,k,i)
        for j in range(3):kwiat(x+(.2+1.7*(j>0))*math.cos(a+2.4*(j-1.5)*(j>0)),y+(.2+1.7*(j>0))*math.sin(a+2.4*(j-1.5)*(j>0)),.7,1.25,'niezapominajka',mat('#f4faff',.4,Emission_Color='#cfe6ff',Emission_Strength=.35),'#fff4c0',j)
    return lambda:naroza(f)
def splot(m):
    """celtycki węzeł"""
    def f(x,y,a,i):
        P=[((1.55+.75*math.cos(3*t))*math.cos(2*t)*1.25,(1.55+.75*math.cos(3*t))*math.sin(2*t)*1.25,.45+.3*math.sin(3*t)) for t in np.linspace(0,2*pi,140)];P+=P[1:2];one(tube(P,.3,12),m,(x+.4*math.cos(a),y+.4*math.sin(a),0),(0,0,a+pi/2));one(torus(3.25,.2,72,12),m,(x+.4*math.cos(a),y+.4*math.sin(a),.2))
    return lambda:naroza(f)
# ---------------------------------------------------------------- linie na planszy
def linie(m,sekt=True,r=.075):
    for R_ in(21.95,26.05):one(torus(R_,r,256,8),m,(0,0,.02))
    if sekt:
        b=MB()
        for k in range(6):
            a0=pi/2+k*pi/3;P=[];d=2.75;r1,r2=7.6,20.6
            for t in np.linspace(math.asin(d/r2)+.07,pi/3-math.asin(d/r2)-.07,24):P.append((r2*math.cos(a0+t),r2*math.sin(a0+t),.02))
            e=pi/3;q=d/math.sin(pi/6);am=a0+pi/6;w=(q*math.cos(am)+.7*math.cos(am),q*math.sin(am)+.7*math.sin(am),.02);n=len(P)
            for u in np.linspace(.04,.96,14):P.append((P[n-1][0]*(1-u)+w[0]*u,P[n-1][1]*(1-u)+w[1]*u,.02))
            P.append(w)
            for u in np.linspace(.04,.96,14):P.append((w[0]*(1-u)+P[0][0]*u,w[1]*(1-u)+P[0][1]*u,.02))
            A=np.array(P)
            for _ in range(5):A=(np.roll(A,1,0)+2*A+np.roll(A,-1,0))/4
            P=[tuple(q) for q in A];P+=[P[0],P[1]];b.add(tube(P,r*.72,8),m)
        b.obj()
# ---------------------------------------------------------------- motywy
Z=lambda c='#ffd27a',r=.24:zloto(c,r)
M={
'wood':lambda:(('skora','#7a3ab0','#4c1f7c','#2c0f4e'),lambda:r_drewno('#a8683a','#5a2e14'),filigran(k='#2f7fd8'),Z()),
'felt':lambda:(('sukno','#2a8a48','#17602e','#0c3e1c'),lambda:r_drewno('#8a4426','#3e180c'),zetony(),Z()),
'biblioteka':lambda:(('skora','#2f6446','#1d4430','#112c1e'),lambda:r_drewno('#7a4220','#36190a'),filigran(k='#8a1a24'),Z()),
'kosmos':lambda:(('metal','#24345e','#131d3c','#080d1e',1,gwiazdki('#cfe4ff',.55)),lambda:r_tech('#5a6a88','#7fc4ff','#c8d4e8'),planety(),mat('#8ab8f0',.3,.8)),
'kosmos2':lambda:(('metal','#2c3264','#171c44','#0a0d24',1,gwiazdki('#ffd8b0',.55)),lambda:r_tech('#4a4e68','#ff9a3c','#ff9a3c'),planety((('#e8743a','#ffc070',1),('#3ab0a8','#b0fff0',0),('#c84a8a','#ffb0d8',1),('#d8b040','#fff0b0',0))),mat('#ffb070',.3,.8)),
'czarnadziura':lambda:(('lupek','#2c1410','#180c12','#0a0608',1,zyly('#ff8a2a',1.5,.06,.010)),lambda:r_tech('#4a3a38','#ffb050','#ffb050'),krysztaly(('#ff5a3a','#ffb070'),.8),mat('#ffb060',.3,.8)),
'nocne':lambda:(('sukno','#24387a','#142250','#0a122e',1,gwiazdki('#fff2c8',.6,1.6)),lambda:r_drewno('#3c4a7a','#1a2244',Z('#e8eeff')),ksiezyc(),Z('#e8eeff')),
'mars':lambda:(('piasek','#c8683a','#a04a26','#6a2a14'),lambda:r_tech('#8a8c94','#ffb070','#d0642a'),glazy(nm([(.3,'#7a3418'),(.7,'#b8623a')],.6,9,.85,.7,.2)),mat('#ffd0a8',.35,.8)),
'stacja':lambda:(('metal','#e8eef4','#ccd5de','#9aa6b4'),lambda:r_tech('#dfe5ec','#4ab8ff','#d4a531'),pady(('#3ab0ff','#ffb030','#3ab0ff','#ffb030'),('kolo','romb','kolo','romb')),mat('#5a7090',.35,.8)),
'wiosna':lambda:(('len','#dff2c4','#b8df98','#86bd66'),lambda:r_drewno('#fbf7ec','#dcd2bc',Z('#f4a0c0',.3),.4),bukiet([('tulipan','#f0427a'),('tulipan','#ffc82a'),('stokrotka','#ffffff'),('tulipan','#b05ae0'),('niezapominajka','#7ab8f4','#ffe060')]),Z('#f07aa4',.35)),
'lato':lambda:(('len','#fff0b8','#ffd566','#e8a236'),lambda:r_drewno('#e09a4a','#a85c1e'),bukiet([('stokrotka','#ffc21e','#5a3010'),('mak','#e0301c'),('stokrotka','#ffffff'),('niezapominajka','#4a7ae0','#fff0a0')],n=10,r0=1.35),mat('#c8641a',.35,.6)),
'jesien':lambda:(('drewno','#a85428','#76341a','#461a0a'),lambda:r_drewno('#8a4a22','#40200c'),klony(),Z('#ffc870')),
'szaruga':lambda:(('lupek','#5a6270','#414855','#272c36'),lambda:r_metal(zloto('#7a828e',.35),zloto('#c8d0da',.25)),klony(('#8a5a2a','#b0762c','#6a3c1e','#c89a3a'),8,False),mat('#c0c8d4',.3,.9)),
'zima':lambda:(('snieg','#fafdff','#dcebf8','#a8c6e2'),r_lod,krysztaly(('#8fd4ff','#e0f6ff'),.12),mat('#6a9ac8',.25,.8)),
'gory':lambda:(('snieg','#eef5fc','#cadcef','#94b2d2'),r_lod,prezenty_gory(),mat('#7a4a26',.4,.3)),
'swieta':lambda:(('sukno','#c0242e','#8c141e','#540a12'),r_girlanda,bombki(),Z()),
'jarmark':lambda:(('drewno','#8a2a26','#64181a','#3a0c0e'),lambda:r_girlanda('#6a3c20','#301a0c','#ffdc90',('#e8b040','#c01826','#1f7a44','#e8b040')),pierniki(),Z()),
'mikolajki':lambda:(('sukno','#d0202e','#a0141e','#600a12'),lambda:r_mikolaj(),prezenty(),Z('#ffffff',.3)),
'sylwester':lambda:(('skora','#282260','#141034','#07061a',1,gwiazdki('#ffe0a0',.7,1.4)),lambda:r_metal(Z('#ffd27a',.18)),konfetti_serp(),Z()),
'walentynki':lambda:(('len','#fff0f4','#ffcede','#f09cba'),lambda:r_drewno('#fff6f4','#ecd4d4',Z('#ff9ab0',.25),.5),serca(),Z('#e8588a',.3)),
'karnawal':lambda:(('sukno','#6a2090','#44106a','#22063c'),lambda:r_zarowki('#e8a030','#ffd27a','#ffe0a0'),maski(),Z()),
'marzanna':lambda:(('len','#c0e29a','#94c86c','#5e9a42'),lambda:r_drewno('#f6eed8','#c8a878',Z('#8a6ad0',.3)),bukiet([('krokus','#8a4ad8'),('krokus','#ffffff'),('krokus','#ffb42a'),('krokus','#b48af0')],n=12,r0=1.15),mat('#6a4ab8',.35,.5)),
'wielkanoc':lambda:(('len','#fffbee','#f8eccc','#e8cf9e'),lambda:r_drewno('#fdfaf0','#dfd4ba',Z('#ffd27a',.25),.4),pisanki(),Z('#e0a040',.3)),
'kupala':lambda:(('sukno','#263a66','#172548','#0c142c',1,gwiazdki('#d8ff8a',.45,1.6)),lambda:r_pnacze('#5a4a2a','#2a2212',('#1f4a22','#5a8a34')),bukiet([('stokrotka','#ffffff'),('niezapominajka','#5a8af0','#ffe060'),('mak','#e03a1c'),('stokrotka','#ffe08a','#c87a1e')],n=12),Z('#ffe08a')),
'zaduszki':lambda:(('lupek','#48405a','#302a40','#1a1624'),lambda:r_kamien([(.3,'#4a4652'),(.7,'#7a7484')]),znicze(),Z('#d8a860',.3)),
'plaza':lambda:(('piasek','#fff6de','#fae6b4','#ecca88'),r_bambus,muszle(),mat('#0a9ab8',.3,.1)),
'las':lambda:(('drewno','#2e5a38','#1a3a24','#0c2012'),lambda:r_pnacze(),grzyby(),mat('#a8d070',.4,.3)),
'zorza':lambda:(('lod','#e8f8ff','#b8def0','#74b0cc'),r_lod,krysztaly(('#5affc0','#c0a0ff'),.5),mat('#2aa890',.25,.7)),
'burza':lambda:(('lupek','#3e4c60','#28323f','#141a22'),lambda:r_drewno('#6a7684','#2e3640',Z('#dfe8f4')),kotwice(),mat('#b0c4dc',.25,.9)),
'pustynia':lambda:(('piasek','#f8dca4','#e0b06c','#b0743a'),lambda:r_metal(Z('#f0b050',.25),mat('#1a9aa0',.15,.2,Coat_Weight=1)),filigran(k='#18a0a8'),mat('#a85a24',.4,.4)),
'night':lambda:(('metal','#1c1444','#100a2a','#070414',1,siatka('#29a8ff',2.8,.022,.35)),lambda:r_neon('#29e7ff','#ff3fb4'),pady(ks=('kolo','piorun','serce','gwiazda')),em('#8a4aff',1.6)),
'synthwave':lambda:(('metal','#34105a','#1c0636','#0c0118',1,siatka('#ff2fd0',3.2,.03,.7)),lambda:r_neon('#ff2fd0','#ffb03a','#14002a'),pady(('#ff2fd0','#3ae0ff','#ffb03a','#ff2fd0'),('trojkat','trojkat','trojkat','trojkat')),em('#3ae0ff',1.6)),
'retro':lambda:(('metal','#2a1a5c','#181040','#0c0822',1,siatka('#3cff78',2.2,.02,.28)),lambda:r_pixel(),piksele(),em('#3cff78',1.5)),
'arcade':lambda:(('metal','#201a50','#120e32','#080618',1,siatka('#3dd6ff',2.4,.018,.3)),lambda:r_neon('#ff2b6a','#3dff7a','#0c0a1c'),pady(ks=('krzyz','kolo','kwadrat','trojkat')),em('#3dd6ff',1.6)),
'cyberpunk':lambda:(('metal','#1a2030','#0e1119','#060709',1,siatka('#00f0ff',4.0,.02,.35)),lambda:r_neon('#fcee0a','#ff003c','#0a0a0c'),pady(('#fcee0a','#00f0ff','#ff003c','#fcee0a'),('romb','kwadrat','romb','kwadrat')),em('#fcee0a',1.4)),
'teleturniej':lambda:(('metal','#2444b8','#142874','#0a143e'),lambda:r_zarowki('#ffc030','#fff0b0'),gwiazdy(),Z()),
'szachy':lambda:(('drewno','#f0d8a8','#dcbc84','#b08850',1,szachownica('#6a3c20')),lambda:r_drewno('#5a2e16','#22100a'),filigran(k='#1a1210'),Z()),
'steampunk':lambda:(('skora','#7a4422','#522a12','#2c1408'),lambda:r_metal(Z('#d88a4a',.28),Z('#ffd890',.2)),zebatki(),Z('#f0b060')),
'shire':lambda:(('len','#a8d878','#7cb850','#4c8a30'),lambda:r_pnacze('#8a6438','#4a3018',('#3a7a28','#8ac044'),420),bukiet([('stokrotka','#ffffff'),('mak','#e8401c'),('niezapominajka','#6a9af0','#ffe060'),('stokrotka','#ffe45a','#c87a1e')],('#3a8a2c','#7ac040')),Z('#e8c050',.3)),
'rivendell':lambda:(('marmur','#fbf4e4','#ece0c8','#c8b898',.6),lambda:r_metal(Z('#e8eef4',.2),Z('#ffd27a',.2)),filigran(zloto('#dfe8f0',.18),'#3a78c8'),Z('#c8a050',.28)),
'bree':lambda:(('drewno','#8a5e34','#623e20','#3a2010'),lambda:r_drewno('#5a3a20','#2a180c',Z('#d8a040')),splot(Z('#e0a848',.28)),Z('#e8b050')),
'lorien':lambda:(('sukno','#2e6a66','#1c4a48','#0e2c2c',1,gwiazdki('#fff0b8',.4,1.4)),lambda:r_metal(Z('#dfe6ea',.22),Z('#ffd27a',.2)),lisc_mal(),Z('#eaf0f4')),
'moria':lambda:(('lupek','#465066','#2e3646','#181c26'),lambda:r_kamien([(.3,'#3a4252'),(.7,'#6a7488')]),runy('#8ac0ff',2.4),mat('#a8c0e8',.2,1)),
'mordor':lambda:(('lupek','#3a1c16','#221010','#100606',1,zyly('#ff4a0a',2.4,.085,.016)),lambda:r_kamien([(.3,'#1a1012'),(.7,'#4a3430')]),glazy(nm([(.3,'#1c1214'),(.7,'#46302c')],.6,9,.7,.8,.25),'#ff5a14'),mat('#ff7a3a',.3,.7)),
'rohan':lambda:(('len','#b8cc88','#8aa860','#5c7a3c'),lambda:r_drewno('#a87838','#5a3a16'),tarcze(),Z()),
'gondor':lambda:(('marmur','#ffffff','#eceef4','#c4c8d6',.45),lambda:r_metal(mat('#23232c',.18,.3,Coat_Weight=1),zloto('#e8ecf4',.16)),filigran(zloto('#e8ecf4',.16),'#14141c'),mat('#3a3c48',.3,.8)),
'ithilien':lambda:(('sukno','#4c9040','#33702c','#1e4c1c'),lambda:r_pnacze('#7a6a4a','#3e3420',('#2e6e2a','#74b044')),bukiet([('niezapominajka','#ffffff','#ffe060'),('stokrotka','#f8a0c8'),('krokus','#6a5ae0'),('stokrotka','#ffffff')],n=12),Z('#f0e0b0')),
'przystanie':lambda:(('marmur','#8a94c4','#5c6898','#343e66',.7),lambda:r_metal(Z('#e4e8f4',.2),Z('#ffd8a8',.2)),muszle(),Z('#ffe0c0')),
'isengard':lambda:(('metal','#4a4450','#2e2a34','#17141a'),lambda:r_metal(mat('#3c3840',.35,1),mat('#ff7a2a',.4,.2,Emission_Color='#ff6a1a',Emission_Strength=1.6)),zebatki(),mat('#ff9a50',.3,.8)),
'helmowy':lambda:(('lupek','#66707e','#474f5c','#2a3038'),lambda:r_kamien([(.3,'#4c525e'),(.7,'#868e9a')]),tarcze((('#8a1e22','#e8c060'),('#2a6a3a','#e8c060'))*2),Z('#e8b050',.3)),
'puszcza':lambda:(('drewno','#24482a','#14301a','#08180c'),lambda:r_pnacze('#3a3026','#16120c',('#163a1c','#3a6a30'),260),grzyby(('#58ffd8','#9aff6a')),mat('#8ad0a0',.4,.4)),
'emynmuil':lambda:(('lupek','#6e6884','#4c4860','#2c2a3a'),lambda:r_kamien([(.3,'#403c50'),(.7,'#767088')]),glazy(nm([(.3,'#3e3a4c'),(.7,'#7c7690')],.6,9,.85,.7,.2)),mat('#c8c0e0',.3,.8)),
'bagna':lambda:(('lupek','#46583c','#2e3c2a','#182016'),lambda:r_pnacze('#4a4430','#201c12',('#2c4420','#5e7a34'),240),grzyby(('#b0ffa0','#d8ffb0'),1.1),mat('#a8c890',.4,.4)),
'grabow':lambda:(('sukno','#b8462c','#92301e','#5e1c10'),lambda:r_drewno('#fbf7ec','#ddd2ba',Z('#2c7a3c',.3)),bukiet([('roza','#d81e2c'),('stokrotka','#ffc02a','#a85a10'),('roza','#ffffff')],n=9,r0=1.45),Z('#fff0d0')),
'halloween':lambda:(('drewno','#54307a','#361c54','#1c0c30'),lambda:r_drewno('#3a2440','#160c1c',Z('#ff9a30',.3)),halloween(),Z('#ff9a3a')),
'niepodleglosc':lambda:(('marmur','#4c5268','#343a4c','#1e2230',.6),lambda:r_biel_czerwien(),flagi(),Z()),
'pociag':lambda:(('skora','#24468e','#16305e','#0a1834'),lambda:r_drewno('#7c4222','#34160a'),kola_parowozu(),Z()),
'jezioro':lambda:(('lod','#2a7488','#124a66','#06203a',1,gwiazdki('#eef8ff',.42,1.5)),lambda:r_pomost(),grzybienie(),Z('#e8eef4')),
'meteory':lambda:(('sukno','#2a3a80','#16225a','#0a1030',1,gwiazdki('#fff2d0',.62,1.8)),lambda:r_laka(),komety(),Z('#ffe6a8')),
'peron':lambda:(('sukno','#1f6048','#123f30','#07211a',1,gwiazdki('#fff2d0',.62,1.8)),lambda:r_tory(),zegary(),Z('#ffe6a8')),
'wydmy':lambda:(('piasek','#4a4a8c','#2c2c60','#141432'),lambda:r_mozaika(),astrolabia(),Z('#ffdf9a')),
'tundra':lambda:(('lod','#2f7288','#14405c','#081c34',1,gwiazdki('#f0faff',.62,1.7)),lambda:r_brzoza(),kompasy(),Z('#e6f0f8')),
'starylasnoc':lambda:(('skora','#20506e','#12324c','#081828',1,gwiazdki('#dcecff',.5,1.5)),lambda:r_korzenie(True),sowy(),Z('#c8e0ea')),
'starylas':lambda:(('skora','#6a7040','#424a24','#1e2410'),lambda:r_korzenie(),zoledzie(),Z('#e0c890')),
'korytarz':lambda:(('skora','#9a2838','#6c1624','#3c0a14'),lambda:r_kufer(),bagaze(),Z()),
'fantasy':lambda:(('skora','#3468c8','#204a98','#112c64'),lambda:r_metal(Z('#ffd27a',.2)),monety(),Z()),
}
def prezenty_gory():
    def f(x,y,a,i):
        for d,s in((-.9,4.4),(-.2,5.0),(.5,4.6),(1.1,3.8)):galaz(x+1.4*math.cos(a),y+1.4*math.sin(a),a+pi+d,s,False)
        for j,(d,t,s) in enumerate(((.3,0,1.0),(1.9,2.2,.85),(1.9,-2.0,.8))):
            b=MB();m=nm([(.3,'#5a3a20'),(.7,'#8e6238')],2,4,.8,.4,.05)
            for k in range(9):
                n=11-k;r=1.0*(1-k/10.5)
                for q in range(n):t_=q*2*pi/n+k*.3;b.add(sph(.26,10,7,.5),m,True,(r*math.cos(t_),r*math.sin(t_),.3+k*.17),(0,-.7+.06*k,t_))
            b.obj((x+.5*math.cos(a)+d*math.cos(a+t),y+.5*math.sin(a)+d*math.sin(a+t),.1),(U(-.4,.4),U(-.4,.4),0),s)
        m=nm([(.3,'#eef4fb'),(.7,'#ffffff')],1.5,6,.55,.4,.12)
        for j in range(4):t=a+(j-1.5)*.5;one(sph(U(.7,1.2),28,18,.5),m,(x+2.2*math.cos(t),y+2.2*math.sin(t),.2))
    return lambda:naroza(f)
def pierniki():
    g=bombki(('#e8b040','#c01826','#1f7a44','#e8b040'))
    def f(x,y,a,i):
        gb=nm([(.35,'#8a4a20'),(.65,'#b46c32')],1.2,5,.75,.3,.05);l=mat('#fffaf0',.5);x0,y0=x-1.9*math.cos(a),y-1.9*math.sin(a)
        o=heart(1.75,.4,gb);o.location=(x0,y0,.55);o.rotation_euler=(0,0,.25*(-1)**i);P=[(16*math.sin(t)**3/17*1.35,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17*1.35,.42) for t in np.linspace(0,2*pi,50)];one(tube(P,.085,8),l,(x0,y0,.55),(0,0,.25*(-1)**i));one(sph(.22,14,9,.6),mat('#d8202c',.2,Coat_Weight=1),(x0,y0,1.0))
    def h():g();naroza(f)
    return h
def r_mikolaj():
    m=mat('#c8182a',.75,Sheen_Weight=.7);rama(PROF,m);w=nm([(.3,'#fbfaf8'),(.7,'#ffffff')],7,8,.95,1.0,.3,Sheen_Weight=1.0,Emission_Color='#ffffff',Emission_Strength=.12)
    f=lambda x,j:(.12*float(fbm(np.array([x*1.1+7]),np.array([j*.4]),4)[0]),.16*float(fbm(np.array([x*1.3]),np.array([j*.5+3]),4)[0]))
    rama(lista([(-.05,.2),(-.1,.9),(.2,1.25),(.65,1.25),(.9,.9),(.9,.3)],5),w,fal=f);rama(lista([(1.45,.6),(1.4,1.2),(1.7,1.5),(2.0,1.4),(2.25,.9),(2.2,0)],5),w,fal=f)
def r_biel_czerwien():
    rama([(0,0),(0,.5),(.1,.62),(1.0,.62),(1.05,.5)],mat('#f8f6f0',.35,Coat_Weight=.7));rama([(1.05,.5),(1.1,.95),(1.25,1.08),(1.9,1.0),(2.12,.7),(2.12,0)],mat('#c8102e',.3,Coat_Weight=.8));listwa(Z(),.94,.24,.85,.2)
def kotwice():
    m=mat('#c8d4e2',.22,1)
    def f(x,y,a,i):
        b=MB();x0,y0=x+.2*math.cos(a),y+.2*math.sin(a);b.add(tube([(0,-2.3,.4),(0,1.6,.4)],.26,12),m);b.add(tube([(-1.1,1.0,.4),(1.1,1.0,.4)],.2,10),m);b.add(torus(.55,.17,36,10),m,True,(0,2.1,.4));b.add(tube([(2.3*math.cos(t),.1+2.3*math.sin(t),.4) for t in np.linspace(pi+.35,2*pi-.35,26)],[.14+.16*math.sin(pi*q/25) for q in range(26)],10),m)
        for s in(-1,1):b.add(cyl(.55,.02,1.0,4),m,False,(s*2.15,-.72,.4),(pi/2*0-pi/2,0,0 if s>0 else 0))
        b.obj((x0,y0,.1),(0,0,[.6,-.6,-.6,.6][i]));P=[(x0+3.6*math.cos(t),y0+3.6*math.sin(t),.25) for t in np.linspace(a+pi-1.35,a+pi+1.35,50)];one(tube(P,[.3+.05*(q%2) for q in range(50)],10),nm([(.3,'#a88a5a'),(.7,'#d8c08a')],3,5,.9,.8,.1))
    return lambda:naroza(f)
def kola_parowozu():
    """koło parowozu ze szprychami i przeciwwagą, a wokół łuk toru z podkładami"""
    cz=mat('#a01c20',.35,.1,Coat_Weight=.7);ms=zloto('#ffd27a',.22);st=mat('#b8c0cc',.24,1);dr=nm([(.3,'#3a2214'),(.7,'#6e4428')],1.2,8,.7,.4,.06)
    def f(x,y,a,i):
        x0,y0=x+.15*math.cos(a),y+.15*math.sin(a);b=MB();b.add(torus(2.25,.27,90,14),cz,True,(0,0,.42));b.add(lathe([(2.42,.20),(2.62,.22),(2.64,.62),(2.42,.64)],90),ms,True);b.add(lathe(pro([(0,.92),(.34,.90),(.52,.72),(.58,.30),(0,.28)],6),40),cz,True);b.add(lathe(pro([(0,1.06),(.20,1.04),(.24,.90),(0,.88)],5),30),ms,True)
        for k in range(12):t=k*pi/6+.26;b.add(tube([(.45*math.cos(t),.45*math.sin(t),.52),(1.3*math.cos(t),1.3*math.sin(t),.46),(2.2*math.cos(t),2.2*math.sin(t),.42)],[.17,.12,.15],10),cz)
        P=[(2.1*math.cos(t),2.1*math.sin(t)) for t in np.linspace(-.62,.62,18)]+[(1.32,.62),(1.18,0),(1.32,-.62)];b.add(prism(P,.34,.30),cz,False);b.add(cyl(.20,.20,.55,24),ms,True,(-1.0,0,.45));b.add(cyl(.34,.34,.18,28),st,True,(-1.0,0,.45));b.obj((x0,y0,0),(0,0,a+[.5,2.2,-.6,1.4][i]),1.16)
        for R1 in(3.70,4.54):one(tube([(x0+R1*math.cos(t),y0+R1*math.sin(t),.30) for t in np.linspace(a+pi-1.28,a+pi+1.28,60)],.095,10),st)
        q=MB()
        for t in np.linspace(a+pi-1.2,a+pi+1.2,13):q.add(box(1.45,.32,.16,.04),dr,False,(x0+4.12*math.cos(t),y0+4.12*math.sin(t),0),(0,0,t))
        q.obj(bevel=.03)
    return lambda:naroza(f)
def r_kufer(c1='#8a4e24',c2='#5a2e14'):
    """rama jak bok starego kufra: skóra ze szwem, pasy z klamrami, mosiężne okucia narożników z nitami"""
    sk=nm([(.3,c2),(.7,c1)],1.1,9,.42,.35,.10,0,(1,1,1),.4,3.4,Coat_Weight=.25,Coat_Roughness=.3);ms=zloto('#ffd27a',.24);ps=nm([(.3,'#2c140a'),(.7,'#4a2410')],1.4,8,.5,.3,.08,Coat_Weight=.2);ni=mat('#f0dcb0',.7)
    rama(lista([(0,0),(0,.5),(.16,.86),(.6,1.06),(1.1,1.10),(1.6,1.0),(1.98,.7),(2.12,.3),(2.12,0)],5),sk);listwa(ms)
    for q in range(4):
        b=MB()
        for i in range(74):x=-W_+1.9+(2*W_-3.8)*i/73;b.add(tube([(x-.22,W_+1.72,.93),(x-.1,W_+1.72,1.03),(x+.1,W_+1.72,1.03),(x+.22,W_+1.72,.93)],.055,7),ni)
        b.obj((0,0,0),(0,0,q*pi/2))
        for x in(-10.5,10.5):
            b=MB();P=[(-.02,.5),(.14,.92),(.6,1.15),(1.1,1.20),(1.62,1.10),(2.06,.78),(2.20,.3)];V=np.array([(x+dx,W_+u,z) for dx in(-.95,.95) for u,z in P]);k=len(P);b.add((V,[(j,j+1,k+j+1,k+j) for j in range(k-1)]),ps,False)
            for dx in(-.80,.80):b.add(tube([(x+dx,W_+u,z+.03) for u,z in P],.045,7),ni)
            b.add(tube([(x-1.12,W_+.58,1.30),(x+1.12,W_+.58,1.30),(x+1.12,W_+1.52,1.28),(x-1.12,W_+1.52,1.28),(x-1.12,W_+.58,1.30),(x+1.12,W_+.58,1.30)],.13,10),ms);b.add(tube([(x,W_+.5,1.36),(x,W_+1.5,1.34)],.09,9),ms);b.obj((0,0,0),(0,0,q*pi/2))
        b=MB();y=W_+1.06;b.add(rbox(3.5,3.5,.20,1.0,z=1.06),ms,False)
        for dx,dy in((-1.15,1.15),(1.15,1.15),(-1.15,-1.15)):b.add(sph(.22,16,10,.7),ms,True,(dx,dy,1.27))
        b.obj((-y*math.cos(q*pi/2)-y*math.sin(q*pi/2),-y*math.sin(q*pi/2)+y*math.cos(q*pi/2),0),(0,0,q*pi/2),bevel=.10,seg=3)
def bagaze():
    """walizka oklejona naklejkami albo klucz do przedziału z numerem na emaliowanej zawieszce"""
    ms=zloto('#ffd27a',.24)
    def f(x,y,a,i):
        if i%2==0:
            c1,c2=(('#2c5a9a','#1a3a6c'),('#c08a4a','#8a5a28'))[i//2];sk=nm([(.3,c2),(.7,c1)],1.2,8,.45,.3,.08,Coat_Weight=.25);ps=nm([(.3,'#3a1c0c'),(.7,'#6a3a1c')],1.4,8,.5,.3,.06);b=MB();b.add(rbox(6.0,4.1,1.15,.62),sk,False);o=(x+.1*math.cos(a),y+.1*math.sin(a),.02);r=(0,0,a-pi/2+(.10 if i else -.10));b.obj(o,r,bevel=.16,seg=4);b=MB()
            for u in(-1.75,1.75):b.add(rbox(.52,4.24,1.20,.05),ps,False,(u,0,0));b.add(tube([(u-.36,-.9,1.27),(u+.36,-.9,1.27),(u+.36,-1.5,1.27),(u-.36,-1.5,1.27),(u-.36,-.9,1.27),(u+.36,-.9,1.27)],.075,8),ms)
            for u in(-1,1):
                for v in(-1,1):b.add(sph(.52,22,14,.75),ms,True,(u*2.62,v*1.68,.98))
            b.add(tube(spl([(-.75,-2.0,.7),(-.62,-2.62,.75),(.62,-2.62,.75),(.75,-2.0,.7)],8),.17,10),ps);b.obj(o,r,bevel=.04,seg=2);b=MB()
            for (u,v,ra,k1,k2) in((-.55,.62,.72,'#f4ecd8','#c8382c'),(.62,-.45,.62,'#f0c24a','#1c3a6c')):b.add(cyl(ra,ra,.03,40),mat(k1,.5),True,(u,v,1.16));b.add(cyl(ra*.80,ra*.80,.03,40),mat(k2,.5),True,(u,v,1.175));V=np.array([(u+ra*.62*(.42 if q%2 else 1)*math.sin(q*pi/5),v+ra*.62*(.42 if q%2 else 1)*math.cos(q*pi/5),1.215) for q in range(10)]);b.add((V,[tuple(range(9,-1,-1))]),mat(k1,.5),False)
            b.obj(o,r)
        else:
            x0,y0=x-.1*math.cos(a),y-.1*math.sin(a);r=(0,0,a-pi/2);b=MB();b.add(lathe(pro([(0,.62),(1.62,.62),(1.78,.52),(1.80,.2),(1.7,.1),(0,.1)],5),72),mat('#f8f2e2',.14,Coat_Weight=1),True,(0,.9,0),(0,0,0),(.92,1.22,1));b.add(tube([(1.72*.96*math.cos(t),.9+1.72*1.24*math.sin(t),.52) for t in np.linspace(0,2*pi,72)],.16,10),ms);b.add(tube([(1.36*.94*math.cos(t),.9+1.36*1.2*math.sin(t),.62) for t in np.linspace(0,2*pi,64)],.045,6),mat('#1c3070',.4));b.add(torus(.34,.10,36,10),ms,True,(0,-1.62,.5),(.5,0,0))
            Q=(1.5,-1.9)      # klucz: ucho, trzon, pióro
            b.add(torus(.95,.20,56,12),ms,True,(0,-2.75,.34));L=3.9;d=(-.80,.60);p0=(-.80,-2.1)
            b.add(tube([(-.72,-2.2,.34),(-.72+d[0]*L,-2.2+d[1]*L,.34)],.21,12),ms);b.add(torus(.24,.12,24,8),ms,True,(-.72+d[0]*.5,-2.2+d[1]*.5,.34),(pi/2,0,math.atan2(d[1],d[0])+pi/2))
            for t,l in((3.0,.85),(3.55,.85)):e=(-d[1],d[0]);b.add(tube([(-.72+d[0]*t,-2.2+d[1]*t,.34),(-.72+d[0]*t+e[0]*-l,-2.2+d[1]*t+e[1]*-l,.34)],.19,10),ms)
            b.obj((x0,y0,0),r);c=text(str((7,10)[i//2]),mat('#14224a',.4),(0,0,0),(0,0,0),2.0 if i==1 else 1.55,.02,0);c.rotation_euler=(0,0,-pi/4);c.location=(x0+.9*math.cos(a),y0+.9*math.sin(a),.64)
    return lambda:naroza(f)
def r_pomost():
    """rama z desek pomostu: gwoździe, lina wzdłuż krawędzi, w rogach pale owinięte liną"""
    m=[nm([(.25,a),(.6,b_),(.85,c_)],.55,10,.62,.55,.07,0,(3.4,.30,3.4),1.2,Coat_Weight=.12) for a,b_,c_ in(('#3a3028','#6e5e4c','#94826a'),('#332c28','#645a50','#8a7e70'),('#42342a','#7c6850','#a48c6c'))];li=nm([(.3,'#8a7450'),(.7,'#d8c296')],3,6,.9,.5,.05);gw=mat('#4a4a50',.35,.9);rama([(0,0),(0,.35),(2.1,.35),(2.1,0)],mat('#14100c',1));rs=np.random.RandomState(8)
    for q in range(4):
        n=27;b=[MB() for _ in m];g=MB()
        for i in range(n):x=-W_+.2+(2*W_-.4)*(i+.5)/n;d=(2*W_-.4)/n;b[rs.randint(0,3)].add(rbox(d-.16,2.10+rs.uniform(-.10,.12),.86+rs.uniform(-.06,.07),.10),m[0],False,(x,W_+1.03+rs.uniform(-.04,.04),0),(0,0,rs.uniform(-.012,.012)));[g.add(sph(.085,12,6,.6),gw,True,(x+rs.uniform(-.05,.05),W_+yy,.93)) for yy in(.62,1.62)]
        for k,bb in enumerate(b):
            if bb.V:bb.M=[m[k]];bb.obj((0,0,0),(0,0,q*pi/2),bevel=.07,seg=3)
        g.obj((0,0,0),(0,0,q*pi/2));P=[(x,W_+.20+.05*math.sin(x*1.1),1.02) for x in np.linspace(-W_+.4,W_-.4,60)]
        for k in range(3):one(tube([(x,y+.115*math.cos(x*5.2+k*2.094),z+.115*math.sin(x*5.2+k*2.094)) for x,y,z in [(u,W_+.20+.05*math.sin(u*1.1),1.02) for u in np.linspace(-W_+.3,W_-.3,420)]],.125,8),li,(0,0,0),(0,0,q*pi/2))
        y=W_+1.03;X,Y=-y*math.cos(q*pi/2)-y*math.sin(q*pi/2),-y*math.sin(q*pi/2)+y*math.cos(q*pi/2);b=MB();b.add(lathe(pro([(0,1.86),(.9,1.84),(1.16,1.70),(1.22,1.4),(1.22,0)],5),44),nm([(.2,'#4a3c2e'),(.5,'#8a745a'),(.8,'#b09a7a')],.9,8,.7,.5,.06,0,(1,1,.3)),True)
        for k in range(3):b.add(torus(1.30+.02*k,.17,48,10),li,True,(0,0,.62+.30*k))
        b.obj((X,Y,0))
def grzybienie(kol=('#f8f2ff','#ffd6e4')):
    """liście grążeli i kwitnące grzybienie"""
    def f(x,y,a,i):
        rs=np.random.RandomState(i+4);LM=[nm([(.3,'#2c6a3c'),(.7,'#5a9a4c')],.8,6,.3,.25,.04,Coat_Weight=.5),nm([(.3,'#3a5c2c'),(.7,'#7a8a3c')],.8,6,.35,.25,.04,Coat_Weight=.4)];b=MB()
        for j,(d,t,s) in enumerate(((.6,1.3,2.0),(1.9,-1.1,1.75),(3.6,2.75,1.45),(3.9,-2.6,1.25),(2.4,2.2,1.2),(5.1,3.05,.85))):
            X,Y=x+d*math.cos(a+t),y+d*math.sin(a+t);n=54;V=[(X,Y,.16+.05*j)];q0=rs.uniform(0,6)
            for k in range(n+1):q=.20+(2*pi-.40)*k/n;r=s*(1+.025*math.sin(5*q+j));px,py=X+r*math.cos(q+q0),Y+r*math.sin(q+q0);V.append((max(-26.8,min(26.8,px)),max(-26.8,min(26.8,py)),.20+.05*j+.05*math.sin(6*q+j)+.06))
            b.add((np.array(V),[(0,k+1,k+2) for k in range(n)]),LM[j%3==2],True)
        b.obj()
        for X,Y,s,c in((x+.35*math.cos(a+1.3),y+.35*math.sin(a+1.3),2.05,kol[i%2]),(x+4.0*math.cos(a+2.85),y+4.0*math.sin(a+2.85),1.15,kol[1-i%2])):
            q=MB();pm=mat(c,.4,0,Subsurface_Weight=.25,Subsurface_Scale=.2)
            for k,(m,L_,w,up) in enumerate(((10,1.,.30,.22),(9,.84,.29,.55),(7,.62,.26,.95),(5,.38,.2,1.25))):
                for z in range(m):
                    a_=2*pi*(z+.5*(k%2))/m;C_,S_=math.cos(a_),math.sin(a_);Pp=[(s*L_*t*math.cos(up*t*.9),s*w*math.sin(pi*(.08+.92*t))**.8*L_,s*L_*t*math.sin(up*(.35+t*.75))*.62+.38+.05*k) for t in np.linspace(0,1,8)];Q=[]
                    for (r0,w0,z0),(r1,w1,z1) in zip(Pp,Pp[1:]):
                        for u0,u1 in((-1,0),(0,1)):Q.append([(r*C_-u*W2*S_,r*S_+u*W2*C_,zz+.10*s*w*abs(u)) for r,W2,zz,u in((r0,w0,z0,u0),(r0,w0,z0,u1),(r1,w1,z1,u1),(r1,w1,z1,u0))])
                    q.quads(np.array(Q),pm,True)
            q.add(sph(s*.16,20,12,.7),mat('#ffc83a',.6),True,(0,0,.42+s*.10))
            for z in range(16):t=z*2.4;q.add(tube([(0,0,.45),(s*.10*math.cos(t),s*.10*math.sin(t),.5+s*.16),(s*.19*math.cos(t),s*.19*math.sin(t),.5+s*.20)],s*.016,6),mat('#ffd860',.5),True)
            q.obj((X,Y,.10))
    return lambda:naroza(f)
def komety():
    """złota gwiazda z warkoczem: ogon ucieka po łuku wzdłuż rogu"""
    zl=zloto('#ffd884',.18);og=mat('#bfe8ff',.35,0,Emission_Color='#8fd0ff',Emission_Strength=.25,Coat_Weight=.4);og2=mat('#ffe9b0',.35,0,Emission_Color='#ffd070',Emission_Strength=.22)
    def f(x,y,a,i):
        k=1 if i%2 else -1;o=star2d(1.75,.55,zl,5,.44);cx,cy=x+1.9*math.cos(a)-0*k,y+1.9*math.sin(a);o.location=(cx,cy,.25);o.rotation_euler=(0,0,a-pi/2+.2*k)
        rs=np.random.RandomState(i+3)
        for j in range(15):      # warkocz: pęk cienkich nitek, w środku dłuższe i jaśniejsze
            u=(j-7)/7;sz=u*1.25;dl=(6.9-3.4*abs(u)**1.3)*rs.uniform(.88,1.08);w=.15*(1-.45*abs(u));P=[];n=26;d0=a+pi-.62*k
            for q in range(n+1):t=q/n;r=.9+dl*t;th=d0+.42*k*t;P.append((cx+r*math.cos(th)-sz*(1-.55*t)*math.sin(th),cy+r*math.sin(th)+sz*(1-.55*t)*math.cos(th),.34-.12*t))
            one(tube(P,[w*(1-q/n)**.7+.012 for q in range(n+1)],8),og if j%5==2 else (zl if j%2 else og2))
        for d,t,s in((3.0,1.75*k,.55),(5.0,-2.62*k,.42),(2.6,-1.5*k,.42),(6.4,2.6*k,.30)):q=star2d(s,.28,zl,5,.42);q.location=(max(-26.2,min(26.2,x+d*math.cos(a+t))),max(-26.2,min(26.2,y+d*math.sin(a+t))),.12);q.rotation_euler=(0,0,a+t)
    return lambda:naroza(f)
def r_laka():
    """rama z pnączy obrośnięta kwiatami z łąki"""
    r_pnacze('#4a4028','#241c10',('#2a5a26','#6a9a3c'),380,None,.62);rs=np.random.RandomState(12);K_=[('mak','#e0301c'),('niezapominajka','#4a6cff','#ffe060'),('stokrotka','#ffffff'),('mak','#d8281a'),('stokrotka','#f4f0ff'),('niezapominajka','#5a7cff','#ffe060')]
    for q in range(4):
        for i in range(25):
            u=-W_-.2+(2*W_+.4)*(i+.5+rs.uniform(-.25,.25))/25;y=W_+1.05+rs.uniform(-.45,.45);a=q*pi/2;k=K_[rs.randint(0,6)];kwiat(u*math.cos(a)-y*math.sin(a),u*math.sin(a)+y*math.cos(a),1.55,rs.uniform(.70,1.02)*(1.1 if k[0]=='mak' else 1),k[0],k[1],k[2] if len(k)>2 else '#f2b705',rs.uniform(0,6))
TOR=dict(c=W_+1.10,r=3.1,g=.40)      # tor wokół planszy („Stacyjka w lesie”): oś toru, promień łuku, pół rozstawu szyn; te same liczby ma PLA.kolejka w zycie.js
def tor_xy(u,o=0.):
    """punkt osi toru (przesuniętej o o na zewnątrz) po przejechaniu u jednostek od środka górnego boku, zgodnie z ruchem wskazówek zegara; zwraca x,y,kąt kierunku jazdy"""
    c,r=TOR['c'],TOR['r'];h=c-r;L=2*h+pi*r/2;u=u%(4*L);k=int(u//L);v=u-k*L
    if v<h:x,y,a=v,c+o,0
    elif v<h+pi*r/2:q=(v-h)/r;x,y,a=h+(r+o)*math.sin(q),h+(r+o)*math.cos(q),-q
    else:x,y,a=c+o,h-(v-h-pi*r/2),-pi/2
    C_,S_=[(1,0),(0,-1),(-1,0),(0,1)][k];return x*C_-y*S_,x*S_+y*C_,a-k*pi/2
def r_tory():
    """rama-tor: stalowe szyny na ośnieżonych podkładach biegną dookoła planszy (jeździ po nich mała kolejka – PLA.kolejka)"""
    sn=nm([(.3,'#d4e2f6'),(.7,'#f4f8ff')],.9,9,.8,.5,.16,Subsurface_Weight=.12,Subsurface_Scale=.3);pod=nm([(.25,'#33241a'),(.7,'#6c4e36')],.8,9,.8,.6,.08,0,(1,5,5));st=mat('#c4ccd8',.20,.95);rd=mat('#5a3a2a',.7,.4);sr=mat('#d8dce4',.3,.9);bz=zloto('#ffd27a',.24)
    rama(lista([(0,0),(0,.42),(.20,.60),(.55,.50),(1.1,.46),(1.65,.50),(1.98,.60),(2.16,.36),(2.18,0)],5),sn,gladko=True);listwa(bz,-.10,.20,.60,.16)
    c,r,g=TOR['c'],TOR['r'],TOR['g'];Lc=4*(2*(c-r)+pi*r/2);n=round(Lc/.84);b=MB();q=MB();rs=np.random.RandomState(4)
    for i in range(n):x,y,a=tor_xy(i*Lc/n);b.add(rbox(.40,1.66,.24,.07),pod,False,(x,y,.42),(0,0,a+rs.normal(0,.015)));[q.add(sph(.075,10,5,.6),rd,True,(x+o*-math.sin(a)*1.0,y+o*math.cos(a),.67)) for o in(-g-.16,-g+.16,g-.16,g+.16)]
    b.obj(bevel=.04,seg=2);q.obj()
    for o in(-g,g):
        P=[tor_xy(i*Lc/480,o)[:2] for i in range(481)]
        for w,z0,z1,m in((.15,.62,.70,rd),(.065,.70,.82,rd),(.125,.82,.90,st)):
            V=[];F=[]
            for i,(x,y) in enumerate(P):
                a=tor_xy(i*Lc/480)[2];nx,ny=-math.sin(a),math.cos(a);V+=[(x+nx*k*w/2,y+ny*k*w/2,z) for k,z in((-1,z0),(-1,z1),(1,z1),(1,z0))]
            for i in range(480):F+=[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for j in range(4)]
            one((np.array(V),F),m,smooth=False)
    b=MB()      # czapki śniegu na podkładach i zaspy przy brzegach
    for i in range(260):
        x,y,a=tor_xy(rs.uniform(0,Lc),rs.choice([-.98,.98,0],p=[.42,.42,.16])+rs.uniform(-.10,.10));k=rs.uniform(.16,.46);b.add(sph(1,14,7,.5),sn,True,(x,y,.60),(0,0,a),(k*1.7,k*.62,k*.55))
    b.obj()
def zegary():
    """zegar dworcowy i skrzydlate koło, na przemian"""
    zl=zloto('#ffd884',.18);zc=mat('#141a18',.35,Coat_Weight=.5);tar=mat('#f8f0dc',.4,Coat_Weight=.6)
    def f(x,y,a,i):
        x+=.5*math.cos(a);y+=.5*math.sin(a);b=MB()
        if i%2==0:
            b.add(lathe(pro([(0,0),(2.55,0),(2.62,.25),(2.45,.62),(2.20,.66),(2.10,.42),(0,.42)],4),72),zl,True);b.add(cyl(2.12,2.12,.05,64),tar,False,(0,0,.41))
            for k in range(60):q=k*pi/30;L=.34 if k%5==0 else .12;w=.13 if k%15==0 else (.09 if k%5==0 else .035);b.add(box(w,L,.05,0),zc,False,((1.92-L/2)*math.sin(q),(1.92-L/2)*math.cos(q),.45),(0,0,-q))
            for q,L,w in((2*pi*(11.75/12),1.05,.17),(2*pi*.75,1.60,.12)):b.add(prism([(-w*.5,-.3),(w*.5,-.3),(w*.9,L*.62),(0,L),(-w*.9,L*.62)],.07),zc,False,(0,0,.52),(0,0,-q))
            b.add(sph(.17,18,10,.7),zl,True,(0,0,.58))
            for k in range(4):q=a+(k-1.5)*.42+pi;b.add(sph(.13,14,8),zl,True,(3.05*math.cos(q),3.05*math.sin(q),.16))
        else:
            b.add(lathe([(1.28,.0),(1.62,.0),(1.62,.42),(1.50,.50),(1.36,.50),(1.28,.42),(1.28,0)],64),zl,True);b.add(lathe(pro([(0,0),(.42,0),(.42,.44),(.22,.56),(0,.58)],3),32),zl,True);[b.add(tube([(.3*math.cos(q),.3*math.sin(q),.24),(1.34*math.cos(q),1.34*math.sin(q),.24)],[.10,.075],10),zl,True) for q in [k*pi/5 for k in range(10)]]
            for sg in(-1,1):
                for k in range(6):
                    L=2.75-.34*k;q=.62-.23*k;w=.27;Pp=[(0,-w*.5),(L*.55,-w*.72),(L*.92,-w*.40),(L,0),(L*.9,w*.5),(L*.5,w*.62),(0,w*.4)];V=[(sg*(1.18+px*math.cos(q)-py*math.sin(q)),.62-.26*k+px*math.sin(q)+py*math.cos(q)) for px,py in spl([(u,v,0) for u,v in Pp],4) for px,py in[(px,py)]] if 0 else [(sg*(1.18+t[0]*math.cos(q)-t[1]*math.sin(q)),.62-.26*k+t[0]*math.sin(q)+t[1]*math.cos(q)) for t in spl([(u,v,0) for u,v in Pp],4)];b.add(prism(V if sg>0 else V[::-1],.16),zl,False,(0,0,.12+.07*(5-k)))
        b.obj((x,y,.02),bevel=.03,seg=2)
        for k,(d,t) in enumerate(((3.9,2.45),(3.9,-2.45),(4.9,pi))):o=star2d(.40 if k<2 else .30,.18,zl,5,.44);o.location=(x+d*math.cos(a+t),y+d*math.sin(a+t),.05)
    return lambda:naroza(f)
def gw8(R,h,m,b,x,y,z,a=0.,w=None):
    """ośmioramienna gwiazda (dwa kwadraty) – motyw mozaik; w: druga, mniejsza gwiazda na wierzchu"""
    r=R*.7654;P=[((R if i%2==0 else r)*math.cos(a+i*pi/8),(R if i%2==0 else r)*math.sin(a+i*pi/8)) for i in range(16)];b.add(prism(P,h),m,False,(x,y,z))
    if w:gw8(R*.56,.07,w[0],b,x,y,z+h,a);b.add(sph(R*.17,16,8,.7),w[1],True,(x,y,z+h+.06))
def r_mozaika():
    """rama z mozaiki: szkliwione ośmioramienne gwiazdy (lazur i turkus) w piaskowcu, między złotymi listwami"""
    pi_=nm([(.3,'#8a6846'),(.7,'#c09a6c')],1.2,9,.85,.6,.08);bz=zloto('#ffd27a',.22);la=emalia('#143f8c',1.1);tu=emalia('#0f8f98',1.1);kr=emalia('#efe0c0');oc=emalia('#c8781e');rama(lista([(0,0),(0,.52),(.12,.64),(2.0,.64),(2.14,.50),(2.16,0)],3),pi_,gladko=False);listwa(bz,-.06,.22,.62,.18);listwa(bz,1.94,.22,.62,.18)
    n=26;d=(2*W_)/n
    for q in range(4):
        b=MB()
        for i in range(n):
            x=-W_+d*(i+.5);y=W_+1.05;gw8(.80,.10,(la,tu)[i%2],b,x,y,.62,0,(kr if i%2 else bz,(oc,tu)[i%2]))
            if i<n-1:xm=x+d/2;b.add(prism([(-.13,0),(0,-.34),(.13,0),(0,.34)],.09),oc,False,(xm,y,.62));[b.add(prism([(-.40,0),(0,-.22),(.40,0),(0,.16)] if g<0 else [(-.40,0),(0,-.16),(.40,0),(0,.22)],.08),kr,False,(xm,y+g*.60,.62)) for g in(-1,1)]
        b.obj((0,0,0),(0,0,q*pi/2),bevel=.035,seg=2)
    b=MB();[gw8(1.0,.13,la,b,a*(W_+1.02),c*(W_+1.02),.62,0,(bz,tu)) for a in(-1,1) for c in(-1,1)];b.obj(bevel=.04,seg=2)
def astrolabia():
    """astrolabium (do odczytywania gwiazd) i mozaikowy medalion, na przemian"""
    zl=zloto('#ffd27a',.18);z2=zloto('#d89a48',.28);la=emalia('#143f8c',1.1);tu=emalia('#12a0a8',1.15);kr=emalia('#efe0c0');cz=mat('#2a1c12',.6)
    def f(x,y,a,i):
        x+=.3*math.cos(a);y+=.3*math.sin(a);b=MB()
        if i%2==0:
            b.add(cyl(2.45,2.45,.16,72),emalia('#102a5a',1.0),False);b.add(lathe([(2.05,.1),(2.55,.1),(2.55,.46),(2.42,.54),(2.18,.54),(2.05,.46),(2.05,.1)],72),zl,True)
            for k in range(72):q=k*pi/36;L=.26 if k%6==0 else .13;b.add(box(.045,L,.04,0),cz,False,((2.30)*math.cos(q),(2.30)*math.sin(q),.54),(0,0,q+pi/2))
            b.add(torus(1.42,.075,56,10),zl,True,(0,.0,.30));b.add(torus(.86,.065,48,10),zl,True,(.32,.38,.32));b.add(torus(.40,.05,36,8),zl,True,(-.62,-.55,.32))      # rete: okrąg ekliptyki i wskazówki gwiazd
            for q,r0 in((.2,1.45),(1.1,1.5),(1.9,1.4),(2.7,1.5),(3.6,1.45),(4.4,1.4),(5.3,1.5)):
                c,s_=math.cos(q),math.sin(q);b.add(tube(spl([(r0*c,r0*s_,.32),((r0+.28)*math.cos(q+.12),(r0+.28)*math.sin(q+.12),.36),((r0+.52)*math.cos(q+.02),(r0+.52)*math.sin(q+.02),.32)],5),[.07]*4+[.05]*3+[.03]*4,8),zl,True)
            b.add(box(4.0,.20,.08,0),z2,False,(0,0,.44),(0,0,a+.5));b.add(sph(.24,20,10,.8),zl,True,(0,0,.52));o=star2d(.36,.10,zl,8,.5);o.location=(x,y,.72);ca,sa=math.cos(a),math.sin(a);b.add(torus(.42,.10,28,10),zl,True,(2.95*ca,2.95*sa,.26));b.add(sph(.20,14,8),zl,True,(2.58*ca,2.58*sa,.3))
        else:
            gw8(2.35,.20,zl,b,0,0,0,a);gw8(2.12,.16,la,b,0,0,.16,a);gw8(1.62,.12,zl,b,0,0,.30,a);gw8(1.44,.10,tu,b,0,0,.40,a);gw8(.92,.10,kr,b,0,0,.48,a);gw8(.62,.10,zl,b,0,0,.56,a);b.add(sph(.34,24,12,.7),tu,True,(0,0,.66));[b.add(sph(.13,14,8,.8),kr,True,(1.86*math.cos(a+k*pi/4),1.86*math.sin(a+k*pi/4),.34)) for k in range(8)]
        b.obj((x,y,.02),bevel=.02,seg=2)
        for k,(d,t) in enumerate(((3.9,2.45),(3.9,-2.45),(4.9,pi))):o=star2d(.40 if k<2 else .30,.18,zl,8,.5);o.location=(x+d*math.cos(a+t),y+d*math.sin(a+t),.05)
    return lambda:naroza(f)
def r_brzoza():
    """rama z ośnieżonych brzozowych żerdzi związanych tkaną, czerwoną krajką"""
    m=bpy.data.materials.new('brzoza');m.use_nodes=True;t=m.node_tree;b0=K._bsdf(m);N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord')
    def sz(sc,st,det=6):mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;L(tc.outputs['Object'],mp.inputs[0]);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;L(mp.outputs[0],n.inputs['Vector']);return n.outputs[0]
    r1=ramp(t,[(.3,'#cfc4b4'),(.6,'#f2ece0')]);L(sz(.6,(1,2,2)),r1.inputs[0]);r2=ramp(t,[(.60,(0,0,0)),(.66,(1,1,1))]);L(sz(1.1,(3.6,.75,.75),4),r2.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';L(r2.outputs[0],mx.inputs[0]);L(r1.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*H('#2a221e'),1);L(mx.outputs[2],b0.inputs['Base Color']);b0.inputs['Roughness'].default_value=.6
    sn=nm([(.3,'#d4e2f6'),(.7,'#f4f8ff')],.9,9,.8,.5,.16,Subsurface_Weight=.12,Subsurface_Scale=.3);cz=mat('#b32a2a',.9,Sheen_Weight=.4);bi=mat('#f0e6cc',.9);ni=mat('#1f4a86',.9);zo=mat('#e8a838',.9);rama([(0,0),(0,.3),(2.1,.3),(2.1,0)],mat('#1a1614',1));rs=np.random.RandomState(3)
    for q in range(4):
        for y,z,r in((W_+.52,.50,.50),(W_+1.58,.56,.55)):
            e=.95 if (q%2==0)==(y<W_+1) else 1.35;Pp=np.linspace(-W_-e-.7,W_+e+.7,90);one(tube([(x,y+.05*math.sin(x*.32+q*2),z+(.16 if q%2 else 0)) for x in Pp],[r*(1+.05*math.sin(x*.8+y)+.03*math.sin(x*2.3)) for x in Pp],20),m,(0,0,0),(0,0,q*pi/2))
        b=MB()
        for x in(-21,-14,-7,0,7,14,21):
            Q=lambda k:[(-.10+.02*k,.42),(.05,.98),(.55,1.24),(1.08,1.10),(1.60,1.34),(2.08,1.02),(2.24,.42)];sh=.16 if q%2 else 0
            for dx,w,mm in((-.66,.30,cz),(-.42,.12,zo),(-.24,.18,cz),(0,.24,ni),(.24,.18,cz),(.42,.12,zo),(.66,.30,cz)):
                P_=Q(0);V=np.array([(x+dx+g*w/2,W_+u,z+sh) for g in(-1,1) for u,z in P_]);k=len(P_);b.add((V,[(j,j+1,k+j+1,k+j) for j in range(k-1)]),mm,True)
            for u,z in((.30,1.17),(.82,1.22),(1.34,1.26),(1.84,1.24)):b.add(prism([(-.12,0),(0,-.17),(.12,0),(0,.17)],.04),bi,False,(x,W_+u,z+sh))
            for g in(-1,1):b.add(tube(spl([(x+g*.2,W_-.02,.55),(x+g*.45,W_-.45,.30),(x+g*.40,W_-.95,.10)],5),[.07]*8+[.12]*3,8),cz,True)
        b.obj((0,0,0),(0,0,q*pi/2))
    b=MB()
    for i in range(150):q=rs.randint(0,4)*pi/2;x=rs.uniform(-W_-1.6,W_+1.6);y=W_+rs.choice([.52,1.58,1.05],p=[.4,.4,.2])+rs.uniform(-.12,.12);k=rs.uniform(.25,.75);b.add(sph(1,16,8,.5),sn,True,(x*math.cos(q)-y*math.sin(q),x*math.sin(q)+y*math.cos(q),(1.02 if abs(y-W_-1.05)>.3 else .62)+(.16 if round(q/(pi/2))%2 else 0)),(0,0,q),(k*1.8,k*.50,k*.36))
    b.obj()
def kompasy():
    """kompas z kości i mosiądzu oraz srebrna śnieżynka, na przemian"""
    mo=zloto('#e8b868',.2);sr=mat('#dfeaf6',.16,.95);ko=mat('#f2ead8',.4,Coat_Weight=.5);cz=mat('#b8282a',.35,Coat_Weight=.6);gr=mat('#17324e',.35,Coat_Weight=.6)
    def f(x,y,a,i):
        x+=.3*math.cos(a);y+=.3*math.sin(a);b=MB()
        if i%2==0:
            b.add(lathe(pro([(0,0),(2.45,0),(2.52,.22),(2.36,.58),(2.14,.60),(2.05,.38),(0,.38)],4),72),mo,True);b.add(cyl(2.06,2.06,.05,64),ko,False,(0,0,.37))
            for k in range(36):q=k*pi/18;L=.30 if k%9==0 else .15;b.add(box(.05,L,.04,0),gr,False,(1.84*math.cos(q),1.84*math.sin(q),.42),(0,0,q+pi/2))
            for k in range(8):
                q=k*pi/4+pi/2;R=1.55 if k%2==0 else 1.0;w=.26 if k%2==0 else .20;c,s_=math.cos(q),math.sin(q)
                for g,mm in((-1,gr),(1,ko if k%2 else mo)):b.add((np.array([(0,0,.52),(R*c,R*s_,.44),(w*math.cos(q+g*pi/4)*1.2,w*math.sin(q+g*pi/4)*1.2,.46)]),[(0,1,2) if g>0 else (0,2,1)]),mm,False)
            q=pi/2-.42
            for g,mm in((1,cz),(-1,sr)):c,s_=g*math.cos(q),g*math.sin(q);b.add((np.array([(-.17*math.sin(q),.17*math.cos(q),.66),(1.72*c,1.72*s_,.66),(.17*math.sin(q),-.17*math.cos(q),.66),(0,0,.76)]),[(0,3,1),(1,3,2),(0,1,2)]),mm,False)
            b.add(sph(.20,18,10,.8),mo,True,(0,0,.74))
        else:
            for k in range(6):
                q=k*pi/3+pi/6;c,s_=math.cos(q),math.sin(q);b.add(tube([(0,0,.30),(2.55*c,2.55*s_,.24)],[.15,.085],10),sr,True);b.add(sph(.15,14,8),sr,True,(2.62*c,2.62*s_,.24))
                for r_,l in((.85,.62),(1.45,.86),(2.0,.52)):
                    for g in(-1,1):q2=q+g*pi/3;b.add(tube([(r_*c,r_*s_,.28),(r_*c+l*math.cos(q2),r_*s_+l*math.sin(q2),.24)],[.095,.05],8),sr,True);b.add(sph(.075,10,6),sr,True,(r_*c+l*math.cos(q2),r_*s_+l*math.sin(q2),.24))
            P=[(.62*math.cos(k*pi/3),.62*math.sin(k*pi/3)) for k in range(6)];b.add(prism(P,.46),sr,False,(0,0,.05));b.add(sph(.26,18,10,.8),mat('#6ad0ff',.08,0,Coat_Weight=1),True,(0,0,.52))
        b.obj((x,y,.02),bevel=.02,seg=2)
        for k,(d,t) in enumerate(((3.9,2.45),(3.9,-2.45),(4.9,pi))):o=star2d(.40 if k<2 else .30,.18,sr,4,.36);o.location=(x+d*math.cos(a+t),y+d*math.sin(a+t),.05)
    return lambda:naroza(f)
def r_korzenie(noc=False):
    """splecione, omszałe korzenie starych drzew"""
    def ko(m1,m2,mech):
        m=nm([(.28,m2),(.5,m1),(.8,'#8a7658')],.8,10,.92,1.,.16,0,(.35,2.2,2.2),1.2);t=m.node_tree;b=K._bsdf(m);N=t.nodes.new;L=t.links.new;g=N('ShaderNodeNewGeometry');sp=N('ShaderNodeSeparateXYZ');L(g.outputs['Normal'],sp.inputs[0]);tc=N('ShaderNodeTexCoord');no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.34;no.inputs['Detail'].default_value=8;L(tc.outputs['Object'],no.inputs['Vector']);ad=N('ShaderNodeMath');ad.operation='MULTIPLY';L(sp.outputs[2],ad.inputs[0]);L(no.outputs[0],ad.inputs[1]);mr=N('ShaderNodeMapRange');mr.inputs[1].default_value=.40;mr.inputs[2].default_value=.58;L(ad.outputs[0],mr.inputs[0]);old=b.inputs['Base Color'].links[0].from_socket;mx=N('ShaderNodeMix');mx.data_type='RGBA';L(mr.outputs[0],mx.inputs[0]);L(old,mx.inputs[6]);n2=N('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=3;r=ramp(t,[(.3,mech[0]),(.7,mech[1])]);L(tc.outputs['Object'],n2.inputs['Vector']);L(n2.outputs[0],r.inputs[0]);L(r.outputs[0],mx.inputs[7]);L(mx.outputs[2],b.inputs['Base Color']);return m
    ms=[ko('#4a4c50','#1c1f24',('#24463c','#5c9a86')),ko('#54565a','#22262c',('#20403a','#4f8c80')),ko('#3e4046','#181b20',('#2c5046','#6cae9a'))] if noc else [ko('#5e4a34','#2a1e12',('#3a5a1c','#86a83c')),ko('#6a5842','#30241a',('#34521e','#7a9a3a')),ko('#4e3c2a','#221810',('#4a6420','#96b04a'))];rama([(0,0),(0,.3),(2.1,.3),(2.1,0)],mat('#120d08',1));rs=np.random.RandomState(4)
    for q in range(4):
        for k in range(5):
            ph=k*1.257+q*.7;fr=.27+.05*(k%3);R_=[.66,.56,.50,.42,.34][k];xs=np.linspace(-W_-1.5,W_+1.5,150);one(tube([(x,W_+1.02+.58*math.sin(x*fr+ph)+.16*math.sin(x*1.1+k*2),.60+.42*math.cos(x*fr+ph)+.08*math.sin(x*1.7+k)) for x in xs],[R_*(1+.16*math.sin(x*.9+k*1.7)+.08*math.sin(x*2.3+q)) for x in xs],16),ms[(k+q)%3],(0,0,0),(0,0,q*pi/2))
        y=W_+.95;X,Y=-y*math.cos(q*pi/2)-y*math.sin(q*pi/2),-y*math.sin(q*pi/2)+y*math.cos(q*pi/2);b=MB()
        for k in range(6):t=k*1.047+q;b.add(tube(spl([(.2*math.cos(t),.2*math.sin(t),1.55),(1.0*math.cos(t+.5),1.0*math.sin(t+.5),1.5),(1.7*math.cos(t+1.1),1.7*math.sin(t+1.1),.95),(2.3*math.cos(t+1.35),2.3*math.sin(t+1.35),.2)],6),[.50*(1-i/24)+.10 for i in range(19)],12),ms[k%3])
        b.add(sph(1.05,28,14,.7),ms[q%3],True,(0,0,.95));b.obj((X,Y,0))
        C_=[(rs.uniform(-W_,W_),W_+1.0+rs.normal(0,.6),1.35+rs.uniform(0,.35)) for _ in range(34)];a=q*pi/2;liscie([(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z) for x,y,z in C_],.42,('#4f8a7c','#2f5f58') if noc else ('#c89a2a','#8a9a34'),q+20)
def sowy():
    """Stary Las nocą: sowa na omszałej gałęzi (lewy górny i prawy dolny róg), świecące grzyby w pozostałych"""
    def f(x,y,a,i):
        if i%2:return
        pi_=nm([(.3,'#5c5248'),(.7,'#9a8c7c')],2.2,6,.9,.35,.08,0,(2,.7,1));ja=nm([(.3,'#c4b6a0'),(.7,'#efe6d4')],2.6,6,.9,.3,.06,0,(2,.6,1));cz=mat('#0a0808',.12,Coat_Weight=1);dz=mat('#e8a830',.35);zl=mat('#ffb01e',.18,Emission_Color='#ff9a10',Emission_Strength=.9,Coat_Weight=1);sk=nm([(.3,'#3c342c'),(.7,'#6a5c4e')],2.4,6,.9,.4,.1,0,(1.6,.6,1))
        C_=[(x+U(-4.2,4.2),y-3.4+U(-.8,.7),.15+U(0,.3)) for _ in range(26)];liscie([c for c in C_ if abs(c[0])<26.2 and abs(c[1])<26.2],.8,('#2c6a5c','#4f9a86'),i)
        kz=nm([(.3,'#2c2a2a'),(.7,'#5a5450')],1.2,8,.9,.8,.15,0,(.5,2,2));one(tube(spl([(x-4.3,y-3.25,.5),(x-1.6,y-3.0,.72),(x+1.4,y-3.2,.72),(x+4.3,y-2.85,.45)],8),[.42+.1*math.sin(q*.9) for q in range(25)],12),kz)
        b=MB();b.add(sph(1,40,26),pi_,True,(0,-.55,.35),(0,0,0),(2.25,2.75,1.25));b.add(sph(1,40,24),ja,True,(0,-.85,.75),(0,0,0),(1.45,2.1,1.05));b.add(sph(1,40,26),pi_,True,(0,2.05,.6),(0,0,0),(2.2,1.85,1.35))
        for q in(-1,1):
            b.add(sph(1,30,20),sk,True,(q*2.0,-.85,.55),(0,0,-q*.16),(.62,2.35,.95));b.add(lathe([(0,0),(.62,0),(.30,.75),(0,1.35)],16),sk,True,(q*1.45,3.25,.75),(-pi/2,0,-q*.42),(1,.6,1))
            b.add(sph(1,40,20),ja,True,(q*.93,2.0,1.35),(0,0,0),(1.08,1.16,.62));b.add(sph(1,36,18),zl,True,(q*.93,2.02,1.86),(0,0,0),(.74,.74,.26));b.add(sph(1,30,16),cz,True,(q*.93,2.02,2.02),(0,0,0),(.42,.42,.20));b.add(sph(.11,12,8),mat('#ffffff',.1,Emission_Color='#ffffff',Emission_Strength=1.),True,(q*.93+.15,2.2,2.21))
            for t in(-.22,0,.22):b.add(tube([(q*.75+t,-2.75,.9),(q*.75+t*1.3,-3.05,1.28),(q*.75+t*1.4,-3.4,1.05)],[.15,.14,.06],8),dz)
        b.add(lathe([(0,0),(.36,0),(.20,.5),(0,.95)],14),dz,True,(0,1.62,1.85),(pi/2+.5,0,0),(1,.8,1))
        for r_ in range(5):   # ciemne kreski piór na piersi
            for c_ in range(-2+r_%2,3):
                X=c_*.55-(.27 if r_%2 else 0);Y=.55-r_*.62
                if abs(X)<1.25-.05*r_:b.add(sph(1,10,6),sk,True,(X,Y,1.78-.09*abs(r_-2)**1.6-.22*X*X),(0,0,0),(.11,.22,.05))
        b.obj((x,y-(.35 if y>0 else -.1),.15),(0,0,0),.95)
    g=grzyby(('#4ff0d0','#8affc0'),1.5,(1,3));return lambda:(naroza(f),g())
def zoledzie():
    """dębowe liście, żołędzie i muchomor – ściółka Starego Lasu"""
    def li(x,y,z,s,a,c):
        n=60;V=[(0,0,.10)];P=[]
        for k in range(n+1):
            t=k/n*2*pi;u=(1-math.cos(t))/2;w=.46*math.sin(pi*min(1,u*.98+.01))**.7*(1+.32*math.cos(u*22));P.append((s*(u*2-1)*1.25,s*w*(1 if t<pi else -1)*(.55+.75*u),.02+.16*s*(w/.46)*.35))
        V+=P;m=leaf(c[0],c[1],.15);b=MB();b.add((np.array(V),[(0,k+1,k+2) for k in range(n)]),m,True);b.add(tube([(-s*1.65,0,.02),(-s*.6,0,.12),(s*1.1,0,.10)],[s*.05,s*.04,s*.012],6),mat('#6a4a24',.7));return b.obj((x,y,z),(U(-.12,.12),U(-.12,.12),a))
    def f(x,y,a,i):
        kl=[('#c8862a','#a8641c'),('#8a8a2c','#6a7a28'),('#b0561e','#8a3e16'),('#5a7a2c','#3f5e22'),('#d8a83a','#b8862a')]
        for j,(d,t,r,s) in enumerate(((.4,0,2.3,2.0),(2.7,2.2,.6,1.75),(2.8,-2.2,-1.2,1.75),(4.3,2.85,2.9,1.35),(4.4,-2.8,-.4,1.35),(1.9,1.5,1.4,1.5),(1.9,-1.6,-2.2,1.5))):li(x+d*math.cos(a+t),y+d*math.sin(a+t),.10+.07*j,s,a+r,kl[(i+j)%5])
        zo=nm([(.3,'#8a5a20'),(.7,'#c89040')],.7,5,.3,.05,.02,0,(4,4,.5),Coat_Weight=.6);cz=nm([(.35,'#4a341c'),(.65,'#80643c')],3,4,.9,1.,.12)
        for d,t,r,s in((1.0,2.6,.7,1.05),(1.9,-2.7,-.5,.95)) if i%2 else((1.6,2.9,.9,1.05),):b=MB();b.add(lathe(pro([(0,-1.25),(.10,-1.18),(.42,-.9),(.55,-.4),(.54,.1),(.44,.35),(0,.4)],6),30),zo,True);b.add(lathe(pro([(.60,.02),(.68,.18),(.58,.52),(.30,.74),(0,.80)],6),30),cz,True);b.add(tube([(0,0,.75),(.05,0,1.05),(.16,0,1.35)],.08,8),cz);b.obj((x+d*math.cos(a+t),y+d*math.sin(a+t),1.05),(pi/2,0,a+r),s)
        if i%2==0:
            ob=mat('#b8301c',.25,Coat_Weight=.7);tr=mat('#f0e6d0',.6,Subsurface_Weight=.2);kr=mat('#f8f2e2',.8);bl=mat('#d8c8a4',.8)
            grzyb(x+.5,y-2.2,1.55,ob,tr,kr,bl,.10,1.2);grzyb(x-1.75,y-2.35,.98,ob,tr,kr,bl,.42,.9,.8,.3)
    return lambda:naroza(f)
def zrob(k):
    K.reset(sum(map(ord,k)));otoczenie(1.0);swiatla(.95);kamera(BOK);(g,r,o,l)=M[k]()
    one(rbox(2*W_+1.6,2*W_+1.6,.4,2.0,z=-.4),grunt(*g),smooth=False);r();o() if o else None;linie(l)
if __name__=='__main__':
    import argparse,time,traceback;a=argparse.ArgumentParser();a.add_argument('n',nargs='*');a.add_argument('-o',default='/tmp/plansze');a.add_argument('-w',type=int,default=700);a.add_argument('-s',type=int,default=12);a.add_argument('--skip',action='store_true');A=a.parse_args();os.makedirs(A.o,exist_ok=True)
    for k in A.n or M:
        p=f'{A.o}/{k}.png'
        if A.skip and os.path.exists(p):continue
        t=time.time()
        try:zrob(k);b=time.time()-t;zdjecie(A.w,A.s,p);print(k,f'{b:.0f}+{time.time()-t-b:.0f}s',flush=True)
        except Exception:print('BLAD',k);traceback.print_exc()
