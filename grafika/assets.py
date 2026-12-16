import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cv2,kit
from props import *
from kit import *
OUT=os.environ.get('WQ_DODATKI','/home/claude/render/assets');os.makedirs(OUT,exist_ok=True)
def ortho(size,w,h,spp,out,alpha=False):
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=size;o=bpy.data.objects.new('c',c);K.C.objects.link(o);o.location=(0,0,20);K.S.camera=o;shoot(w,h,spp,out,alpha)
def shoot(w,h,spp,out,alpha=False,look='AgX - Medium High Contrast',exp=0):
    S=K.S;S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=spp;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=6;S.render.resolution_x=w;S.render.resolution_y=h;S.render.film_transparent=alpha;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA' if alpha else 'RGB';S.render.image_settings.compression=30;S.view_settings.view_transform='AgX';S.view_settings.look=look;S.view_settings.exposure=exp;S.render.filepath=out
    fd=os.dup(1);dn=os.open('/dev/null',os.O_WRONLY);os.dup2(dn,1)
    try:bpy.ops.render.render(write_still=True)
    finally:os.dup2(fd,1)
def world(c='#ffffff',s=.5):
    w=bpy.data.worlds.new('w');K.S.world=w;w.use_nodes=True;g=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');g.inputs[0].default_value=(*col(c),1);g.inputs[1].default_value=s
def tex(name,m,build=None,ctr=.9,sun_el=32):
    kit.reset(3);world('#ffffff',.35)
    if build:build(m)
    else:one((np.array([(-3,-3,0),(3,-3,0),(3,3,0),(-3,3,0)],float),[(0,1,2,3)]),m() if callable(m) else m,smooth=False)
    sun(-40,sun_el,3.2,'#ffffff',3);p=f'{OUT}/t_{name}.png';ortho(4,640,640,24,p)
    g=cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2GRAY).astype(np.float32);lo=cv2.GaussianBlur(g,(0,0),90);g=g-lo*.75;g=(g-g.mean())/(g.std()+1e-3);g=np.clip(127+g*46*ctr,0,255);cv2.imwrite(p,g);os.system(f'cwebp -quiet -q 32 -m 6 {p} -o {OUT}/t_{name}.webp 2>/dev/null')
    if not os.path.exists(f'{OUT}/t_{name}.webp'):
        from PIL import Image;Image.open(p).convert('L').save(f'{OUT}/t_{name}.webp',quality=32,method=6)
def planks(m):
    for i in range(7):one(box(9,.655,.1),m(),(U(-.8,.8),-2+i*.66,0),bevel=.012,smooth=False)
def weave():
    m=bpy.data.materials.new('w');m.use_nodes=True;t=m.node_tree;b=K._bsdf(m);N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');a=[]
    for d in('X','Y'):w=N('ShaderNodeTexWave');w.bands_direction=d;w.inputs['Scale'].default_value=17;w.inputs['Distortion'].default_value=1.1;w.inputs['Detail Scale'].default_value=3;L(tc.outputs['Object'],w.inputs['Vector']);a.append(w.outputs[0])
    mu=N('ShaderNodeMath');mu.operation='MULTIPLY';L(a[0],mu.inputs[0]);L(a[1],mu.inputs[1]);bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.02;L(mu.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);b.inputs['Base Color'].default_value=(.45,.45,.45,1);b.inputs['Roughness'].default_value=.9;return m
def leatherm():
    m=bpy.data.materials.new('l');m.use_nodes=True;t=m.node_tree;b=K._bsdf(m);N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');v=N('ShaderNodeTexVoronoi');v.feature='SMOOTH_F1';v.inputs['Scale'].default_value=24;L(tc.outputs['Object'],v.inputs['Vector']);bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.03;bp.invert=True;L(v.outputs['Distance'],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);b.inputs['Base Color'].default_value=(.35,.35,.35,1);b.inputs['Roughness'].default_value=.42;return m
def marblem():
    m=bpy.data.materials.new('mm');m.use_nodes=True;t=m.node_tree;b=K._bsdf(m);N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.55;n.inputs['Detail'].default_value=12;n.inputs['Distortion'].default_value=2.6;L(tc.outputs['Object'],n.inputs['Vector']);r=ramp(t,[(.40,(.5,.5,.5)),(.485,(.46,.46,.46)),(.5,(.16,.16,.16)),(.515,(.46,.46,.46)),(.62,(.55,.55,.55))]);L(n.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.3;return m
g5=[(.3,'#6a6a6a'),(.7,'#a8a8a8')]
def faces():
    """kostka: kazda scianka z gory"""
    P={1:[(0,0)],2:[(-1,1),(1,-1)],3:[(-1,1),(0,0),(1,-1)],4:[(-1,1),(1,1),(-1,-1),(1,-1)],5:[(-1,1),(1,1),(0,0),(-1,-1),(1,-1)],6:[(-1,1),(1,1),(-1,0),(1,0),(-1,-1),(1,-1)]};ims=[]
    for k in range(1,7):
        kit.reset(1);world('#fff4e0',.55);area((-3,3,5),(0,0,0),190,'#fff6e8',2.5);area((4,-2,5),(0,0,0),50,'#dfe8ff',3)
        o=one(box(2,2,2),mat('#f3e3c2',.24,Coat_Weight=.5,Subsurface_Weight=.06),(0,0,-1),bevel=.34,seg=8,smooth=False)
        for x,y in P[k]:
            one(cyl(.222,.222,.003,48),mat('#b89a68',.5),(x*.5,y*.5,.0));one(sph(.2,40,20,.16),mat('#e2620a',.2,Coat_Weight=.7),(x*.5,y*.5,.004))
        p=f'{OUT}/f{k}.png';ortho(2.0,200,200,40,p);ims.append(cv2.imread(p))
    cv2.imwrite(f'{OUT}/kostka.png',np.hstack(ims));import subprocess,sys;subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'kostka_biala.py'),OUT],check=True)
