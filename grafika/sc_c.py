from props import *
def planet(loc,r,c,bands=None,ring=None,rough=.8,seed=0,atm=None,emi=0,tilt=.3,seg=96):
    if bands: m=nm(bands,1.2/r*1.2,7,rough,0,0,stretch=(.12,.12,2.2),distort=.5)
    else:m=nm(c,1.6/r,10,rough,.5,r*.03)
    o=ball(loc,r,m,seg);o.rotation_euler=(tilt,tilt*.6,seed)
    if atm:
        a=ball(loc,r*1.045,rimglow(atm[0],atm[1]),64);a.visible_shadow=False
    if ring:
        for r0,r1,cc,al in ring:
            V=[];F=[];n=160
            for i in range(n):a=2*pi*i/n;V+=[(r*r0*math.cos(a),r*r0*math.sin(a),0),(r*r1*math.cos(a),r*r1*math.sin(a),0)]
            for i in range(n):j=(i+1)%n;F.append((2*i,2*i+1,2*j+1,2*j))
            one((np.array(V),F),mat(cc,.8,Alpha=al),loc,(tilt+.25,tilt*.5,0))
    return o
def rimglow(c,s,p=3.5):
    m=bpy.data.materials.new('rim');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;w=N('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;q=N('ShaderNodeMath');q.operation='POWER';q.inputs[1].default_value=p;L(w.outputs['Facing'],q.inputs[0]);k=N('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=.8;L(q.outputs[0],k.inputs[0]);e=N('ShaderNodeEmission');e.inputs[0].default_value=(*col(c),1);e.inputs[1].default_value=s;tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');L(k.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(e.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputMaterial');L(mx.outputs[0],o.inputs[0]);return m
def spx(px,py,d):
    o=K.S.camera;bpy.context.view_layer.update();f=o.data.lens/36;v=Vector(((px/1600-.5)/f,-(py/900-.5)*9/16/f,-1));return tuple(o.matrix_world.translation+(o.matrix_world.to_3x3()@v)*d)
def craters(X,Y,seed=0,n=70,x=(-40,40),y=(-6,60),r=(.4,4)):
    rs=np.random.RandomState(seed);Z=np.zeros_like(X)
    for i in range(n):
        cx,cy=rs.uniform(*x),rs.uniform(*y);q=r[0]+(r[1]-r[0])*rs.rand()**3;d=np.hypot(X-cx,Y-cy)/q;Z+=q*(np.where(d<1,-.22*(1-d**2),0)+.11*np.exp(-((d-1)/.22)**2))
    return Z
def s_kosmos():
    cam_land(4.2,15,20);sky([(0,'#060a1e'),(1,'#02030a')],.25,1,stars=1.8,nebula=[('#5a2ad0',2.4,.8),('#1a6ad8',3.2,.6),('#e04a9a',3.6,.3)]);sun(-48,26,4.2,'#fff4e0',.6)
    f=lambda X,Y:craters(X,Y,3)+.12*fbm(X*.6,Y*.6,6,2)+smooth(22,60,Y)*3.5*(fbm(X*.06,Y*.06,4,3)+.35);terrain(-70,70,-7,80,.16,f,nm([(.3,'#4a4a52'),(.7,'#8a8a94')],3,9,.95,.5,.04,coords='World'))
    planet(spx(1060,120,300),30,None and 0 or [(.3,'#1a4a9a'),(.47,'#2a6ac8'),(.5,'#3a7a3a'),(.56,'#8a7a4a'),(.62,'#e8f0f6')],atm=('#5ab0ff',2.2),rough=.5,seed=2);planet(spx(80,60,420),16,[(.3,'#9a5a3a'),(.7,'#d8a070')])
    for i,(a,b,s) in enumerate(((60,850,.4),(130,866,.22),(1060,852,.38),(985,868,.2),(40,560,.6),(1100,600,.5),(430,862,.16),(700,868,.2))):rock((*at(a,b),0),s,i,nm([(.3,'#4a4a52'),(.7,'#8a8a94')],3,9,.95,.5,.04),(1,.9,.8),4,.55)
    def ship(x,y,s=1,rz=0):
        b=MB();w=mat('#e8ecf2',.25,.1,Coat_Weight=.5);r=mat('#d2331e',.3,Coat_Weight=.4);b.add(lathe(pro([(0,.5),(.55,.5),(.8,1.4),(.85,2.6),(.6,3.9),(.25,4.8),(0,5.2)],7),40),w);b.add(lathe([(.42,4.35),(.27,4.8),(0,5.25)],40),r);b.add(lathe([(.3,.1),(.5,.1),(.42,.6),(0,.6)],24),STEEL());b.add(sph(.34,24,12),mat('#3ab8f0',.05,Emission_Color='#3ab8f0',Emission_Strength=.8),True,(0,-.62,3.0),(0,0,0),(1,.45,1));b.add(torus(.36,.06,28,8),STEEL(),True,(0,-.74,3.0),(pi/2,0,0))
        for k in range(3):a=k*2*pi/3+.5;V,F=prism([(0,0),(.95,-.95),(.95,-.1),(.1,1.5)],.1,-.05);b.add((V,F),r,False,(.72*math.cos(a),.72*math.sin(a),1.0),(pi/2,0,a))
        b.obj((x,y,0),(0,0,rz),s)
    ship(*at(1085,400),1.15,.4);b=MB();x,y=at(70,470);b.add(cyl(.03,.03,2.2,8),STEEL());b.add(box(1.1,.02,.66,1.5),mat('#2468c8',.7),False,(.58,0,0));st=star2d(.2,.02,mat('#ffffff',.6));st.location=(x+.6,y-.03,1.86);st.rotation_euler=(pi/2,0,0);b.obj((x,y,0))
    return dict(bloom=.1,vig=.3,exp=-.1)
