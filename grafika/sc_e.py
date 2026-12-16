"""3.19.0: Grabow nad Prosna, Halloween, 11 listopada"""
from props import *
import tempfile
def texm(path,w,h,flip=False,rough=.8,**k):
    """obraz na plachcie: x 0..w, z 0..h (wspolrzedne obiektu); flip: z rosnie w dol"""
    m=mat('#ffffff',rough,0,'tex'+path,**k);m=m.copy();t=m.node_tree;b=K._bsdf(m);N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/w,1/h,1/h)
    s=N('ShaderNodeSeparateXYZ');c=N('ShaderNodeCombineXYZ');L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],s.inputs[0]);L(s.outputs[0],c.inputs[0])
    if flip:q=N('ShaderNodeMath');q.operation='SUBTRACT';q.inputs[0].default_value=1;L(s.outputs[2],q.inputs[1]);L(q.outputs[0],c.inputs[1])
    else:L(s.outputs[2],c.inputs[1])
    i=N('ShaderNodeTexImage');i.image=bpy.data.images.load(path,check_existing=True);i.extension='EXTEND';L(c.outputs[0],i.inputs[0]);L(i.outputs[0],b.inputs['Base Color']);return m
def flaga(x,y,z,w,h,ms,amp=.16,f=7,ph=0,rz=0,sc=1,droop=.12,nx=44,nz=16):
    """plachta od masztu: lokalnie x 0..w, z 0..h; ms = materialy pasow od gory"""
    b=MB();V=[];F={m:[] for m in ms};g=lambda u,v:(u*w*(1-.05*u),amp*(u**.75)*math.sin(u*f+ph+v*1.1)+.35*amp*u*math.sin(u*f*1.9+ph*2-v*2.3),v*h-droop*h*u*u+.04*h*u*math.sin(u*f+ph))
    for i in range(nx+1):
        for j in range(nz+1):V.append(g(i/nx,j/nz))
    for i in range(nx):
        for j in range(nz):k=i*(nz+1)+j;F[ms[min(len(ms)-1,int((1-(j+.5)/nz)*len(ms)))]].append((k,k+nz+1,k+nz+2,k+1))
    A=np.array(V);[b.add((A,fs),m) for m,fs in F.items()];return rr(b.obj((x,y,z),(0,0,rz),sc),'tkanina')
# ---------- Grabow nad Prosna
def dach(b,w,d,z0,rh,c,ov=.35,c2=None,hip=0):
    """dwuspadowy dach z rzedami dachowek, kalenica wzdluz x"""
    m=nm([(.3,c),(.7,c2 or tuple(x*.62 for x in col(c)))],3.5,6,.75,.3,.03);W=w+ov*2;nx=int(W/.085);rows=max(6,int(math.hypot(d/2+ov,rh)/.34));nv=rows*3
    for s in(-1,1):
        u=np.linspace(-1,1,nx+1);v=np.linspace(0,1,nv+1);X,Vv=np.meshgrid(u,v,indexing='ij');fr=(Vv*rows)%1;fr=np.where(np.isclose(Vv,1),1,fr);dz=.045*np.abs(np.sin(X*W/2*pi/.30))+.05*(1-fr);xx=X*(W/2)*(1-hip*Vv);yy=s*(d/2+ov)*(1-Vv);zz=z0-ov*rh/(d/2)*(1-Vv)+rh*Vv+dz-.03*np.sin((X+1)*pi/2)*rh*.2
        P=np.stack([xx,yy,zz],-1).reshape(-1,3);i=np.arange(nx*(nv+1)).reshape(nx,nv+1)[:,:-1].ravel();q=[(a,a+nv+1,a+nv+2,a+1) if s<0 else (a,a+1,a+nv+2,a+nv+1) for a in i];b.add((P,q),m)
    if hip:
        for s in(-1,1):V=[(s*W/2,-d/2-ov,z0-ov*rh/(d/2)),(s*W/2,d/2+ov,z0-ov*rh/(d/2)),(s*W/2*(1-hip),0,z0+rh)];b.add((np.array(V),[(0,1,2)]),m,False)
    b.add(tube([(-W/2*(1-hip),0,z0+rh+.04),(0,0,z0+rh),(W/2*(1-hip),0,z0+rh+.04)],.1,8),m);return m
def szyba():return mat('#16222e',.06,0,Specular_IOR_Level=.8)
def okno(b,x,y,z,w=.8,h=1.3,t='#f2efe6',gz=1,kr='#ffffff'):
    tm=mat(t,.7);f=mat(kr,.5);b.add(box(w+.26,.08,h+.26),tm,False,(x,y-.04,z));b.add(box(w,.1,h),szyba(),False,(x,y-.045,z));b.add(box(w+.4,.2,.08),tm,False,(x,y-.08,z-h/2-.14))
    if gz:b.add(box(w+.42,.18,.1),tm,False,(x,y-.07,z+h/2+.2))
    for q in(-w/2+.03,0,w/2-.03):b.add(box(.06,.13,h),f,False,(x+q,y-.05,z))
    for q in(-h/2+.03,h*.18,h/2-.03):b.add(box(w,.13,.06),f,False,(x,y-.05,z+q))
def drzwi(b,x,y,w=1.0,h=2.1,c='#4a2c1a'):b.add(box(w+.3,.1,h+.2,0),mat('#e6e0d2',.7),False,(x,y-.03,0));b.add(box(w,.14,h,0),mat(c,.5),False,(x,y-.04,0));b.add(box(w*.7,.16,h*.28),szyba(),False,(x,y-.045,h*.78))
def tynk(c):return nm([(.3,c),(.7,tuple(x*.86 for x in col(c)))],1.2,7,.9,.25,.02)
def kam(x,y,rz,w,h,d,wall,roof,rh,n,fl=2,trim='#f2efe6',typ='',door=None,low='#8a8478',win_h=1.25):
    """kamienica / dom przy rynku"""
    b=MB();wm=tynk(wall);tm=mat(trim,.7);y0=-d/2;b.add(box(w,d,h,0),wm,False);b.add(box(w+.08,d+.08,.5,0),mat(low,.85),False)
    H_=h/fl
    for f in range(1,fl+1):
        g=.14 if f<fl else .3;b.add(box(w+g,d+g,.14,f*H_-.14),tm,False)
        if f==fl:b.add(box(w+.16,d+.16,.12,f*H_-.34),tm,False)
    dr=n//2 if door is None else door
    for f in range(fl):
        for i in range(n):
            xx=-w/2+w*(i+.5)/n
            if f==0 and i==dr:drzwi(b,xx,y0);continue
            okno(b,xx,y0,f*H_+H_*.52,min(.95,w/n*.5),min(win_h,H_*.46),trim,f)
    for s in(-1,1):
        for f in range(fl):b.add(box(.1,.8,1.2),szyba(),False,(s*(w/2),0,f*H_+H_*.52))
    if rh:
        hip=.34 if typ=='hip' else 0;m=dach(b,w,d,h,rh,roof,.35,hip=hip)
        if not hip:
            for s in(-1,1):b.add((np.array([(s*w/2,-d/2,h),(s*w/2,d/2,h),(s*w/2,0,h+rh*.98)]),[(0,1,2)]),wm,False)
        b.add(box(.55,.55,1.1,h+rh*.62),nm([(.3,'#7a3e2c'),(.7,'#95543e')],5,4,.9,.4),False,(w*.27,d*.14,0))
    if typ=='okap':  # lukowa facjata
        P=[(-1.5,0),(1.5,0),(1.5,1.0)]+[(1.5*math.cos(a),1.0+.9*math.sin(a)) for a in np.linspace(0,pi,18)]+[(-1.5,1.0)];V,F=prism(P,1.6,-.8);b.add((V,F),wm,False,(0,y0+.7,h+.1),(pi/2,0,0));okno(b,0,y0-.12,h+1.1,1.1,.95,trim,0)
    if typ=='facjata':
        P=[(-2,0),(2,0),(2,1.6),(0,3.3),(-2,1.6)];V,F=prism(P,2.6,-1.3);b.add((V,F),wm,False,(0,y0+1.2,h-.1),(pi/2,0,0));b.add(box(2.6,.9,.12,h+.02),tm,False,(0,y0-.42,0));[b.add(cyl(.025,.025,.85,6),mat('#20242a',.4,.6),True,(q,y0-.82,h+.1)) for q in np.linspace(-1.25,1.25,12)];b.add(box(2.6,.06,.06,h+.95),mat('#20242a',.4,.6),False,(0,y0-.82,0));okno(b,-.6,y0-.1,h+1.15,.75,1.2,trim,0);okno(b,.6,y0-.1,h+1.15,.75,1.2,trim,0)
        for s in(-1,1):V=[(s*2.25,y0-.35,h+1.35),(0,y0-.35,h+3.45),(0,y0+3.2,h+3.45),(s*2.25,y0+2.0,h+1.35)];b.add((np.array(V),[(0,1,2,3)]),mat(roof,.8),False)
    if typ=='szczyt':  # falista attyka
        w2=w/2+.1;L_=[(-w2,0),(w2,0),(w2,.55),(w2*.80,.62)]+[(w2*(.80-.26*t),.62+1.0*t**1.8) for t in np.linspace(.1,1,8)]+[(w2*.5,1.85)]+[(w2*.5*math.cos(a),1.9+1.25*math.sin(a)) for a in np.linspace(.1,pi-.1,20)];L_+=[(-w2*.5,1.85)]+[(-w2*(.80-.26*t),.62+1.0*t**1.8) for t in np.linspace(1,.1,8)]+[(-w2*.80,.62),(-w2,.55)]
        V,F=prism(L_,.45,-.22);b.add((V,F),wm,False,(0,y0+.2,h),(pi/2,0,0));top=[(a,c) for a,c in L_[3:-1]];b.add(tube([(a,y0-.03,h+c+.03) for a,c in top],.1,7),tm)
        for q in(-.42,.42):b.add(box(.42,.1,.95),szyba(),False,(q,y0-.06,h+1.55));b.add(sph(.21,14,8,1),szyba(),True,(q,y0+.06,h+2.02))
        for q in np.linspace(-w/2+.2,w/2-.2,n+1):b.add(box(.22,.16,h-.6,.5),tm,False,(q,y0-.03,0))
    if typ=='helm':  # narozny wykusz z helmem
        b.add(box(2.1,1.0,h-H_*.9,H_*.95),wm,False,(0,y0-.35,0));b.add(box(2.4,1.2,.16,h),tm,False,(0,y0-.35,0));okno(b,0,y0-.85,h-H_*.45,1.0,1.4,trim,1);b.add(box(2.1,1.0,1.1,h),wm,False,(0,y0-.35,0));b.add(box(2.4,1.2,.14,h+1.1),tm,False,(0,y0-.35,0));b.add(lathe(pro([(1.25,0),(1.3,.1),(1.12,.5),(.8,.85),(.36,1.1),(.26,1.25),(.3,1.4),(.1,1.75),(.03,2.4),(0,2.6)],5),28),mat('#8d969c',.45,.5),True,(0,y0-.35,h+1.24));b.add(cyl(.02,.01,.8,6),mat('#8d969c',.4,.6),True,(0,y0-.35,h+3.7));b.add(sph(.1,10,8),GOLD(),True,(0,y0-.35,h+3.9))
        for q in np.linspace(-w/2+.5,w/2-.5,10):b.add(box(.18,.3,.16,h+.12),tm,False,(q,y0,0)) if abs(q)>1.4 else None
    return b.obj((x,y,0),(0,0,rz),bevel=.0)
