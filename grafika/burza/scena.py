"""Motyw „Burza” (3.36.0): sztormowe morze, latarnia na skale, żaglowiec. Trzy przejścia tej samej sceny: zwykłe światło, piorun z lewej, piorun z prawej.
v/bin/python -W ignore grafika/burza/scena.py <katalog> [-w 1600] [-s 14] [--maska]     Potem: zloz.py <katalog>"""
import sys,os,argparse;H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(H_))
import kit;from kit import *;from props import *
import cv2
a=argparse.ArgumentParser();a.add_argument('out');a.add_argument('-w',type=int,default=1600);a.add_argument('-s',type=int,default=14);a.add_argument('--maska',action='store_true');a.add_argument('--tylko');A=a.parse_args();os.makedirs(A.out,exist_ok=True)
POCH=7.7;WYS=6.4;F0=20/36*1600
def ocean(q=44,skala=2.9,wiatr=17,rozm=92,ziarno=4,czas=3.2):
    """kafelek fal z modyfikatora Ocean -> przesunięcia i piana na siatce n×n"""
    d=bpy.data.meshes.new('oc');o=bpy.data.objects.new('oc',d);kit.C.objects.link(o);m=o.modifiers.new('oc','OCEAN');m.geometry_mode='GENERATE';m.resolution=m.viewport_resolution=q;m.spatial_size=rozm;m.wave_scale=skala;m.wind_velocity=wiatr;m.choppiness=1.35;m.wave_alignment=.45;m.wave_direction=math.radians(-68);m.damping=.35;m.random_seed=ziarno;m.time=czas;m.wave_scale_min=.02;m.use_foam=True;m.foam_layer_name='piana';m.foam_coverage=.0
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();n=int(round(len(e.vertices)**.5));c=np.empty(n*n*3,np.float32);e.vertices.foreach_get('co',c);c=c.reshape(n,n,3)
    f=np.zeros(len(e.attributes['piana'].data)*4,np.float32);e.attributes['piana'].data.foreach_get('color',f);f=f.reshape(-1,4)[:,0];lv=np.empty(len(e.loops),np.int32);e.loops.foreach_get('vertex_index',lv);pf=np.zeros(n*n,np.float32);pf[lv]=f;pf=pf.reshape(n,n)
    g=np.linspace(-rozm/2,rozm/2,n);ax=0 if abs(np.polyfit(np.arange(n),c[0,:,0],1)[0])<.01 else 1
    if ax==0:c=c.transpose(1,0,2);pf=pf.T
    X,Y=np.meshgrid(g,g);D=np.stack([c[...,0]-X,c[...,1]-Y,c[...,2]],-1);print('szew',np.abs(D[0]-D[-1]).max(),np.abs(D[:,0]-D[:,-1]).max(),'ax',ax,D[...,:2].reshape(-1,2).mean(0));bpy.data.objects.remove(o);return D[:-1,:-1],pf[:-1,:-1],rozm
def prob(T,L,x,y):
    n=T.shape[0];u=((x/L)%1*n).astype(np.float32);v=((y/L)%1*n).astype(np.float32);t=np.pad(T,((3,3),(3,3))+((0,0),)*(T.ndim-2),mode='wrap');return cv2.remap(t.astype(np.float32),u+3,v+3,cv2.INTER_CUBIC)
SKALY=[]   # (x,y,r) – przy nich zbiera się piana
def skala(px,py,s,seed,sq=(1.15,1,.75),z=-.2,rough=.5):
    x,y=at(px,py);o=one(rockvf(seed,6,rough*.72,sq),BAZ,(x,y,z),(0,0,seed*1.7),s);d=o.data;c=np.empty(len(d.vertices)*3);d.vertices.foreach_get('co',c);c=c.reshape(-1,3);n=c/np.linalg.norm(c,axis=1,keepdims=True);q=c*3.1+seed*5;w_=q[:,2]*1.5+q[:,0]*.35+.5*fbm(q[:,0]*.5,q[:,1]*.5,3,seed);k=.075*ridge(q[:,0]*.7+q[:,2]*.5,q[:,1]*.7-q[:,2]*.4,5,seed,.42)+.022*fbm(q[:,0]*2.2+q[:,2],q[:,2]*2.2+q[:,1],4,seed+3)-.05*smooth(.36,.5,np.abs(w_-np.round(w_)));c=c+n*k[:,None];d.vertices.foreach_set('co',c.ravel());d.update();SKALY.append((x,y,s*1.05));return x,y
