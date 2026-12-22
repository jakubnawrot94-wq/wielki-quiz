import bpy, math, random, sys, os
import numpy as np
from mathutils import Vector, Matrix, Euler
pi=math.pi; U=random.uniform; R=random.random; RC=random.choice
def H(h,k=1):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(k*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)
def col(c): return H(c) if isinstance(c,str) else tuple(c[:3])
S=None;C=None;_M={};NOGL=[False]
POST=dict(fog=None,bloom=.12,bth=1.0,exp=0,sat=1.0,vig=.35,con=1.0,tint=(1,1,1))
def reset(seed=1):
    global S,C
    random.seed(seed);np.random.seed(seed);bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection;_M.clear();NOGL[0]=False
# ---------- szum
_P=np.random.RandomState(5).permutation(4096);_G=np.random.RandomState(6).uniform(-1,1,4096)
def vn(x,y,s=0):
    xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);fx=x-xi;fy=y-yi;u=fx*fx*fx*(fx*(fx*6-15)+10);v=fy*fy*fy*(fy*(fy*6-15)+10)
    h=lambda a,b:_G[(_P[(a+s*37)&4095]+b*57+s*101)&4095]
    return (h(xi,yi)*(1-u)+h(xi+1,yi)*u)*(1-v)+(h(xi,yi+1)*(1-u)+h(xi+1,yi+1)*u)*v
def fbm(x,y,o=5,s=0,g=.5,l=2.03):
    x=np.asarray(x,float);y=np.asarray(y,float);a=1;t=0;n=0
    for i in range(o): t=t+a*vn(x,y,s+i);n+=a;a*=g;x=x*l+3.1;y=y*l+7.7
    return t/n
def ridge(x,y,o=6,s=0,g=.5):
    a=1;t=0;n=0;x=np.asarray(x,float);y=np.asarray(y,float)
    for i in range(o): t=t+a*(1-np.abs(vn(x,y,s+i))*2);n+=a;a*=g;x=x*2.07+1.7;y=y*2.07+9.2
    return t/n
def smooth(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
# ---------- materialy
def _bsdf(m): return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def mat(c='#888888',rough=.5,metal=0,name=None,**k):
    key=('m',str(c),rough,metal,str(sorted(k.items(),key=str)))
    if key in _M: return _M[key]
    m=bpy.data.materials.new(name or 'm');m.use_nodes=True;b=_bsdf(m)
    b.inputs['Base Color'].default_value=(*col(c),1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    for a,v in k.items():
        a=a.replace('_',' ')
        b.inputs[a].default_value=(*col(v),1) if isinstance(v,(str,)) else v
    _M[key]=m;return m
def em(c,s=5):
    key=('e',str(c),s)
    if key in _M:return _M[key]
    m=bpy.data.materials.new('em');m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*col(c),1);e.inputs[1].default_value=s
    o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);_M[key]=m;return m
def glass(c='#ffffff',rough=.0,ior=1.45): return mat(c,rough,0,Transmission_Weight=1.0,IOR=ior)
def ramp(t,stops,interp='LINEAR'):
    r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.interpolation=interp;e=r.color_ramp.elements
    while len(e)>1:e.remove(e[-1])
    e[0].position=stops[0][0];e[0].color=(*col(stops[0][1]),1)
    for p,c in stops[1:]:
        q=e.new(p);q.color=(*col(c),1)
    return r