def wieza(x,y,s=1,rz=.35,h=13):
    """wieza kosciola: bialy czworobok, zegar, cebulasty helm z latarnia"""
    b=MB();W=tynk('#efe9da');t=mat('#d8d0bd',.8);cu=nm([(.3,'#6f8f93'),(.7,'#8fa9ab')],2,6,.5,.2,.02,.35);b.add(box(4,4,h,0),W,False)
    for z in(h*.45,h*.72,h-.25):b.add(box(4.4,4.4,.28,z),t,False)
    for q in(-1,1):
        for r in(-1,1):b.add(box(.5,.5,h,0),t,False,(q*1.85,r*1.85,0))
    for a in(0,pi/2,-pi/2):
        c_,s_=math.cos(a),math.sin(a)
        for z,hh in((h*.58,1.5),(h*.86,1.9)):
            V,F=prism([(-.5,0),(.5,0),(.5,hh*.7)]+[(.5*math.cos(k),hh*.7+.5*math.sin(k)) for k in np.linspace(0,pi,12)]+[(-.5,hh*.7)],.2,-.1);P=T((V,F),(0,-2.02,z-hh*.5),(pi/2,0,0))[0];P=np.stack([P[:,0]*c_-P[:,1]*s_,P[:,0]*s_+P[:,1]*c_,P[:,2]],-1);b.add((P,F),mat('#2a2622',.8),False)
    b.add(lathe(pro([(2.9,0),(2.85,.25),(2.2,.6),(2.15,1.0),(2.45,1.7),(2.2,2.6),(1.35,3.3),(.95,3.7),(.95,3.85),(1.05,3.95)],6),40),cu,True,(0,0,h));b.add(lathe([(0,0),(.95,0),(.95,.12),(0,.12)],20),cu,False,(0,0,h+3.95))
    for i in range(8):a=2*pi*i/8;b.add(cyl(.1,.1,1.5,8),W,True,(.78*math.cos(a),.78*math.sin(a),h+4.0))
    b.add(lathe(pro([(1.1,0),(1.05,.15),(.75,.35),(.85,.75),(.7,1.15),(.25,1.5),(.12,1.9),(.06,3.1),(0,3.3)],6),28),cu,True,(0,0,h+5.45));b.add(sph(.2,14,10),GOLD(),True,(0,0,h+8.75));b.add(box(.07,.07,1.3,0),GOLD(),False,(0,0,h+8.8));b.add(box(.75,.07,.07),GOLD(),False,(0,0,h+9.65));return b.obj((x,y,0),(0,0,rz),s)
def latarnia(x,y,s=1,rz=0,h=4.3):
    """czarna latarnia z pastoralem"""
    k=mat('#101315',.35,.7);b=MB();b.add(lathe(pro([(0,0),(.2,0),(.2,.12),(.13,.22),(.15,.6),(.1,.8),(.06,1.0),(.05,h*.72),(.075,h*.73),(.045,h*.75),(.035,h),(0,h)],4),16),k)
    P=[(0,0,h-.1)]+[(.42-.42*math.cos(a),0,h+.42*math.sin(a)) for a in np.linspace(0,pi*1.0,14)]+[(.84,0,h-.18)];b.add(tube(P,.034,8),k);b.add(tube([(.02,0,h-.75),(.16,0,h-.35),(.36,0,h-.12),(.5,0,h-.2),(.44,0,h-.36),(.34,0,h-.3)],.018,6),k)
    b.add(lathe(pro([(.05,.2),(.09,.12),(.22,.02),(.3,-.14),(.31,-.18),(.28,-.17),(0,-.12)],4),22),k,True,(.84,0,h-.32));b.add(sph(.19,20,12,.95),mat('#fbf8ee',.25,Subsurface_Weight=.4,Emission_Color='#fff4d8',Emission_Strength=.35),True,(.84,0,h-.55));return b.obj((x,y,0),(0,0,rz),s)
def lawka(x,y,rz,s=1):
    b=MB();w=wood('#c4662a','#8a3e16',.4,.3);k=mat('#15181a',.4,.7)
    for q in range(5):b.add(box(1.8,.085,.045,.45),w,False,(0,-.2+q*.105,0))
    for q in range(4):b.add(box(1.8,.045,.085,.56+q*.115),w,False,(0,.27+q*.035,0))
    for q in(-.72,.72):b.add(tube(spl([(q,-.28,0),(q,-.22,.42),(q,.2,.43),(q,.28,.6),(q,.42,1.02)],5),.028,7),k);b.add(tube(spl([(q,.36,0),(q,.22,.2),(q,.2,.43)],4),.028,7),k);b.add(tube(spl([(q,-.24,.43),(q,-.28,.68),(q,.1,.7),(q,.3,.68)],5),.02,6),k)
    return b.obj((x,y,0),(0,0,rz),s,bevel=.008)
def krzew(x,y,s=1,c=('#2f5f22','#5d9038'),kw=None,n=2600,sq=(1,1,.85),kn=120,kr=.07,seed=0):
    """okragly krzew; kw = kolor kwiatow"""
    rs=np.random.RandomState(seed+int(abs(x)*31)%97);d=rs.normal(0,1,(n,3));d/=np.linalg.norm(d,axis=1)[:,None];r=rs.uniform(.72,1.04,(n,1));p=d*r*np.array(sq);p[:,2]=np.maximum(p[:,2]+sq[2]*.82,.02);a=rs.normal(0,1,(n,3))*.7+d;D,u,v=basis(a);q=.055*rs.uniform(.7,1.4,(n,1))/max(.5,s)**.5;b=MB();b.quads(np.stack([p-u*q*.7,p-v*q*1.2,p+u*q*.7,p+v*q*1.2],1),leaf(*c,tr=.3));b.add(sph(.8,24,14),mat(tuple(x*.45 for x in col(c[0])),.95),True,(0,0,sq[2]*.82),sc=sq)
    if kw:
        m=[leaf(k,k2,.25) for k,k2 in kw];d=rs.normal(0,1,(kn,3));d[:,2]=np.abs(d[:,2])*.9-.25;d[:,1]=-np.abs(d[:,1])*.8+.2*d[:,1];d/=np.linalg.norm(d,axis=1)[:,None]
        for i,e in enumerate(d):
            c0=e*np.array(sq)*1.04+np.array([0,0,sq[2]*.82]);D,u,v=basis(e[None]);u,v=u[0],v[0];Q=[]
            for k in range(3):
                for j in range(6):a=2*pi*(j+k*.5)/6;g=u*math.cos(a)+v*math.sin(a);h=-u*math.sin(a)+v*math.cos(a);R_=kr*(1-.28*k);c1=c0+e*.018*k;Q.append([c1+g*R_*.1,c1+g*R_*.7-h*R_*.45,c1+g*R_*1.05+e*.02*k,c1+g*R_*.7+h*R_*.45])
            b.quads(np.array(Q),m[i%len(m)])
    return rr(b.obj((x,y,0),sc=s),'drzewo')