def wheel():
    """pionek: szary plastik -> mapa cieniowania"""
    kit.reset(1);world('#ffffff',.5);area((-3.2,3.4,4.5),(0,0,0),230,'#ffffff',1.6);area((4,-3,4),(0,0,0),40,'#ffffff',3);m=mat('#8a8a8a',.2,Coat_Weight=.8);b=MB();b.add(lathe(pro([(.84,.0),(.84,.16),(.87,.22),(.93,.24),(.985,.18),(1.0,.05),(1.0,-.2)],7),128),m)
    for i in range(6):
        a0=math.radians(60*i+32.6);a1=math.radians(60*i+87.4);c=math.radians(60*i+60);P=[(.075*math.cos(c),.075*math.sin(c))]+[(.815*math.cos(a),.815*math.sin(a)) for a in np.linspace(a0,a1,24)];w=MB();w.add(prism(P,.17),m,False);w.obj(bevel=.045,seg=5)
    b.add(cyl(.9,.9,.02,64),mat('#3a3a3a',.6),True,(0,0,-.02));b.obj();p=f'{OUT}/pionek.png';ortho(2.04,256,256,64,p,True);from PIL import Image;im=np.array(Image.open(p)).astype(np.float32);l=im[...,:3]@[.3,.59,.11];a=im[...,3]/255;med=np.median(l[a>.9]);g=np.where(l<med,l/med*128,128+(l-med)/(255-med)*127);g=np.clip(g,0,255);print('pionek mediana',med)
    o=np.dstack([g,g,g,a*255]).astype(np.uint8);Image.fromarray(o).save(f'{OUT}/pionek.webp',quality=80,method=6)
def cup():
    kit.reset(1);world('#fff0d0',.45);G=mat('#f2b63a',.16,1,Coat_Weight=.3);b=MB();b.add(lathe(pro([(0,1.0),(.16,1.0),(.2,1.12),(.14,1.3),(.3,1.55),(.78,1.95),(.95,2.5),(1.0,3.1),(1.06,3.16),(1.0,3.2),(.92,3.12),(.86,2.5),(.6,2.0),(0,1.75)],9),96),G);b.add(lathe(pro([(0,.62),(.62,.62),(.6,.7),(.3,.8),(.14,1.02),(0,1.02)],7),72),G)
    for s in(-1,1):b.add(tube(spl([(s*.93,0,2.85),(s*1.35,0,2.95),(s*1.55,0,2.6),(s*1.3,0,2.15),(s*.78,0,1.98)],10),.075,14),G)
    b.obj();w=MB();w.add(box(1.5,1.5,.5,0),mat('#3a1c0e',.25,Coat_Weight=.7),False);w.add(box(1.66,1.66,.14,-.1),mat('#2a1208',.25,Coat_Weight=.7),False);w.obj(bevel=.04);one(box(.8,.02,.26),G,(0,-.765,.25),bevel=.01);st=star2d(.34,.07,mat('#fff0b8',.12,1));st.rotation_euler=(pi/2*.94,0,0);st.location=(0,-.94,2.55)
    cs=['#2f7fd8','#e11d9a','#ffd60a','#8b5a2b','#2fa86a','#ff7a00'];q=MB()
    for i,c in enumerate(cs):a=pi+(i+.5)*pi/6;q.add(sph(.075,18,12),mat(c,.08,Coat_Weight=1,Emission_Color=c,Emission_Strength=.25),True,(1.03*math.cos(a),1.03*math.sin(a),3.06))
    q.obj();area((-4,-5,6),(0,0,2),700,'#fff4dc',2.2);area((5,-3,3),(0,0,2),260,'#ffd9a0',2);area((0,5,5),(0,0,2.4),380,'#bcd0ff',3);area((0,-6,-1),(0,0,1.5),60,'#ffb060',3);cam((0,-9.2,3.0),(0,0,1.62),60);p=f'{OUT}/puchar.png';shoot(380,420,96,p,True,exp=.1);from PIL import Image;Image.open(p).save(f'{OUT}/puchar.webp',quality=86,method=6)
if __name__=='__main__':
    W=set(sys.argv[1:])
    T_={'skora':(leatherm,None,.75),'sukno':(lambda:nm(g5,95,6,.98,.9,.03),None,.6),'metal':(lambda:nm(g5,3,10,.35,.35,.01,.9,stretch=(.35,30,1)),None,.7),'piasek':(lambda:nm(g5,60,9,.9,.8,.03),None,.6),'len':(weave,None,.6),'drewno':(lambda:wood('#9a7a58','#4a3626',.45,.2,(.8,7,7),.2),planks,.85),'snieg':(lambda:nm(g5,2.2,10,.6,.6,.08),None,.55),'lod':(lambda:nm([(.42,'#b8b8b8'),(.495,'#a0a0a0'),(.5,'#ffffff'),(.505,'#a0a0a0'),(.6,'#8a8a8a')],.9,12,.15,.1,.02,distort=1.4),None,.6),'lupek':(lambda:nm(g5,1.3,14,.7,.9,.07),None,.8),'marmur':(marblem,None,.8)}
    for k,v in T_.items():
        if not W or k in W:tex(k,v[0],v[1],v[2]);print(k,flush=True)
    for k,f in(('kostka',faces),('pionek',wheel),('puchar',cup)):
        if not W or k in W:f();print(k,flush=True)