def nm(stops,scale=4,detail=6,rough=.6,bump=.2,dist=.05,metal=0,stretch=(1,1,1),distort=0,bscale=None,coords='Object',snow=None,snowc='#eef4ff',rr=None,kind='noise',**k):
    """material z szumu: stops=[(pozycja,kolor)]"""
    key=('n',str((stops,scale,detail,rough,bump,dist,metal,stretch,distort,bscale,coords,snow,snowc,rr,kind,sorted(k.items(),key=str))))
    if key in _M:return _M[key]
    m=bpy.data.materials.new('n');m.use_nodes=True;t=m.node_tree;b=_bsdf(m);L=t.links.new;N=t.nodes.new
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=(*col(v),1) if isinstance(v,str) else v
    if coords=='World': g=N('ShaderNodeNewGeometry');src=g.outputs['Position']
    else: src=N('ShaderNodeTexCoord').outputs[coords]
    mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;L(src,mp.inputs[0])
    if kind=='voronoi':
        n=N('ShaderNodeTexVoronoi');n.inputs['Scale'].default_value=scale;out=n.outputs['Distance']
    else:
        n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;n.inputs['Distortion'].default_value=distort;out=n.outputs[0]
    L(mp.outputs[0],n.inputs['Vector']);r=ramp(t,stops);L(out,r.inputs[0]);cout=r.outputs[0]
    if bump:
        n2=N('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=bscale or scale*3;n2.inputs['Detail'].default_value=detail;L(mp.outputs[0],n2.inputs['Vector'])
        bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=dist;L(n2.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    if rr:
        q=N('ShaderNodeMapRange');q.inputs[3].default_value=rr[0];q.inputs[4].default_value=rr[1];q.inputs[1].default_value=.35;q.inputs[2].default_value=.65;L(out,q.inputs[0]);L(q.outputs[0],b.inputs['Roughness'])
    if snow is not None:
        g=N('ShaderNodeNewGeometry');s=N('ShaderNodeSeparateXYZ');L(g.outputs['Normal'],s.inputs[0]);ad=N('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.35;L(out,ad.inputs[0]);L(s.outputs[2],ad.inputs[2])
        q=N('ShaderNodeMapRange');q.inputs[1].default_value=snow;q.inputs[2].default_value=snow+.12;L(ad.outputs[0],q.inputs[0])
        mx=N('ShaderNodeMix');mx.data_type='RGBA';L(q.outputs[0],mx.inputs[0]);L(cout,mx.inputs[6]);mx.inputs[7].default_value=(*col(snowc),1);cout=mx.outputs[2]
    L(cout,b.inputs['Base Color']);_M[key]=m;return m
def woda(*a,**k):
    m=nm(*a,**k);m['ruch']='woda';return m
def wood(c1='#7a4a22',c2='#3a1e0b',rough=.42,coat=.16,stretch=(.55,6,6),bump=.12): return nm([(.3,c2),(.72,c1)],1.6,9,rough,bump,.03,0,stretch,.9,14,Coat_Weight=coat,Coat_Roughness=.2)
def leaf(c,c2=None,tr=.35):
    key=('lf',str(c),str(c2),tr)
    if key in _M:return _M[key]
    m=bpy.data.materials.new('leaf');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new
    g=N('ShaderNodeNewGeometry');oi=N('ShaderNodeObjectInfo');r=ramp(t,[(0,c),(1,c2 or c)]);ad=N('ShaderNodeMath');ad.operation='ADD';fr=N('ShaderNodeMath');fr.operation='FRACT'
    L(g.outputs['Random Per Island'],ad.inputs[0]);L(oi.outputs['Random'],ad.inputs[1]);L(ad.outputs[0],fr.inputs[0]);L(fr.outputs[0],r.inputs[0])
    d=N('ShaderNodeBsdfDiffuse');x=N('ShaderNodeBsdfTranslucent');mx=N('ShaderNodeMixShader');mx.inputs[0].default_value=tr;L(r.outputs[0],d.inputs[0]);L(r.outputs[0],x.inputs[0]);L(d.outputs[0],mx.inputs[1]);L(x.outputs[0],mx.inputs[2])
    o=N('ShaderNodeOutputMaterial');L(mx.outputs[0],o.inputs[0]);_M[key]=m;return m
def water(c='#0a2a33',rough=.06,scale=1.5,bump=.25,dist=.1,stretch=(1,2.2,1)): return woda([(.3,c),(.7,c)],scale,5,rough,bump,dist,0,stretch,0,scale,coords='World',Specular_IOR_Level=.6)
def fade(c,s,axis=2,stops=((0,0),(.2,1),(1,0)),noise=0,nscale=2):
    """swiecenie z przezroczystoscia wzdluz osi (Generated)"""
    m=bpy.data.materials.new('fade');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new
    tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],sp.inputs[0]);r=ramp(t,[(p,(v,v,v)) for p,v in stops]);L(sp.outputs[axis],r.inputs[0]);f=r.outputs[0]
    if noise:
        n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=nscale;n.inputs['Detail'].default_value=4;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=tuple(.12 if i==axis else 1 for i in range(3));L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],n.inputs['Vector'])
        q=N('ShaderNodeMapRange');q.inputs[1].default_value=.5-noise;q.inputs[2].default_value=.5+noise;L(n.outputs[0],q.inputs[0]);mu=N('ShaderNodeMath');mu.operation='MULTIPLY';L(q.outputs[0],mu.inputs[0]);L(f,mu.inputs[1]);f=mu.outputs[0]
    if isinstance(c,(list,)):
        cr=ramp(t,c);L(sp.outputs[axis],cr.inputs[0])
    e=N('ShaderNodeEmission');e.inputs[1].default_value=s
    if isinstance(c,list):L(cr.outputs[0],e.inputs[0])
    else:e.inputs[0].default_value=(*col(c),1)
    tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');L(f,mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(e.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputMaterial');L(mx.outputs[0],o.inputs[0]);return m