def fontanna(x,y,s=1):
    """bialy okragly basen z granitowa kula i strumieniami"""
    b=MB();W=nm([(.3,'#dcdad2'),(.7,'#f6f4ee')],1.2,7,.6,.15,.02);b.add(lathe([(2.0,0),(2.1,0),(2.1,.12),(2.0,.16),(2.0,.62),(2.12,.66),(2.12,.78),(1.72,.78),(1.72,.4)],72),W,False);b.add(lathe(pro([(.0,.3),(.34,.3),(.3,.5),(.22,.62),(.3,.85),(.0,.88)],4),28),W);b.obj((x,y,0),sc=s,bevel=.015)
    one(sph(.42,40,24),nm([(.35,'#c9c6c0'),(.65,'#efede8')],3,8,.3,.1,.01,Coat_Weight=.4),(x,y,1.24*s),sc=s);one(lathe([(0,.56),(1.75,.56)],60),water('#3f8fa0',.05,3,.5,.06),(x,y,0),sc=s);wd=fade('#f4fbff',1.15,2,((0,.75),(.6,.75),(1,.55)),.25,9);q=MB();rs=np.random.RandomState(5)
    for i in range(20):
        a=2*pi*i/20;P=[]
        for t in np.linspace(0,1,12):r=1.6-1.12*t;P.append((r*math.cos(a),r*math.sin(a),.58+2.2*t*(1-t)*1.35))
        q.add(tube(P,[.016+.02*t for t in np.linspace(0,1,12)],6),wd)
    for i in range(420):a=rs.uniform(0,2*pi);r=abs(rs.normal(.5,.16));q.add(sph(rs.uniform(.008,.02),6,4),wd,True,(r*math.cos(a),r*math.sin(a),.6+abs(rs.normal(0,.12))))
    o=q.obj((x,y,0),sc=s);o.visible_shadow=False;rr(o,'woda')
def choragiew_herb(x,y,s=1,rz=0,w=1.12,h=1.52,top=3.55):
    """herb na poprzeczce latarni; lokalnie z w dol, zeby falowal dol plachty"""
    import herb,cv2
    p=tempfile.gettempdir()+'/herb_grabow.png';cv2.imwrite(p,herb.rysuj());m=texm(p,w,h,True,.75,Sheen_Weight=.25);V=[];F=[];nx,nz=26,34
    for i in range(nx+1):
        for j in range(nz+1):u,v=i/nx,j/nz;V.append((u*w,.05*v*math.sin(u*6.5+v*2.2)+.03*v*v*math.sin(v*7),v*h))
    for i in range(nx):
        for j in range(nz):k=i*(nz+1)+j;F.append((k,k+1,k+nz+2,k+nz+1))
    o=one((np.array(V),F),m);o.matrix_world=Matrix.Translation((x,y,top*s))@Matrix.Rotation(rz,4,'Z')@Matrix.Diagonal((s,s,-s,1));rr(o,'drzewo')
    b=MB();k=mat('#101315',.35,.7);b.add(tube([(-.14,0,.03),(w+.06,0,.03)],.022,8),k);b.add(sph(.045,10,8),k,True,(w+.08,0,.03));b.obj((x,y,top*s),(0,0,rz),s)
def kostka_br(path_pts,w,c=('#a8a6a0','#c6c4bd'),edge='#5a5c5e',z=.02):
    """sciezka z szarej kostki z ciemnymi pasami"""
    P=np.array(path_pts,float);m=[nm([(.3,c[0]),(.7,c[1])],3,6,.8,.3,.02,coords='World'),nm([(.3,'#908e88'),(.7,'#b2b0a8')],3,6,.8,.3,.02,coords='World')];e=mat(edge,.8);b=MB();L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(L[-1]/.31);rs=np.random.RandomState(3)
    for i in range(n):
        s=(i+.5)*.31;p=np.array([np.interp(s,L,P[:,0]),np.interp(s,L,P[:,1])]);q=np.array([np.interp(s+.1,L,P[:,0]),np.interp(s+.1,L,P[:,1])]);d=q-p;a=math.atan2(d[1],d[0]);nrm=np.array([-math.sin(a),math.cos(a)]);k=int(w/.2)
        for j in range(k):
            t=(j+.5)/k*w-w/2;o=.5*.31*(j%2) if 0 else 0;pp=p+nrm*t;b.add(box(.298,w/k-.012,.05,z),e if abs(abs(t)-w*.36)<w/k*.75 else m[rs.randint(2)],False,(pp[0],pp[1],rs.uniform(0,.006)),(0,0,a))
    b.obj(bevel=.008,seg=1)