def buduj():
    global BAZ
    kit.reset(77);c=cam((0,-9,WYS),(0,1,WYS-10*math.tan(math.radians(POCH))),20)
    BAZ=nm([(.30,'#0f1215'),(.52,'#23282c'),(.75,'#454b50')],2.6,11,.62,.85,.045,bscale=7,Coat_Weight=.22,Coat_Roughness=.22,Specular_IOR_Level=.45)
    # ---- skały
    lx,ly=at(1230,512,0);SK=[]
    for px,py,s,sd,sq in((1243,500,3.5,3,(1.25,1,.52)),(1333,522,3.7,11,(1.2,1,.74)),(1146,540,2.2,5,(1.3,1,.60)),(1128,548,1.45,17,(1.2,1,.95)),(1170,553,1.25,18,(1.3,1,.9)),(1211,554,1.3,19,(1.2,1,.9)),(1254,551,1.6,20,(1.2,1,1.0)),(1298,546,1.7,31,(1.2,1,1.1)),(1086,566,1.35,8,(1.3,1,.7)),(1430,556,2.9,14,(1.2,1,.66)),(1540,580,2.5,9,(1.2,1,.7))):skala(px,py,s,sd,sq)
    for px,py,s,sd,sq in((70,880,1.25,21,(1.3,1,.85)),(-40,760,2.1,22,(1.2,1,1.0)),(190,930,.95,23,(1.3,1,.75)),(1262,862,1.15,24,(1.3,1,.82)),(1385,890,1.4,25,(1.2,1,.8)),(1570,840,2.1,26,(1.2,1,1.0)),(1165,930,.8,27,(1.4,1,.75)),(345,950,.75,28,(1.4,1,.7))):skala(px,py,s,sd,sq)
    # ---- latarnia
    zb=1.55;H=8.4;W=nm([(.35,'#b9b5ab'),(.65,'#dedad0')],2.2,8,.55,.25,.02,Coat_Weight=.3);C=nm([(.35,'#7a1a18'),(.65,'#a52a22')],2.2,8,.5,.25,.02,Coat_Weight=.3);K_=mat('#14171b',.35,.7);r=lambda z:.86-.30*(z/H)**.8
    b=MB();n=7
    for i in range(n):
        z0,z1=H*i/n,H*(i+1)/n;b.add(lathe([(r(z0+(z1-z0)*t/6),z0+(z1-z0)*t/6) for t in range(7)],64),W if i%2==0 else C,True)
    b.add(lathe([(0,-.9),(1.18,-.9),(1.12,.12),(.98,.22),(.86,.22)],48),nm([(.3,'#4a4d50'),(.7,'#6c6f70')],3,7,.7,.5,.04),False)
    b.obj((lx,ly,zb));g=MB();zt=H
    g.add(lathe([(.50,-.32),(.66,-.16),(.94,-.04),(.98,0),(.98,.07),(0,.07)],56),K_,False,(0,0,zt))
    for i in range(18):a=2*pi*i/18;g.add(cyl(.018,.018,.46,8),K_,True,(.92*math.cos(a),.92*math.sin(a),zt+.07))
    for h in(.22,.36,.52):g.add(torus(.92,.016 if h<.5 else .026,56,8),K_,True,(0,0,zt+h))
    for i in range(10):a=2*pi*i/10;g.add(cyl(.026,.026,.98,8),K_,True,(.50*math.cos(a),.50*math.sin(a),zt+.27))
    g.add(cyl(.54,.54,.22,40),W,False,(0,0,zt+.07));[g.add(torus(.50,.02,40,8),K_,True,(0,0,zt+h)) for h in(.58,.90)]
    g.add(lathe(pro([(.66,1.22),(.62,1.30),(.40,1.62),(.16,1.80),(.10,1.92),(.13,2.0),(.05,2.10),(0,2.12)],5),40),K_,True,(0,0,zt));g.add(cyl(.018,.008,.75,8),K_,True,(0,0,zt+2.1));g.obj((lx,ly,zb))
    one(lathe(pro([(0,.42),(.17,.50),(.24,.72),(.17,.96),(0,1.06)],6),28),em('#ffdc92',34),(lx,ly,zb+zt)).visible_shadow=False
    pt((lx,ly-.1,zb+zt+.75),900,'#ffd488',.2,.4);pt((lx-1.0,ly-1.6,zb+zt+.6),130,'#ffd488',.3,.2)
    okno=em('#ffb44e',7);w=MB()
    for z,sz in((1.0,1),(3.3,.85),(5.6,.75)):
        rr_=r(z)+.012;w.add(box(.26*sz,.10,.46*sz),okno,False,(-.12,-rr_+.03,z+.3))
        for dx in(-.15*sz,0,.15*sz):w.add(box(.03,.13,.52*sz),K_,False,(-.12+dx,-rr_+.02,z+.3))
        for dz in(-.26*sz,0,.26*sz):w.add(box(.33*sz,.13,.03),K_,False,(-.12,-rr_+.02,z+.3+dz))
    w.obj((lx,ly,zb))
    # ---- domek latarnika
    hx,hy=lx-2.02,ly-.30;hz=1.25;h=MB();sz=nm([(.3,'#a29c90'),(.7,'#cfc9bc')],3,8,.7,.4,.03);rf=nm([(.35,'#23272c'),(.65,'#3c4249')],3,6,.4,.5,.04,0,(1,6,1),Coat_Weight=.4);h.add(box(2.1,1.5,1.25,0),sz,False);V=np.array([(-1.05,-.75,1.25),(-1.05,.75,1.25),(-1.05,0,1.95),(1.05,-.75,1.25),(1.05,.75,1.25),(1.05,0,1.95)],float);h.add((V,[(0,2,1),(3,4,5)]),sz,False)
    for s_ in(-1,1):h.add(T(box(2.4,1.12,.09),(0,s_*.42,1.60),(-s_*.755,0,0)),rf,False)
    h.add(box(.34,.34,.85),nm([(.3,'#5a3a30'),(.7,'#7c5244')],5,5,.8,.5,.04),False,(.6,.15,1.95))
    for dx in(-.62,.62):
        h.add(box(.42,.06,.46),okno,False,(dx,-.755,.72));[h.add(box(.035,.09,.54),K_,False,(dx+q,-.765,.72)) for q in(-.23,0,.23)];[h.add(box(.5,.09,.035),K_,False,(dx,-.765,.72+q)) for q in(-.25,0,.25)]
    h.add(box(.40,.08,.92,0),mat('#26323a',.5),False,(0,-.76,0));h.obj((hx,hy,hz),(0,0,.10),bevel=.012,seg=2);pt((hx-.6,hy-1.3,hz+.7),26,'#ffb04a',.2);pt((hx+.6,hy-1.3,hz+.7),22,'#ffb04a',.2)
    MB().add(box(3.9,2.4,1.2,-1.1),nm([(.3,'#3a3d40'),(.7,'#565a5c')],2.5,8,.7,.6,.06),False).obj((lx-1.35,ly-.1,zb-.25),bevel=.12)
    # ---- żaglowiec w oddali
    f=70.;sy=f-9;sx=(84/1600-.5)/(20/36)*f;b=MB();hu=mat('#1a1410',.5,Coat_Weight=.4);zg=mat('#8f8a7c',.85,Sheen_Weight=.3);V=[];n=24;m=8
    for i in range(n+1):
        t=i/n*2-1;w=1.35*(1-abs(t)**3.2)**.6+.04;zz=.95+.55*t*t+.25*max(0,t)
        for j in range(m+1):u=j/m*2-1;V.append((t*5.2+.6*(1 if t>0 else .2)*(1-abs(u))*0+.9*max(0,t)**3*(abs(u)),w*u,zz-(1.75)*(1-abs(u)**2.6)))
    F=[(i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1) for i in range(n) for j in range(m)];b.add((np.array(V),F),hu);b.add(box(9.4,2.2,.08),mat('#3a2a1a',.6),False,(0,0,.95));b.add(box(2.3,2.0,.9),hu,False,(-3.9,0,1.65));b.add(tube([(5.0,0,1.7),(8.2,0,2.9)],[.13,.05],8),hu)
    for mx,mh,ZG in((2.4,8.6,((3.0,2.6),(5.6,2.0))),(-1.0,9.6,((3.2,2.9),(6.1,2.2))),(-3.9,6.6,((3.4,1.6),))):
        b.add(cyl(.13,.05,mh,10),hu,True,(mx,0,.9))
        for z,w in ZG:
            b.add(tube([(mx,-w,z+2.3),(mx,w,z+2.3)],.06,8),hu);P=[];nn=10
            for i in range(nn+1):
                for j in range(nn+1):u=i/nn*2-1;v=j/nn;P.append((mx+.75*math.sin(pi*v)*(1-.6*u*u)+.1,u*w*(1-.10*(1-v)),z+2.25*v+.1*u*u*(1-v)))
            b.add((np.array(P),[(i*(nn+1)+j,(i+1)*(nn+1)+j,(i+1)*(nn+1)+j+1,i*(nn+1)+j+1) for i in range(nn) for j in range(nn)]),zg)
    for x0,z0,x1,z1 in((8.2,2.9,2.4,8.9),(5.2,1.8,2.4,6.4),(2.4,9.3,-1.0,10.2),(-1.0,10.3,-3.9,7.3),(-3.9,7.3,-5.2,1.6),(-1,8,2.4,1.2),(-3.9,5,-1,1.2)):b.add(tube([(x0,0,z0),(x1,0,z1)],.025,5),hu)
    for P3 in(((8.0,0,3.1),(2.7,0,8.3),(3.2,0,2.9)),((5.6,0,2.4),(2.6,0,6.6),(2.9,0,2.3)),((2.0,0,8.6),(-.8,0,9.9),(-.6,0,5.2)),((-4.1,0,6.9),(-4.1,0,2.4),(-7.2,0,3.1)),((-4.1,0,6.9),(-7.2,0,3.1),(-6.3,0,5.6))):
        p,q,w_=[np.array(v,float) for v in P3];V=[];nn=8;ID={}
        for i in range(nn+1):
            for j in range(nn+1-i):u_,v_=i/nn,j/nn;ID[i,j]=len(V);V.append(tuple(p*(1-u_-v_)+q*u_+w_*v_+np.array((0,-1.5*u_*v_*(1-u_-v_)*9-.0,0))))
        b.add((np.array(V),[(ID[i,j],ID[i+1,j],ID[i,j+1]) for i in range(nn) for j in range(nn-i)]+[(ID[i+1,j],ID[i+1,j+1],ID[i,j+1]) for i in range(nn) for j in range(nn-i-1)]),zg)
    b.add(sph(.16,12,8),em('#ffb450',40),True,(-5.0,0,2.7));b.add(box(.7,.05,.3),em('#ffb450',10),False,(-3.9,-1.02,1.7));st=b.obj((sx,sy,1.3),(.07,-.13,math.radians(-33)),.92);pt((sx-2.6,sy-2.4,3.2),60,'#ffb450',.3)
    # ---- morze: siatka liczona z ekranu, przesunięta falami
    D,P,L=ocean();print('fala',D.reshape(-1,3).min(0),D.reshape(-1,3).max(0),'piana',P.mean(),flush=True)
    NX,NY=1150,900;u=np.linspace(-1.22,1.22,NX);t=np.linspace(0,1,NY);fy=20/36*1600;yp=450-fy*math.tan(math.radians(POCH))+1.2+(1130-(450-fy*math.tan(math.radians(POCH))))*t**1.55
    ka=np.arctan((yp-450)/fy)+math.radians(POCH);dep=WYS/np.tan(ka);dep=np.minimum(dep,900);X=u[None]*(800/fy)*dep[:,None];Y=np.repeat(dep[:,None]-9,NX,1);k=smooth(700,90,dep)[:,None]*.75+.25
    d=prob(D,L,X,Y);f=prob(P,L,X,Y);d2=prob(D,L,X*2.7+31,Y*2.7+17)/2.7;blisko=smooth(9,34,np.hypot(X,Y+9))*.80+.20
    Z=(d[...,2]*blisko+d2[...,2]*.55)*k;XX=X+(d[...,0]*blisko+d2[...,0]*.5)*k;YY=Y+(d[...,1]*blisko+d2[...,1]*.5)*k
    sk=np.zeros_like(X)
    for x,y,r_ in SKALY:q=np.hypot(X-x,Y-y)/r_;sk=np.maximum(sk,smooth(1.95,.95,q+.55*fbm(X*.55,Y*.55,5,3)));
    i=np.arange((NY-1)*NX).reshape(NY-1,NX)[:,:-1].ravel();F=np.stack([i,i+NX,i+NX+1,i+1],-1);me=bpy.data.meshes.new('morze');me.from_pydata(np.stack([XX,YY,Z],-1).reshape(-1,3).tolist(),[],F.tolist());me.update();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    kr=np.gradient(np.gradient(Z,axis=0),axis=0);gr=smooth(.55,1.75,Z)*.9;at_=me.attributes.new('piana','FLOAT','POINT');at_.data.foreach_set('value',np.clip(np.maximum(f*1.1,0)+gr*.45,0,1.2).ravel().astype(np.float32));a2=me.attributes.new('brzeg','FLOAT','POINT');a2.data.foreach_set('value',sk.ravel().astype(np.float32));a3=me.attributes.new('wys','FLOAT','POINT');a3.data.foreach_set('value',Z.ravel().astype(np.float32))
    m=bpy.data.materials.new('morze');m['ruch']='woda';m.use_nodes=True;tt=m.node_tree;Bs=kit._bsdf(m);N=tt.nodes.new;LN=tt.links.new
    def AT(n):q=N('ShaderNodeAttribute');q.attribute_name=n;return q.outputs['Fac']
    def MR(x,a0,a1,b0=0,b1=1):q=N('ShaderNodeMapRange');q.interpolation_type='SMOOTHSTEP';[q.inputs[i].__setattr__('default_value',v) for i,v in((1,a0),(2,a1),(3,b0),(4,b1))];LN(x,q.inputs[0]);return q.outputs[0]
    def MT(op,x,y):
        q=N('ShaderNodeMath');q.operation=op
        for i,v in enumerate((x,y)):
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:LN(v,q.inputs[i])
        return q.outputs[0]
    geo=N('ShaderNodeNewGeometry').outputs['Position']
    def SZ(sc,det,st=(1,1,1),dist=0,rot=0,rough=.6):q=N('ShaderNodeTexNoise');q.inputs['Scale'].default_value=sc;q.inputs['Detail'].default_value=det;q.inputs['Distortion'].default_value=dist;q.inputs['Roughness'].default_value=rough;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;mp.inputs['Rotation'].default_value=(0,0,rot);LN(geo,mp.inputs[0]);LN(mp.outputs[0],q.inputs['Vector']);return q.outputs[0]
    drob=SZ(1.7,9,(1,1,1),.8,0,.68);smugi=SZ(.62,8,(.42,2.3,1),1.2,math.radians(14),.62)
    pi_=MR(MT('ADD',MT('MULTIPLY',AT('piana'),1.0),MT('SUBTRACT',drob,.5)),.24,.62);sm=MT('MULTIPLY',MR(MT('ADD',smugi,MT('MULTIPLY',MT('SUBTRACT',drob,.5),.45)),.60,.76),.50);br=MT('MULTIPLY',MR(MT('ADD',AT('brzeg'),MT('MULTIPLY',MT('SUBTRACT',drob,.5),3.4)),.62,1.5),.85);fo=MT('MAXIMUM',MT('MAXIMUM',pi_,sm),br)
    rp=ramp(tt,[(0,'#04090c'),(.45,'#0a181d'),(.8,'#1a3a3f'),(1,'#33605f')]);LN(MR(AT('wys'),-1.4,1.7),rp.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';LN(fo,mx.inputs[0]);LN(rp.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*kit.H('#c9d6da'),1);LN(mx.outputs[2],Bs.inputs['Base Color']);LN(MR(fo,0,1,.10,.75),Bs.inputs['Roughness']);Bs.inputs['IOR'].default_value=1.34
    bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.10;LN(MT('ADD',SZ(3.2,7,(1,.55,1),.4,.3),MT('MULTIPLY',fo,.5)),bp.inputs['Height']);LN(bp.outputs[0],Bs.inputs['Normal']);me.materials.append(m);o=bpy.data.objects.new('morze',me);kit.C.objects.link(o)
def swiat(kt):
    for o in [o for o in bpy.data.objects if o.name.startswith(('sw_','a_','s.')) or o.get('sw')]:bpy.data.objects.remove(o)
    if kt=='dzien':
        sky([(0,'#5c6e7a'),(.08,'#4a5a66'),(.25,'#27323b'),(1,'#151b21')],1,1);L=[sun(-62,24,.35,'#a9c0d4',30),sun(-28,8,.30,'#c2d2dc',25)]
    else:
        az=-38 if kt=='lewy' else 24;sky([(0,'#10151c'),(1,'#07090d')],1,1,glow=[(az,9,'#c6d2ff',2.6,26),(az,16,'#8c9ce0',.8,5)]);L=[sun(az,16,3.4,'#cad6ff',5),sun(az*.6,55,.5,'#aab8f0',40)]
    for l in L:l['sw']=1
buduj()
if A.maska:kit.maska(A.out+'/maska');print('maska');sys.exit()
def renderuj(n):
    import OpenEXR;S=kit.S;kit.render(16,9,1,A.out+'/_p',dict(bloom=0));S.render.film_transparent=True;S.cycles.samples=A.s;S.cycles.max_bounces=6;S.render.resolution_x=A.w;S.render.resolution_y=A.w*9//16;p=A.out+f'/{n}.exr';S.render.filepath=p;bpy.ops.render.render(write_still=True)
    with OpenEXR.File(p,separate_channels=True) as f:ch={k:np.array(c.pixels) for k,c in f.channels().items()}
    g=lambda s:next(v for k,v in ch.items() if k.endswith(s));z=g(next(k for k in ch if 'epth' in k or k.endswith(('.Z','.V'))));np.savez_compressed(A.out+f'/{n}.npz',a=np.stack([g('Combined.R'),g('Combined.G'),g('Combined.B'),g('Combined.A')],-1).astype(np.float16),z=np.minimum(z,1e5).astype(np.float32));os.remove(p)
LAMP=[(o,o.data.energy) for o in bpy.data.objects if o.type=='LIGHT'];EM=[(n,n.inputs[1].default_value) for m in bpy.data.materials if m.name.startswith('em') for n in m.node_tree.nodes if n.type=='EMISSION']
import time
for n in(A.tylko.split(',') if A.tylko else ['dzien','lewy','prawy']):
    t=time.time();k=1 if n=='dzien' else 0
    for o,e in LAMP:o.data.energy=e*k
    for q,e in EM:q.inputs[1].default_value=e*k
    swiat(n);fd=os.dup(1);dn=os.open('/dev/null',os.O_WRONLY);os.dup2(dn,1)
    try:renderuj(n)
    finally:os.dup2(fd,1)
    print(n,round(time.time()-t),'s',flush=True)
kit.S.camera and None