def s_kosmos2():
    cam_land(4.2,15,20);sky([(0,'#0a0c22'),(1,'#03040e')],.2,1,stars=1.8,nebula=[('#1ab0a8',2.2,.45),('#e0602a',3.0,.35),('#4a2a90',2.6,.6)]);sn=ball(spx(60,40,260),26,nm([(.35,'#ff7a10'),(.65,'#ffd25a')],.12,9,1,0,Emission_Color='#ff9a2a',Emission_Strength=5));h=ball(spx(60,40,340),95,halo('#ff8a20',1.6,2.6));h.visible_shadow=False;sun(-42,16,5,'#ffd0a0',1);area((6,-8,10),(0,0,0),300,'#5a8ad8',8)
    planet(spx(1060,210,170),17,0,[(.3,'#b08050'),(.45,'#e8cfa0'),(.55,'#c89a68'),(.7,'#f0dcb8')],[(1.3,1.62,'#d8c09a',.75),(1.66,1.95,'#b09a7a',.6),(2.0,2.25,'#e0ccaa',.4)],tilt=.32);planet(spx(560,60,380),22,0,[(.3,'#a85a3a'),(.45,'#e0b088'),(.55,'#c07a50'),(.7,'#f0d0b0')]);planet(spx(330,96,300),6,[(.3,'#2a6ac8'),(.5,'#3a8a5a'),(.6,'#e8f0f6')],atm=('#6ac0ff',2));planet(spx(820,40,400),9,[(.3,'#a8381a'),(.7,'#d8683a')]);planet(spx(1290,60,320),9,0,[(.3,'#3a6ad8'),(.7,'#6aa8f0')],atm=('#6aa8ff',1.5))
    m=nm([(.3,'#3a3430'),(.7,'#7a6a5c')],2,9,.95,.6,.06);f=lambda X,Y:craters(X,Y,8,60,r=(.4,3))+.25*fbm(X*.5,Y*.5,6,2)-.0015*np.maximum(np.hypot(X,Y-4)-8,0)**2.4;terrain(-60,60,-7,50,.16,f,nm([(.3,'#3a3430'),(.7,'#7a6a5c')],2,9,.95,.6,.06,coords='World'))
    for i in range(60):a=U(-60,60);rock((a,U(34,90),U(-3,12)),U(.3,1.6),i%9,m,(1,.8,.7),3,.6)
    for i,(a,b,s) in enumerate(((50,850,.55),(150,868,.3),(1085,846,.5),(1000,866,.26),(30,540,.8),(1110,560,.7),(500,866,.22))):rock((*at(a,b),0),s,i,m,(1,.9,.8),4,.55)
    for i,(a,b) in enumerate(((85,640),(1060,700),(1100,430),(60,430))):
        x,y=at(a,b);c=['#40e0ff','#ff9a40'][i%2];q=MB();[q.add(lathe([(0,0),(.14,0),(.16,.1+.5*k),(0,.35+.6*k)],6),mat(c,.05,Transmission_Weight=.6,Emission_Color=c,Emission_Strength=1.6),False,(.22*math.cos(j*1.7),.22*math.sin(j*1.7),0),(.35*math.sin(j*1.7),-.35*math.cos(j*1.7)*-1,j)) for j,k in enumerate((1.6,.9,1.1,.6,.8))];q.obj((x,y,-.05));pt((x,y-.5,.8),50,c,.3)
    return dict(bloom=.14,vig=.3,exp=0)
def s_mars():
    cam_land(4.0,16,20);sky([(0,'#e8b088'),(.15,'#d08a60'),(.6,'#9a5a3c'),(1,'#5a3226')],.9,1,glow=(19,9,'#d8e4ff',1.4,400));sun(18,18,4.4,'#ffdcc0',.5);b1=ball((280,850,125),5,em('#f0f6ff',30));b1.visible_shadow=False
    f=lambda X,Y:craters(X,Y,5,26,r=(.5,3.2))*.8+.14*fbm(X*.4,Y*.4,6,2)+.025*np.sin(X*1.2+Y*5+3*fbm(X*.3,Y*.3,3,3))+smooth(20,70,Y)*4*(fbm(X*.05,Y*.05,4,3)+.4);g=nm([(.3,'#8a3a1c'),(.7,'#c0623a')],2.5,9,.95,.45,.04,coords='World');terrain(-90,90,-7,110,.2,f,g);rk=nm([(.3,'#5a2614'),(.7,'#a04c2c')],2,8,.95,.6,.08);mountains(80,30,200,1.4,12,nm([(.3,'#7a3a22'),(.7,'#b0664a')],.08,9,.95,.8,1,coords='World'),80,1.2,fr=.014)
    for i in range(46):a=U(-22,22);b=U(-4,26);(abs(a+1)<5+.2*b and b<9) or rock((a,b,float(f(np.array(a),np.array(b)))),U(.08,.6)**1.3,i%12,rk,(1,.9,.7),3,.55)
    for i,(a,b,s) in enumerate(((50,848,.5),(140,868,.25),(1080,848,.42),(990,868,.22),(600,868,.16))):rock((*at(a,b),0),s,i,rk,(1,.9,.75),4,.55)
    def rover(x,y,rz,s=1):
        b=MB();w=mat('#e8e4dc',.4);k=mat('#2a2a2e',.6);b.add(box(1.5,1.0,.35,.62),w,False);b.add(box(1.4,1.3,.04,1.02),mat('#1a2a5a',.15,.3,Coat_Weight=.8),False);b.add(cyl(.05,.05,1.0,10),STEEL(),True,(-.55,.25,1.0));b.add(box(.36,.2,.2,1.95),w,False,(-.55,.25,0));[b.add(cyl(.055,.055,.06,14),mat('#101828',.05),True,(-.55+q,.14,2.05),(pi/2,0,0)) for q in(-.09,.09)]
        for q in(-1,1):
            for x_ in(-.8,0,.8):b.add(cyl(.27,.27,.22,24),k,False,(x_,q*.72-.11,.27),(-pi/2,0,0));b.add(cyl(.12,.12,.24,12),STEEL(),False,(x_,q*.72-.12,.27),(-pi/2,0,0))
            b.add(tube([(-.8,q*.6,.35),(-.3,q*.6,.75),(.3,q*.6,.7),(.8,q*.6,.35)],.035,8),STEEL())
        b.add(tube([(.75,-.2,.8),(1.2,-.3,1.1),(1.55,-.3,.6)],.04,8),STEEL());b.obj((x,y,.02),(0,0,rz),s,bevel=.02)
    rover(*at(1085,560),-.4,1.05)
    for a,b,r in((60,330,2.2),(150,270,1.8),(1110,300,2.0)):x,y=at(a,b);one(sph(r,40,20),glass('#cfe6f0') if 0 else mat('#dfe6ea',.2,Coat_Weight=.6),(x,y,0));q=MB();[q.add(torus(r*1.005,.05,48,6,pi),STEEL('#8a929c'),True,(0,0,0),(pi/2,0,k*pi/4)) for k in range(4)];q.add(torus(r*1.01,.09,48,8),STEEL('#8a929c'));[q.add(box(.5,.12,.5),em('#ffd890',6),False,(r*1.0*math.sin(k),-r*1.0*math.cos(k),.55),(0,0,k)) for k in(-.6,.1,.8)];q.obj((x,y,.02))
    return dict(fog=('#d8946c',.006,22,0),bloom=.07,vig=.28,exp=-.05)