def s_grabow():
    cam_land(4.2,16,20);sky([(0,'#cfe8f6'),(.07,'#9fd0f2'),(.25,'#5aa8e8'),(1,'#2468bc')],1,1.12,clouds=[(.62,'#ffffff',.5)]);sun(-42,40,4.3,'#ffeccb',1.2)
    plane(nm([(.35,'#3f6a1e'),(.65,'#5c8a2c')],.6,8,.95,.5,.05,coords='World'),200);fx,fy=at(1072,318)
    S1=spl([at(560,1060),at(690,820),at(800,620),at(935,440),(fx-1.5,fy-3.0)],10);S2=[(fx+1.8,fy-1.2),(fx+9,fy-5.5),(fx+20,fy-9)];S3=[(fx-2.2,fy+.3),(fx-12,fy+2.5),(fx-30,fy+4.5)]
    for q in(S1,S2,S3):kostka_br([tuple(v) for v in q],1.9)
    b=MB();cm=nm([(.3,'#a8a6a0'),(.7,'#c6c4bd')],3,6,.8,.3,.02,coords='World')
    for r in np.arange(2.15,3.5,.22):
        n=int(2*pi*r/.3);[b.add(box(.21,2*pi*r/n-.012,.05,.02),mat('#5a5c5e',.8) if abs(r-3.25)<.1 else cm,False,(fx+r*math.cos(2*pi*i/n),fy+r*math.sin(2*pi*i/n),0),(0,0,2*pi*i/n)) for i in range(n)]
    b.obj()
    def poza(x,y):
        if math.hypot(x-fx,y-fy)<3.7 or y>26:return True
        for q in(S1,S2,S3):
            for (x0,y0),(x1,y1) in zip(q[:-1],q[1:]):
                dx,dy=x1-x0,y1-y0;t=max(0,min(1,((x-x0)*dx+(y-y0)*dy)/(dx*dx+dy*dy)))
                if math.hypot(x-x0-t*dx,y-y0-t*dy)<1.08:return True
        return False
    grass((-26,26,-5.6,25),30000,.13,('#4a7d22','#86b040'),None,poza,3,.014,.5,(.7,1.2),.12,16);flowers((-14,14,-5,14),520,[('daisy','#ffffff','#f2b705',.2)],None,poza,(.38,.62))
    # jezdnia i zabudowa rynku
    one((np.array([(-60,26.2,.02),(60,26.2,.02),(60,30.5,.02),(-60,30.5,.02)],float),[(0,1,2,3)]),nm([(.3,'#4e5052'),(.7,'#66686a')],1,8,.9,.2,.02,coords='World'),smooth=False);one((np.array([(-60,30.5,.08),(60,30.5,.08),(60,33,.08),(-60,33,.08)],float),[(0,1,2,3)]),cm,smooth=False);Y=35.5
    kam(-38.5,Y+.6,.10,9,3.4,6,'#e9dfc4','#c2561f',3.2,4,1,win_h=1.2);kam(-29.3,Y,.05,8.4,7.2,6,'#f1ead8','#8a3a22',0,5,2,typ='szczyt');kam(-20.2,Y,.02,8.6,7.0,6,'#e8dcc0','#6a6e70',0,5,2,typ='helm');kam(-11.6,Y,0,7.8,6.6,6,'#f6f2e6','#a8321f',3.2,4,2,typ='okap')
    kam(-3.2,Y,0,8.2,6.9,6,'#e7b9b0','#5a4a44',.9,5,2,trim='#f7efe8',typ='hip');kam(9.0,Y,0,14.6,6.2,6.4,'#f0e2b4','#a5341f',3.8,7,2,trim='#b4563a',typ='okap',low='#9a5a40');kam(21.8,Y+.3,-.02,9.4,3.5,6,'#f4efe2','#cc5f22',3.4,4,1);kam(31.8,Y,-.06,9.2,4.3,6.4,'#f3f1ea','#b5421f',3.9,4,1,typ='facjata',low='#8a8478');kam(42,Y+.5,-.1,9,7,6,'#e9dcb6','#63686a',2.2,4,2,typ='hip')
    kam(-31.5,20,1.18,10,3.4,6,'#f2e7c8','#c75a20',3.3,4,1);kam(-30,8.5,1.35,9,6.6,6,'#dfe6d0','#8a3a22',3,4,2);kam(32.5,20.5,-1.15,10,6.4,6,'#ecd9a8','#a8381f',3,5,2);kam(31,9,-1.35,10,3.5,6,'#f5f0e4','#c9601f',3.3,4,1)
    wieza(-24.5,60,.80,.3,14);kam(-33.5,62,.3,15,7.6,9,'#eee4cf','#7a4632',5.6,4,1,win_h=2.2)
    wieza(38,60,.70,.2,13)
    fontanna(fx,fy,1.0)
    for a,b_,rz in((74,520,0),(1128,470,pi),(168,268,0),(962,232,pi),(1420,330,pi),(560,214,0),(1600,560,pi)):latarnia(*at(a,b_),1,rz)
    x,y=at(74,520);choragiew_herb(x+.07,y-.05,1.0);x,y=at(1420,330);choragiew_herb(x-1.24,y-.05,1.0)
    for a,b_,rz in((1000,372,.35),(1140,372,-.35),(1080,850,-.55),(1420,520,-.7)):lawka(*at(a,b_),rz)
    for i,(a,b_,h) in enumerate(((118,212,6.4),(325,200,6),(770,196,5.6),(1235,222,6.4),(1530,240,7),(-60,300,7.5),(870,206,5.4))):
        x,y=at(a,b_);t=tree(h,('#4f8a2c','#93bd4a'),'#5a4636',5,i+11,26,.15,clump=1.05,tr=.4,spread=.5);t.location=(x,y,-.05)
        if i in(1,2,6):[one(cyl(.035,.035,1.7,8),mat('#d8b878',.7),(x+.42*math.cos(k),y+.42*math.sin(k),0)) for k in(.4,2.5,4.6)]
    s_=conifer(8.5,nm([(.3,'#274a44'),(.7,'#4d7468')],3,3,.8,0),seed=4,dens=1.25);s_.location=(*at(20,262),0)
    # dawny klomb: glazy, szalwia, aksamitki, roze
    G=lambda a,b_:nm([(.28,tuple(x*.45 for x in col(a))),(.45,a),(.6,b_),(.78,'#c2b4a6')],5.5,12,.85,.9,.05,bscale=9)
    for a,b_,s,c,k in((48,800,.62,('#8a6a5e','#a98a7c'),1),(150,862,.44,('#6e6a62','#908a80'),5),(-40,690,.8,('#6c6862','#8c877e'),8),(1238,792,.5,('#8a6a5e','#a98a7c'),12)):rock((*at(a,b_),.22*s),s,k,G(*c),(1.15,.95,.78),5,.28)
    def klomb(a0,a1,b0,b1,kol,n,h=.2):
        P=[]
        for _ in range(n):x,y=at(U(a0,a1),U(b0,b1));P.append((x,y,0,U(.8,1.2)))
        b=MB();g=leaf('#3c6a24','#5f8f36');Q=[]
        for i in range(10):a=i*2.4;d=np.array([math.cos(a),math.sin(a),0]);p=np.array([-d[1],d[0],0]);z=np.array([0,0,.03+.012*i]);Q.append([z,z+d*.06-p*.025+np.array([0,0,.02]),z+d*.11,z+d*.06+p*.025+np.array([0,0,.02])])
        b.quads(np.array(Q),g);Q=[];m=leaf(*kol,tr=.2)
        for k in range(4):
            for j in range(8):a=2*pi*(j+k*.5)/8;d=np.array([math.cos(a),math.sin(a),0]);p=np.array([-d[1],d[0],0]);r=.075*(1-.2*k);z=np.array([0,0,h*.75+.018*k]);Q.append([z,z+d*r*.7-p*r*.4+np.array([0,0,.01]),z+d*r+np.array([0,0,.004]),z+d*r*.7+p*r*.4+np.array([0,0,.01])])
        b.quads(np.array(Q),m);scatter(rr(b.obj(),'trawa'),P)
    klomb(90,430,806,880,('#d41f1a','#f04a30'),300);klomb(200,560,846,930,('#f29a08','#ffc933'),300);klomb(880,1060,820,905,('#f29a08','#ffc933'),190);klomb(960,1190,800,850,('#d41f1a','#f04a30'),160);klomb(1240,1600,820,920,('#d41f1a','#f04a30'),260);klomb(1300,1600,780,830,('#f29a08','#ffc933'),200)
    R_=[('#c4122a','#e83a4a'),('#d81f3a','#f0566a')];krzew(*at(1146,640),.85,kw=R_,kn=170);krzew(*at(-6,600),.8,kw=R_,kn=150);krzew(*at(1500,680),1.1,kw=R_,kn=220);krzew(*at(250,820),.3,('#4c7a3a','#86ac5a'),n=1500)
    for i in range(14):a=2*pi*i/14;krzew(fx+3.85*math.cos(a),fy+3.85*math.sin(a),.24,('#3c6e2c','#6a9a40'),n=600)
    def golab(x,y,rz,s=.62,je=0):
        b=MB();g=mat('#8a93a0',.75);c=mat('#59636f',.7);b.add(lathe(pro([(0,-.34),(.05,-.3),(.1,-.18),(.145,0),(.135,.14),(.08,.25),(0,.29)],5),18),g,True,(0,0,.24),(0,pi/2-.32,0));P=[(.2,0,.3),(.27,0,.38),(.29,0,.48)] if not je else [(.2,0,.28),(.31,0,.24),(.36,0,.13)];b.add(tube(spl(P,4),[.085,.08,.072,.066,.06,.056,.054,.052,.05][:len(spl(P,4))],10),mat('#3f6258',.35,.35),True);h=P[-1];b.add(sph(.06,14,10),c,True,h);b.add(lathe([(.016,0),(0,.06)],8),mat('#2c2c2c',.5),True,(h[0]+.05,0,h[2]-.005),(0,pi/2+.2,0))
        for q in(-1,1):b.add(sph(.011,8,6),mat('#e0661a',.3),True,(h[0]+.025,q*.052,h[2]+.012));b.add(sph(.13,16,8,.32),g,True,(-.06,q*.115,.27),(q*1.35,.2,0),(1.75,1,1));b.add(box(.2,.015,.022),c,False,(-.12,q*.142,.27),(0,.28,0));b.add(tube([(.02,q*.05,.14),(.03,q*.05,.01),(.08,q*.05,.005)],.011,5),mat('#c4563a',.6))
        b.add(box(.26,.13,.022),c,False,(-.4,0,.14),(0,-.28,0));b.obj((x,y,.06),(0,0,rz),s)
    for a,b_,rz in((628,858,.5),(712,846,2.5),(676,884,-.3)):golab(*at(a,b_),rz,.6,int(a)%2)
    return dict(fog=('#cfe2f0',.0016,28,0),bloom=.05,vig=.16,exp=.12,sat=1.03)