def halo(c,s,p=2.2):
    """miekka poswiata na kuli (do ognia, ksiezyca)"""
    m=bpy.data.materials.new('halo');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new
    w=N('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;i=N('ShaderNodeMath');i.operation='SUBTRACT';i.inputs[0].default_value=1;L(w.outputs['Facing'],i.inputs[1]);q=N('ShaderNodeMath');q.operation='POWER';q.inputs[1].default_value=p;L(i.outputs[0],q.inputs[0])
    e=N('ShaderNodeEmission');e.inputs[0].default_value=(*col(c),1);e.inputs[1].default_value=s;tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');L(q.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(e.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputMaterial');L(mx.outputs[0],o.inputs[0]);return m
# ---------- bryly (V,F)
def T(vf,loc=(0,0,0),rot=(0,0,0),sc=1):
    V,F=vf;sc=np.array(sc if hasattr(sc,'__len__') else (sc,)*3,float);M=np.array(Euler(rot).to_matrix());return (np.asarray(V,float)*sc)@M.T+np.array(loc,float),F
def box(x,y,z,z0=None):
    a,b,c=x/2,y/2,z/2;V=[(i,j,k) for i in(-a,a) for j in(-b,b) for k in(-c,c)];F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    V=np.array(V,float)
    if z0 is not None:V[:,2]+=c+z0
    return V,F
def lathe(prof,n=32):
    k=len(prof);V=[(r*math.cos(2*pi*i/n),r*math.sin(2*pi*i/n),z) for i in range(n) for r,z in prof];F=[(i*k+q,((i+1)%n)*k+q,((i+1)%n)*k+q+1,i*k+q+1) for i in range(n) for q in range(k-1)];return np.array(V,float),F
def cyl(r1,r2,h,n=24): return lathe([(0,0),(r1,0),(r2,h),(0,h)],n)
def sph(r=1,n=32,k=16,sq=1): return lathe([(r*math.sin(i*pi/k),-r*sq*math.cos(i*pi/k)) for i in range(k+1)],n)
def torus(R_,r,n=48,k=12,arc=2*pi):
    full=abs(arc-2*pi)<1e-6;N_=n if full else n+1;V=[];F=[]
    for i in range(N_):
        a=arc*i/n
        for j in range(k): b=2*pi*j/k;V.append(((R_+r*math.cos(b))*math.cos(a),(R_+r*math.cos(b))*math.sin(a),r*math.sin(b)))
    for i in range(n):
        for j in range(k): F.append((i*k+j,((i+1)%N_)*k+j,((i+1)%N_)*k+(j+1)%k,i*k+(j+1)%k))
    return np.array(V),F
def tube(path,rad,n=8,cap=True):
    P=[Vector(p) for p in path];V=[];F=[];K=len(P);rad=rad if hasattr(rad,'__len__') else [rad]*K;up=Vector((0,0,1))
    px=None
    for i,p in enumerate(P):
        d=(P[min(i+1,K-1)]-P[max(i-1,0)]);d=d.normalized() if d.length>1e-9 else Vector((0,0,1))
        if px is None: px=d.cross(up if abs(d.z)<.95 else Vector((1,0,0))).normalized()
        else:
            px=(px-d*px.dot(d));px=px.normalized() if px.length>1e-6 else d.cross(Vector((1,0,0))).normalized()
        py=d.cross(px)
        for j in range(n): a=2*pi*j/n;V.append(tuple(p+(px*math.cos(a)+py*math.sin(a))*rad[i]))
    for i in range(K-1):
        for j in range(n):F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    if cap:F+= [tuple(range(n-1,-1,-1)),tuple(range((K-1)*n,K*n))]
    return np.array(V),F
def prism(poly,h,z0=0):
    n=len(poly);V=[(x,y,z0) for x,y in poly]+[(x,y,z0+h) for x,y in poly];F=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)];return np.array(V,float),F
def spl(P,s=8):
    out=[];P=[P[0]]+list(P)+[P[-1]]
    for i in range(1,len(P)-2):
        for q in range(s):
            t=q/s;p0,p1,p2,p3=[np.array(p,float) for p in P[i-1:i+3]];out.append(tuple(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)))
    return out+[tuple(P[-1])]
