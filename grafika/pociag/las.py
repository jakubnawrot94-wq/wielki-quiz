"""Las za oknem „Nocnego pociągu”: pasy krajobrazu renderowane osobno (rzut równoległy, przezroczyste tło), zawijane w poziomie bez szwu.
v/bin/python -W ignore grafika/pociag/las.py <katalog> [-s 24] [grzbiet] [las] [polana] [drzewa] [skarpa]      Potem zloz.py składa z nich arkusz kraj-pociag.webp."""
import sys,os,argparse,time;H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(H_))
import kit;from kit import *;from props import *
a=argparse.ArgumentParser();a.add_argument('out');a.add_argument('co',nargs='*');a.add_argument('-s',type=int,default=24);A=a.parse_args();os.makedirs(A.out,exist_ok=True)
def pf(x,P,o=4,s=0,k0=3):   # szum okresowy w x (okres P)
    t=0;n=0;am=1.
    for i in range(o):
        k=k0*2**i;g=np.random.RandomState(s*31+i).uniform(-1,1,k);u=(np.asarray(x,float)/P%1)*k;j=np.floor(u).astype(int);f=u-j;f=f*f*(3-2*f);t=t+am*(g[j%k]*(1-f)+g[(j+1)%k]*f);n+=am;am*=.5
    return t/n
# ---------------------------------------------------------------- drzewa
def igly(b,Q,m):b.quads(np.concatenate(Q),m)
def swierk(h=5.,seed=0,gest=1.,dol=.10,m=None,szer=.20,link=False,dr=1.):
    """świerk: piętra opadających gałęzi, na każdej gałązki z igłami; dr – drobność igieł (większa = drobniejsze, do drzew z bliska)"""
    r=np.random.RandomState(seed);m=m or leaf('#20382c','#3c5a44',.12);b=MB();b.add(tube([(0,0,0),(.01*h,0,h*.5),(0,0,h*1.02)],[h*.018,h*.010,.002],8),nm([(.3,'#2a2019'),(.7,'#4a3a2e')],4,6,.95,.6,.04));Q=[];n=int(17*gest+h*.7)
    for i in range(n):   # piętra: odstęp maleje ku górze
        f=(i/n)**.86;z0=h*(dol+(1-dol)*f);L=h*szer*(1-f)**.92*r.uniform(.86,1.10)+.004*h;k=int(6+6*(1-f))
        for j in range(k):
            a_=2*pi*(j+r.uniform(-.4,.4))/k+i*2.4;l=L*r.uniform(.70,1.12);ca,sa=math.cos(a_),math.sin(a_);z=z0+r.uniform(-.012,.012)*h;op=.42+.30*(1-f)+r.uniform(-.08,.08);st_=.020*h/dr;q=max(4,int(l/st_));t=np.linspace(.10,1,q);px=l*t
            c=np.stack([ca*px,sa*px,z-l*op*t+l*.34*t**2.6],-1);tl=np.minimum(.055*h,l*.42)*(1-t)**.65*(.75+.5*r.rand(q))+.006*h;side=np.array([-sa,ca,0]);out=np.array([ca,sa,0])
            for sg in(-1,1):
                for w_ in range(int(1+dr)):
                    u=w_/max(1,int(dr));e=c+(side*sg*(.86-.30*u)+out*(.50+.25*u))[None]*tl[:,None]+np.stack([0*t,0*t,-tl*(.30+.42*u)],-1);hw=(out*.0095*h/dr+np.array([0,0,.0035*h/dr]))[None];Q.append(np.stack([c-hw,c+hw,e+hw*.10,e-hw*.10],1))
            tip=c[-1:]+(out*.030*h+np.array([0,0,.004*h]))[None];Q.append(np.stack([c[-1:]-side*.006*h,c[-1:]+side*.006*h,tip+side*.001,tip-side*.001],1))
    igly(b,Q,m);return b.obj(link=link)