# ---------- Halloween
def dynia(x,y,s=.5,c='#d8651a',rz=0,buzia=0,moc=4.2):
    """wydrazona dynia ze swiecaca buzia; przod patrzy w -y"""
    a0=-pi/2;zeb=lambda a:1-.14*(1-abs(math.sin(a*5))**.45);b=MB();n=100;k=26;V=[];F=[]
    for i in range(n):
        a=2*pi*i/n;l=zeb(a)
        for j in range(k+1):p=pi*j/k;V.append((math.sin(p)*l*math.cos(a),math.sin(p)*l*math.sin(a),-.80*math.cos(p)*(1-.16*math.exp(-(p-pi)**2*5))))
    for i in range(n):
        for j in range(k):F.append((i*(k+1)+j,((i+1)%n)*(k+1)+j,((i+1)%n)*(k+1)+j+1,i*(k+1)+j+1))
    b.add((np.array(V),F),nm([(.3,tuple(q*.72 for q in col(c))),(.7,c)],3,6,.42,.15,Coat_Weight=.3));b.add(tube(spl([(0,0,.62),(.03,0,.84),(.17,.04,1.06),(.3,.05,1.1)],5),[.13,.11,.1,.09,.08,.08,.075,.075,.07,.07,.07,.07,.075,.08,.085,.09],9),nm([(.3,'#3f4a20'),(.7,'#6f7436')],6,5,.8,.4))
    def pt_(a,z,e):l=zeb(a0+a);q=max(-.99,min(.99,z/.80));r=math.sqrt(1-q*q);k_=1+e;return (r*l*math.cos(a0+a)*k_,r*l*math.sin(a0+a)*k_,z*k_)
    def pas(xs,top,bot,m,e):
        Q=[];H_=6
        for x0,x1 in zip(xs[:-1],xs[1:]):
            for h in range(H_):
                t0,t1=h/H_,(h+1)/H_;f=lambda x,t:bot(x)+(top(x)-bot(x))*t
                Q.append([pt_(x0,f(x0,t0),e),pt_(x1,f(x1,t0),e),pt_(x1,f(x1,t1),e),pt_(x0,f(x0,t1),e)])
        b.quads(np.array(Q),m,True)
    zar=em('#ffb52e',moc);br=mat('#5a2206',.8)
    def ksz(xs,top,bot):
        pas(xs,top,bot,zar,.02);w=.035
        pas(np.linspace(xs[0]-w,xs[-1]+w,len(xs)),lambda x:top(min(max(x,xs[0]),xs[-1]))+w,lambda x:bot(min(max(x,xs[0]),xs[-1]))-w*.6,br,.008)
    for q in(-1,1):
        if buzia==0:ksz(np.linspace(q*.40-.20,q*.40+.20,17),lambda x,q=q:.12+.34*max(0,1-abs((x-q*.40)-(-q*.06))/.20),lambda x:.12)
        elif buzia==1:ksz(np.linspace(q*.42-.21,q*.42+.21,17),lambda x,q=q:.16+.26*max(0,((x-q*.42)*q+.21)/.42),lambda x,q=q:.16-.10*math.sin(pi*max(0,min(1,((x-q*.42)+.21)/.42))))
        else:ksz(np.linspace(q*.38-.16,q*.38+.16,19),lambda x,q=q:.24+.19*math.sqrt(max(0,1-((x-q*.38)/.16)**2)),lambda x,q=q:.24-.19*math.sqrt(max(0,1-((x-q*.38)/.16)**2)))
    ksz(np.linspace(-.075,.075,9),lambda x:-.04+.13*max(0,1-abs(x)/.075),lambda x:-.04);M=.74
    zab=lambda x,n_,w_:.085*(1 if abs(((x/M*n_)%1)-.5)<w_ else 0)
    if buzia==2:ksz(np.linspace(-.22,.22,25),lambda x:-.26+.14*math.sqrt(max(0,1-(x/.22)**2)),lambda x:-.26-.15*math.sqrt(max(0,1-(x/.22)**2)))
    else:
        xs=np.linspace(-M,M,61);ug=(lambda x:-.20+.24*(x/M)**2) if buzia==0 else (lambda x:-.18+.20*(x/M)**2+.03*math.sin(x*9));gr=lambda x:.20*max(0,1-(x/M)**2)**.6
        ksz(xs,lambda x:ug(x)-zab(x,1.5,.17)*(abs(x)<M*.8),lambda x:ug(x)-gr(x)-.012+zab(x+.25,1.5,.15)*(abs(x)<M*.7)*1.0)
    o=b.obj((x,y,.74*s),(0,0,rz),s);d=Vector((math.sin(rz),-math.cos(rz),0));pt((x+d.x*s*1.5,y+d.y*s*1.5,.55*s),62*s*s,'#ff9a30',.12*s,.2);return o
def dom_strachow(x,y,s=1,rz=0):
    """krzywy dom na wzgorzu: pietra z wygieciem, wiezyczka, swiecace okna"""
    b=MB();W=nm([(.3,'#2c2438'),(.7,'#463a58')],3,7,.9,.5,.04,stretch=(1,1,5));R_=nm([(.3,'#120e1c'),(.7,'#2a2138')],6,5,.8,.6,.05);t=mat('#1a1424',.8);z_=em('#ffa02c',4.2);z2=em('#ffc45a',5)
    def okn(x_,y_,z,w,h,m=None,rot=0):
        P=[(-w/2,0),(w/2,0),(w/2,h*.7)]+[(w/2*math.cos(a),h*.7+w*.55*math.sin(a)) for a in np.linspace(0,pi,12)]+[(-w/2,h*.7)];V,F=prism(P,.06,-.03);b.add((V,F),m or z_,False,(x_,y_,z),(pi/2,0,rot));b.add(box(.05,.1,h*1.05,0),t,False,(x_,y_-.03,z));b.add(box(w,.1,.05),t,False,(x_,y_-.03,z+h*.45));b.add(box(w+.22,.2,.1),t,False,(x_,y_-.05,z-.06))
    b.add(box(6.6,5,3.6,0),W,False);b.add(box(7,5.4,.22,3.5),t,False);b.add(box(5.2,4.4,3.2,3.6),W,False,(-.3,0,0),(0,.02,0));b.add(box(5.6,4.8,.2,6.7),t,False,(-.2,0,0))
    def spic(x_,y_,z,w,d,h,kr=.0,n=4,p=1.7):
        prof=[(1,0)]+[((1-u)**p*.98+.02*(1-u),u*h) for u in np.linspace(.04,1,16)];V=[];F=[];m=n*6
        for i,(r,zz) in enumerate(prof):
            for k in range(m):
                a=2*pi*k/m+pi/n;sq=math.cos(pi/n)/math.cos(((a-pi/n)%(2*pi/n))-pi/n) if n<8 else 1;V.append((x_+w*r*sq*math.cos(a-pi/n+pi/4 if n==4 else a)+kr*(zz/h)**2,y_+d*r*sq*math.sin(a-pi/n+pi/4 if n==4 else a),z+zz+.12*math.sin(k/m*2*pi*n)*(i==0)))
        for i in range(len(prof)-1):
            for k in range(m):F.append((i*m+k,i*m+(k+1)%m,(i+1)*m+(k+1)%m,(i+1)*m+k))
        b.add((np.array(V),F),R_,False);b.add(cyl(.05,.01,1.1,6),t,True,(x_+kr,y_,z+h-.1));b.add(sph(.12,10,8),t,True,(x_+kr,y_,z+h+.3))
    spic(-.3,0,6.8,4.3,3.7,4.2,.5);b.add(lathe([(1.35,0),(1.2,.4),(1.2,7.6),(1.5,8.1),(1.5,8.4)],14),W,False,(3.1,-1.6,0));spic(3.1,-1.6,8.4,1.95,1.95,5.2,.75,12,1.5)
    b.add(lathe([(.8,4.6),(.95,5.0),(.95,8.4),(1.15,8.8)],12),W,False,(-3.2,-1.8,0));spic(-3.2,-1.8,8.8,1.5,1.5,3.6,-.45,12,1.5);b.add(box(2.2,1.0,2.4,6.6),W,False,(-.3,-1.9,0));spic(-.3,-1.9,9.0,1.6,.95,2.2,.15)
    okn(-2.0,-2.53,1.0,.8,1.5);okn(1.4,-2.53,1.0,.8,1.5,z2);okn(-1.7,-2.24,4.2,.7,1.4,z2);okn(-.1,-2.24,4.2,.7,1.4);okn(1.4,-2.24,4.2,.7,1.4);okn(-.3,-2.43,7.2,.75,1.1);okn(3.1,-2.82,2.6,.55,1.3);okn(3.1,-2.82,6.2,.6,1.4,z2);okn(-3.2,-2.77,6.3,.5,1.2)
    b.add(box(1.3,.2,2.4,0),mat('#150e10',.7),False,(-.3,-2.52,0));b.add(box(2.4,1.4,.18,2.7),t,False,(-.3,-3.0,0));[b.add(cyl(.09,.09,2.7,8),t,True,(-.3+q,-3.5,0)) for q in(-1.05,1.05)];[b.add(box(2.4-.1*i,.5,.18,.0),t,False,(-.3,-3.5-.45*i,0)) for i in range(3)]
    b.add(box(.7,.7,2.8,8.6),nm([(.3,'#2a1c20'),(.7,'#40282c')],5,5,.9,.5),False,(1.9,.8,0),(0,-.06,0));o=b.obj((x,y,0),(0,0,rz),s);return o
def nietoperz(p,s=1,kat=0,m=None):
    W=[(0,.10),(.05,.2),(.09,.11),(.22,.2),(.5,.34),(.86,.22),(1.02,-.06),(.82,.02),(.64,-.16),(.46,-.02),(.28,-.2),(.12,-.08),(0,-.3)];P=W+[(-a,c) for a,c in W[::-1][1:-1]];V,F=prism(P,.02,-.01);o=one((V,F),m or mat('#0a0610',.9),smooth=False);o.matrix_world=Matrix.Translation(p)@K.S.camera.matrix_world.to_3x3().normalized().to_4x4()@Matrix.Rotation(kat,4,'Z')@Matrix.Rotation(.45,4,'X')@Matrix.Scale(s,4);return o
