import bpy, math, random, sys
from mathutils import Vector
W,H,SPP,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=S.collection
def mat(name,col,rough=.5,metal=0,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m,m.node_tree,b
def wood(name,c1,c2,scale=(1,9,9),rough=.32,coat=.35,bump=.12):
    m,t,b=mat(name,c1,rough,0,Coat_Weight=coat,Coat_Roughness=.18); N,L=t.nodes,t.links
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=scale
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=9; n.inputs['Distortion'].default_value=.9
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=14; n2.inputs['Detail'].default_value=4
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.3;e[0].color=(*c2,1);e[1].position=.72;e[1].color=(*c1,1)
    mx=N.new('ShaderNodeMath'); mx.operation='MULTIPLY_ADD'; mx.inputs[1].default_value=.22
    L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],n.inputs['Vector']);L.new(mp.outputs[0],n2.inputs['Vector'])
    L.new(n2.outputs[0],mx.inputs[0]);L.new(n.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.03
    L.new(mx.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']); return m
def leather(name,c):
    m,t,b=mat(name,c,.45,0,Coat_Weight=.15,Coat_Roughness=.3);N,L=t.nodes,t.links
    tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=26;n.inputs['Detail'].default_value=5
    v=N.new('ShaderNodeTexNoise');v.inputs['Scale'].default_value=3.2
    r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.3;e[0].color=(*[x*.45 for x in c],1);e[1].position=.75;e[1].color=(*[min(1,x*1.35) for x in c],1)
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.22;bp.inputs['Distance'].default_value=.015
    for q in(n,v):L.new(tc.outputs['Object'],q.inputs['Vector'])
    L.new(v.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color']);L.new(n.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return m
def mesh(name,v,f,m,smooth=False):
    d=bpy.data.meshes.new(name);d.from_pydata(v,[],f);d.update();o=bpy.data.objects.new(name,d);C.objects.link(o);d.materials.append(m)
    if smooth:
        for p in d.polygons:p.use_smooth=True
    return o
def box(sx,sy,sz,loc,m,rz=0,bev=.02,parent=None):
    x,y,z=sx/2,sy/2,sz/2
    v=[(a,b,c) for a in(-x,x) for b in(-y,y) for c in(-z,z)]
    o=mesh('b',v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m)
    o.location=loc;o.rotation_euler[2]=rz
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    if parent:o.parent=parent
    return o
def lathe(prof,m,loc,n=64):
    v=[];f=[]
    for i in range(n):
        a=2*math.pi*i/n
        v+=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof]
    k=len(prof)
    for i in range(n):
        j=(i+1)%n
        f+=[(i*k+q,j*k+q,j*k+q+1,i*k+q+1) for q in range(k-1)]
    o=mesh('l',v,f,m,True);o.location=loc;return o
def spl(P,s=10):
    out=[];P=[P[0]]+P+[P[-1]]
    for i in range(1,len(P)-2):
        for q in range(s):
            t=q/s;p0,p1,p2,p3=[Vector(p) for p in P[i-1:i+3]]
            out.append(tuple(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)))
    return [(max(0,r),z) for r,z in out+[P[-1]]]
table=wood('table',(.17,.062,.02),(.045,.014,.005),(.55,6,6),.42,.16,.1)
shelf=wood('shelf',(.11,.04,.014),(.03,.01,.004),(.8,7,7),.45,.15)
brass=mat('brass',(.83,.55,.2),.2,1)[0]; gold=mat('gold',(.9,.62,.22),.32,1)[0]
paper=mat('paper',(.78,.66,.45),.85)[0]
cols=[(.28,.035,.025),(.03,.13,.06),(.03,.05,.17),(.30,.14,.03),(.15,.03,.08),(.10,.05,.025),(.04,.12,.14),(.36,.20,.07),(.07,.07,.08),(.22,.06,.02)]
LE=[leather(f'L{i}',c) for i,c in enumerate(cols)]
# stół z desek
for i in range(9): box(26,1.35,.4,(random.uniform(-.6,.6),-6.1+i*1.36,-.2),table,0,.018)
# regał
Y=8.6
box(40,.3,16,(0,Y+1.5,2),shelf,0,0)
for k in range(7):
    z=-4.2+k*2.25; box(40,1.9,.16,(0,Y+.55,z),shelf,0,.02); x=-17
    while x<17:
        if random.random()<.07: x+=random.uniform(.2,.6);continue
        w=random.uniform(.2,.5);h=random.uniform(1.35,1.95);d=random.uniform(1.1,1.4);m=random.choice(LE)
        lean=random.choice([0]*9+[.09]); 
        b=box(w*.96,d,h,(x+w/2,Y+.55-.2+random.uniform(-.06,.06),z+.08+h/2),m,0,.045); b.rotation_euler[1]=lean
        for zz in random.choice([(.34,-.34),(.38,.3,-.38),(.25,),(.36,.12,-.12,-.36)]): box(w*.98,.02,.035,(0,-d/2-.004,h*zz),gold,0,0,b)
        if random.random()<.35: box(w*.6,.02,h*.16,(0,-d/2-.004,h*.16),random.choice(LE),0,0,b)
        x+=w+lean*1.2
for x in(-13.2,-6.4,.4,7.2,14): box(.26,2.0,16,(x,Y+.5,2),shelf,0,.02)
def book(loc,w,d,h,m,rz,parent=None):
    e=bpy.data.objects.new('e',None);C.objects.link(e);e.location=loc;e.rotation_euler[2]=rz
    t=.05;box(w-.1,d-.1,h-2*t,(0.03,0,h/2),paper,0,.01,e)
    box(w,d,t,(0,0,t/2),m,0,.015,e);box(w,d,t,(0,0,h-t/2),m,0,.015,e);box(t,d,h,(-w/2,0,h/2),m,0,.024,e)
    for q in(-.38,-.13,.13,.38): box(.03,.045,h*.96,(-w/2-.018,d*q,h/2),gold,0,.008,e)
    for q in((0,d/2-.1),(0,-d/2+.1)): box(w-.18,.018,.006,(q[0],q[1],h+.001),gold,0,0,e)
    for q in(w/2-.1,-w/2+.1): box(.018,d-.2,.006,(q,0,h+.001),gold,0,0,e)
    return e
def stack(x,y,spec):
    z=0
    for w,d,h,i,r in spec: book((x+random.uniform(-.05,.05),y+random.uniform(-.05,.05),z),w,d,h,LE[i],r);z+=h+.004
    return z
wax=mat('wax',(.9,.78,.55),.4,0,Subsurface_Weight=.6,Subsurface_Scale=.25)[0]
wax.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(1,.45,.2)
fl=bpy.data.materials.new('fl');fl.use_nodes=True;t=fl.node_tree;t.nodes.clear();em=t.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(1,.5,.14,1);em.inputs[1].default_value=38;o_=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(em.outputs[0],o_.inputs[0])
wick=mat('wick',(.01,.01,.01),.9)[0]
def candle(x,y,z,h,stick=True,e=260):
    if stick:
        lathe(spl([(0,0),(.52,.0),(.56,.05),(.5,.1),(.22,.16),(.1,.3),(.15,.42),(.08,.55),(.07,.8),(.14,.92),(.08,1.02),(.2,1.12),(.3,1.16),(.3,1.2),(.16,1.2),(0,1.2)]),brass,(x,y,z));z+=1.18
    r=.145
    lathe(spl([(0,0),(r*1.1,0),(r*1.04,.1),(r,h*.5),(r*1.02,h*.9),(r*1.06,h),(r*.82,h+.015),(r*.5,h-.05),(0,h-.06)]),wax,(x,y,z))
    for q in range(4):
        a=random.uniform(0,6.28);L=random.uniform(.2,.55)*h
        lathe(spl([(0,0),(.035,.03),(.026,L*.5),(.022,L),(0,L+.03)],6),wax,(x+r*.98*math.cos(a),y+r*.98*math.sin(a),z+h-L),12)
    lathe([(0,0),(.011,0),(.009,.12),(0,.12)],wick,(x,y,z+h-.06),10)
    f=lathe(spl([(0,0),(.04,.04),(.062,.12),(.045,.24),(.016,.37),(0,.44)]),fl,(x,y,z+h+.03),24); f.visible_shadow=False
    l=bpy.data.lights.new('c','POINT');l.energy=e;l.color=(1,.56,.24);l.shadow_soft_size=.09;l.specular_factor=.22;q=bpy.data.objects.new('c',l);C.objects.link(q);q.location=(x,y,z+h+.24)
# rekwizyty: lewy gorny rog
zt=stack(-7.75,3.6,[(2.1,1.5,.42,2,.12),(1.9,1.4,.34,0,-.1),(1.7,1.25,.3,3,.22)])
candle(-7.8,3.6,zt,.75,False,170)
candle(-7.05,1.35,0,1.0,True,230)
# przod lewy: otwarta ksiega
def openbook(x,y,rz,s=1):
    e=bpy.data.objects.new('ob',None);C.objects.link(e);e.location=(x,y,0);e.rotation_euler[2]=rz;e.scale=(s,s,s)
    box(3.1,2.05,.05,(0,0,.03),LE[0],0,.02,e)
    for sg in(-1,1):
        v=[];f=[];n=20
        for i in range(n+1):
            u=i/n;xx=sg*(u*1.48);zz=.07+.2*math.sin(min(1,u*1.9+.12)*math.pi/2)*(1-.55*u**2)
            v+=[(xx,-.96,.055),(xx,-.96,zz),(xx,.96,zz),(xx,.96,.055)]
        for i in range(n):
            a,b=i*4,i*4+4
            for q in range(3): f.append((a+q,b+q,b+q+1,a+q+1) if sg>0 else (a+q+1,b+q+1,b+q,a+q))
        f+=[(n*4,n*4+1,n*4+2,n*4+3)]
        o=mesh('pg',v,f,page,False);o.parent=e
        for p in o.data.polygons:p.use_smooth=len(p.vertices)==4 and abs(p.normal.z)>.5
page,t,b=mat('page',(.8,.68,.46),.8);N,L=t.nodes,t.links
tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sx.inputs[0])
def M(op,a,b=None,c=None):
    n=N.new('ShaderNodeMath');n.operation=op
    for i,q in enumerate((a,b,c)):
        if q is None:continue
        if isinstance(q,(int,float)):n.inputs[i].default_value=q
        else:L.new(q,n.inputs[i])
    return n.outputs[0]