def pro(P,s=8): return [(max(0,r),z) for r,z in spl(P,s)]
def rockvf(seed=0,sub=3,rough=.45,sq=(1,1,.7)):
    key=('ico',sub)
    if key not in _M:
        import bmesh;bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1);_M[key]=(np.array([v.co[:] for v in bm.verts]),[tuple(v.index for v in f.verts) for f in bm.faces]);bm.free()
    V,F=_M[key];a,b,c=V.T
    d=1+rough*(fbm(a*1.1+seed*3.3+c*.9,b*1.1+c*.7+seed,4,seed)+.5*np.round(fbm(a*1.7+seed+c,b*1.7-c+seed,2,seed+9)*4)/4)
    return V*d[:,None]*np.array(sq),F
def quad(w,h): return np.array([(-w/2,0,0),(w/2,0,0),(w/2,h,0),(-w/2,h,0)],float),[(0,1,2,3)]
# ---------- budowanie siatki
class MB:
    def __init__(s): s.V=[];s.F=[];s.I=[];s.S=[];s.M=[];s.n=0
    def add(s,vf,m,smooth=True,loc=(0,0,0),rot=(0,0,0),sc=1):
        V,F=T(vf,loc,rot,sc) if (loc!=(0,0,0) or rot!=(0,0,0) or sc!=1) else vf
        if m not in s.M:s.M.append(m)
        k=s.M.index(m);s.V.append(np.asarray(V,float));n=s.n;s.F+=[tuple(i+n for i in f) for f in F];s.I+=[k]*len(F);s.S+=[smooth]*len(F);s.n+=len(V);return s
    def quads(s,V4,m,smooth=False):
        """V4: (N,4,3)"""
        V4=np.asarray(V4,float);N=len(V4)
        if m not in s.M:s.M.append(m)
        k=s.M.index(m);s.V.append(V4.reshape(-1,3));n=s.n;s.F+=[(n+4*i,n+4*i+1,n+4*i+2,n+4*i+3) for i in range(N)];s.I+=[k]*N;s.S+=[smooth]*N;s.n+=4*N;return s
    def obj(s,loc=(0,0,0),rot=(0,0,0),sc=1,bevel=0,seg=3,parent=None,subd=0,link=True):
        d=bpy.data.meshes.new('o');d.from_pydata(np.concatenate(s.V).tolist(),[],s.F);d.update()
        for m in s.M:d.materials.append(m)
        d.polygons.foreach_set('material_index',s.I);d.polygons.foreach_set('use_smooth',s.S)
        o=bpy.data.objects.new('o',d)
        if link:C.objects.link(o)
        o.location=loc;o.rotation_euler=rot;o.scale=sc if hasattr(sc,'__len__') else (sc,)*3
        if bevel:
            q=o.modifiers.new('b','BEVEL');q.width=bevel;q.segments=seg;q.limit_method='ANGLE';q.angle_limit=math.radians(40);d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
            try:o.modifiers.new('w','WEIGHTED_NORMAL').keep_sharp=True
            except Exception:pass
        if subd:
            q=o.modifiers.new('s','SUBSURF');q.levels=subd;q.render_levels=subd
        if parent:o.parent=parent
        return o
def one(vf,m,loc=(0,0,0),rot=(0,0,0),sc=1,smooth=True,**k): return MB().add(vf,m,smooth).obj(loc,rot,sc,**k)
def inst(o,loc,rz=0,sc=1,rot=None):
    q=bpy.data.objects.new('i',o.data);q['ruch']=o.get('ruch','');C.objects.link(q);q.location=loc;q.rotation_euler=rot or (0,0,rz);q.scale=sc if hasattr(sc,'__len__') else (sc,)*3
    for m in o.modifiers:
        n=q.modifiers.new(m.name,m.type)
        for a in('width','segments','limit_method','angle_limit','levels','render_levels'):
            if hasattr(m,a):setattr(n,a,getattr(m,a))
    return q