def niebo(px,py,D):
    o=K.S.camera;bpy.context.view_layer.update();f=o.data.lens/36;d=Vector(((px/1600-.5)/f,-(py/900-.5)*9/16/f,-1));return o.matrix_world.translation+(o.matrix_world.to_3x3()@d)*D
def s_halloween():
    cam_land(3.3,15,20);sky([(0,'#c2541c'),(.07,'#7a2f52'),(.22,'#3a1f5c'),(1,'#0c0920')],.62,1,stars=.7,clouds=[(.5,'#4a2452',.6)],glow=[(-31.5,7.6,'#ffb860',.55,60),(-31.5,7.6,'#ff9a50',.16,9)]);sun(-30,26,2.5,'#b9a6ff',2)
    f=lambda X,Y:.10*fbm(X*.3,Y*.3,4,1)+smooth(13,34,Y)*(3.0*np.exp(-((X-12.8)/8.5)**2)+1.6*np.exp(-((X+24)/11)**2))+smooth(30,70,Y)*2.5*(fbm(X*.05,Y*.05,3,4)+.4)
    terrain(-70,70,-8,90,.35,f,nm([(.35,'#14150f'),(.6,'#2a2a1c'),(.7,'#3a3424')],1.6,8,.95,.6,.05,coords='World'));z=lambda x,y:float(f(np.array(float(x)),np.array(float(y))))
    grass((-22,22,-5.6,24),15000,.24,('#3a4020','#7a7438'),f,None,3,.015,.6,(.6,1.2),.12,20);[petals((-14,14,-5.5,20),1300,l,.09,.02,f,.06) for l in(('#b8501a','#e08a2c'),('#8a2c14','#c04a1a'),('#c8871c','#ecb94a'))]
    moon(-31.5,7.7,900,50,'#ffe2a0',1.7,False)
    X0,Y0=12.6,32.5;o=dom_strachow(X0,Y0,.63,-.16);o.location.z=z(X0,Y0)-.35
    pt((X0-.8,Y0-4.2,z(X0,Y0)+1.8),150,'#ff9a3a',.6,.2)
    # sciezka z latarenek
    for i,(a,b_,h,sd) in enumerate(((22,330,9.5,3),(150,236,10,7),(1190,290,9.5,12),(330,214,9,21),(880,206,9,31),(1390,250,11,44),(1570,300,10,51),(610,200,8.5,61),(-70,420,9,71))):
        x,y=at(a,b_);t=tree(h,bark='#1c1620',seed=sd,leaves=False,lv=5,spread=.62);t.location=(x,y,z(x,y)-.15);t.rotation_euler=(U(-.06,.06),U(-.08,.08),U(0,6))
    st=nm([(.3,'#4c4a58'),(.6,'#726e80'),(.75,'#4a5a3c')],2.5,9,.85,.6,.04)
    def nag(x,y,rz,k,s=1,tl=0):
        b=MB()
        if k==0:P=[(-.5,0),(.5,0),(.5,1.0)]+[(.5*math.cos(a),1.0+.5*math.sin(a)) for a in np.linspace(0,pi,16)]+[(-.5,1.0)];V,F=prism(P,.2,-.1);b.add((V,F),st,False,(0,0,0),(pi/2,0,0))
        elif k==1:b.add(box(.22,.2,1.8,0),st,False);b.add(box(.95,.2,.22,1.1),st,False);b.add(torus(.3,.06,24,8),st,True,(0,0,1.21),(pi/2,0,0))
        else:P=[(-.45,0),(.45,0),(.45,.9),(.3,1.05),(.3,1.2),(0,1.5),(-.3,1.2),(-.3,1.05),(-.45,.9)];V,F=prism(P,.22,-.11);b.add((V,F),st,False,(0,0,0),(pi/2,0,0))
        b.add(box(1.25,.5,.16,0),st,False);o=b.obj((x,y,z(x,y)-.06),(U(-.08,.08),tl,rz),s,bevel=.03)
    for i,(a,b_,rz,k) in enumerate(((58,470,.3,0),(120,338,.2,1),(1088,372,-.2,2),(1012,300,-.1,0),(205,262,.1,2),(1140,262,-.2,1),(470,246,0,0),(760,242,.05,1),(1330,360,-.2,0),(1480,420,-.3,2),(-40,330,.2,0))):nag(*at(a,b_),rz,k,1.0,U(-.16,.16))
    # plot
    k=mat('#0b0a10',.5,.6);b=MB();xs=np.arange(-36,36,.42)
    for i,x in enumerate(xs):
        y=25.5+.8*math.sin(x*.13);h=z(x,y);b.add(cyl(.03,.03,1.75,6),k,True,(x,y,h));b.add(lathe([(.075,0),(0,.28)],6),k,False,(x,y,h+1.72))
        if i%9==0:b.add(box(.22,.22,2.1,0),st,False,(x,y,h));b.add(sph(.16,12,8),st,True,(x,y,h+2.2))
    for q in(.35,1.5):b.add(tube([(x,25.5+.8*math.sin(x*.13),z(x,25.5+.8*math.sin(x*.13))+q) for x in xs[::3]],.028,5,False),k)
    b.obj()
    D_=((66,858,.60,0,.22,'#d8651a'),(178,876,.42,1,.05,'#c9541a'),(2,792,.46,2,.35,'#e07a22'),(1078,852,.58,1,-.28,'#d8651a'),(968,878,.40,0,-.12,'#e07a22'),(1178,800,.44,2,-.45,'#c9541a'),(30,600,.50,0,.5,'#d8651a'),(1128,590,.50,1,-.55,'#e07a22'),(1300,862,.62,0,-.35,'#d8651a'),(1452,842,.46,2,-.4,'#c9541a'),(1566,872,.56,1,-.5,'#d8651a'),(560,876,.34,0,0,'#c9541a'),(90,410,.42,1,.4,'#e07a22'),(1046,445,.42,0,-.3,'#d8651a'),(1420,560,.5,0,-.4,'#e07a22'))
    for a,b_,s,m,rz,c in D_:x,y=at(a,b_);o=dynia(x,y,s,c,rz,m);o.location.z+=z(x,y)-.03
    for a,b_,s in((268,868,.30),(890,872,.26),(660,868,.22),(1238,880,.28),(1380,880,.24)):x,y=at(a,b_);q=pumpkin(x,y,s,RC(['#c9541a','#e07a22','#e8d2a0']),U(0,6));q.location.z+=z(x,y)-.02
    for a,b_,h in((330,862,.42),(372,874,.28),(806,866,.38),(846,876,.24),(724,878,.3)):x,y=at(a,b_);candle(x,y,z(x,y)-.02,h,.085,16,False,'#e9dcc6')
    # kociolek
    x,y=at(462,852);b=MB();ki=nm([(.3,'#121216'),(.7,'#26262e')],4,6,.45,.3,.02,.7);b.add(lathe(pro([(0,.0),(.28,.03),(.46,.2),(.5,.42),(.42,.62),(.47,.7),(.44,.74),(.38,.66),(.4,.6),(0,.58)],5),36),ki);[b.add(cyl(.05,.035,.2,8),ki,True,(.32*math.cos(a),.32*math.sin(a),-.1),(0,0,0)) for a in(.5,2.6,4.7)];gr=em('#6cff5a',1.5);b.add(cyl(.39,.39,.02,30),gr,True,(0,0,.63));[b.add(sph(U(.03,.08),14,10),gr,True,(U(-.26,.26),U(-.26,.26),.65)) for _ in range(16)];[b.add(tube([(q*.47,-.04,.6),(q*.6,-.04,.5),(q*.5,-.04,.4)],.025,7),ki) for q in(-1,1)];b.obj((x,y,z(x,y)+.08));pt((x,y-.1,z(x,y)+1.15),17,'#6cff5a',.2,.2)
    for a,b_,D,s,r in((300,40,46,1.5,.2),(392,78,50,1.2,-.3),(188,112,44,1.1,.35),(250,24,55,1.0,-.1),(520,50,52,1.4,.15),(700,34,56,1.1,-.25),(900,62,50,1.3,.3),(1110,22,52,1.2,-.15),(1330,70,46,1.4,.2),(1490,40,50,1.1,-.3)):nietoperz(niebo(a,b_,D),s,r)
    def mgla(a,b_,w,h,c,s_):x,y=at(a,b_);o=one((np.array([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],float),[(0,1,2,3)]),fade(c,s_,2,((0,.35),(.25,.5),(1,0)),.28,.5),(x,y,z(x,y)-.1),smooth=False);o.visible_shadow=False
    for a,b_,w,h in((200,300,26,1.5),(1150,320,24,1.5),(600,262,50,2.0),(1400,280,30,1.8)):mgla(a,b_,w,h,'#7a5aa8',.16)
    x,y=at(112,300);lantern(x+.6,y,z(x,y)+1.9,.7,60)
    return dict(fog=('#4a2a5e',.011,17,0),bloom=.10,bth=1.1,vig=.24,exp=1.0,sat=1.05)