def s_stacja():
    cam_land(4.2,18,20);sky([(0,'#02030a'),(1,'#02030a')],.2,1,stars=1.6);w=nm([(.3,'#aab2c0'),(.7,'#c8d0dc')],.8,6,.35,.05,.01,.3);d=mat('#2a3140',.4,.5);b=MB();fl=MB();g=MB()
    for i in range(-8,9):
        for j in range(-3,9):(fl.add(box(2.34,2.34,.2),w if (i+j)%5 else d,False,(i*2.4,j*2.4,-.1)))
    fl.obj(bevel=.04,seg=2)
    for j in range(-3,9):
        for s in(-1,1):g.add(box(.1,1.7,.03,0),em('#5ad0ff',9),False,(s*(8.6),j*2.4,.01))
    g.add(box(30,.12,.04,0),em('#ffb020',8),False,(0,13.6,.0));g.obj();Y=14.5
    b.add(box(44,.8,1.6,0),d,False,(0,Y,0));b.add(box(44,.8,2,9.2),d,False,(0,Y,0))
    for x in(-16.5,-9.9,-3.3,3.3,9.9,16.5):b.add(box(.7,1.0,8,1.5),w,False,(x,Y,0));b.add(box(.2,1.1,7.6,1.6),em('#5ad0ff',5),False,(x,Y-.02,0)) if 0 else None
    for s in(-1,1):b.add(box(.6,26,10,0),d,False,(s*15.5,2,0));[b.add(box(.3,3.0,2.2,1.2+q*2.6),w,False,(s*15.15,y,0)) for y in(-3,1,5,9) for q in(0,1,2)]
    b.obj(bevel=.06,seg=2);planet((-18,150,-62),92,[(.3,'#0c3a8a'),(.46,'#1c5ab8'),(.5,'#3a7a3a'),(.56,'#9a8a5a'),(.6,'#f2f6fa'),(.75,'#ffffff')],atm=('#6ab8ff',3),rough=.5,seed=1,seg=160);sun(-60,30,4,'#fff4e6',.5)
    def console(x,y,rz,c):
        b=MB();b.add(prism([(-1.3,-.5),(1.3,-.5),(1.3,.5),(-1.3,.5)],.95),w,False);b.add((np.array([(-1.3,-.55,.95),(1.3,-.55,.95),(1.3,.5,1.45),(-1.3,.5,1.45)]),[(0,1,2,3)]),mat('#10141e',.2),False);L=[('#40e0ff',6),('#ff5a3a',6),('#60f090',6),('#ffc030',6)]
        for i in range(8):
            for j in range(3):q=RC(L);b.add(box(.14,.1,.03),em(q[0],q[1]*U(.3,1.2)),False,(-1.1+i*.16,-.35+j*.2,1.06+j*.1),(.44,0,0))
        b.add(box(1.0,.62,.02),em(c,3),False,(.62,-.05,1.24),(.44,0,0));b.obj((x,y,0),(0,0,rz),bevel=.03)
    console(*at(62,480),.5,'#2a8ad8');console(*at(1090,520),-.45,'#2ad890')
    for a,b_ in((60,860),(1060,855),(1000,868)):x,y=at(a,b_);q=MB();q.add(box(.8,.6,.5,0),d,False);q.add(box(.82,.1,.52,-.005),mat('#f0a020',.5),False);q.add(box(.2,.62,.08,.3),em('#5ad0ff',8),False);q.obj((x,y,0),(0,0,U(-.4,.4)),.7,bevel=.03)
    area((0,2,9),(0,2,0),900,'#dfeaff',8);area((-9,10,6),(0,0,0),500,'#8ac8ff',4);return dict(bloom=.12,vig=.3,exp=.15)
def s_czarnadziura():
    cam_land(4.2,15,20);sky([(0,'#0a0510'),(1,'#020106')],.1,1,stars=1.7,nebula=[('#7a2a10',2.4,.7),('#2a1a6a',3,.6)]);sun(10,20,1.6,'#ff9a50',3);area((0,12,9),(0,0,0),700,'#ff8a3a',8)
    f=lambda X,Y:craters(X,Y,21,60,r=(.4,3.6))+.25*fbm(X*.5,Y*.5,6,2)+smooth(16,50,Y)*-1.5;terrain(-60,60,-7,60,.16,f,nm([(.3,'#1e1a20'),(.7,'#4a4048')],2,9,.85,.6,.06,coords='World'))
    bh=blackhole();p=spx(1000,120,500);o=one(quad(760,430),bh,rot=(pi/2,0,0));o.location=(p[0],p[1],p[2]-215);o.visible_shadow=False;o.visible_diffuse=False
    rk=nm([(.3,'#1a161c'),(.7,'#463c42')],2,9,.85,.6,.06)
    for i in range(70):rock((U(-70,70),U(36,100),U(-5,14)),U(.3,1.8),i%9,rk,(1,.8,.7),3,.6)
    for i,(a,b,s) in enumerate(((50,850,.55),(150,868,.3),(1085,846,.5),(1000,866,.26),(30,540,.8),(1110,560,.75),(60,420,1.2),(1060,420,.9),(500,866,.22))):rock((*at(a,b),0),s,i,rk,(1,.9,.9),4,.6)
    for a,b in((100,650),(1075,700)):
        x,y=at(a,b);q=MB();[q.add(lathe([(0,0),(.12,0),(.14,.4*k),(0,.75*k)],6),mat('#ff7a30',.05,Transmission_Weight=.5,Emission_Color='#ff6a20',Emission_Strength=1.8),False,(.18*math.cos(j*1.7),.18*math.sin(j*1.7),0),(.35*math.sin(j*1.7),.35*math.cos(j*1.7),j)) for j,k in enumerate((1.6,.9,1.1,.7))];q.obj((x,y,-.05));pt((x,y-.5,.8),45,'#ff7a30',.3)
    return dict(bloom=.16,vig=.3,exp=.25)
