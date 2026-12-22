"""Warstwy do ruchu (3.29.0): Sylwester bez fajerwerków (gra odpala własne) i steampunk bez zębatek i wskazówek (gra kręci je sama).
v/bin/python -W ignore grafika/warstwy.py <katalog> [sylwester] [steampunk] [swieta]
Wynik: <katalog>/noc-sylwester.png, <katalog>/noc-steampunk.png, <katalog>/zeb-steampunk.webp (arkusz zębatek i przodu) i zeby.json."""
import sys,os,json,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit,sc_f,bpy,numpy as np,cv2
from kit import *
OUT=sys.argv[1];CO=sys.argv[2:] or ['sylwester','steampunk'];os.makedirs(OUT,exist_ok=True)
def cicho(f):
    fd=os.dup(1);dn=os.open('/dev/null',os.O_WRONLY);os.dup2(dn,1)
    try:return f()
    finally:os.dup2(fd,1)
def zbieraj(naz):
    L=[];org=getattr(sc_f,naz)
    def w(*a,**k):o=org(*a,**k);L.append(o);return o
    setattr(sc_f,naz,w);return L,lambda:setattr(sc_f,naz,org)
def scena(n):kit.reset(sum(map(ord,n)));return vars(sc_f)['s_'+n]() or {}
if 'sylwester' in CO:
    L,cof=zbieraj('fajerwerk');post=scena('sylwester');cof()
    for o in L:bpy.data.objects.remove(o)
    cicho(lambda:render(1600,900,14,OUT+'/noc-sylwester',post));print('sylwester',flush=True)
if 'swieta' in CO:   # okno bez nieruchomych płatków: śnieg pada w grze (AKTY.snieg_w_oknie)
    post=scena('swieta');bpy.data.objects.remove(bpy.data.objects['snieg_za_oknem']);cicho(lambda:render(1600,900,14,OUT+'/noc-swieta',post));print('swieta',flush=True)
if 'steampunk' in CO:
    W0,H0,DX,DY=1600,900,100,200;W,Hh=W0+2*DX,H0+DY
    def rzut(p):
        c=kit.S.camera;q=c.matrix_world.inverted()@Vector(p);f=c.data.lens/36;return((q.x/-q.z*f+.5)*W0,(.5-q.y/-q.z*f*W0/H0)*H0)
    def szeroko():
        c=kit.S.camera.data;c.sensor_fit='HORIZONTAL';c.sensor_width*=W/W0;c.shift_y=DY/2/W
    def obrob(out,P0):   # jak kit.post_img, ale z winietą liczoną w kadrze 1600x900
        P=dict(kit.POST);P.update(P0);a=np.load(out+'.npz')['a'].astype(np.float32)*2**P['exp'];b=np.minimum(np.maximum(a-P['bth'],0),30);h,w=a.shape[:2];s=cv2.resize(b,(w//4,h//4),interpolation=cv2.INTER_AREA);acc=0
        for r,q in((2,.5),(6,.3),(16,.2),(40,.14)):acc=acc+cv2.GaussianBlur(s,(0,0),r)*q
        a=(a+cv2.resize(acc,(w,h))*P['bloom']*4)*np.array(P['tint'],np.float32);y,x=np.mgrid[0:h,0:w].astype(np.float32);x-=DX;y-=DY;r=np.hypot((x/W0-.5)*1.1,y/H0-.5)/.74;a=a*(1-P['vig']*np.clip(r,0,1)[...,None]**2.4);return np.clip(kit.agx(a,P['con'],P['sat']),0,1)
    def alfa(widac):
        for o in bpy.data.objects:
            if o.type in('MESH','CURVE','FONT'):o.hide_render=o.name not in widac
        kit.S.render.film_transparent=True;cy=kit.S.cycles;cy.samples=24;cy.use_denoising=False;cy.max_bounces=0;kit.S.render.image_settings.media_type='IMAGE';kit.S.render.image_settings.file_format='PNG';kit.S.render.image_settings.color_mode='RGBA';p=OUT+'/_a.png';kit.S.render.filepath=p;cicho(lambda:bpy.ops.render.render(write_still=True));m=cv2.imread(p,-1)[...,3].astype(np.float32)/255;os.remove(p);return m
    sc_f.BEZ_WSKAZOWEK=1
    Z,c1=zbieraj('gear');R1,c2=zbieraj('pipe');R2,c3=zbieraj('gauge');R3,c4=zbieraj('one');post=scena('steampunk');[c() for c in(c1,c2,c3,c4)]
    Z=[o for o in Z if abs(o.rotation_euler.x-pi/2)<.01];przod=[o for o in R1+R2+R3 if o is not None and o.location.y>8 or o in R1];nz=[o.name for o in Z];np_=[o.name for o in przod];print(len(Z),'zębatek,',len(przod),'z przodu',flush=True)
    dane=[]
    for o in Z:
        p=o.location;r=max(math.hypot(v.co.x,v.co.y) for v in o.data.vertices);c=rzut(p);ex=rzut((p.x+r,p.y-.18,p.z));ez=rzut((p.x,p.y-.18,p.z+r));c=rzut((p.x,p.y-.18,p.z));dane.append([c[0],c[1],ex[0]-c[0],ex[1]-c[1],ez[0]-c[0],ez[1]-c[1]])
    zx=sc_f.pok(560,16-1.2,4.6);T=(zx,16-1.1-.1,4.5);c=rzut(T);ex=rzut((T[0]+3.5,T[1],T[2]));ez=rzut((T[0],T[1],T[2]+3.5));tar=[c[0],c[1],ex[0]-c[0],ex[1]-c[1],ez[0]-c[0],ez[1]-c[1]]
    # A: bez zębatek
    for o in Z:o.hide_render=True
    cicho(lambda:render(1600,900,14,OUT+'/noc-steampunk',post));print('tło bez zębatek',flush=True)
    # B: zębatki bez rur przed nimi, w szerszym kadrze
    szeroko()
    for o in Z:o.hide_render=False
    for o in przod:o.hide_render=True
    B_=OUT+'/_b';cicho(lambda:render(W,Hh,14,B_,post));im=obrob(B_,post);print('zębatki',flush=True)
    mp=alfa(np_);A=[]
    for o in Z:A.append(alfa([o.name]))
    np.savez_compressed(OUT+'/_steam.npz',im=(im*255+.5).astype(np.uint8),mp=(mp*255).astype(np.uint8),A=(np.stack(A)*255).astype(np.uint8));json.dump(dict(zeby=dane,tarcza=tar,dx=DX,dy=DY),open(OUT+'/_steam.json','w'));print('gotowe',flush=True)