# ---------- 11 listopada
def kolumnada(x,y,s=1):
    """trzy arkady z podwojna kolumnada nad nimi (zachowany fragment Palacu Saskiego)"""
    b=MB();W=nm([(.3,'#b9aa8e'),(.7,'#e2d5ba')],.9,8,.85,.35,.04);t=mat('#d8cab0',.8);L_=4.1;n=3;w=n*L_+1.5;H1=5.4;d=3.6
    # arkady: filary + luki z wyciecia
    for i in range(n+1):b.add(box(1.35,d,H1,0),W,False,(-w/2+.68+i*(w-1.36)/n,0,0));b.add(box(1.55,d+.2,.35,0),t,False,(-w/2+.68+i*(w-1.36)/n,0,0));b.add(box(1.5,d+.16,.2,3.15),t,False,(-w/2+.68+i*(w-1.36)/n,0,0))
    p=(w-1.36)/n;r=(p-1.35)/2
    for i in range(n):
        cx=-w/2+.68+p*(i+.5);P=[(-p/2,H1),(p/2,H1),(p/2,3.25),(r,3.25)]+[(r*math.cos(a),3.25+r*math.sin(a)) for a in np.linspace(0,pi,26)]+[(-r,3.25),(-p/2,3.25)]
        for j in range(26):
            a0,a1=pi*j/26,pi*(j+1)/26;q=[(r*math.cos(a0),3.25+r*math.sin(a0)),(r*math.cos(a0),H1),(r*math.cos(a1),H1),(r*math.cos(a1),3.25+r*math.sin(a1))]
            V,F=prism(q[::-1],d,-d/2);b.add((V,F),W,False,(cx,0,0),(pi/2,0,0))
        b.add(tube([(cx+(r+.12)*math.cos(a),-d/2-.03,3.25+(r+.12)*math.sin(a)) for a in np.linspace(0,pi,24)],.1,7),t);b.add(box(.5,.3,.75,3.25+r-.05),t,False,(cx,-d/2-.02,0))
    for z,g,h in((H1,.5,.22),(H1+.22,.9,.2),(H1+.42,.4,.45)):b.add(box(w+g,d+g,h,z),t,False)
    z0=H1+.87;hk=4.3
    for i in range(n*2+2):
        x_=-w/2+.75+i*(w-1.5)/(n*2+1)
        for q in(-.3,.3):
            for yy in(-d/2+.45,d/2-.45):b.add(box(.52,.52,.22,z0),t,False,(x_+q,yy,0));b.add(lathe(pro([(.23,.2),(.225,hk*.4),(.19,hk-.35)],5),18),W,True,(x_+q,yy,z0));b.add(lathe([(.19,0),(.27,.14),(.27,.2)],16),t,True,(x_+q,yy,z0+hk-.38));b.add(box(.56,.56,.14,z0+hk-.2),t,False,(x_+q,yy,0))
    for z,g,h in((z0+hk-.06,-.1,.5),(z0+hk+.44,.35,.18),(z0+hk+.62,.75,.2),(z0+hk+.82,.2,.5)):b.add(box(w+g,d+g,h,z),t if g>.1 else W,False)
    nt=int(w/.36)
    for i in range(nt):b.add(box(.16,.2,.16,z0+hk+.3),t,False,(-w/2+.2+i*(w-.4)/(nt-1),-d/2-.1,0))
    for i in range(n*2+2):
        x_=-w/2+.75+i*(w-1.5)/(n*2+1);b.add(box(.6,.5,.4,z0+hk+1.32),t,False,(x_,-d/2+.3,0));b.add(lathe(pro([(0,0),(.2,0),(.1,.12),(.26,.4),(.2,.62),(.08,.75),(0,.95)],4),14),t,True,(x_,-d/2+.3,z0+hk+1.72))
    b.obj((x,y,0),sc=s,bevel=.02,seg=2);return z0*s,(z0+hk)*s
def jezyk(b,x,y,z,w,h,lx=0,ly=0,k=9,c=(1,.40,.09)):
    """wygiety jezyk ognia"""
    P=[];R_=[]
    for i in range(15):t=i/14;P.append((x+lx*t**1.7+.05*h*math.sin(t*5+x*40)*t,y+ly*t**1.7,z+h*t));R_.append(max(.004,w*(math.sin(pi*min(1,(t*.93+.07))**.55))**1.15*(1-.35*t)))
    b.add(tube(P,R_,14),em(c,k))
def wieniec(x,y,rz,s=1):
    """bialo-czerwony wieniec ze wstega, oparty na stojaku"""
    b=MB();rs=np.random.RandomState(int(abs(x)*10)%99);n=1500;a=rs.uniform(0,2*pi,n);q=rs.uniform(0,2*pi,n);r=.17*rs.uniform(.6,1.15,n);c=np.stack([(.62+r*np.cos(q))*np.cos(a),-r*np.sin(q)*1.0,(.62+r*np.cos(q))*np.sin(a)],-1);d=np.stack([np.cos(q)*np.cos(a),-np.sin(q),np.cos(q)*np.sin(a)],-1)+rs.normal(0,.35,(n,3));D,u,v=basis(d);L_=.11*rs.uniform(.7,1.3,(n,1));b.quads(np.stack([c-u*L_*.16,c+D*L_*.5-u*L_*.28,c+D*L_*1.1,c+D*L_*.5+u*L_*.28],1),leaf('#1f4a22','#3f7434',.2))
    for k,(m1,m2) in enumerate((('#f6f2ec','#ffffff'),('#c4122a','#e02a3c'))):
        m=leaf(m1,m2,.2);Q=[]
        for i in range(15):
            t=pi*(i+.5)/15+(0 if k==0 else pi);g=np.array([(.62)*math.cos(t),-.17,.62*math.sin(t)])+np.array([rs.normal(0,.04),0,rs.normal(0,.04)])
            for w in range(4):
                for j in range(8):h=2*pi*(j+w*.5)/8;e=np.array([math.cos(h),0,math.sin(h)]);f_=np.array([-math.sin(h),0,math.cos(h)]);R_=.125*(1-.2*w);z=np.array([0,-.018*w,0]);Q.append([g+z,g+z+e*R_*.7-f_*R_*.4,g+z+e*R_+np.array([0,.012,0]),g+z+e*R_*.7+f_*R_*.4])
        b.quads(np.array(Q),m)
    for q,m in((-.13,mat('#f7f4ee',.5,Sheen_Weight=.3)),(.13,mat('#c8102e',.5,Sheen_Weight=.3))):
        V=[];F=[]
        for i in range(15):t=i/14;V+=[(q-.11+q*t*1.6,-.2-.05*math.sin(t*6),-.5-.72*t),(q+.11+q*t*1.6,-.2-.05*math.sin(t*6+.6),-.5-.72*t)]
        for i in range(14):F.append((2*i,2*i+1,2*i+3,2*i+2))
        b.add((np.array(V),F),m)
    b.obj((x,y,.88*s),(.22,0,rz),s)
def kotylion(x,y,s=1):
    b=MB();B=mat('#f7f4ee',.5,Sheen_Weight=.4);C=mat('#c8102e',.5,Sheen_Weight=.4)
    for m,r,z in((C,.5,0),(B,.36,.05)):
        n=30;V=[];F=[]
        for i in range(n*2):a=pi*i/n;q=z+(.05 if i%2 else 0);V+=[(r*.45*math.cos(a),r*.45*math.sin(a),z+.07),(r*math.cos(a),r*math.sin(a),q)]
        for i in range(n*2):j=(i+1)%(n*2);F.append((2*i,2*i+1,2*j+1,2*j))
        b.add((np.array(V),F),m,False)
    b.add(sph(.17,24,12,.35),C,True,(0,0,.12));[b.add((np.array([(q-.09,-.3,.02),(q+.09,-.3,.02),(q*1.9+.1,-1.05,.015),(q*1.9,-.95,.015),(q*1.9-.1,-1.05,.015)]),[(0,1,2,3,4)]),m,False) for q,m in((-.11,B),(.11,C))];b.obj((x,y,.03),(.0,0,.35),s)