def blackhole():
    """dysk akrecyjny liczony numerycznie (uproszczone zakrzywienie swiatla)"""
    W,Hh=1400,792;u=(np.arange(W)+.5)/W*2-1;v=(1-(np.arange(Hh)+.5)/Hh*2)*Hh/W;X,Y=np.meshgrid(u*15,v*15);X=X.astype(np.float32);Y=Y.astype(np.float32);inc=.135
    pos=np.stack([X,np.full_like(X,-26)*math.cos(inc)+Y*math.sin(inc)*-1*-1*0+0*X,Y],-1);ci,si=math.cos(inc),math.sin(inc)
    p=np.stack([X,-26*ci-Y*si,26*si+Y*ci],-1);d=np.zeros_like(p);d[...,1]=ci;d[...,2]=-si;h=np.cross(p,d);h2=(h*h).sum(-1);col_=np.zeros((Hh,W,3),np.float32);tr=np.ones((Hh,W),np.float32);al=np.ones((Hh,W),bool);dt=.12
    for i in range(460):
        r=np.sqrt((p*p).sum(-1));st=dt*np.clip(r/6,.35,1.6);acc=-1.5*h2[...,None]*p/np.maximum(r,.5)[...,None]**5;d=d+acc*st[...,None]*1.0;q=p+d*st[...,None]*al[...,None];cr=(p[...,2]*q[...,2]<0)&al
        if cr.any():
            t=(p[...,2]/(p[...,2]-q[...,2]+1e-9))[cr];c=p[cr]+(q[cr]-p[cr])*t[:,None];rr=np.hypot(c[:,0],c[:,1]);ph=np.arctan2(c[:,1],c[:,0]);m=(rr>2.7)&(rr<11.5);n=.5+.5*fbm(rr*2.6,ph*1.2+rr*.35,5,3);n2=.55+.9*fbm(rr*.9+9,np.cos(ph)*2+np.sin(ph),4,8);I=m*np.clip((11.5-rr)/8.8,0,1)**1.5*np.clip((rr-2.7)/.5,0,1)*(.35+1.5*n*np.clip(n2,0,2));dop=(1+.55*(-np.sin(ph))*0+.6*np.cos(ph)*-1)**2.2;T=np.clip((11.5-rr)/8.8,0,1)[:,None];cc=np.array([1,.28,.05])*(1-T)+np.array([1,.78,.5])*T;a=np.clip(I*1.5,0,.93);col_[cr]+=(tr[cr]*I*dop)[:,None]*cc*3.2;tr[cr]*=1-a
        p=q;al&=(r>1.02)&(r<40)
    hole=(np.sqrt((p*p).sum(-1))<1.3);A=np.clip(1-tr+hole*1.0+col_.max(-1),0,1);im=bpy.data.images.new('bh',W,Hh,alpha=True,float_buffer=True);px=np.concatenate([col_*(1),A[...,None]],-1)[::-1];im.pixels.foreach_set(px.astype(np.float32).ravel());im.pack()
    m=bpy.data.materials.new('bh');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');ix=N('ShaderNodeTexImage');ix.image=im;ix.extension='CLIP';L(tc.outputs['Generated'],ix.inputs[0]);e=N('ShaderNodeEmission');e.inputs[1].default_value=1.5;L(ix.outputs[0],e.inputs[0]);tr_=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');L(ix.outputs[1],mx.inputs[0]);L(tr_.outputs[0],mx.inputs[1]);L(e.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputMaterial');L(mx.outputs[0],o.inputs[0]);return m
def brick(c1='#3a2a3a',c2='#241a28',mort='#15101a',sc=1.6):
    m=bpy.data.materials.new('br');m.use_nodes=True;t=m.node_tree;b=K._bsdf(m);N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(pi/2,0,0);br=N('ShaderNodeTexBrick');br.inputs['Scale'].default_value=sc
    for k,c in(('Color1',c1),('Color2',c2),('Mortar',mort)):br.inputs[k].default_value=(*col(c),1)
    L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],br.inputs['Vector']);L(br.outputs[0],b.inputs['Base Color']);bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.03;bp.invert=True;L(br.outputs['Fac'],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=.7;return m
def ngrid(c,s,z=.01,x=(-40,40),y=(-8,60),d=1.5,r=.018):
    b=MB();m=em(c,s);[b.add(box(r*2,y[1]-y[0],r),m,False,(a,(y[0]+y[1])/2,z)) for a in np.arange(x[0],x[1]+.1,d)];[b.add(box(x[1]-x[0],r*2,r),m,False,((x[0]+x[1])/2,a,z)) for a in np.arange(y[0],y[1]+.1,d)];return b.obj()
circ=lambda r,n=40,a0=0,a1=2*pi:[(r*math.cos(a0+(a1-a0)*i/n),0,r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def s_night():
    cam_table2(2);K.NOGL[0]=True;one(box(60,28,.4),nm([(.3,'#07060f'),(.7,'#100d1e')],1,6,.16,.08,.01,Coat_Weight=.5),(0,2,-.2),smooth=False);daylight0(.05,'#4050a0');wall(brick(),15,24)
    P,Cn,Y_,G_,O_='#ff2fb0','#22e0ff','#ffe23a','#4aff8a','#ff7a1e';z=3.6;W=14.8
    neon(circ(1.5),Cn,10,.06,(-13.5,W,z));neon([(0,0,0),(.8,0,1.3),(.1,0,1.2),(.9,0,2.7),(-.5,0,.9),(.2,0,1.0)],Y_,11,.06,(-9.4,W,z-1.5),closed=True);neon([(math.sin(i*4*pi/5)*1.5,0,math.cos(i*4*pi/5)*1.5) for i in range(5)],P,10,.06,(-5,W,z),closed=True);neon([(-1.3,0,-1),(1.3,0,-1),(0,0,1.3)],G_,10,.06,(-.6,W,z),closed=True);neon([(16*math.sin(t)**3/11,0,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/11) for t in np.linspace(0,2*pi,40)],P,10,.06,(4,W,z));neon([(-1.1,0,-1.1),(1.1,0,-1.1),(1.1,0,1.1),(-1.1,0,1.1)],O_,10,.06,(8.2,W,z),closed=True);neon(circ(.45),O_,10,.05,(8.2,W,z));neon([(-.75,0,.6),(-.5,0,1.15),(.1,0,1.4),(.7,0,1.1),(.8,0,.5),(.1,0,-.1),(0,0,-.7)],Cn,10,.06,(12.2,W,z),smooth_=True);one(sph(.1,12,8),em(Cn,12),(12.2,W,z-1.2))
    for x,c in((-13,Cn),(-5,P),(4,P),(12,Cn),(-.6,G_)):pt((x,13.4,z),420,c,1.2,.3)
    for a,b,c in((52,560,Cn),(1088,560,P)):x,y,_=scr(a,b);neon(circ(.45,30),c,12,.05,(x,y,.5));pt((x,y-.3,.5),60,c,.3)
    die(*scr(95,850)[:2],.5,.4,'#0c0a1c','#22e0ff',0,9);die(*scr(1070,846)[:2],.5,-.3,'#0c0a1c','#ff2fb0',0,9,(6,2,1));die(*scr(990,866)[:2],.4,.2,'#0c0a1c','#ffe23a',0,9,(3,4,1))
    for a,b,c in((330,866,P),(560,868,Cn),(780,866,Y_)):x,y,_=scr(a,b);one(box(1.1,.06,.05),em(c,10),(x,y,.04),(0,0,U(-.1,.1)),bevel=.02)
    return dict(bloom=.28,vig=.35,exp=.35)
def daylight0(w,c):
    wd=bpy.data.worlds.new('w');K.S.world=wd;wd.use_nodes=True;g=next(n for n in wd.node_tree.nodes if n.type=='BACKGROUND');g.inputs[0].default_value=(*col(c),1);g.inputs[1].default_value=w
def s_synthwave():
    cam_land(4.0,15,20);sky([(0,'#ff5a9a'),(.06,'#c0308a'),(.2,'#4a1470'),(1,'#0a0424')],.5,1,stars=1.2);plane(mat('#0a0420',.18,Coat_Weight=.5),300);ngrid('#ff3ad0',4.5,.012,(-60,60),(-8,90),1.6,.022)
    b=MB();n=90;V=[];F=[]
    def sunmesh():
        m=em('#ffffff',1);V=[];F=[];r=30
        for k in range(26):
            z0=-r+2*r*k/26;z1=z0+2*r/26*(.52+.48*min(1,k/17));
            if k<4:continue
            w0=math.sqrt(max(0,r*r-z0*z0));w1=math.sqrt(max(0,r*r-z1*z1));i=len(V);V+=[(-w0,0,z0),(w0,0,z0),(w1,0,z1),(-w1,0,z1)];F.append((i,i+1,i+2,i+3))
        return V,F
    m=fade([(0,'#ff2f9a'),(.5,'#ff8a3a'),(1,'#ffe25a')],2.2,2,((0,1),(1,1)));o=one(sunmesh(),m,(-3,200,16));o.visible_shadow=False
    def f(X,Y):e=smooth(10,26,np.abs(X))*smooth(16,36,Y);return e*(13*np.maximum(ridge(X*.05,Y*.05,3,6),0)**1.2)-.05
    t=terrain(-110,110,14,90,3.2,f,mat('#120630',.35),False);w=terrain(-110,110,14,90,3.2,lambda X,Y:f(X,Y)+.03,em('#4ad8ff',2.2),False);q=w.modifiers.new('w','WIREFRAME');q.thickness=.07
    for a,b_,h,r in((20,400,7,.2),(95,330,8,.6),(1080,370,7.5,2.8),(1150,300,8,2.4),(1020,280,7,3.0)):palm(*at(a,b_),h,rz=r,dark=True)
    def car(x,y,rz,s):
        b=MB();p=mat('#b01a6a',.12,.6,Coat_Weight=1);k=mat('#08060e',.06,.2,Coat_Weight=.8);P=[(-2.1,.35),(-2.15,.7),(-1.0,.86),(-.35,1.22),(.75,1.24),(1.45,.95),(2.1,.9),(2.15,.4)];V,F=prism(P,1.7,-.85);b.add((V,F),p,False,rot=(pi/2,0,0));P=[(-.9,.9),(-.32,1.19),(.7,1.21),(1.25,.96)];V,F=prism(P,1.74,-.87);b.add((V,F),k,False,rot=(pi/2,0,0));[b.add(cyl(.37,.37,.25,26),k,False,(q,r*.8-.12,.37),(-pi/2,0,0)) for q in(-1.3,1.35) for r in(-1,1)];b.add(box(.04,1.5,.1),em('#ff2040',14),False,(2.17,0,.72));b.obj((x,y,0),(0,0,rz),s,bevel=.05);pt((x+2.6*s*math.cos(rz),y+2.6*s*math.sin(rz),.5),60,'#ff2050',.3)
    car(*at(1075,720),-1.95,.62)
    for a,b_,c in((40,860,'#22e0ff'),(120,846,'#ff3ad0'),(960,866,'#22e0ff')):x,y=at(a,b_);neon([(-.35,0,0),(.35,0,0),(0,0,.6)],c,12,.035,(x,y,.04),closed=True);pt((x,y-.2,.3),14,c,.2)
    return dict(bloom=.22,vig=.3,exp=.15)
def s_arcade():
    cam_land(4.0,19,20);daylight0(.05,'#5040a0');m=nm([(.36,'#140a30'),(.5,'#1c0f44'),(.62,'#2a1260')],.8,3,.55,.1,coords='World');plane(m,60);b=MB()
    for i in range(420):
        x,y=U(-16,16),U(-5,18);c=RC(['#ff2fb0','#22e0ff','#ffe23a','#4aff8a','#ff7a1e']);k=i%3
        if k==0:b.add(box(.28,.03,.004),em(c,1.6),False,(x,y,.004),(0,0,U(0,3)))
        elif k==1:b.add(torus(.1,.013,18,4),em(c,1.6),True,(x,y,.003))
        else:b.add(tube([(x+j*.07,y+(.05 if j%2 else -.05),.004) for j in range(6)],.012,4),em(c,1.6))
    b.obj();one(box(60,.3,14,0),brick('#1a1030','#120a24','#0a0616'),(0,17.5,0),smooth=False)
    SCN=[]
    def cab(x,y,rz,c,s=1,k=0):
        b=MB();P=[(-.55,0),(.6,0),(.6,2.75),(-.35,2.75),(-.42,2.35),(.0,2.15),(-.12,1.35),(-.72,1.2),(-.72,1.0)];V,F=prism(P,1.1,-.55);b.add((V,F),mat('#15102a',.35,Coat_Weight=.4),False,rot=(pi/2,0,0))
        for q in(-.58,.58):V,F=prism(P,.06,-.03);b.add((V,F),mat(c,.3,Coat_Weight=.5,Emission_Color=c,Emission_Strength=.35),False,(0,q,0),(pi/2,0,0))
        b.add(box(.06,1.04,.34),em(c,7),False,(-.4,0,2.55),(0,-.17,0));R_=Euler((0,.15,0)).to_matrix();b.add(box(.04,.98,.78),mat('#04060f',.1),False,(-.075,0,1.74),(0,.15,0));cs=['#ff3a5a','#ffe23a','#3aff8a','#3ac8ff','#ffffff']
        for j in range(7):
            for i in range(9):
                if (j in(0,1,2) and (i+j)%2==0) or (j==6 and abs(i-(3+k%3))<1) or (j in(3,4) and R()<.16):b.add(box(.02,.08,.075),em(cs[j%5] if j<6 else '#ffffff',7),False,(-.125-.0*j+ (j-3)*-.016,-.42+i*.105,2.04-j*.1),(0,.15,0))
        b.add(sph(.065,14,10),mat('#e02020',.2,Coat_Weight=.6),True,(-.5,.28,1.5));b.add(cyl(.018,.018,.22,8),STEEL(),True,(-.5,.28,1.27));[b.add(cyl(.045,.045,.06,14),em(cs[i],5),True,(-.5,-.05-i*.13,1.28)) for i in range(4)];b.obj((x,y,0),(0,0,rz+pi/2),s);pt((x+1.3*s*math.sin(rz)*1,y-1.3*s*math.cos(rz),1.8*s),38,c,.4)
    CC=['#ff2f7a','#22c8ff','#ffb020','#4aff8a','#b05aff']
    for i,x in enumerate(np.linspace(-17,17,14)):cab(x,15.8,0,CC[i%5],1.2,i)
    cab(*at(58,470),.75,CC[0],1.15,1);cab(*at(40,330),.7,CC[1],1.15,2);cab(*at(1092,500),-.75,CC[4],1.1,0);cab(*at(1100,360),-.7,CC[2],1.15,1);cab(*at(1030,300),-.4,CC[3],1.1,2)
    neon([(-14,0,5.6),(14,0,5.6)],'#ff2fb0',10,.07,(0,17.2,0));neon([(-14,0,6.0),(14,0,6.0)],'#22e0ff',10,.07,(0,17.2,0))
    for i,(a,b_) in enumerate(((70,862),(105,850),(140,868),(1070,858),(1035,868),(700,866),(400,868))):coin(*at(a,b_),.13,'#f0c05a',0,RC([1,3,5]))
    return dict(bloom=.22,vig=.35,exp=.55)
def s_cyberpunk():
    cam_land(3.8,14,20);sky([(0,'#3a1a5a'),(.12,'#1a1038'),(1,'#05040f')],.5,1,clouds=(.5,'#2a1440',.8));g=nm([(.4,'#08090f'),(.6,'#14161f')],.5,8,.2,.2,.02,rr=(.03,.42),coords='World',Coat_Weight=.3);plane(g,200)
    for s in(-1,1):
        for i in range(9):h=U(16,42);w=U(5,8);o=skyscraper(w,w,h,RC([('#ffcf6a','#ff5ac0'),('#4ae0ff','#b8f0ff'),('#ffd9a0','#4ae0ff')]),U(.25,.5),'#0a0b16',4.5,.8,.7);o.location=(s*(15.5+U(0,4)+i*.6),4+i*7.5,0)
    for i in range(11):h=U(22,50);o=skyscraper(7,7,h,('#4ae0ff','#ff5ac0'),.35,'#0a0b16',3.5,.9,.8);o.location=(-34+i*7,74+U(-5,5),0)
    Cc=['#ff2fb0','#22e0ff','#f4ff3a','#ff6a1e','#7a5aff']
    def sign(x,y,z,w,h,c,rz,k):
        b=MB();b.add(box(w,.2,h),mat('#0a0a14',.4),False);E=em(c,11)
        for q in((0,h/2-.08,w-.1,.08),(0,-h/2+.08,w-.1,.08)):b.add(box(q[2],.06,q[3]),E,False,(q[0],-.12,q[1]))
        for q in(-1,1):b.add(box(.08,.06,h-.1),E,False,(q*(w/2-.08),-.12,0))
        n=max(1,int(h/w*1.1));rs=random.Random(k)
        for j in range(n):
            cz=h/2-(j+.5)*h/n;u=min(w,h/n)*.28
            for q in range(5):
                a=rs.choice([0,pi/2]);b.add(box(u*rs.uniform(.7,1.7),.06,.1),em(Cc[(k+1)%5],11),False,(rs.uniform(-.5,.5)*u,-.12,cz+rs.uniform(-.8,.8)*u),(0,a,0))
        b.obj((x,y,z),(0,0,rz))
    for i in range(7):sign(-12+U(-.4,.2)-i*.4,4+i*6.5,U(4.5,11),U(1.6,2.4),U(3,6),Cc[i%5],.9,i);sign(12+U(-.2,.4)+i*.4,6+i*6.5,U(4.5,11),U(1.6,2.4),U(3,6),Cc[(i+2)%5],-.9,i+9)
    for i in range(8):pt((U(-11,-9),2+i*6,U(3,6)),800,Cc[i%5],.8,.04);pt((U(9,11),4+i*6,U(3,6)),800,Cc[(i+2)%5],.8,.04)
    for i in range(6):
        x,y,z=U(-12,12),U(14,50),U(7,16);b=MB();b.add(sph(1,20,10,.32),mat('#15151f',.2,.5),True,(0,0,0),(0,0,0),(1.4,.7,1));b.add(box(.5,.1,.1),em('#ff3030',20),False,(1.3,0,0));b.add(box(.3,.5,.08),em('#c0e8ff',24),False,(-1.35,0,0));b.obj((x,y,z),(0,0,RC([0,pi])+U(-.3,.3)))
    st=MB();[st.add(box(.4,2.4,.012,0),mat('#b8bcc8',.5),False,(-6.6+i*1.1,12.5,.004)) for i in range(13)];st.obj()
    for a,b_,c in((45,620,Cc[1]),(1105,640,Cc[0])):x,y=at(a,b_);q=MB();q.add(cyl(.14,.12,1.1,18),mat('#1a1a24',.4,.6));q.add(cyl(.145,.145,.12,18),em(c,16),True,(0,0,.85));q.obj((x,y,0));pt((x,y-.3,.9),50,c,.2)
    for a,b_,r in((80,862,.3),(1060,858,-.4)):x,y=at(a,b_);q=MB();q.add(box(.9,.6,.5,0),mat('#20222e',.35,.6),False);q.add(box(.92,.06,.06,.22),em(RC(Cc),12),False);q.obj((x,y,0),(0,0,r),.8,bevel=.03)
    b=MB()
    for i in range(700):y=U(-5,30);x=U(-.9,.9)*(y+9);z=U(0,10);b.add(box(.006+.0006*(y+9),.006,U(.25,.6)),mat('#9ab0d0',.3,Emission_Color='#a0b8e0',Emission_Strength=.35),False,(x,y,z),(0,.06,0))
    b.obj();return dict(fog=('#3a1c58',.012,18,0),bloom=.26,vig=.35,exp=.55)
def s_retro():
    cam_land(5.2,20,20);sky([(0,'#ff8ac0'),(.12,'#b84ac0'),(.3,'#4a2a9a'),(1,'#140a3a')],.9,1,stars=.8);sun(-40,38,3.4,'#ffe0c0',1);B=MB();q=.5;gc=[mat(c,.8) for c in('#4ac85a','#3ab04a','#5ad86a')];dc=mat('#8a5a34',.9);sc=mat('#f0d880',.9);wc=mat('#2a7ae8',.15,Coat_Weight=.5)
    for i in range(-44,45):
        for j in range(-8,60):
            x,y=i*q*1.0,j*q*1.0+(-1.5);h=0
            if j>18:h=max(0,int(round((fbm(np.array(x*.11),np.array(y*.11),3,4)+.22)*9*min(1,(j-18)/14))))
            riv=abs(x-(6.2+.36*y+1.2*math.sin(y*.4)))<1.0 and h==0
            if riv:B.add(box(q,q,q),wc,False,(x,y,-q/2-.2));continue
            m=sc if abs(x-(6.2+.36*y+1.2*math.sin(y*.4)))<1.6 and h==0 else gc[(i*7+j*13)%3]
            B.add(box(q,q,q*(1+h)),m if h<6 else mat('#f4f8ff',.8),False,(x,y,-q/2+h*q/2))
    for i in range(-44,45,1):
        for j in range(60,64):h=int(3+6*abs(fbm(np.array(i*.12),np.array(j*.3),3,9))*2);B.add(box(1.0,1.0,h),mat('#6a4ac0',.8),False,(i*1.0,j*.5+4+(j-60),h/2))
    o=B.obj()
    def vox(P,x,y,s,z=0):
        b=MB();[b.add(box(1,1,1),mat(c,.5,**({} if not e else dict(Emission_Color=c,Emission_Strength=e))),False,(a,d,f+.5)) for a,d,f,c,e in P];return b.obj((x,y,z),sc=s)
    def vtree(x,y,s=.5,c=('#2a9a4a','#3ab85a')):
        P=[(0,0,k,'#7a4a24',0) for k in range(3)]
        for k in range(3,7):
            r=2 if k<5 else 1
            for a in range(-r,r+1):
                for d in range(-r,r+1):
                    if abs(a)==2 and abs(d)==2:continue
                    P.append((a,d,k,c[(a+d+k)%2],0))
        vox(P,x,y,s)
    sn=lambda v:round(v*2)/2
    for a,b_ in((35,420),(90,330),(160,262),(1060,330),(1130,262),(20,300),(950,240),(1010,262)):x,y=at(a,b_);vtree(sn(x),sn(y))
    def sprite(rows,pal,x,y,s,rz=0,e=0,z=0):
        b=MB();h=len(rows)
        for r_,row in enumerate(rows):
            for c_,ch in enumerate(row):
                if ch!='.':b.add(box(1,1,1),mat(pal[ch],.4,Coat_Weight=.3,**({} if not e else dict(Emission_Color=pal[ch],Emission_Strength=e))),False,(c_-len(row)/2+.5,0,h-r_-.5))
        return b.obj((x,y,z),(0,0,rz),s)
    hrt=['.rr.rr.','rwrrrrr','rwrrrrr','.rrrrr.','..rrr..','...r...'];co=['..yyy..','.yoyyy.','.yoyyy.','.yoyyy.','.yoyyy.','.yoyyy.','..yyy..'];gem=['..ccc..','.cwccc.','cwccccc','.ccccc.','..ccc..','...c...'];pal=dict(r='#f0283c',w='#ffffff',y='#ffc81e',o='#fff0a0',c='#2ad8ff')
    sprite(hrt,pal,*at(70,600),.115,.2,.5,.25);sprite(co,pal,*at(1090,560),.12,-.2,.5,.25);sprite(gem,pal,*at(1085,852),.075,-.15,.6,.1);sprite(co,pal,*at(70,862),.065,.2,.5,.08);sprite(hrt,pal,*at(975,866),.06,0,.5,.08);sprite(gem,pal,*at(190,868),.06,.1,.6,.08)
    for k,(x,y,z,w) in enumerate(((-16,32,9.5,5),(-3,36,11.5,6),(11,33,10,5))):
        b=MB();[b.add(box(1,1,1),mat('#ffffff',.8,Emission_Color='#ffd0f0',Emission_Strength=.35),False,(a,0,c)) for a in range(-w//2,w//2+1) for c in range(2) if not(c==1 and abs(a)>w//2-2)];b.obj((x,y,z),sc=.8)
    return dict(bloom=.06,vig=.22,exp=.05,fog=('#d07ac8',.006,24,0))
def s_zaduszki():
    cam_land(3.4,16,20);sky([(0,'#5a4668'),(.15,'#2e2648'),(1,'#0a0918')],.9,1,clouds=(.5,'#3a3050',.7));f=lambda X,Y:.07*fbm(X*.3,Y*.3,4,1);terrain(-60,60,-8,70,.4,f,nm([(.35,'#1c1a14'),(.65,'#33301f')],2,7,.95,.5,coords='World'));sun(20,30,.35,'#a8a0d8',8)
    for l in(('#b8641c','#e09a3a'),('#8a3a14','#b85a20'),('#c89a2a','#e8c860')):petals((-14,14,-5.5,18),1500,l,.085,.015,f,.04)
    st=nm([(.3,'#4a4a50'),(.7,'#7c7c84')],2,8,.75,.4,.03)
    def grave(x,y,rz,k,s=1):
        b=MB();b.add(box(1.5,2.4,.25,0),st,False,(0,-1.0,0));b.add(box(1.25,2.1,.12,.25),st,False,(0,-1.0,0))
        if k==0:P=[(-.55,0),(.55,0),(.55,1.1)]+[(.55*math.cos(a),1.1+.45*math.sin(a)) for a in np.linspace(0,pi,14)]+[(-.55,1.1)];V,F=prism(P,.22,-.11);b.add((V,F),st,False,(0,.2,.25),(pi/2,0,0))
        elif k==1:b.add(box(.24,.22,1.9,.25),st,False,(0,.2,0));b.add(box(1.0,.22,.24,1.35),st,False,(0,.2,0));b.add(box(.8,.4,.35,.25),st,False,(0,.2,0))
        else:b.add(box(1.2,.24,1.0,.25),st,False,(0,.2,0));b.add(box(1.3,.3,.12,1.25),st,False,(0,.2,0))
        b.obj((x,y,0),(0,0,rz),s,bevel=.03)
        for i in range(RC([2,3,4])):a,d=U(-.5,.5),U(-1.8,-.3);znicz(x+(a*math.cos(rz)-d*math.sin(rz))*s,y+(a*math.sin(rz)+d*math.cos(rz))*s,RC(['#b0151a','#b0151a','#e0902a','#f4ead0','#2f7a3a']),.8*s,7,.37*s)
    for i,(a,b) in enumerate(((50,420),(1095,440),(150,330),(1020,330),(20,300),(1140,300),(330,262),(520,255),(720,255),(900,262),(1300,300),(1480,330))):grave(*at(a,b),U(-.15,.15)+(.35 if a<200 else -.35 if 1000<a<1200 else 0),i%3)
    for i in range(26):x=U(-30,30);y=U(22,40);grave(x,y,U(-.1,.1),i%3) if i%2 else znicz(x,y,RC(['#b0151a','#e0902a']),1,0)
    for a,b,s,c in((50,855,.62,'#b0151a'),(98,868,.5,'#e0902a'),(150,852,.58,'#b0151a'),(205,870,.45,'#f4ead0'),(1090,852,.62,'#b0151a'),(1035,866,.5,'#2f7a3a'),(980,856,.55,'#b0151a'),(925,872,.42,'#e0902a'),(32,660,.8,'#b0151a'),(1112,680,.8,'#b0151a')):znicz(*at(a,b),c,s,16*s)
    for i,(a,b,h) in enumerate(((15,330,10),(180,250,11),(1000,250,10),(1170,285,11),(620,215,12),(1420,250,11))):t=tree(h,bark='#2a221c',seed=i+3,leaves=False,lv=5,spread=.5);t.location=(*at(a,b),0)
    def mum(x,y,c,s=1):b=MB();b.add(lathe([(0,0),(.16,0),(.2,.26),(0,.26)],18),mat('#7a3a22',.8));rs=np.random.RandomState(int(x*97)%999);n=420;d=rs.normal(0,1,(n,3));d[:,2]=np.abs(d[:,2]);d/=np.linalg.norm(d,axis=1)[:,None];p=d*.3+np.array([0,0,.34]);D,u,v=basis(d);b.quads(np.stack([p-u*.02,p+d*.07-v*.03,p+d*.11,p+d*.07+v*.03],1),leaf(*c));b.obj((x,y,0),sc=s)
    mum(*at(270,858),('#f4ead0','#ffffff'),1);mum(*at(330,872),('#e0a81c','#f6d04a'),.8);mum(*at(860,862),('#e0a81c','#f6d04a'),1);return dict(fog=('#4a3f5c',.016,12,0),bloom=.2,vig=.3,exp=1.25)
def s_szaruga():
    cam_land(3.8,15,20);sky([(0,'#9aa0a8'),(.3,'#767c86'),(1,'#565c66')],.75,.95,clouds=(.7,'#6a707a',.9));sun(-20,50,.5,'#d8e0f0',20);g=nm([(.4,'#2a2d32'),(.6,'#44484e')],.5,8,.3,.3,.03,rr=(.05,.5),coords='World',Coat_Weight=.2);plane(g,200)
    b=MB();[b.add(box(1.14,.74,.1),nm([(.3,'#4a4d52'),(.7,'#666a70')],1.5,6,.35,.3,rr=(.12,.5),coords='World'),False,(i*1.17+(j%2)*.58,j*.77,-.04)) for i in range(-16,17) for j in range(-8,22)];b.obj(bevel=.015,seg=2)
    for s in(-1,1):
        for i in range(6):o=house(6,6,U(9,12),2.4,RC(['#8a8680','#9a8a7a','#7a8088','#94887c']),'#3a3436',4,.35,'#4a4644',False,4,'#ffc878',3.2,False);o.location=(s*(15.5+i*.8),5+i*6.6,0);o.rotation_euler=(0,0,-s*pi/2)
    for i in range(7):o=house(7,6,U(9,13),2.4,RC(['#8a8680','#9a8a7a','#7a8088']),'#3a3436',4,.35,'#4a4644',False,4,'#ffc878',3.2,False);o.location=(-22+i*7.4,48,0)
    for i,(a,b_,h) in enumerate(((20,380,9),(120,270,10),(1120,330,9.5),(1030,262,10),(1290,300,9))):t=tree(h,('#8a5a24','#a8782c'),'#28241f',5,i+5,2,.1,spread=.5);t.location=(*at(a,b_),0)
    def lamp(x,y,s=1):b=MB();k=mat('#15171a',.4,.7);b.add(lathe(pro([(0,0),(.25,0),(.22,.3),(.09,.5),(.07,3.6),(.12,3.75),(0,3.8)],4),14),k);b.add(lathe([(.14,3.8),(.26,4.35),(.1,4.4)],6),em('#ffd08a',7),False);b.add(lathe([(.3,4.35),(0,4.75)],6),k,False);b.obj((x,y,0),sc=s);pt((x,y-.1,4.0*s),420,'#ffc070',.25,.5)
    lamp(*at(62,560));lamp(*at(1085,520));lamp(*at(150,300));lamp(*at(980,300))
    def bench(x,y,rz):b=MB();w=wood('#5a3a24','#2e1c10',.4,.3);[b.add(box(2.2,.16,.06,.5),w,False,(0,q*.2,0)) for q in(-1,0,1)];[b.add(box(2.2,.05,.16,.75+.24*q),w,False,(0,.36+.04*q,0)) for q in(0,1)];k=mat('#15171a',.4,.7);[b.add(box(.07,.6,.5,0),k,False,(q*.9,.05,0)) for q in(-1,1)];[b.add(box(.07,.07,.65,.5),k,False,(q*.9,.34,0)) for q in(-1,1)];b.obj((x,y,0),(0,0,rz),bevel=.012)
    bench(*at(50,740),.6);umbrella(*at(1085,800),.62,('#d8323c','#b8202c'),.9,(1.05,0,.45),1.3);petals((-12,12,-5.5,14),420,('#a8642a','#d8a03a'),.09,.018);b=MB()
    for i in range(900):y=U(-5,30);x=U(-.9,.9)*(y+9);b.add(box(.005+.0005*(y+9),.005,U(.25,.55)),mat('#c8d0dc',.3,Emission_Color='#c8d4e8',Emission_Strength=.25),False,(x,y,U(0,10)),(0,.08,0))
    b.obj();return dict(fog=('#8a9098',.016,14,0),bloom=.1,vig=.3,exp=.1,sat=.85)