KORA=lambda:nm([(.3,'#332a24'),(.55,'#655446'),(.75,'#8c7864')],3.5,9,.95,.9,.09,0,(2.4,2.4,.5),.6)
def sosna(h=11.,seed=0,link=False):
    r=np.random.RandomState(seed);b=MB();P=[(r.uniform(-.05,.05)*k,0,h*k/6) for k in range(7)];b.add(tube(spl(P,6),[.24-.13*i/36 for i in range(37)],18),KORA());m=mat('#4a382c',.95)
    for i in range(16):
        z=h*r.uniform(.16,.8);a_=r.uniform(0,2*pi);l=r.uniform(.2,1.1);d=np.array([math.cos(a_),math.sin(a_),r.uniform(-.25,.35)]);p=np.array([0,0,z]);b.add(tube(spl([tuple(p),tuple(p+d*l*.5+[0,0,-.03]),tuple(p+d*l+[0,0,r.uniform(-.15,.1)])],4),[.035,.032,.028,.025,.02,.016,.012,.008,.004],6),m)
    return b.obj(link=link)
def sosna_cala(h=9.5,seed=0,link=False):
    """sosna z koroną: goły pień, w górnej części konary z kępami igieł"""
    r=np.random.RandomState(seed);b=MB();P=[(r.uniform(-.04,.04)*k,0,h*k/6) for k in range(7)];S=spl(P,6);b.add(tube(S,[.15-.115*i/36 for i in range(37)],14),KORA());m=mat('#5a4234',.95);ig=leaf('#263c30','#4a6248',.12);Q=[]
    for i in range(30):
        f=r.uniform(.50,1.) if i>5 else r.uniform(.30,.5);p=np.array(S[int(f*36)]);a_=r.uniform(0,2*pi);l=(1.75-1.25*max(0,f-.5)/.5)*r.uniform(.55,1.) if i>5 else r.uniform(.2,.6);d=np.array([math.cos(a_),math.sin(a_),r.uniform(.12,.55)]);e=p+d*l+[0,0,.10*l];b.add(tube(spl([tuple(p),tuple(p+d*l*.5-[0,0,.05]),tuple(e)],5),[.035*(1-.85*q/10) for q in range(11)],6),m)
        if i<=5:continue
        for k in range(5):
            c=p+(e-p)*r.uniform(.55,1.05)+r.normal(0,.16,3)*[1,1,.5]
            for q in range(70):
                v=r.normal(0,1,3);v[2]=abs(v[2])*.6+.1;v/=np.linalg.norm(v);w=np.cross(v,r.normal(0,1,3));w/=np.linalg.norm(w)+1e-6;L_=r.uniform(.13,.27);Q.append(np.array([[c-w*.010,c+w*.010,c+v*L_+w*.003,c+v*L_-w*.003]]))
    igly(b,Q,ig);return b.obj(link=link)