def scatter(o,pts):
    """pts: (x,y,z,skala[,normalna]) -> tysiace kopii"""
    V=[];F=[]
    for i,p in enumerate(pts):
        x,y,z,s=p[:4];n=Vector(p[4]) if len(p)>4 else Vector((0,0,1));a=U(0,2*pi);t=n.orthogonal().normalized();b=n.cross(t);u=t*math.cos(a)+b*math.sin(a);v=n.cross(u);c=Vector((x,y,z));h=s/2
        V+=[tuple(c-u*h-v*h),tuple(c+u*h-v*h),tuple(c+u*h+v*h),tuple(c-u*h+v*h)];F.append((4*i,4*i+1,4*i+2,4*i+3))
    d=bpy.data.meshes.new('sc');d.from_pydata(V,[],F);d.update();e=bpy.data.objects.new('sc',d);C.objects.link(e);e.instance_type='FACES';e.use_instance_faces_scale=True;e.show_instancer_for_render=False;e.show_instancer_for_viewport=False
    o.parent=e;o.location=(0,0,0);return e
def terrain(x0,x1,y0,y1,res,fn,m,smooth_=True):
    nx=int((x1-x0)/res)+1;ny=int((y1-y0)/res)+1;X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny));Z=fn(X,Y)*np.ones_like(X);V=np.stack([X,Y,Z],-1).reshape(-1,3)
    i=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel();F=np.stack([i,i+1,i+nx+1,i+nx],-1)
    d=bpy.data.meshes.new('t');d.from_pydata(V.tolist(),[],F.tolist());d.update();d.materials.append(m);d.polygons.foreach_set('use_smooth',[smooth_]*len(d.polygons));o=bpy.data.objects.new('t',d);C.objects.link(o);return o