ax=M('ABSOLUTE',sx.outputs[0]);ay=M('ABSOLUTE',sx.outputs[1])
ln=M('LESS_THAN',M('FRACT',M('MULTIPLY',sx.outputs[1],9.5)),.34)
ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=1;mp.inputs['Scale'].default_value=(17,9.5,0);sn=N.new('ShaderNodeVectorMath');sn.operation='SNAP';sn.inputs[1].default_value=(.001,1,1)
L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],sn.inputs[0]);L.new(sn.outputs[0],ns.inputs['Vector'])
wd=M('GREATER_THAN',ns.outputs[0],.43);inr=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',ax,.2),M('LESS_THAN',ax,1.3)),M('LESS_THAN',ay,.8))
ink=M('MULTIPLY',M('MULTIPLY',ln,wd),inr);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.8,.68,.46,1);mx.inputs[7].default_value=(.16,.09,.04,1)
L.new(M('MULTIPLY',ink,.75),mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color'])
openbook(-4.6,-4.35,.16,.95)
# globus i swieca po prawej
def globe(x,y,s):
    g,t,b=mat('gl',(.1,.2,.25),.3,0,Coat_Weight=.6,Coat_Roughness=.08);N,L=t.nodes,t.links
    tc=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.5;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.58
    r=N.new('ShaderNodeValToRGB');r.color_ramp.interpolation='LINEAR';e=r.color_ramp.elements;e[0].position=.505;e[0].color=(.045,.13,.15,1);e[1].position=.525;e[1].color=(.42,.27,.10,1);q=e.new(.515);q.color=(.12,.07,.03,1);q=e.new(.66);q.color=(.3,.2,.06,1)
    L.new(tc.outputs['Object'],n.inputs['Vector']);L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
    lathe(spl([(0,0),(.75,0),(.8,.07),(.7,.13),(.25,.2),(.11,.36),(.17,.5),(.08,.62),(.08,.75),(0,.75)]),brass,(x,y,0))
    sp=lathe([(1.05*math.sin(i*math.pi/48),-1.05*math.cos(i*math.pi/48)) for i in range(49)],g,(x,y,1.95),96);sp.rotation_euler=(.35,.2,.9)
    cv=bpy.data.curves.new('r','CURVE');cv.dimensions='3D';cv.bevel_depth=.045;s_=cv.splines.new('POLY');pts=[(1.17*math.cos(a),0,1.17*math.sin(a)) for a in [math.radians(-110+i*220/40) for i in range(41)]];s_.points.add(40)
    for i,p in enumerate(pts): s_.points[i].co=(*p,1)
    o=bpy.data.objects.new('r',cv);C.objects.link(o);o.location=(x,y,1.95);o.rotation_euler=(0,math.radians(23),math.radians(-25));cv.materials.append(brass)
globe(4.75,4.0,1)
candle(2.2,2.3,0,1.05,True,220)
zt=stack(6.9,2.2,[(2.0,1.45,.4,1,-.25),(1.8,1.3,.33,4,.05),(1.65,1.2,.3,7,-.35)])
# przod prawy: kostka, kalamarz
cream=mat('cream',(.86,.76,.56),.28,0,Coat_Weight=.5,Subsurface_Weight=.1)[0];org=mat('org',(.85,.2,.01),.3)[0]
def die(x,y,s,r):
    e=box(s,s,s,(x,y,s/2),cream,r,s*.16)
    def pip(p,n):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=s*.1);o=bpy.context.object;o.data.materials.append(org);o.parent=e;o.location=p
        o.scale=[.22 if abs(a)>.5 else 1 for a in n]
        for q in o.data.polygons:q.use_smooth=True
    h=s/2;d=s*.25
    for a,b_ in((-d,-d),(-d,d),(d,-d),(d,d),(0,0)): pip((a,b_,h),(0,0,1))
    for a,b_ in((-d,-d),(0,0),(d,d)): pip((a,-h,b_),(0,1,0))
    for a,b_ in((-d,d),(d,-d)): pip((-h,a,b_),(1,0,0))