def brzoza(h=9.,seed=0,link=False):
    r=np.random.RandomState(seed);b=MB();bi=nm([(.36,'#1a1614'),(.42,'#d4d0c6'),(.7,'#f2efe6')],2.6,7,.75,.25,.02,0,(.35,.35,2.6),1.1);lean=r.uniform(-.06,.06);P=[(lean*h*(k/6)**1.6*2+r.uniform(-.04,.04),0,h*k/6) for k in range(7)];S=spl(P,6);b.add(tube(S,[.135-.085*i/36 for i in range(37)],16),bi);m=mat('#3a2e28',.9);lm=leaf('#5a6a3a','#8a944e',.3);Q=[]
    for i in range(46):
        k=int(r.uniform(.24,.98)*36);p=np.array(S[k]);a_=r.uniform(0,2*pi);l=r.uniform(.45,1.5)*(1.15-.5*k/36);d=np.array([math.cos(a_),math.sin(a_),r.uniform(.7,1.7)]);zw=r.uniform(.15,.6);j=lambda:r.normal(0,.05,3)*l
        c=spl([tuple(p),tuple(p+d*l*.42+j()),tuple(p+d*l*.78*np.array([1,1,.92])+j()),tuple(p+d*l*np.array([1.08,1.08,.80])+j()-[0,0,zw*.35*l])],5);n=len(c);b.add(tube(c,[.013*(1-.9*q/(n-1))+.002 for q in range(n)],5),m)
        for q in range(int(4+l*4)):     # zwisające witki z listkami
            u=np.array(c[r.randint(n//3,n)]);L_=r.uniform(.25,.85);w0=np.array([r.normal(0,.12),r.normal(0,.12),-1.]);t_=[tuple(u+w0*L_*x_+np.array([math.cos(a_),math.sin(a_),0])*.10*math.sin(x_*2.2)) for x_ in(0,.35,.7,1)];b.add(tube(t_,[.004,.0035,.003,.002],4,False),m)
            for _ in range(int(16*L_/.5)):
                e=np.array(t_[r.randint(0,4)])+w0*L_*r.uniform(-.15,.15)+r.normal(0,.028,3);s=r.uniform(.013,.028);v=r.normal(0,1,3);v/=np.linalg.norm(v);w=np.cross(v,[0,0,1.]);w/=np.linalg.norm(w)+1e-6;Q.append(np.array([[e-v*s,e+w*s*.6,e+v*s,e-w*s*.6]]))
    igly(b,Q,lm);return b.obj(link=link)
def krzak(s=1.,seed=0,link=False):
    r=np.random.RandomState(seed);b=MB();lm=leaf('#33452a','#66743c',.25);Q=[]
    for i in range(22):
        a_=r.uniform(0,2*pi);l=s*r.uniform(.5,1.1);d=np.array([math.cos(a_)*.6,math.sin(a_)*.6,1.]);p=d*l;b.add(tube([(0,0,0),tuple(p*.6),tuple(p)],[.018*s,.012*s,.004*s],5),mat('#3a2e26',.9))
        for q in range(46):
            e=p*r.uniform(.35,1.05)+r.normal(0,.13*s,3);z=r.uniform(.04,.085)*s;v=r.normal(0,1,3);v/=np.linalg.norm(v);w=np.cross(v,r.normal(0,1,3));w/=np.linalg.norm(w)+1e-6;Q.append(np.array([[e-v*z,e+w*z*.6,e+v*z,e-w*z*.6]]))
    igly(b,Q,lm);return b.obj(link=link)
def paproc(s=1.,seed=0,link=False):
    r=np.random.RandomState(seed);b=MB();Q=[]
    for i in range(11):
        a_=r.uniform(0,2*pi);l=s*r.uniform(.6,1.1);ca,sa=math.cos(a_),math.sin(a_);t=np.linspace(0,1,18);c=np.stack([ca*l*t*.85,sa*l*t*.85,l*(.95*t-.75*t*t)],-1);w=np.array([-sa,ca,0]);ln=.26*l*np.sin(pi*np.clip(t*.92+.06,0,1))**.8
        for sg in(-1,1):e=c+w[None]*sg*ln[:,None]+np.array([ca,sa,0])[None]*ln[:,None]*.45-np.array([0,0,1])[None]*ln[:,None]*.25;d=np.array([ca,sa,0])*.018*s;Q.append(np.stack([c-d,c+d,e+d*.2,e-d*.2],1))
    igly(b,Q,leaf('#2f4a26','#5c7a38',.3));return b.obj(link=link)
def trawa_(h=.5,seed=0):return tuft(h,26,('#4a5a30','#8a8c50'),.012,.22,seed,.6,False)
# ---------------------------------------------------------------- render pasa
def pas(n,W,Hh,ppu,z0,kad=False):
    import OpenEXR;S=kit.S;c=bpy.data.cameras.new('c');c.type='ORTHO';c.sensor_fit='HORIZONTAL';c.ortho_scale=W/ppu;c.clip_end=500;o=bpy.data.objects.new('c',c);kit.C.objects.link(o);o.location=(0,-60,z0+Hh/ppu/2);o.rotation_euler=(pi/2,0,0);S.camera=o
    kit.render(16,9,1,A.out+'/_p',dict(bloom=0));S.camera=o;S.render.film_transparent=True;S.cycles.samples=A.s;S.cycles.max_bounces=3;S.cycles.use_denoising=True;S.render.resolution_x=W;S.render.resolution_y=Hh;p=f'{A.out}/{n}.exr';S.render.filepath=p;t=time.time();fd=os.dup(1);dn=os.open('/dev/null',os.O_WRONLY);os.dup2(dn,1)
    try:bpy.ops.render.render(write_still=True)
    finally:os.dup2(fd,1)
    with OpenEXR.File(p,separate_channels=True) as f:ch={k:np.array(q.pixels) for k,q in f.channels().items()}
    g=lambda s:next(v for k,v in ch.items() if k.endswith(s));z=g(next(k for k in ch if 'epth' in k or k.endswith(('.Z','.V'))));np.savez_compressed(f'{A.out}/{n}.npz',a=np.stack([g('Combined.R'),g('Combined.G'),g('Combined.B'),g('Combined.A')],-1).astype(np.float16),z=np.minimum(z,1e4).astype(np.float32));os.remove(p);print(n,(W,Hh),round(time.time()-t),'s',flush=True)
def ksiezyc(e=2.2,cieple=0):
    sky([(0,'#7f96bc'),(1,'#33466e')],.9,1);sun(12,40,e*1.6,'#cfdcff',4);sun(-118,38,e*.75,'#a9bfe8',10)
    if cieple:   # światło z okien pociągu: od strony widza, nisko
        [area((x,-9,2.2),(x,0,.6),cieple,'#ffb45e',3) for x in np.linspace(-18,18,7)]
def grunt(P,fz,y0,y1,res,c1='#26331f',c2='#46543a'):
    nx=int(P*1.5/res)+1;ny=int((y1-y0)/res)+1;X,Y=np.meshgrid(np.linspace(-P*.75,P*.75,nx),np.linspace(y0,y1,ny));Z=fz(X,Y);V=np.stack([X,Y,Z],-1).reshape(-1,3);i=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel();F=np.stack([i,i+1,i+nx+1,i+nx],-1);d=bpy.data.meshes.new('g');d.from_pydata(V.tolist(),[],F.tolist());d.update();d.materials.append(nm([(.3,c1),(.7,c2)],2.2,8,.95,.6,.06,coords='World'));d.polygons.foreach_set('use_smooth',[True]*len(d.polygons));o=bpy.data.objects.new('g',d);kit.C.objects.link(o)
def sadz(protos,pts,P):
    """pts: (x,y,z,skala,obrót,który); kopia po drugiej stronie okresu, żeby pas się zawijał"""
    for x,y,z,s,r,k in pts:
        for dx in(-P,0,P):
            if abs(x+dx)<P*.5+6:inst(protos[k%len(protos)],(x+dx,y,z),0,s,(0,0,r))
R_=lambda s:np.random.RandomState(s)
def grzbiet():      # daleki, zalesiony grzbiet: 2400×140
    P=120.;ksiezyc(2.6);f=lambda X,Y:1.3+1.15*pf(X,P,4,3,3)+.10*pf(X,P,3,9,40)+np.asarray(Y)*.17;grunt(P,f,-1,17,.5);pr=[swierk(2.0,i,.8,.05) for i in range(4)];r=R_(1);pts=[(r.uniform(-P/2,P/2),r.uniform(-1,16)) for _ in range(2600)];pts=[(x,y,float(f(x,y))-.15,r.uniform(.55,.95),r.uniform(0,6),r.randint(4)) for x,y in pts];sadz(pr,pts,P);pas('grzbiet',2400,140,20,0)
def las():          # ściana lasu na wzgórzach: 2800×230
    P=70.;ksiezyc(2.4);f=lambda X,Y:.75+.55*pf(X,P,4,5,3)+np.asarray(Y)*.13;grunt(P,f,-2,14,.3);pr=[swierk(3.0,10+i,1.,.05) for i in range(5)]+[tree(2.6,('#3a4c30','#64744a'),seed=31+i,n=22,ls=.09,link=False) for i in range(2)];r=R_(2);pts=[]
    for _ in range(1500):
        x,y=r.uniform(-P/2,P/2),r.uniform(-1.6,13)
        if y<6 and pf(x,P,2,8,4)<-.12-.05*y:continue        # polany
        k=r.randint(5) if r.rand()<.86 else 5+r.randint(2);pts.append((x,y,float(f(x,y))-.1,r.uniform(.55,1.0),r.uniform(0,6),k))
    sadz(pr,pts,P);pas('las',2800,230,40,0)
def polana():       # bliższy las z polanami, leśniczówka z oświetlonymi oknami: 3200×350
    P=3200/60;ksiezyc(2.3);f=lambda X,Y:.55+.28*pf(X,P,4,6,3)+np.asarray(Y)*.10;grunt(P,f,-2,12,.2);pr=[swierk(4.6,20+i,1.1,.06) for i in range(6)]+[tree(3.8,('#3f5230','#6e7c4a'),seed=41+i,n=34,ls=.10,link=False) for i in range(2)]+[brzoza(4.6,50+i) for i in range(2)];r=R_(3);pts=[];DX=11.5
    def wolne(x,y):
        if abs(x-DX)<3.0 and y<5:return False
        if abs(x-DX)<4.6 and y<1.5:return False
        return y>7.5 or pf(x,P,2,12,5)>.10+.035*(6-y)
    for _ in range(620):
        x,y=r.uniform(-P/2,P/2),r.uniform(-1.4,11.5)
        if not wolne(x,y):continue
        u=r.rand();k=r.randint(6) if u<.78 else 6+r.randint(2) if u<.88 else 8+r.randint(2);pts.append((x,y,float(f(x,y))-.08,r.uniform(.50,1.0),r.uniform(0,6),k))
    sadz(pr,pts,P);random.seed(5);z=float(f(DX,2.2));o=house(1.75,1.35,.95,.85,'#6a4a32','#2a2422',2,1.,wc='#ffb85a',ws=7,chim=True);o.location=(DX,2.2,z-.05);o.rotation_euler=(0,0,.22);pt((DX-.1,1.0,z+.5),26,'#ffb050',.1)
    pl=MB();mw=mat('#4a3a2c',.9)
    for i in range(30):x=DX-3.4+i*.235;pl.add(cyl(.018,.016,.36,6),mw,True,(x,-.1,float(f(x,-.1))-.03))
    for h in(.14,.27):pl.add(tube([(DX-3.4+i*.235,-.1,float(f(DX-3.4+i*.235,-.1))+h) for i in range(30)],.011,5),mw)
    pl.obj();gr=[trawa_(.34,i) for i in range(3)];q=[(r.uniform(-P/2,P/2),r.uniform(-1.9,4)) for _ in range(1300)];sadz(gr,[(x,y,float(f(x,y))-.02,r.uniform(.5,1.1),r.uniform(0,6),r.randint(3)) for x,y in q],P);pas('polana',3200,450,60,0)
def drzewa():       # pojedyncze drzewa tuż przy torach: 8 × (400×560), dół oświetlony z okien
    L=[lambda:[(swierk(8.6,60,1.5,.03,szer=.23,link=True,dr=2),0,1.)],lambda:[(sosna(11,3,True),-.55,1.),(sosna(11,4,True),.75,.82),(swierk(2.6,63,1.2,.03,link=True),.1,1.)],lambda:[(brzoza(9.6,2,True),-.3,1.),(brzoza(8.6,5,True),.85,.8)],lambda:[(swierk(6.6,66,1.4,.03,link=True,dr=2),-.5,1.),(swierk(4.2,67,1.3,.03,link=True,dr=1.5),1.35,1.)],
       lambda:[(sosna(11,8,True),.1,1.12),(krzak(1.5,2,True),-1.2,1.)],lambda:[(brzoza(9.2,9,True),.5,1.),(swierk(3.8,68,1.3,.03,link=True,dr=1.5),-1.0,1.)],lambda:[(swierk(9.8,69,1.5,.03,szer=.21,link=True,dr=2),.2,1.)],lambda:[(sosna(11,12,True),-.9,.9),(brzoza(8.8,13,True),.9,.9),(krzak(1.2,4,True),0,1.)]]
    for i,fn in enumerate(L):
        kit.reset(100+i);ksiezyc(1.9,130)
        for o,x,s in fn():o.location=(x,0,0);o.scale=(s,)*3;o.rotation_euler=(0,0,i*1.3)
        for q in range(7):r=R_(i*7+q);k=paproc(r.uniform(.5,.9),i*9+q,True) if q%2 else trawa_(.55,q);k.name='x';kit.C.objects.link(k) if k.name not in kit.C.objects else None;k.location=(r.uniform(-2.4,2.4),r.uniform(-1,.6),-.02)
        pas(f'drzewo{i}',400,560,70,0)
def skarpa():       # skarpa przy torze: trawa, paprocie, krzaki w świetle okien: 2600×130
    P=2600/70;ksiezyc(1.2,170);f=lambda X,Y:.42+.10*pf(X,P,4,7,6)+np.asarray(Y)*.05;grunt(P,f,-2.5,3,.08,'#2c3420','#5a5a3a');r=R_(9);gr=[trawa_(.42,i) for i in range(5)];sadz(gr,[(x,y,float(f(x,y))-.02,r.uniform(.6,1.25),r.uniform(0,6),r.randint(5)) for x,y in zip(r.uniform(-P/2,P/2,2300),r.uniform(-2.2,2.6,2300))],P)
    pp=[paproc(.8,i) for i in range(4)]+[krzak(.85,20+i) for i in range(3)]+[swierk(1.25,80+i,1.2,.03) for i in range(2)];sadz(pp,[(x,y,float(f(x,y))-.03,r.uniform(.6,1.1),r.uniform(0,6),(r.randint(4) if r.rand()<.6 else 4+r.randint(3) if r.rand()<.75 else 7+r.randint(2))) for x,y in zip(r.uniform(-P/2,P/2,170),r.uniform(-1.8,2.4,170))],P);pas('skarpa',2600,150,70,0)
def cale():         # całe drzewa do widoku w perspektywie (korytarz): 10 × (400×800), 80 px na metr; księżyc z tyłu, dół oświetlony z okien
    S=[lambda:[(swierk(9.4,60,1.5,.04,szer=.215,link=True,dr=2),0,1.)],lambda:[(swierk(8.3,61,1.4,.05,szer=.20,link=True,dr=2),0,1.)],lambda:[(swierk(6.8,62,1.4,.03,szer=.21,link=True,dr=2),-.6,1.),(swierk(3.6,63,1.2,.03,link=True,dr=1.5),1.2,1.)],lambda:[(sosna_cala(9.5,3,True),0,1.)],lambda:[(sosna_cala(8.8,5,True),-.2,1.),(swierk(2.4,64,1.2,.03,link=True,dr=1.5),1.2,1.)],
       lambda:[(brzoza(9.3,2,True),0,1.)],lambda:[(brzoza(9.0,5,True),-.8,.95),(brzoza(7.8,7,True),.9,.95)],lambda:[(swierk(4.6,66,1.3,.02,link=True,dr=2),-.9,1.),(swierk(3.2,67,1.2,.02,link=True,dr=1.5),.9,1.),(swierk(2.1,68,1.1,.02,link=True,dr=1.5),-.0,1.)],lambda:[(swierk(9.7,69,1.6,.03,szer=.235,link=True,dr=2),0,1.)],lambda:[(tree(7.0,('#33482c','#65764a'),seed=48,n=110,ls=.075,link=True),-.7,.92)]]
    for i,fn in enumerate(S):
        kit.reset(200+i);ksiezyc(1.9,34)
        for o,x,s in fn():o.location=(x,0,0);o.scale=(s,)*3;o.rotation_euler=(0,0,i*1.7)
        pas(f'cale{i}',400,800,80,0)
def podszyt():      # krzaki, paprocie, trawa i małe świerczki przy samym torze: 8 × (300×170), 120 px na metr
    for i in range(8):
        kit.reset(300+i);ksiezyc(1.4,60);r=R_(70+i);L=[]
        if i in(0,3,6):L.append((krzak(1.0+.1*i/6,40+i,True),r.uniform(-.3,.3)))
        if i in(1,4,7,2):L+=[(paproc(r.uniform(.7,1.),50+i*3+q,True),r.uniform(-.8,.8)) for q in range(3)]
        if i==5:L.append((swierk(1.25,90,1.1,.02,link=True,dr=1.5),.1))
        for q in range(9):o=tuft(r.uniform(.3,.55),26,('#4a5a30','#8a8c50'),.010,.2,q+i*9,.6,True);L.append((o,r.uniform(-1.05,1.05)))
        for o,x in L:o.location=(x,r.uniform(-.3,.3),-.02)
        pas(f'podszyt{i}',300,170,120,0)
for n in A.co or ['grzbiet','las','polana','drzewa','skarpa']:kit.reset(sum(map(ord,n)));vars()[n]()