def plane(m,s=400,z=0): return one((np.array([(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],float),[(0,1,2,3)]),m,(0,0,z),smooth=False)
# ---------- swiatlo, niebo, kamera
def sun(az,el,e,c='#ffffff',ang=1.5):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=col(c);l.angle=math.radians(ang);o=bpy.data.objects.new('s',l);C.objects.link(o);a=math.radians(az);b=math.radians(el);d=Vector((math.sin(a)*math.cos(b),math.cos(a)*math.cos(b),math.sin(b)));o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return o
def pt(loc,e,c='#ffb060',r=.1,spec=1):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=col(c);l.shadow_soft_size=r;l.specular_factor=spec;o=bpy.data.objects.new('p',l);C.objects.link(o);o.location=loc;return o
def area(loc,tgt,e,c='#ffffff',s=4):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=col(c);l.size=s;o=bpy.data.objects.new('a',l);o.visible_glossy=not NOGL[0];C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def spot(loc,tgt,e,c='#ffffff',deg=40,blend=.5,r=.1):
    l=bpy.data.lights.new('sp','SPOT');l.energy=e;l.color=col(c);l.spot_size=math.radians(deg);l.spot_blend=blend;l.shadow_soft_size=r;o=bpy.data.objects.new('sp',l);C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def sky(stops,light=1,vis=1,stars=0,clouds=None,nebula=None,glow=None,flat=None):
    """stops: [(0 horyzont .. 1 zenit, kolor)]; clouds=(ilosc,kolor,skala); nebula=[(kolor,skala,moc)]; glow=(az,el,kolor,moc,ostrosc)"""
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;t=w.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new
    def M(op,a,b=None,c=None):
        n=N('ShaderNodeMath');n.operation=op
        for i,q in enumerate((a,b,c)):
            if q is None:continue
            if isinstance(q,(int,float)):n.inputs[i].default_value=q
            else:L(q,n.inputs[i])
        return n.outputs[0]
    def MIX(f,a,b,mode='MIX'):
        n=N('ShaderNodeMix');n.data_type='RGBA';n.blend_type=mode;n.clamp_factor=True
        for i,q in((0,f),(6,a),(7,b)):
            if isinstance(q,(int,float)):n.inputs[i].default_value=q
            elif isinstance(q,(str,tuple)):n.inputs[i].default_value=(*col(q),1)
            else:L(q,n.inputs[i])
        return n.outputs[2]
    tc=N('ShaderNodeTexCoord');g=tc.outputs['Generated'];s=N('ShaderNodeSeparateXYZ');L(g,s.inputs[0]);r=ramp(t,stops);z=M('MAXIMUM',s.outputs[2],0);L(z,r.inputs[0]);c=r.outputs[0]
    def proj(sc):
        d=M('ADD',z,.12);n=N('ShaderNodeCombineXYZ');L(M('MULTIPLY',M('DIVIDE',s.outputs[0],d),sc),n.inputs[0]);L(M('MULTIPLY',M('DIVIDE',s.outputs[1],d),sc),n.inputs[1]);return n.outputs[0]
    for nc,ns,nk in (nebula or []):
        n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=ns;n.inputs['Detail'].default_value=8;n.inputs['Distortion'].default_value=.6;mp=N('ShaderNodeMapping');mp.inputs['Location'].default_value=(U(0,9),U(0,9),U(0,9));L(g,mp.inputs[0]);L(mp.outputs[0],n.inputs['Vector']);f=N('ShaderNodeMapRange');f.inputs[1].default_value=.48;f.inputs[2].default_value=.78;L(n.outputs[0],f.inputs[0]);c=MIX(1,c,MIX(M('MULTIPLY',f.outputs[0],1),(0,0,0),H(nc,nk) if isinstance(nc,str) else nc),'ADD')
    if glow:
        for az,el,gc,gs,gp in (glow if isinstance(glow,list) else [glow]):
            a=math.radians(az);b=math.radians(el);d=N('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';L(g,d.inputs[0]);d.inputs[1].default_value=(math.sin(a)*math.cos(b),math.cos(a)*math.cos(b),math.sin(b));f=M('POWER',M('MAXIMUM',d.outputs['Value'],0),gp);c=MIX(1,c,MIX(f,(0,0,0),H(gc,gs)),'ADD')
    if stars:
        for sc,th,br in((190,.11,1),(420,.12,.45)):
            v=N('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=sc;L(g,v.inputs['Vector']);sp=N('ShaderNodeSeparateColor');L(v.outputs['Color'],sp.inputs[0]);k=M('MULTIPLY',M('LESS_THAN',v.outputs['Distance'],M('MULTIPLY',th,M('ADD',M('MULTIPLY',sp.outputs[0],.8),.35))),M('MULTIPLY',M('POWER',sp.outputs[1],3),br*stars));c=MIX(1,c,MIX(k,(0,0,0),(stars*3,stars*3,stars*3.3)),'ADD')
    if clouds:
        for am,cc,cs in (clouds if isinstance(clouds,list) else [clouds]):
            n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.56;n.inputs['Distortion'].default_value=.25;L(proj(cs),n.inputs['Vector']);f=N('ShaderNodeMapRange');f.inputs[1].default_value=.62-am*.3;f.inputs[2].default_value=.86-am*.3;L(n.outputs[0],f.inputs[0]);hz=N('ShaderNodeMapRange');hz.interpolation_type='SMOOTHSTEP';hz.inputs[1].default_value=.0;hz.inputs[2].default_value=.09;L(s.outputs[2],hz.inputs[0]);c=MIX(M('MULTIPLY',f.outputs[0],hz.outputs[0]),c,cc)
    lp=N('ShaderNodeLightPath');b1=N('ShaderNodeBackground');b2=N('ShaderNodeBackground');L(c,b1.inputs[0]);L(c,b2.inputs[0]) if not flat else None
    if flat:b2.inputs[0].default_value=(*col(flat),1)
    b1.inputs[1].default_value=vis;b2.inputs[1].default_value=light;mx=N('ShaderNodeMixShader');L(lp.outputs['Is Camera Ray'],mx.inputs[0]);L(b2.outputs[0],mx.inputs[1]);L(b1.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputWorld');L(mx.outputs[0],o.inputs[0])
def cam(loc,tgt,lens=27,fs=0,focus=None):
    c=bpy.data.cameras.new('c');c.lens=lens;c.clip_end=5000;o=bpy.data.objects.new('c',c);C.objects.link(o);o.location=loc;d=Vector(tgt)-Vector(loc);o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();S.camera=o
    if fs:c.dof.use_dof=True;c.dof.aperture_fstop=fs;c.dof.focus_distance=(Vector(focus or tgt)-Vector(loc)).length
    return o
def cam_table(fs=.9): return cam((-.6,-8.2,7.4),(-.6,.75,.2),27,fs,(-.6,1.5,0))
def cam_table2(fs=1.0,pitch=22,lens=22,h=5.8): return cam((-.4,-8.2,h),(-.4,1.8,h-10*math.tan(math.radians(pitch))),lens,fs,(-.4,0,0))
def cam_land(h=4.2,pitch=17,lens=20,y=-9,fs=0,focus=None): return cam((0,y,h),(0,y+10,h-10*math.tan(math.radians(pitch))),lens,fs,focus)
def scr(px,py,z=0):
    """punkt na wysokosci z widoczny w pikselu (1600x900)"""
    o=S.camera;bpy.context.view_layer.update();f=o.data.lens/36;d=Vector(((px/1600-.5)/f,-(py/900-.5)*9/16/f,-1));q=o.matrix_world.to_3x3()@d;p=o.matrix_world.translation
    if abs(q.z)<1e-6:return None
    t=(z-p.z)/q.z;return tuple(p+q*t) if t>0 else None
# ---------- render + obrobka
AM=np.array([[0.842479062253094,0.0784335999999992,0.0792237451477643],[0.0423282422610123,0.878468636469772,0.0791661274605434],[0.0423756549057051,0.0784336,0.879142973793104]])
AI=np.array([[1.19687900512017,-0.0980208811401368,-0.0990297440797205],[-0.0528968517574562,1.15190312990417,-0.0989611768448433],[-0.0529716355144438,-0.0980434501171241,1.15107367264116]])
def agx(x,con=1.0,sat=1.0):
    v=x@AM.T;v=np.clip((np.log2(np.maximum(v,1e-10))+12.47393)/(4.026069+12.47393),0,1);v2=v*v;v4=v2*v2
    v=15.5*v4*v2-40.14*v4*v+31.96*v4-6.868*v2*v+.4298*v2+.1191*v-.00232
    v=np.maximum(v,0)**(1.18*con);l=(v@np.array([.2126,.7152,.0722]))[...,None];v=l+(v-l)*1.22*sat
    return np.clip(v@AI.T,0,1)
def render(W,Hh,spp,out,post=None):
    import cv2,OpenEXR
    P=dict(POST);P.update(post or {})
    S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=spp;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.04;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE'
    try:cy.denoising_prefilter='FAST'
    except Exception:pass
    cy.max_bounces=P.get('bounces',5);cy.diffuse_bounces=2;cy.glossy_bounces=3;cy.transmission_bounces=6;cy.transparent_max_bounces=14;cy.sample_clamp_indirect=4;cy.sample_clamp_direct=P.get('clamp',0);cy.caustics_reflective=False;cy.caustics_refractive=False
    S.render.use_persistent_data=False;S.render.resolution_x=W;S.render.resolution_y=Hh;S.render.resolution_percentage=100;S.view_layers[0].use_pass_z=True
    try:S.render.image_settings.media_type='MULTI_LAYER_IMAGE'
    except Exception:pass
    S.render.image_settings.file_format='OPEN_EXR_MULTILAYER';S.render.image_settings.color_depth='32';S.render.image_settings.exr_codec='ZIP';S.render.image_settings.use_exr_interleave=True;tmp=out+'.exr';S.render.filepath=tmp
    bpy.ops.render.render(write_still=True)
    with OpenEXR.File(tmp,separate_channels=True) as f: ch={k:np.array(c.pixels) for k,c in f.channels().items()}
    globals().__setitem__('CHN',list(ch));g=lambda s:next(v for k,v in ch.items() if k.endswith(s));a=np.stack([g('Combined.R'),g('Combined.G'),g('Combined.B')],-1).astype(np.float32);z=g(next(k for k in ch if 'epth' in k or k.endswith(('.Z','.V')))).astype(np.float32)
    np.savez_compressed(out+'.npz',a=a.astype(np.float16) if a.max()<6e4 else np.minimum(a,6e4).astype(np.float16),z=np.minimum(z,1e5));os.remove(tmp);post_img(out,P)
def post_img(out,P):
    import cv2
    d=np.load(out+'.npz');a=d['a'].astype(np.float32);z=d['z'];h,w=a.shape[:2];k=w/1600
    if P['fog']:
        fc,den,st=P['fog'][:3];skyk=P['fog'][3] if len(P['fog'])>3 else .0;f=1-np.exp(-np.maximum(z-st,0)*den);f=np.where(z>600,skyk,f)[...,None];a=a*(1-f)+np.array(col(fc),np.float32)*(P['fog'][4] if len(P['fog'])>4 else 1)*f
    a=a*2**P['exp']
    if P['bloom']:
        b=np.maximum(a-P['bth'],0);b=np.minimum(b,30);s=cv2.resize(b,(w//4,h//4),interpolation=cv2.INTER_AREA);acc=0
        for r,q in((2,.5),(6,.3),(16,.2),(40,.14)): acc=acc+cv2.GaussianBlur(s,(0,0),r*k)*q
        a=a+cv2.resize(acc,(w,h),interpolation=cv2.INTER_LINEAR)*P['bloom']*4
    a=a*np.array(P['tint'],np.float32)
    y,x=np.mgrid[0:h,0:w];r=np.hypot((x/w-.5)*1.1,(y/h-.5))/.74;a=a*(1-P['vig']*np.clip(r,0,1)[...,None]**2.4)
    o=agx(a,P['con'],P['sat']);n=np.random.RandomState(1).normal(0,.0035,o.shape[:2])[...,None];o=np.clip(o+n,0,1);cv2.imwrite(out+'.png',(o[...,::-1]*255+.5).astype(np.uint8))

def maska(out,W=480,Hh=270):
    """R = ile pikseli (na 1600) moze sie wychylic (x/6), G = woda/lawa, B = niebo"""
    import OpenEXR
    def mk(kind):
        m=bpy.data.materials.new('maska');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;e=N('ShaderNodeEmission');o=N('ShaderNodeOutputMaterial')
        if kind=='brak':e.inputs[0].default_value=(0,0,0,1)
        elif kind=='pusto':
            tr=N('ShaderNodeBsdfTransparent');L(tr.outputs[0],o.inputs[0]);return m
        elif kind=='woda':e.inputs[0].default_value=(0,1,0,1)
        else:
            e.inputs[0].default_value=(1,0,0,1)
            if kind in('zorza',):e.inputs[1].default_value=1.0
            else:
                K_={'drzewo':.0135,'trawa':.085,'ogien':.10,'ognisko':.06,'tkanina':.05}[kind];tc=N('ShaderNodeTexCoord');s=N('ShaderNodeSeparateXYZ');L(tc.outputs['Object'],s.inputs[0]);cd=N('ShaderNodeCameraData');a=N('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=K_*888/6;b=N('ShaderNodeMath');b.operation='DIVIDE';c=N('ShaderNodeMath');c.operation='MAXIMUM';c.inputs[1].default_value=0
                if kind=='tkanina':L(s.outputs[0],c.inputs[0])
                elif kind=='ogien':c.inputs[0].default_value=.35
                else:L(s.outputs[2],c.inputs[0])
                L(c.outputs[0],a.inputs[0]);L(a.outputs[0],b.inputs[0]);L(cd.outputs['View Distance'],b.inputs[1]);q=N('ShaderNodeMath');q.operation='MINIMUM';q.inputs[1].default_value=1;L(b.outputs[0],q.inputs[0]);L(q.outputs[0],e.inputs[1])
        L(e.outputs[0],o.inputs[0]);return m
    MM={k:mk(k) for k in('brak','pusto','woda','zorza','drzewo','trawa','ogien','ognisko','tkanina')}
    for o in list(bpy.data.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o);continue
        if o.type not in('MESH','CURVE','FONT'):continue
        r=o.get('ruch','');D=o.data
        if D.users>1:      # wspólna siatka (kwiaty, trawa): materiał raz na siatkę, inaczej każda kopia zajmuje osobną pamięć
            if D.get('zrob'):continue
            D['zrob']=1;R_=r or next((q.get('ruch','') for q in bpy.data.objects if q.data==D and q.get('ruch','')),'')
            for i,m in enumerate(D.materials):D.materials[i]=MM[R_ or (m.get('ruch','') if m else '') or 'brak']
            continue
        for s in o.material_slots:
            m=s.material;mr=(m.get('ruch','') if m else '');k='brak'
            if r:k=r
            elif mr:k=mr
            elif m and m.name.split('.')[0] in('fade','halo','rim','bh'):k='pusto'
            s.link='OBJECT';s.material=MM[k]
    w=bpy.data.worlds.new('mw');S.world=w;w.use_nodes=True;g=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');g.inputs[0].default_value=(0,0,1,1);g.inputs[1].default_value=1
    if S.camera.data.dof.use_dof:S.camera.data.dof.use_dof=False
    S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=12;cy.use_adaptive_sampling=False;cy.use_denoising=False;cy.max_bounces=0;cy.transparent_max_bounces=20
    S.render.resolution_x=W;S.render.resolution_y=Hh;S.render.resolution_percentage=100;S.render.image_settings.media_type='MULTI_LAYER_IMAGE';S.render.image_settings.file_format='OPEN_EXR_MULTILAYER';S.render.image_settings.use_exr_interleave=True;S.render.filepath=out+'.exr';bpy.ops.render.render(write_still=True)
    with OpenEXR.File(out+'.exr',separate_channels=True) as f:ch={k:np.array(c.pixels) for k,c in f.channels().items()}
    g=lambda s:next(v for k,v in ch.items() if k.endswith(s));a=np.stack([g('Combined.R'),g('Combined.G'),g('Combined.B')],-1);os.remove(out+'.exr');np.save(out+'.npy',np.clip(a,0,1).astype(np.float32))