die(.55,-3.98,.5,.5);die(1.4,-3.8,.5,-.35)
# swiatlo ogolne
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.10,.13,.24,1);bg.inputs[1].default_value=.10
def area(loc,tgt,e,c,s):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=c;l.size=s;o=bpy.data.objects.new('a',l);C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-2,2.5,8.5),(-1,9,2.5),520,(1,.62,.32),4); area((0,-3,10),(-1,0,0),260,(1,.74,.48),5); area((9,-4,7),(2,1,0),110,(.5,.65,1),4)
cam=bpy.data.cameras.new('cam');cam.lens=27;co=bpy.data.objects.new('cam',cam);C.objects.link(co);co.location=(-.6,-8.2,7.4);tg=Vector((-.6,.75,.2));co.rotation_euler=(tg-co.location).to_track_quat('-Z','Y').to_euler();S.camera=co
cam.dof.use_dof=True;cam.dof.focus_distance=(Vector((-.6,1.5,0))-co.location).length;cam.dof.aperture_fstop=.9
S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=SPP;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;cy.use_denoising=True
try: cy.denoiser='OPENIMAGEDENOISE'
except Exception as ex: print(ex)
cy.max_bounces=6;cy.sample_clamp_indirect=4;cy.caustics_reflective=False;cy.caustics_refractive=False
S.render.resolution_x=W;S.render.resolution_y=H;S.render.resolution_percentage=100
S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception as ex:print(ex)
S.view_settings.exposure=.35
S.render.image_settings.file_format='PNG';S.render.filepath=OUT
if len(sys.argv)>5: bpy.ops.wm.save_as_mainfile(filepath=sys.argv[5])
bpy.ops.render.render(write_still=True)