def s_niepodleglosc():
    cam_land(3.6,15,20);sky([(0,'#f2a266'),(.06,'#d4708a'),(.2,'#5a5aa6'),(.5,'#24327a'),(1,'#0d1440')],.95,1,stars=.35,clouds=[(.5,'#e08a8a',.55)],glow=(8,3,'#ffb070',.8,10));sun(-35,16,.9,'#ffc9a0',3)
    pl=nm([(.3,'#6c6a70'),(.7,'#a09c9c')],.9,9,.4,.25,.03,rr=(.16,.5),coords='World',Coat_Weight=.15);plane(mat('#2c2c32',.8),200,-.07);b=MB()
    for i in range(-22,23):
        for j in range(-6,26):b.add(box(1.18,1.18,.1,-.1),pl,False,(i*1.2+.6*(j%2),j*1.2,U(-.004,.004)))
    b.obj(bevel=.014,seg=1);C=mat('#c8102e',.6,Sheen_Weight=.35);B=mat('#fbfaf7',.6,Sheen_Weight=.35)
    kx,ky=0,31;KS=.83;z0,z1=kolumnada(kx,ky,KS)
    for i,x in enumerate(np.linspace(-5.4,5.4,8)):spot((x,ky-4.6,.3),(x*.98,ky-1.2,8.2),900,'#ffffff',40,.6,.3)
    for x in np.linspace(-4.8,4.8,4):spot((x,ky-3.6,.25),(x,ky-1,2.3),330,'#ff2a3a',60,.7,.3)
    for x in(-3.4,0,3.4):pt((x,ky+.5,1.2),130,'#ffb668',.4,.2)
    g=MB();g.add(lathe([(0,0),(.95,0),(.95,.35),(.75,.4),(.75,.55),(0,.55)],40),mat('#2a2a30',.25,.3));g.obj((0,ky-5.2,0));[flame(FB,U(-.35,.35),ky-5.2+U(-.2,.2),.5,U(1.6,2.6)) for FB in [MB()] for _ in range(9)] if 0 else None
    # boki placu: kamienice w mroku
    for i,(x,y,rz,w,h) in enumerate(((-21,36,.1,9,9.5),(-31,33,.35,10,10.5),(21,36,-.1,9,9.5),(31,33,-.35,10,10.5),(-38,24,.9,10,9.5),(39,24,-.9,10,9.5))):
        kam(x,y,rz,w,h,6,('#b8a78c','#a89a90','#b5a08a')[i%3],'#4a3230',2.6,5,3,trim='#cfc4b0',typ='hip',win_h=1.6)
        for f in range(3):
            for q in range(5):
                if R()<.5:c_,s_=math.cos(rz),math.sin(rz);lx=-w/2+w*(q+.5)/5;ly=-3.1;one(box(min(.95,w/5*.5)*.92,.03,min(1.6,h/3*.46)*.94),em('#ffbe6a',U(1.6,3.2)),(x+lx*c_-ly*s_,y+lx*s_+ly*c_,f*h/3+h/3*.52),(0,0,rz),smooth=False)
    for i,(a,b_,h,sd) in enumerate(((150,212,9,3),(1010,212,9,8),(1250,230,9.5,13),(-30,262,10,17),(1600,262,10,23))):
        x,y=at(a,b_);t=tree(h,('#c8781e','#eab04a') if i%2 else ('#a8481c','#d8822c'),'#2c221c',5,sd,9,.14,clump=.95,tr=.45,spread=.5);t.location=(x,y,-.05)
    for i in range(30):
        x=-46+i*3.2;t=RC(LS) if (LS:=globals().setdefault('_ls11',[])) and LS[0][1]==id(K.S.camera) else None
        if t is None:LS[:]=[(tree(8.5,(c1,c2),'#241a18',4,70+q,34,.2,clump=1.1,tr=.3),id(K.S.camera)) for q,(c1,c2) in enumerate((('#7a4420','#b0702c'),('#6a3a1c','#9a5a26'),('#8a5a22','#c08a34')))];[setattr(o,'location',(0,-60,-40)) for o,_ in LS];t=RC(LS)
        inst(t[0],(x+U(-.8,.8),43+U(-1,3),-.1),U(0,6),U(.8,1.1))
    area((-7,-9,5),(0,-1,0),190,'#ffe2c8',5)
    # maszty z flagami
    def maszt(a,b_,h,w,hh,ph,sc=1,rz=0):
        x,y=at(a,b_);q=MB();m=STEEL('#c9ccd2',.3);q.add(lathe(pro([(0,0),(.22,0),(.22,.14),(.1,.22),(.075,.5),(.05,h),(0,h)],4),16),m);q.add(sph(.11,16,10),GOLD(),True,(0,0,h+.08));q.obj((x,y,0),sc=sc);flaga(x+.05*sc,y,(h-hh-.12)*sc,w,hh,[B,C],.17,6.5,ph,rz,sc,.13)
    maszt(44,560,5.3,2.0,1.28,0,1);maszt(1094,520,5.3,2.0,1.28,1.6,1);maszt(176,262,9.5,3.0,1.9,2.4);maszt(978,258,9.5,3.0,1.9,.7);maszt(1300,420,6.6,2.5,1.6,3.1);maszt(1470,470,6.6,2.5,1.6,4.4);maszt(420,226,9.6,3.0,1.9,3.8);maszt(720,226,9.6,3.0,1.9,5.1)
    # znicze, wience, kotylion
    def misa(a,b_,s=1):
        x,y=at(a,b_);q=MB();br=mat('#3a2c20',.35,.8);q.add(lathe(pro([(0,0),(.4,0),(.36,.08),(.12,.16),(.1,.8),(.16,.92),(.5,1.1),(.56,1.22),(.48,1.22),(.4,1.14),(0,1.1)],5),34),br);[jezyk(q,.30*math.cos(a)*U(.3,1),.24*math.sin(a)*U(.3,1),1.08,U(.10,.15),U(.45,.8),-.16*math.cos(a),-.1*math.sin(a),5,(1,.34,.06)) for a in np.linspace(0,2*pi,10)[:-1]];[jezyk(q,U(-.10,.10),-.12+U(-.05,.05),1.10,U(.10,.14),U(.8,1.25),U(-.1,.1),0,9,(1,.50,.14)) for _ in range(5)];[jezyk(q,U(-.07,.07),-.22,1.10,.07,U(.4,.6),0,0,16,(1,.68,.28)) for _ in range(3)];o=q.obj((x,y,0),sc=s);pt((x,y-.1,1.9*s),330*s*s,'#ff9a48',.25,.5)
    misa(66,432,1.05);misa(1072,430,1.05);misa(1398,610,1.0);misa(250,232,1.1);misa(900,232,1.1)
    wieniec(*at(72,792),.32,.82);wieniec(*at(1082,790),-.32,.82);wieniec(*at(1500,700),-.4,.9)
    for a,b_,s,c in((180,868,.50,'#b0151a'),(232,852,.42,'#f4f0e6'),(284,874,.46,'#b0151a'),(338,856,.40,'#f4f0e6'),(20,876,.5,'#f4f0e6'),(128,882,.42,'#b0151a'),(862,858,.42,'#f4f0e6'),(914,874,.48,'#b0151a'),(968,856,.44,'#f4f0e6'),(1020,878,.5,'#b0151a'),(1150,872,.5,'#f4f0e6'),(1240,852,.46,'#b0151a'),(1300,876,.5,'#f4f0e6'),(1362,856,.46,'#b0151a')):x,y=at(a,b_);znicz(x,y,c,s,15*s)
    kotylion(*at(596,852),.62)
    def goz(x,y,rz,c,s=1):
        b=MB();g=leaf('#2f5a2a','#4c7c3c');b.add(tube([(0,0,.02),(.0,-.4,.03),(.04,-.9,.02)],.014,6),g);Q=[]
        for i in range(8):t=-.15-.09*i;w=(-1)**i;Q.append([(0,t,.03),(w*.09,t+.05,.05),(w*.2,t+.06,.03),(w*.1,t-.01,.04)])
        b.quads(np.array(Q),g);m=leaf(*c,tr=.2);rs=np.random.RandomState(4);Q=[]
        for k in range(6):
            for j in range(14):a=2*pi*(j+k*.5)/14+rs.uniform(-.1,.1);r=.15*(1-.14*k);e=np.array([math.cos(a),.35*0+math.sin(a),0]);p_=np.array([-e[1],e[0],0]);c0=np.array([0,.06,.06+.018*k]);Q.append([c0,c0+e*r*.6-p_*r*.16+np.array([0,0,.02]),c0+e*r+np.array([0,0,.015*k]),c0+e*r*.6+p_*r*.16+np.array([0,0,.02])])
        b.quads(np.array(Q),m);b.obj((x,y,0),(0,0,rz),s)
    for a,b_,rz,c in((440,850,.9,('#f4f0ea','#ffffff')),(476,868,.7,('#c4122a','#e83244')),(512,856,1.1,('#f4f0ea','#ffffff')),(700,868,-.8,('#c4122a','#e83244')),(738,852,-.95,('#f4f0ea','#ffffff')),(776,872,-.7,('#c4122a','#e83244'))):goz(*at(a,b_),rz,c,.85)
    [petals((-13,13,-5.5,16),190,l,.09,.02) for l in(('#c8781e','#eab04a'),('#a8481c','#d8822c'))];return dict(fog=('#6a5a8a',.006,20,0),bloom=.09,bth=1.1,vig=.26,exp=.35,sat=1.05)
