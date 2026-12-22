"""Sceny przebudowane w 3.28.0 (nadpisują wcześniejsze o tych samych nazwach – run.py ładuje pliki sc_* alfabetycznie)."""
from props import *
from sc_b import branch
def gz(f,x,y): return float(np.asarray(f(np.array([float(x)]),np.array([float(y)]))).ravel()[0])
def pok(px,y,z):
    """punkt w głębi pokoju: piksel w poziomie (1600), odległość y i wysokość z"""
    o=K.S.camera;bpy.context.view_layer.update();f=o.data.lens/36;M=o.matrix_world.to_3x3();p=o.matrix_world.translation;fw=M@Vector((0,0,-1));dep=(Vector((p.x,y,z))-p).dot(fw);return p.x+(px/1600-.5)/f*dep
def plomienie(x,y,z,w=1.2,h=1.6,n=26,s=7):
    """ogień w kominku: wiele cienkich, przenikających się języków"""
    fm=fade([(0,(1,.8,.36)),(.3,(1,.5,.1)),(.75,(1,.2,.03)),(1,(.6,.06,.01))],s,2,((0,.75),(.35,.6),(1,0)),.42,2.6);b=MB()
    for i in range(n):
        u=(i+.5)/n*2-1;hh=h*(1-.62*abs(u)**1.5)*U(.55,1.1);x0=u*w*.8+U(-.08,.08);lx=U(-.16,.16);r=U(.09,.2);b.add(tube(spl([(x0,U(-.15,.15),0),(x0*.94+lx*.5,U(-.12,.12),hh*.3),(x0*.8+lx,0,hh*.65),(x0*.68-lx*.6,0,hh)],5),[r*(.75+.5*math.sin(pi*min(1,t/16*1.6)))*(1-(t/16)**1.8)+.004 for t in range(16)],9,False),fm)
    f=rr(b.obj((x,y,z)),'ognisko');f.visible_shadow=False;return f
def widok_zimowy(w=1320,h=1480):
    """widok za oknem świątecznego pokoju: zmierzch, śnieżne wzgórza, domki ze światłem w oknach, świerki (obraz jako faktura)"""
    import cv2
    r=np.random.RandomState(24);f=np.float32;Y,X=np.mgrid[0:h,0:w].astype(f);v=1-Y/h   # v: 0 dół, 1 góra
    lin=lambda c:np.array(H(c),f);im=np.zeros((h,w,3),f);P=[(0,'#6f86b8'),(.16,'#5f7cb6'),(.30,'#3f63a6'),(.55,'#234384'),(1,'#0c1c48')]
    for k in range(3):im[...,k]=np.interp(v,[p for p,_ in P],[lin(c)[k] for _,c in P])
    im+=np.exp(-((X/w-.72)/.42)**2-((v-.17)/.12)**2)[...,None]*lin('#e8a890')*.32                      # ostatnia łuna nad wzgórzami
    for _ in range(90):
        x,y=r.randint(0,w),r.randint(0,int(h*.52));cv2.circle(im,(x,y),1,tuple(float(q) for q in lin('#dfe8ff')*r.uniform(.3,1)),-1,cv2.LINE_AA)
    mx,my=int(w*.125),int(h*.642);d=np.hypot(X-mx,Y-my);im+=(np.exp(-(d/120)**1.1)*.22)[...,None]*lin('#cfdcff');cv2.circle(im,(mx,my),30,tuple(float(q) for q in lin('#fff6dc')*1.25),-1,cv2.LINE_AA)
    def wzg(b,am,c0,c1,s,o=4):   # zaśnieżone wzgórze: jaśniejszy grzbiet, ciemniejszy dół
        g=b+am*fbm(np.linspace(0,3.2,w),np.full(w,s*1.7),o,s).astype(f);t=v-g[None];a=np.clip(-t*h/1.6+.5,0,1)[...,None];k_=np.clip(-t/.07,0,1)[...,None];sz=(1+.10*fbm(X/90,Y/40,3,s+5).astype(f))[...,None];im[:]=im*(1-a)+(lin(c0)*(1-k_)+lin(c1)*k_)*sz*a;return g
    def swierk(x,y,hh,c,sn=.75):
        n=9;im_=im
        for i in range(n):
            t=i/n;yy=y-hh*t;ww=hh*.27*(1-t)**.9+2;p=np.array([(x-ww,yy),(x-ww*.45,yy-hh*.035),(x,yy-hh*.21),(x+ww*.45,yy-hh*.035),(x+ww,yy),(x+ww*.4,yy+hh*.012),(x,yy-hh*.012),(x-ww*.4,yy+hh*.012)],np.int32);cv2.fillPoly(im_,[p],tuple(float(q) for q in lin(c)*(1-.12*t)),cv2.LINE_AA)
            q=np.array([(x-ww*.96,yy-1),(x-ww*.45,yy-hh*.04),(x,yy-hh*.20),(x+ww*.12,yy-hh*.12),(x-ww*.2,yy-hh*.045)],np.int32);cv2.fillPoly(im_,[q],tuple(float(z) for z in lin('#c6d6f2')*sn),cv2.LINE_AA)
    def domek(x,y,s,seed):
        R_=np.random.RandomState(seed);W_,H1,D=s,s*.42,s*.46;sc=lin('#3a3a58');cv2.rectangle(im,(int(x),int(y-H1)),(int(x+W_),int(y)),tuple(float(q) for q in sc*.8),-1)
        cv2.fillPoly(im,[np.array([(x-s*.10,y-H1),(x+W_*.16,y-H1-D),(x+W_*.84,y-H1-D),(x+W_+s*.10,y-H1)],np.int32)],tuple(float(q) for q in lin('#d6e2f6')*.86),cv2.LINE_AA);cv2.fillPoly(im,[np.array([(x-s*.10,y-H1),(x-s*.08,y-H1+s*.05),(x+W_+s*.08,y-H1+s*.05),(x+W_+s*.10,y-H1)],np.int32)],tuple(float(q) for q in lin('#9fb4d8')*.7),cv2.LINE_AA)
        cx=x+W_*R_.uniform(.62,.78);cv2.rectangle(im,(int(cx),int(y-H1-D*1.28)),(int(cx+s*.09),int(y-H1-D*.7)),tuple(float(q) for q in sc),-1);cv2.rectangle(im,(int(cx-2),int(y-H1-D*1.36)),(int(cx+s*.09+2),int(y-H1-D*1.26)),tuple(float(q) for q in lin('#e4ecfa')),-1)
        for k in range(3):
            u=x+W_*(.14+.29*k);ww=s*.13;y0=y-H1*.78;cv2.rectangle(im,(int(u),int(y0)),(int(u+ww),int(y0+s*.19)),tuple(float(q) for q in lin('#ffc261')*1.9),-1);cv2.line(im,(int(u+ww/2),int(y0)),(int(u+ww/2),int(y0+s*.19)),tuple(float(q) for q in sc),2);cv2.line(im,(int(u),int(y0+s*.095)),(int(u+ww),int(y0+s*.095)),tuple(float(q) for q in sc),2);SW.append((u+ww/2,y0+s*.1,s))
    SW=[];wzg(.205,.075,'#8ba2d2','#5a74ac',3)
    for x in np.sort(r.uniform(-10,w+10,34)):swierk(x,h*(1-.178)+r.uniform(-8,16),r.uniform(34,64),'#2a4470',.5)
    g=wzg(.165,.045,'#b4c6ea','#7c94c8',9)
    # kościółek i domki
    kx,ky=int(w*.58),int(h*(1-.150));c_=tuple(float(q) for q in lin('#3c3e5e')*.85);cv2.rectangle(im,(kx,ky-86),(kx+34,ky),c_,-1);cv2.fillPoly(im,[np.array([(kx-5,ky-86),(kx+17,ky-160),(kx+39,ky-86)],np.int32)],tuple(float(q) for q in lin('#c4d4f0')*.8),cv2.LINE_AA);cv2.line(im,(kx+17,ky-160),(kx+17,ky-178),c_,2,cv2.LINE_AA);cv2.line(im,(kx+12,ky-172),(kx+22,ky-172),c_,2,cv2.LINE_AA);cv2.rectangle(im,(kx+12,ky-70),(kx+22,ky-50),tuple(float(q) for q in lin('#ffc261')*1.6),-1)
    for x,y,s_,sd in((.07,.128,118,1),(.27,.140,96,2),(.40,.120,126,3),(.66,.124,112,4),(.84,.138,104,5)):domek(w*x,h*(1-y),s_,sd)
    wzg(.100,.035,'#dbe6fa','#93a9d6',14)
    for x,hh in((.02,250),(.205,190),(.355,150),(.545,170),(.80,205),(.955,270)):swierk(w*x,h*(1-.070),hh,'#16304a',.95)
    wzg(.052,.02,'#e6eefc','#a9bce2',21)
    gl=np.zeros((h,w,3),f)
    for x,y,s_ in SW:gl+=(np.exp(-(((X-x)/(s_*.42))**2+((Y-y)/(s_*.36))**2)))[...,None]*lin('#ffae4a')*.32
    im=cv2.GaussianBlur(im+gl,(0,0),2.0);I=bpy.data.images.new('widok',w,h,float_buffer=True,is_data=False);I.colorspace_settings.name='Linear Rec.709';I.pixels.foreach_set(np.concatenate([im[::-1],np.ones((h,w,1),f)],-1).ravel().astype(f));I.pack();return I
def s_swieta():
    cam_table2(1.6);table('#8a5630','#4a2712',18,coat=.3,dl=52)  # podłoga na całą szerokość kadru, do samej ściany
    Y=17;sc=nm([(.3,'#7c2a26'),(.7,'#98382f')],.8,5,.9,.15);wall(sc,Y,30)
    # tapeta: delikatne pionowe pasy, biała boazeria i gzyms
    p=MB();lm=mat('#b04a3c',.75)
    for i in range(-16,17):p.add(box(.35,.06,22,-6),lm,False,(i*1.5,Y-.12,0))
    p.obj()
    # listwa przypodłogowa
    lp=mat('#e9dfd0',.5,Coat_Weight=.3);b=MB();b.add(box(60,.22,.62,0),lp,False,(0,Y-.2,0));b.add(box(60,.32,.12,.6),lp,False,(0,Y-.22,0));b.add(box(60,.3,.14,0),lp,False,(0,Y-.3,0));b.obj(bevel=.02)
    # okno z zimowym wieczorem
    wx=pok(640,Y,7.4);W=mat('#f4efe6',.45,Coat_Weight=.3);widok=widok_zimowy()
    g=bpy.data.materials.new('noc');g.use_nodes=True;t=g.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');q=N('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],q.inputs[0]);cc=N('ShaderNodeCombineXYZ');L(q.outputs[0],cc.inputs[0]);L(q.outputs[2],cc.inputs[1]);ti=N('ShaderNodeTexImage');ti.image=widok;ti.extension='EXTEND';L(cc.outputs[0],ti.inputs[0]);e=N('ShaderNodeEmission');e.inputs[1].default_value=.86;L(ti.outputs[0],e.inputs[0]);o=N('ShaderNodeOutputMaterial');L(e.outputs[0],o.inputs[0])
    b=MB();b.add(box(6.6,.05,7.4),g,False,(wx,Y-.3,7.4));b.obj();s=MB()
    for i in range(70):s.add(sph(U(.03,.075),8,5),em('#ffffff',1.6),True,(wx+U(-3.2,3.2),Y-.36,7.4+U(-3.6,3.6)))
    s.obj().name='snieg_za_oknem'   # śnieg nieruchomy tylko na zwykłym tle; w „noc-swieta” (warstwy.py) go nie ma, bo pada w grze
    for dx in(-3.4,0,3.4):one(box(.28 if dx else .18,.30,8.0),W,(wx+dx,Y-.42,7.26),smooth=False,bevel=.04)
    for dz in(-3.85,0,3.85):one(box(7.06,.24,.3 if dz else .18),W,(wx,Y-.42,7.4+dz),smooth=False,bevel=.03)
    one(box(8.0,.95,.26),W,(wx,Y-.70,3.28),smooth=False,bevel=.06);sn=nm([(.3,'#e4edf8'),(.7,'#ffffff')],3,5,.7,.35,.03,Subsurface_Weight=.25,Subsurface_Scale=.2)
    # nawiany śnieg na parapecie: nierówna zaspa, wyższa przy ramie
    for k,(x0,x1,sg) in enumerate(((-3.24,-.10,-1),(.10,3.24,1))):
        n=60;m=18;V=[]
        for i in range(n+1):
            u=i/n;x=x0+(x1-x0)*u;w=u if sg>0 else 1-u;h=(.20+.42*w**2.2+.07*float(fbm(np.array(x*1.7),np.array(k*3.1),3,4)))*min(1,(min(u,1-u)*n+.4)/3.5)**.5
            for j in range(m+1):f=pi*j/m;V.append((wx+x,Y-.58-.30*math.cos(f)*(.75+.25*math.sin(u*9+k)),3.40+h*math.sin(f)**.8))
        one((np.array(V),[(i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1) for i in range(n) for j in range(m)]),sn)
    # zasłony
    zm=mat('#2f6b45',.8,Sheen_Weight=.5)
    for sg in(-1,1):
        V=[];n=40;h=18
        for i in range(n+1):
            for j in range(h+1):u=i/n;v=j/h;V.append((wx+sg*(3.4+1.9*u*(1-.35*math.exp(-((v-.35)/.12)**2))+.25),Y-.75-.22*math.sin(u*26)*(.6+.4*v),2.0+9.8*v))
        one((np.array(V),[(i*(h+1)+j,(i+1)*(h+1)+j,(i+1)*(h+1)+j+1,i*(h+1)+j+1) for i in range(n) for j in range(h)]),zm)
    one(tube([(wx-6.2,Y-.8,11.9),(wx+6.2,Y-.8,11.9)],.14,12),BRASS())
    # kominek: cegła, biały gzyms, girlanda, skarpety, polana
    kx=pok(1345,15.4,2);ky=15.4;z0=-1.5;HG=7.6;br=MB();cg=[nm([(.3,c),(.7,d)],3,5,.9,.5,.05) for c,d in(('#7a3a2a','#a8543c'),('#8c4632','#b8644a'),('#6a3226','#94483a'))];sp=mat('#cfc0ae',.95);bk=MB();bk.add(box(6.6,.9,HG,0),sp,False);bk.obj((kx,ky+.55,z0))
    for rz in range(20):
        for i in range(-5,6):
            x=i*.66+(.33 if rz%2 else 0);z=.2+rz*.4
            if z>HG-.15:continue
            if abs(x)<1.95 and z<4.7-.0*abs(x):continue
            if abs(x)<3.25:br.add(box(.61,.3,.35),RC(cg),False,(x,-.02,z))
    br.obj((kx,ky,z0),bevel=.03,seg=2)
    one(box(4.2,.1,5.2,0),mat('#120a08',1),(kx,ky+.12,z0),smooth=False)
    g=MB();g.add(box(7.6,1.7,.36,0),W,False);g.add(box(7.1,1.3,.3,-.3),W,False);g.obj((kx,ky-.35,z0+HG),bevel=.06);one(box(6.8,1.5,.25,0),nm([(.3,'#5a5048'),(.7,'#7c7066')],1,5,.7,.3),(kx,ky-.8,z0+1.75-.25),bevel=.05,smooth=False)
    lg=nm([(.3,'#3a2314'),(.7,'#7a5232')],3,6,.9,.6,.06)
    for dx,dz,rz in((-.55,.25,.12),(.55,.25,-.1),(0,.66,.05)):one(tube([(-1.35,0,0),(1.35,0,0)],.26,12),lg,(kx+dx*.5,ky-.5-.2*(dz<.5)*dx,z0+1.75+dz),(0,.03,rz))
    plomienie(kx,ky-.5,z0+2.3,1.45,2.5,34,6.5);pt((kx,ky-1.0,z0+3.2),1500,(1,.5,.17),.7,.3);pt((kx,ky-3.2,z0+2.4),420,(1,.55,.22),1.0,.2)
    G=leaf('#14401f','#3a7a3c',.12);Q=[]
    for i in range(3600):
        u=R()*2-1;c=np.array([kx+u*3.75,ky-1.05+U(-.12,.12),z0+HG+.1-.55*(1-(2*((u*1.5+1.5)%1)-1)**2)]);a=U(0,2*pi);d=np.array([.6*RC([-1,1])*R(),math.cos(a)*.8,math.sin(a)]);d=d/np.linalg.norm(d)*U(.22,.42);w=np.cross(d,[0,1.,0]);w=w/(np.linalg.norm(w)+1e-6)*.017;Q.append([c-w,c+w,c+d+w*.3,c+d-w*.3])
    MB().quads(np.array(Q),G).obj();L_=MB();B={}
    for i in range(22):u=(i+.5)/11-1;L_.add(sph(.075,10,7),em('#ffcf80',16),True,(kx+u*3.7,ky-1.4,z0+HG+.1-.55*(1-(2*((u*1.5+1.5)%1)-1)**2)))
    for i in range(9):u=(i+.5)/4.5-1;B.setdefault(['#c81e2c','#f0c05a'][i%2],MB()).add(sph(.2,20,12),mat(['#c81e2c','#f0c05a'][i%2],.12,.6,Coat_Weight=1),True,(kx+u*3.6,ky-1.42,z0+HG-.2-.5*(1-(2*((u*1.5+1.5)%1)-1)**2)))
    L_.obj();[m.obj() for m in B.values()]
    for i in range(4):
        x=kx-2.55+i*1.7;b=MB();c=['#b3202c','#f1e8d8','#2f6b45','#b3202c'][i];b.add(tube(spl([(0,0,0),(0,-.03,-.75),(.03,-.05,-1.3),(.45,-.08,-1.5)],6),[.3]*13+[.29,.28,.26,.22,.15,.08],16),mat(c,.95,Sheen_Weight=.6));b.add(cyl(.36,.36,.34,20),mat('#fbf7ee' if c!='#f1e8d8' else '#b3202c',1,Sheen_Weight=1),True,(0,0,-.1));b.obj((x,ky-1.5,z0+HG-.65))
    for dx,h in((-2.9,.9),(-2.3,.6),(2.7,.8)):candle(kx+dx,ky-.5,z0+HG+.35,h,.2,26,c='#f6e8cc')
    # choinka z gwiazdą i prezentami
    cx,cy=pok(215,14.2,3),14.2;H_=11.0;PZ=-.75;t=conifer(H_,nm([(.3,'#12401f'),(.7,'#2f7038')],3,3,.8,0),seed=3,dens=1.5);t.location=(cx,cy,PZ);B={}
    rk=lambda z:H_*.25*(1-z/H_)**.85
    for i in range(190):
        z=U(1.1,H_-1.3);r=rk(z)*1.0;a=U(pi*.95,2.05*pi);c=RC(['#c81e2c','#f0c05a','#e8ecf4','#c81e2c','#2f7fc8']);s=U(.13,.23);B.setdefault(c,MB()).add(sph(s,20,12),mat(c,.1,.55 if c!='#e8ecf4' else .3,Coat_Weight=1),True,(cx+r*math.cos(a),cy+r*math.sin(a),z+PZ-r*.2))
    [m.obj() for m in B.values()];L_=MB()
    for i in range(420):z=U(.8,H_-.8);r=rk(z)*1.03;a=i*2.4;L_.add(sph(.05,8,5),em(['#ffd080','#ffd080','#ffb050','#fff0c8'][i%4],22),True,(cx+r*math.cos(a),cy+r*math.sin(a),z+PZ-r*.2))
    L_.obj();gw=MB()
    for k in range(3):
        P=[]
        for i in range(60):u=i/59;z=2+u*(H_-3.6);a=pi+u*12+k*2.1;r=rk(z)*1.05;P.append((cx+r*math.cos(a),cy+r*math.sin(a),z+PZ-r*.24))
        gw.add(tube(P,.045,6),mat('#f0c05a',.25,1))
    gw.obj();st=star2d(.75,.2,mat('#ffd76a',.2,.6,Emission_Color='#ffc860',Emission_Strength=2.2),5,.45);st.rotation_euler=(pi/2,0,0);st.location=(cx,cy-.15,H_+PZ+.5);pt((cx,cy-3.4,3),520,'#ffcf88',1.6,.3)
    for px,w,h,c,rb,y in((90,2.4,1.9,'#2f6b45','#f0c05a',11.8),(175,2.0,1.5,'#b3202c','#fff0d8',10.8),(330,2.2,2.4,'#2a4f8a','#f0c05a',12),(400,1.7,1.3,'#f1e8d8','#c81e2c',11)):giftbox(pok(px,y,0),y,w,h,c,rb,U(-.3,.3),0)
    # światło w pokoju
    area((-1,2,12),(-1,9,2),620,'#ffd9a8',7);area((-9,-3,7),(-3,1,0),260,'#ffcf98',3);area((5,-5,7),(0,0,0),120,'#ffe6c8',3);pt((wx,Y-2.5,7),120,'#8fb4ff',2.0,.2)
    # stół: świece, bombki, gałązki, pierniki, cynamon, pomarańcza, kubek
    candle(*scr(1228,476)[:2],0,1.0,e=120,stick=True);candle(*scr(42,560)[:2],0,1.0,.22,110,c='#b3202c');candle(*scr(100,500)[:2],0,.65,.22,90,c='#f6e8cc');candle(*scr(22,470)[:2],0,.5,.2,70,c='#f6e8cc')
    for a,b_,c,r in((175,846,'#b3151f',.29),(246,862,'#f0c05a',.22),(112,868,'#e8ecf4',.2),(1240,612,'#b3151f',.27),(1262,556,'#f0c05a',.2),(1262,690,'#2f6b45',.22),(1330,760,'#b3151f',.24),(1410,868,'#e8ecf4',.2),(300,884,'#2f6b45',.17)):bauble(*scr(a,b_)[:2],r,c)
    for a,b_,r,s in((60,862,.6,1.1),(150,880,.2,1.0),(1015,860,.2,1.15),(24,610,1.2,.9),(1250,660,1.5,1.0),(1262,590,2.2,.9),(1360,850,.3,1.1)):branch(*scr(a,b_)[:2],r,s)
    giftbox(*scr(1470,820)[:2],.95,.6,'#1f5a34','#c81e2c',.35);giftbox(*scr(1575,760)[:2],.7,.42,'#b3202c','#f0c05a',-.3)
    gb=nm([(.35,'#8a4a20'),(.65,'#b4702f')],5,5,.8,.3,.02);w=mat('#fffaf0',.6)
    for px,r in((520,.1),(612,-.3)):
        x,y=scr(px,866)[:2];st=star2d(.37,.09,gb,5,.55);st.location=(x,y,0);st.rotation_euler=(0,0,r);[one(sph(.03,8,6),w,(x+.24*math.sin(-r+i*2*pi/5),y+.24*math.cos(-r+i*2*pi/5),.1)) for i in range(5)]
    x,y=scr(705,868)[:2];h=heart(.34,.09,gb);h.location=(x,y,0);one(tube([(16*math.sin(t)**3/17*.26+x,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17*.26+y,.095) for t in np.linspace(0,2*pi,40)],.013,6),w)
    cs=MB()
    for i in range(3):cs.add(tube([(-.5,0,0),(.5,0,0)],.07,12),nm([(.3,'#6a3418'),(.7,'#96552a')],4,5,.8,.4),True,(0,i*.1-.1,.07+(.1 if i==1 else 0)),(0,0,.08*i))
    cs.obj((*scr(815,868)[:2],0),(0,0,.2))
    for px,py in((905,864),(950,872)):
        x,y=scr(px,py)[:2];one(cyl(.21,.21,.035,40),nm([(.3,'#d8701a'),(.7,'#f09a34')],6,3,.6,.2),(x,y,.0));one(cyl(.185,.185,.04,40),mat('#fbe6c0',.6),(x,y,.0))
        for i in range(9):a=i*2*pi/9;one(prism([(.02*math.cos(a),.02*math.sin(a)),(.165*math.cos(a-.27),.165*math.sin(a-.27)),(.172*math.cos(a),.172*math.sin(a)),(.165*math.cos(a+.27),.165*math.sin(a+.27))],.045),mat('#f08a1e',.35,Coat_Weight=.5,Subsurface_Weight=.3),(x,y,0))
    return dict(exp=.5,bloom=.13,vig=.28,bth=1.1,sat=1.02)
def fajerwerk(x,y,z,r,c,c2='#fff4d0',n=130,s=9,g=.24,rdzen=True):
    """chryzantema: smugi z żarzącymi się końcami, opadające pod własnym ciężarem"""
    b=MB();m=em(c,s);k=em(c2,s*2.2);h=em(c,s*.35)
    for i in range(n):
        a=i*2.399;ph=math.acos(1-2*(i+.5)/n);l=U(.86,1.06);d=np.array([math.sin(ph)*math.cos(a),math.sin(ph)*math.sin(a)*.6,math.cos(ph)])*l
        f=lambda t:tuple(d*r*t+np.array([0,0,-g*t*t*r]))
        b.add(tube([f(t) for t in(.18,.4,.6)],[.002*r,.005*r,.008*r],4),h);b.add(tube([f(t) for t in(.6,.78,.92,1)],[.008*r,.013*r,.015*r,.006*r],4),m);b.add(sph(.021*r,7,5),k,True,f(1.0))
        if i%2:b.add(sph(.012*r,6,4),k,True,f(.5+U(-.06,.06)))
    if rdzen:b.add(sph(.07*r,10,8),em('#fff6e0',s*1.5))
    o=b.obj((x,y,z));o.visible_shadow=False;return o
def szampan(x,y,s=1):
    """kieliszek z podświetlonym szampanem: widoczny także na ciemnym tle"""
    b=MB();g=mat('#ffffff',.03,0,Transmission_Weight=.92,IOR=1.12,Coat_Weight=.6,Emission_Color='#cfe0ff',Emission_Strength=.05);p=[(0,0),(.3,.005),(.28,.02),(.05,.05),(.028,.2),(.028,.75),(.05,.82),(.13,1.0),(.155,1.4),(.135,1.85),(.128,1.85),(.146,1.4),(.12,1.02),(0,.86)];b.add(lathe(pro(p,5),40),g)
    b.add(lathe([(0,.9),(.11,1.03),(.137,1.35),(.132,1.62),(0,1.62)],36),mat('#f2b83c',.1,0,Transmission_Weight=.35,IOR=1.1,Emission_Color='#ffb428',Emission_Strength=.75));b.add(torus(.133,.008,30,6),em('#fff2c8',3),True,(0,0,1.62));k=em('#fff2c8',4)
    for i in range(26):b.add(sph(.008,6,4),k,True,(U(-.09,.09),U(-.09,.09),U(1.0,1.6)))
    b.add(torus(.133,.006,30,6),em('#ffffff',1.6),True,(0,0,1.85));b.add(torus(.3,.008,40,6),em('#a8c4ff',.8),True,(0,0,.012));return b.obj((x,y,0),sc=s)
def s_sylwester():
    cam_table2(1.6);K.NOGL[0]=True;table('#2c3a78','#141c46',14,coat=.8,dl=52)
    # niebo: granat przechodzący w ciepłą łunę nad miastem
    g=bpy.data.materials.new('niebo');g.use_nodes=True;t=g.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');q=N('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],q.inputs[0]);r=ramp(t,[(0,'#e08a4a'),(.3,'#a0508a'),(.48,'#4a3a90'),(.75,'#1a2560'),(1,'#0c1238')]);L(q.outputs[2],r.inputs[0]);e=N('ShaderNodeEmission');e.inputs[1].default_value=.8;L(r.outputs[0],e.inputs[0]);o=N('ShaderNodeOutputMaterial');L(e.outputs[0],o.inputs[0]);one(box(190,.2,46),g,(0,62,4),smooth=False)
    # miasto w dwóch planach i rzeka z odbiciami
    for i in range(58):x=-62+i*2.2+U(-.5,.5);h=U(5,10)+5*math.exp(-((x+8)/13)**2)+4*math.exp(-((x-30)/9)**2);o=skyscraper(U(1.8,2.8),2,h,('#c98a5a','#b07a68'),.22,'#3a3474',1.1,.5,.42);o.location=(x,52+U(-2,3),-13)
    for i in range(40):x=-46+i*2.35+U(-.5,.5);h=U(4,8.2)+4.5*math.exp(-((x-6)/6)**2);o=skyscraper(U(1.9,3.1),2,h,('#ffd08a','#ffc070','#bfe0ff'),.24,'#12163a',3.2,.5,.44);o.location=(x,36+U(-3,4),-13)
    for px,z,r,c,c2,y in((345,6.6,5.6,'#ffb030','#fff0c0',44),(640,9.0,4.4,'#ff3f7a','#ffd8e8',46),(905,6.6,5.0,'#3fa4ff','#e0f4ff',44),(1190,8.6,4.8,'#ffc030','#fff6d0',46),(1455,5.2,5.6,'#5dff8a','#f0fff0',42),(105,7.6,4.6,'#a86cff','#f0e0ff',46),(1050,3.0,2.0,'#ff6a30','#fff0d0',48),(500,2.6,2.0,'#5dffe0','#f0ffff',48)):fajerwerk(pok(px,y,z),y,z,r*.95,c,c2,190,3.0)
    # balustrada tarasu z lampkami
    by=12.6;iron=mat('#c89a4a',.3,.9);b=MB();b.add(tube([(-26,by,3.0-2.2),(26,by,3.0-2.2)],.1,10),iron);b.add(tube([(-26,by,-1.6),(26,by,-1.6)],.06,8),iron)
    for i in range(-34,35):b.add(tube([(i*.75,by,-1.6),(i*.75,by,.8)],.028,6),iron)
    b.obj();stringlights(((-24,by-.1,1.0),(-8,by-.1,1.0)),26,('#ffd080','#ff8ab0','#8ac8ff'),16,.085,.35);stringlights(((-8,by-.1,1.0),(8,by-.1,1.0)),26,('#ffd080','#ff8ab0','#8ac8ff'),16,.085,.35);stringlights(((8,by-.1,1.0),(24,by-.1,1.0)),26,('#ffd080','#ff8ab0','#8ac8ff'),16,.085,.35)
    area((-3,5,10),(-1,1,0),900,'#ffd49a',6);area((8,-2,8),(4,-1,0),620,'#ffdcb0',4);area((-9,-5,7),(-4,-3,0),480,'#b49aff',3);area((-9,8,5),(-7,3,1),260,'#ffd0e0',2)
    # kieliszki, zegar, serpentyny, konfetti, maska
    [(szampan(*scr(a,b_)[:2],s)) for a,b_,s in((40,560,1.3),(100,470,1.3),(1236,440,1.25))]
    for i,c in enumerate(('#f0c05a','#f4f4fa','#ff5a86','#5aa0ff')):petals((-9,6,-4.8,6),(190,170,151,133)[i],mat(c,.4,.2),.075,.01,kind='conf')
    for a,b_,c,r_ in((330,872,'#f0c05a',.2),(760,870,'#d83a6a',-.15),(1010,866,'#4a8ae0',.3),(30,700,'#f0c05a',1.2),(1262,700,'#e8e8f0',1.5)):streamer(*scr(a,b_)[:2],.0,c,.13,1.5,4,(0,0,r_),.12)
    def zegar(px,py,s):
        x,y,_=scr(px,py);b=MB();b.add(lathe(pro([(0,0),(.8,0),(.86,.08),(.86,.2),(.78,.26)],4),64),GOLD());b.add(cyl(.76,.76,.02,64),mat('#fbf5e4',.4),False,(0,0,.18));k=mat('#14100c',.4)
        for i in range(12):a=i*pi/6;b.add(box(.04 if i%3 else .07,.14,.01),k,False,(.63*math.sin(a),.63*math.cos(a),.205),(0,0,-a))
        b.add(prism([(-.035,-.08),(.035,-.08),(0,.36)],.01),k,False,(0,0,.21),(0,0,.06));b.add(prism([(-.024,-.1),(.024,-.1),(0,.58)],.01),k,False,(0,0,.225),(0,0,.52));b.add(sph(.05,14,8),GOLD(),True,(0,0,.23));b.add(torus(.14,.03,20,8),GOLD(),True,(0,1.0,.12));b.obj((x,y,.02),(0,0,.25),s)
    zegar(1246,592,.6);zegar(1440,800,1.15)
    for a,b_,c,r in((130,856,'#f0c05a',.24),(205,872,'#d8dce8',.19),(262,878,'#d8456a',.15),(1330,866,'#4a8ae0',.2)):bauble(*scr(a,b_)[:2],r,c)
    return dict(exp=.55,bloom=.16,vig=.26,bth=1.0,sat=1.08)

# ---------- karnawał, steampunk, walentynki, jesień (3.28.0)
def mask(x,y,c,c2,rz,s=1):
    V=[];F=[];nx,ny=48,20
    for i in range(nx+1):
        for j in range(ny+1):u=-1+2*i/nx;v=-1+2*j/ny;top=.5+.22*abs(u)**1.5;bot=-.38+.2*abs(u)**2+.16*math.exp(-(u/.16)**2);yy=bot+(top-bot)*(v+1)/2;V.append((u*1.05,yy,.42*(1-u*u)**.6+.16*math.exp(-(u/.15)**2-((yy+.05)/.3)**2)))
    for i in range(nx):
        for j in range(ny):
            a=V[i*(ny+1)+j];cx,cy=a[0],a[1];k=min(((cx-.46)/.27)**2+((cy-.07-.1*(cx-.46))/.125)**2,((cx+.46)/.27)**2+((cy-.07+.1*(cx+.46))/.125)**2)
            if k>1:F.append((i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1))
    b=MB();b.add((np.array(V),F),mat(c,.28,.2,Coat_Weight=.6));g=GOLD();b.add(tube([V[i*(ny+1)+ny] for i in range(nx+1)],.03,8),g);b.add(tube([V[i*(ny+1)] for i in range(nx+1)],.03,8),g)
    for q in(-1,1):b.add(tube([(q*.46+.3*math.cos(t),.07+q*.1*(.3*math.cos(t))+.15*math.sin(t),.05+.42*(1-min(.98,abs(q*.46+.3*math.cos(t))/1.0)**2)**.6+.02) for t in np.linspace(0,2*pi,28)],.026,7),g)
    Q=[]
    for k in range(9):
        a=pi/2+(k-4)*.16;L=1.0-.05*abs(k-4);n=14;P=np.array([(.2*(k-4)*.25+L*t*math.cos(a),.55+L*t*math.sin(a),.35+.3*t-.25*t*t) for t in np.linspace(0,1,n)]);w=np.array([.13*math.sin(pi*min(1,t*.85+.1)) for t in np.linspace(0,1,n)])[:,None]*np.array([-math.sin(a),math.cos(a),0]);Q.append(np.stack([P[:-1]-w[:-1],P[:-1]+w[:-1],P[1:]+w[1:],P[1:]-w[1:]],1))
    b.quads(np.concatenate(Q),leaf(c2,'#ffc21e'));b.obj((x,y,.02),(.25,0,rz),s)

def kurtyna(x0,x1,y,z0,z1,m,fald=1.1,g=.42,upiecie=0,strona=1,seed=0):
    """zasłona z miękkimi fałdami; upiecie>0 – zebrana w talii i odchylona na bok (strona: -1 lewa, 1 prawa)"""
    n=int((x1-x0)*9);h=36;V=np.zeros(((n+1)*(h+1),3));rs=np.random.RandomState(seed);ph=rs.uniform(0,6);u,v=np.meshgrid(np.linspace(0,1,n+1),np.linspace(0,1,h+1),indexing='ij');X=x0+(x1-x0)*u
    w=1-upiecie*np.exp(-((v-.38)/.2)**2)-.45*upiecie*(v<.38)*(1-np.exp(-((v-.38)/.2)**2));ax=x1 if strona>0 else x0;XX=ax+(X-ax)*w
    V[:,0]=XX.ravel();V[:,1]=(y-g*(.5+.5*np.sin(X*2*pi/fald+ph+.5*np.sin(v*3+X)))-.12*np.sin(X*2*pi/fald*2.3+1)).ravel();V[:,2]=(z0+(z1-z0)*v).ravel()
    F=[(a*(h+1)+k,(a+1)*(h+1)+k,(a+1)*(h+1)+k+1,a*(h+1)+k+1) for a in range(n) for k in range(h)];return one((V,F),m)
def kula(x,y,z,r):
    """kula lustrzana z płytek"""
    b=MB();b.add(sph(r*.975,40,24),mat('#20222c',.5),True);cs=[em(c,s) for c,s in(('#ffe9b8',2.6),('#ff9ad8',1.7),('#9adfff',1.7),('#c8b0ff',1.2),('#ffffff',4.5))];me=mat('#dfe6f4',.08,1);n=26
    for i in range(1,n):
        t=pi*i/n;k=max(4,int(2*n*math.sin(t)))
        for j in range(k):
            a=2*pi*j/k;c=np.array([math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)]);e1=np.array([-math.sin(a),math.cos(a),0]);e2=np.cross(c,e1);w=.9*pi/n/2*r;P=[c*r+e1*w*p+e2*w*q for p,q in((-1,-1),(1,-1),(1,1),(-1,1))];b.add((np.array(P),[(0,1,2,3)]),RC(cs) if R()<.3 else me,False)
    b.add(tube([(0,0,r),(0,0,r+9)],.03,6),STEEL());return b.obj((x,y,z),(.2,0,.3))
def promien(p,q,c,s=.5,w=1.5):
    """smuga światła reflektora"""
    p,q=np.array(p,float),np.array(q,float);b=MB();b.add(tube([tuple(p+(q-p)*t) for t in np.linspace(0,1,12)],[.08+w*t for t in np.linspace(0,1,12)],24,False),halo(c,s,1.6));o=b.obj();o.visible_shadow=False;return o
def s_karnawal():
    cam_table2(1.5);K.NOGL[0]=True;table('#5a2a78','#341250',19,coat=.7,dl=60);CC=['#ff3a6a','#ffc21e','#22c8e8','#58d050','#ff7a1e','#b060ff'];Y=17
    wall(nm([(.3,'#4a1658'),(.7,'#6a2278')],.5,4,.8,.1),Y+3,34);V=mat('#a81440',.7,Sheen_Weight=.9);G=GOLD()
    # scena: kotara z lambrekinem i złotą lamówką
    kurtyna(-24,24,Y+1.2,-6,16,mat('#8e1238',.75,Sheen_Weight=.9),1.5,.6,seed=3)
    for sg,(a,b_) in((-1,(-19,-7.5)),(1,(7.5,19))):kurtyna(a,b_,Y-.6,-6,15,mat('#5a1d8a',.7,Sheen_Weight=.9),1.3,.5,.62,sg,seed=5+sg)
    lb=MB();lz=MB()
    for k in range(11):
        x0=-20+k*3.7;Q=[]
        for i in range(25):
            for j in range(9):u=i/24;v=j/8;d=1.75*math.sin(pi*u);Q.append((x0+u*3.7,Y-1.3-.35*math.sin(pi*u)*(1-v)-.08*math.sin(v*16),8.3-v*(.5+d)))
        lb.add((np.array(Q),[(i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1) for i in range(24) for j in range(8)]),V);lz.add(tube([Q[i*9+8] for i in range(25)],.11,8),G)
        for i in range(1,24):p=Q[i*9+8];lz.add(cyl(.05,.07,.42,8),G,True,(p[0],p[1],p[2]-.45))
    lb.obj();lz.obj();one(box(50,.5,1.2),mat('#7a1032',.6,Sheen_Weight=.6),(0,Y-1.4,8.9))
    kula(*(pok(395,13.6,4.7),13.6,4.7),1.5);kula(*(pok(1325,14,5.0),14,5.0),1.15)
    for p,q,c in(((pok(560,15,10),15,10),(pok(420,11,-1),11,-1),'#ff70c0'),((pok(760,15,10),15,10),(pok(900,11,-1),11,-1),'#70d0ff'),((pok(1080,15,10),15,10),(pok(1010,11,-1),11,-1),'#ffd070')):promien(p,q,c,.11,1.9)
    # girlandy świateł i chorągiewki
    stringlights(((-17,14.6,5.6),(-1,14.6,6.2)),30,('#ffd070','#ff80c0','#80e0ff','#b0ff90'),13,.1,.5);stringlights(((-1,14.6,6.2),(17,14.6,5.6)),30,('#ffd070','#ff80c0','#80e0ff','#b0ff90'),13,.1,.5)
    for k,(p,q) in enumerate((((-16,13.4,4.7),(-1,13.8,5.5)),((-1,13.8,5.5),(16,13.4,4.7)))):
        P=[]
        for i in range(17):
            t=(i+.5)/17;a=np.array(p)+(np.array(q)-np.array(p))*t;z=a[2]-1.5*4*t*(1-t)*.5;one((np.array([(-.38,0,0),(.38,0,0),(0,-.05,-.92),(0,-.1,-.2)]),[(0,3,2),(3,1,2),(0,1,3)]),mat(CC[(i+k)%6],.6,Emission_Color=CC[(i+k)%6],Emission_Strength=.25),(a[0],a[1],z),(U(-.1,.1),0,U(-.3,.3)),smooth=False)
        one(tube([tuple(np.array(p)+(np.array(q)-np.array(p))*t-np.array([0,0,3*t*(1-t)])) for t in np.linspace(0,1,40)],.025,6),mat('#f4efe6',.7))
    # balony w pękach
    for px,py_,c,s,z in((34,9,CC[0],1.15,2.0),(96,9.6,CC[1],1.2,3.3),(160,9.2,CC[2],1.05,1.6),(210,10,'#7a2fd0',1.0,3.0),(1160,9.2,CC[3],1.05,2.2),(1215,9.8,CC[4],1.15,3.4),(1262,9,'#7a2fd0',1.0,1.7),(1500,9.6,CC[0],1.2,2.8),(1560,9,CC[2],1.1,1.5)):balloon(pok(px,py_,z),py_,z,c,s)
    for i in range(6):petals((-10,7,-4.9,7.5),(120,109,97,113,127,103)[i],mat(CC[i],.4,.1),.085,.01,kind='conf')
    for i,(a,b_,r_) in enumerate(((330,872,.2),(560,874,-.15),(1010,866,.3),(30,560,1.2),(1262,640,1.5),(800,874,.1))):streamer(*scr(a,b_)[:2],0,CC[i],.15,1.6,4,(0,0,r_),.13)
    mask(*scr(70,690)[:2],'#1f8f8a','#22c8e8',.35,.56);mask(*scr(1240,560)[:2],'#b3202c','#ff3a6a',-.3,.5);mask(*scr(1450,790)[:2],'#e8e2f4','#b060ff',-.2,.95)
    area((-6,3,9),(-2,2,0),760,'#ffe0c0',4);area((7,-2,8),(1,1,0),420,'#ff9ae0',4);area((-9,8,3),(-10,17,5),700,'#ff90c0',4);area((9,8,3),(10,17,5),700,'#a090ff',4);area((0,8,2),(0,17,7),800,'#ffc890',5)
    return dict(exp=.35,bloom=.15,vig=.26,sat=1.05)
def tarcza(x,y,z,R_,h=10,mi=9):
    """wielki podświetlany zegar z ażurowymi wskazówkami"""
    b=MB();M=BRASS('#c98d3e',.25);D=mat('#24180e',.5,.6);b.add(torus(R_,.24,72,14),M);b.add(torus(R_*.84,.05,64,8),D);b.add(torus(R_*.5,.05,60,8),D);b.add(cyl(R_,R_,.05,72),nm([(.3,'#ffd9a0'),(.7,'#ffeec8')],.8,4,.6,0,Emission_Color='#ffb860',Emission_Strength=1.5) if 0 else mat('#fff0d0',.6,Emission_Color='#ffbe6a',Emission_Strength=1.25),False,(0,0,-.12))
    for i in range(60):a=i*pi/30;L=.26 if i%5 else .0;b.add(box(.05,.24,.05),D,False,(R_*.91*math.sin(a),R_*.91*math.cos(a),0),(0,0,-a)) if L else None
    for i,t in enumerate(('XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI')):
        a=i*pi/6;w=0;S=[]
        for ch in t:S.append((ch,w));w+={'I':.2,'V':.42,'X':.42}[ch]*R_/2.6
        for ch,o in S:
            o=o-w/2+{'I':.1,'V':.21,'X':.21}[ch]*R_/2.6;k=R_/2.6;H_=.62*k;T_=[((0,0),(0,H_),.085)] if ch=='I' else [((0,0),(-.13*k,H_),.09),((0,0),(.13*k,H_),.055)] if ch=='V' else [((-.13*k,0),(.13*k,H_),.055),((.13*k,0),(-.13*k,H_),.09)]
            for (x1,y1),(x2,y2),g in T_:
                cx=o+(x1+x2)/2;cy=R_*.67+(y1+y2)/2-H_/2;l=math.hypot(x2-x1,y2-y1);r=math.atan2(x2-x1,y2-y1);b.add(box(g*k,l,.06),D,False,(cx*math.cos(a)+cy*math.sin(a),-cx*math.sin(a)+cy*math.cos(a),.02),(0,0,-a-r))
    def wsk(a,L,w):b.add(prism([(-w*.5,-L*.18),(w*.5,-L*.18),(w*.35,L*.55),(w*.95,L*.68),(0,L),(-w*.95,L*.68),(-w*.35,L*.55)],.05),D,False,(0,0,.1),(0,0,-a))
    if not globals().get('BEZ_WSKAZOWEK'):wsk((h+mi/60)*pi/6,R_*.52,.2*R_/2.6);wsk(mi*pi/30,R_*.8,.16*R_/2.6)
    b.add(sph(.17*R_/2.6,20,10),M,True,(0,0,.14));return b.obj((x,y,z),(pi/2,0,0))
def s_steampunk():
    cam_table2(1.5);K.NOGL[0]=True;table('#7a4a26','#3c2110',17,coat=.5,dl=52);Y=16;M1=mat('#e0a848',.36,.62);M2=mat('#d07440',.36,.62);M3=mat('#9a8a7a',.42,.55);M4=mat('#9a6030',.45,.5)
    wall(nm([(.3,'#5a3c28'),(.7,'#8a5e3e')],.7,8,.65,.3,.05,.1),Y,34);p=MB()
    for i in range(-7,8):
        p.add(box(.34,.16,24,-8),M4,False,(i*3.4,Y-.2,0))
        for z in np.arange(-3,12,.8):p.add(sph(.075,10,5,.6),M1,True,(i*3.4,Y-.3,z))
    for z in(-1.4,8.6):p.add(box(60,.2,.34),M4,False,(0,Y-.24,z));[p.add(sph(.075,10,5,.6),M1,True,(x,Y-.36,z)) for x in np.arange(-22,22,.8)]
    p.obj(bevel=.02)
    zx=pok(560,Y-1.2,4.6);tarcza(zx,Y-1.1,4.5,3.5);pt((zx,Y-3.4,4.5),900,'#ffb45a',1.6,.2)
    for px,z,R_,m,n,dy in((60,5.6,2.3,M1,20,.9),(215,2.6,1.75,M2,16,1.0),(345,6.6,1.5,M3,14,.8),(800,7.2,1.7,M2,16,.9),(905,3.8,2.2,M1,20,1.0),(1085,6.9,1.75,M3,16,.8),(1220,4.0,1.9,M2,18,1.0),(1380,7.0,2.1,M1,20,.8),(1530,3.6,2.2,M3,20,.95),(110,1.2,1.0,M3,11,1.1),(1050,1.2,1.2,M1,12,1.15)):o=gear(R_,.36,n,m);o.location=(pok(px,Y-dy,z),Y-dy,z);o.rotation_euler=(pi/2,U(0,1),0)
    q=lambda px,z,y=Y-1.6:(pok(px,y,z),y,z)
    pipe([q(-60,-.4),q(420,-.4),q(420,1.0),q(760,1.0),q(760,-.2),q(1000,-.2)],.24,M2);pipe([q(980,9.4),q(980,2.6),q(1140,2.0),q(1660,2.0)],.2,M1);pipe([q(140,10),q(140,4.2),q(-60,4.0)],.2,M4)
    for px,z,s in((760,2.0,.62),(1140,3.2,.6),(420,2.0,.5)):x,y,z_=q(px,z,Y-2.0);gauge((x,y,z_),s,(pi/2-.1,0,0),R());one(cyl(.09,.12,1.1,14),M1,(x,y+.1,z_-1.2))
    area((-5,2,9),(-2,3,0),560,'#ffd8a8',4);area((8,-3,8),(3,0,0),420,'#ffc890',3);area((-9,8,7),(-8,16,4),620,'#ffc080',4);area((9,8,7),(9,16,4),620,'#ffb070',4)
    for px,z in((90,6),(330,4),(820,6),(1010,4.5),(1240,6),(1480,5)):pt((pok(px,Y-4,z),Y-4,z),420,'#ffc48a',1.2,.6)
    for a,b,s,n,m in((52,700,.5,14,M2),(90,590,.34,11,M1),(1250,640,.36,12,M1),(1262,730,.26,10,M2),(1430,800,.72,18,M1),(1545,850,.5,14,M2),(130,858,.5,15,M1),(226,874,.32,11,M2),(300,884,.24,9,M3)):x,y,_=scr(a,b);o=gear(s,.13,n,m);o.location=(x,y,.03);o.rotation_euler=(0,0,U(0,2))
    x,y,_=scr(1232,520);gauge((x,y,.86),.52,(1.05,0,-.25),.35);one(cyl(.12,.16,.86,18),M1,(x,y+.1,0))
    def zarowka(x,y,s=1):b=MB();b.add(lathe(pro([(0,0),(.42,0),(.45,.1),(.25,.2),(.2,.4),(0,.42)],5),32),M1);b.add(lathe(pro([(.18,.4),(.22,.6),(.45,1.05),(.36,1.5),(0,1.66)],8),36),mat('#ffe6c0',.02,0,Transmission_Weight=.95,IOR=1.08));b.add(tube([(.1*math.cos(i*1.3)*(1 if i%2 else .6),.1*math.sin(i*1.3),.65+i*.045) for i in range(16)],.016,6),em('#ff9a3a',45));b.obj((x,y,0),sc=s);pt((x,y,1.0*s),150,'#ffa450',.15,.3)
    zarowka(*scr(1246,410)[:2],1.0);zarowka(*scr(40,470)[:2],1.1)
    # plany, cyrkiel, zegarek kieszonkowy na dole
    x,y,_=scr(620,872);pa=nm([(.3,'#c8a878'),(.7,'#e6cfa2')],1.5,6,.9,.15);one(box(2.6,.7,.012),pa,(x,y,.012),(0,0,.04));k=mat('#3a2a1a',.8)
    for r in(.1,.2,.28):one(torus(r,.008,40,5),k,(x-.6,y,.022))
    for i in range(6):one(box(.9-.1*(i%3),.012,.004),k,(x+.5,y-.24+i*.09,.022),(0,0,.04))
    return dict(exp=.62,bloom=.13,vig=.26,sat=1.0)
# ---------- jesień, las, Mordor, walentynki
def lampa(x,y,h=5.2,z=0,e=700,c='#ffc070'):
    """żeliwna latarnia parkowa"""
    b=MB();m=mat('#1c211f',.45,.5);b.add(lathe(pro([(0,0),(.36,0),(.36,.18),(.2,.3),(.13,.7),(.085,1.1),(.07,h-1.1),(.12,h-1.0),(.07,h-.9),(.07,h-.65),(0,h-.65)],5),20),m)
    for a in range(4):t=a*pi/2+pi/4;b.add(tube([(.16*math.cos(t),.16*math.sin(t),h-.62),(.3*math.cos(t),.3*math.sin(t),h+.1)],.022,6),m)
    b.add(lathe([(0,h-.65),(.2,h-.65),(.2,h-.6),(0,h-.6)],20),m);b.add(lathe([(.36,h+.1),(.38,h+.14),(.16,h+.36),(.05,h+.42),(.05,h+.52),(0,h+.56)],20),m);b.add(lathe([(0,h-.58),(.15,h-.58),(.26,h+.06),(0,h+.08)],20),em(c,7));b.obj((x,y,z));pt((x,y-.2,z+h-.25),e,c,.25,.4)
def lawka(x,y,rz=0,z=0,s=1):
    b=MB();w=wood('#a8703c','#6a3f1c');m=mat('#1c211f',.45,.5)
    for i in range(4):b.add(box(3.2,.17,.06),w,False,(0,-.32+i*.2,.86))
    for i in range(3):b.add(box(3.2,.06,.17),w,False,(0,.42+i*.05,1.12+i*.22),(-.2,0,0))
    for dx in(-1.35,1.35):b.add(tube(spl([(dx,-.42,0),(dx,-.38,.8),(dx,.3,.82),(dx,.6,1.75)],6),.05,8),m);b.add(tube([(dx,.5,0),(dx,.32,.8)],.05,8),m);b.add(tube(spl([(dx,-.42,.8),(dx,-.45,1.2),(dx,.3,1.25)],6),.04,8),m)
    b.obj((x,y,z),(0,0,rz),s,bevel=.012)
def s_jesien():
    cam_land(3.7,16,20);sky([(0,'#ffe2b0'),(.12,'#f6c489'),(.4,'#a8b8cc'),(1,'#6f93c0')],.95,1,clouds=(.55,'#ffe8cc',.55),glow=(-24,11,'#ffc878',1.6,26));sun(-30,21,5.0,'#ffc27a',1.6)
    st=lambda y:1.6+3.4*np.sin(y*.12+.2)+y*.12
    f=lambda X,Y:.13*fbm(X*.3,Y*.3,4,1)+smooth(16,60,Y)*5*(fbm(X*.035,Y*.035,3,3)+.45)-.10*np.exp(-((X-st(Y))/1.6)**4)*(Y<60)
    terrain(-90,90,-8,110,.4,f,nm([(.3,'#4c5a1e'),(.55,'#7a6a22'),(.75,'#9a5a20')],1.1,7,.95,.6,coords='World'));grass((-18,18,-5.4,20),6500,.2,('#5a7a24','#b0a040'),f,lambda x,y:abs(x-st(y))<1.7)
    # ścieżka z jasnego żwiru
    P=[];Y=np.linspace(-7,60,200)
    for y in Y:
        for u in np.linspace(-1,1,9):x=st(y)+u*1.55;P.append((x,y,float(f(np.array([x]),np.array([y]))[0])+.035*(1-u*u)+.02))
    one((np.array(P),[(i*9+j,i*9+j+1,(i+1)*9+j+1,(i+1)*9+j) for i in range(199) for j in range(8)]),nm([(.3,'#b89468'),(.7,'#dcc09a')],3,8,.95,.5,.04,coords='World'))
    L=[('#d9541a','#f59a34'),('#c02c14','#e8661c'),('#eab020','#ffdc5a'),('#a84a14','#d8782a')]
    for i,l in enumerate(L):petals((-16,16,-5.6,24),(3900,3300,4100,2900)[i],l,.1,.02,f,.06)
    # wzgórza w kolorach jesieni
    F=[tree(9,L[i%4],'#3a281c',3,i+60,20,.3,clump=.95,tr=.3) for i in range(4)];[setattr(o,'location',(0,-80,-60)) for o in F]
    for i in range(150):x=U(-85,85);y=U(46,108);inst(F[i%4],(x,y,gz(f,x,y)-.3),U(0,6),U(.6,1.05))
    for i,(a,b,h) in enumerate(((-20,360,7.5),(75,262,8.2),(215,205,9),(330,186,9.5),(470,176,9),(655,172,9),(800,172,10),(960,182,9.5),(1100,212,9),(1200,250,8.8),(1335,215,10),(1440,250,9.5),(1580,300,9))):x,y=at(a,b);t=tree(h,L[(i*3+1)%4],'#43301f',4,i+20,62,.15,clump=.85,tr=.45);t.location=(x,y,gz(f,x,y)-.1)
    x,y=at(1222,330);lawka(x,y,-.45,gz(f,x,y));x,y=at(1150,282);lampa(x,y,5.4,gz(f,x,y));x,y=at(262,262);lampa(x,y,5.4,gz(f,x,y))
    for a,b,s in((60,846,.46),(150,868,.3),(1235,800,.34),(1262,715,.26),(1470,830,.62),(1555,770,.42),(28,640,.38)):pumpkin(*at(a,b),s,RC(['#e07a22','#cf5f16','#e88a2a']),U(0,6))
    for a,b in((230,872),(275,880),(1010,874),(1258,610)):x,y=at(a,b);o=mushroom('#9a5426',.32,False);o.location=(x,y,gz(f,x,y))
    # liście spadające z drzew
    for i,l in enumerate(L):petals((-11,11,1,13),26+i,l,.12,.8,None,5.5)
    return dict(fog=('#f2cf9c',.0042,18,0),bloom=.08,vig=.22,sat=1.05,exp=.12)
def paproc(x,y,s=1,z=0,c=('#2c6a34','#6fb060')):
    Q=[]
    for k in range(9):
        a=k*2*pi/9+U(-.2,.2);L=U(.75,1.05);n=16
        for i in range(1,n):
            t=i/n;r=L*t;h=.62*math.sin(pi*t*.78)*L;c0=np.array([r*math.cos(a),r*math.sin(a),h]);l=.2*(1-t)**.7*min(1,t*5)
            for q in(-1,1):d=np.array([-math.sin(a)*q+.35*math.cos(a),math.cos(a)*q+.35*math.sin(a),-.2]);d/=np.linalg.norm(d);w=np.array([math.cos(a),math.sin(a),0])*.024;Q.append([c0-w,c0+w,c0+d*l+w*.3,c0+d*l-w*.3])
    b=MB();b.quads(np.array(Q),leaf(*c,.4));rr(b.obj((x,y,z),(0,0,U(0,6)),s),'drzewo')
def s_las():
    cam_land(3.5,15,20);sky([(0,'#8fd0c4'),(.14,'#4a9aa0'),(.4,'#1f5a78'),(1,'#0c2448')],1.0,.95,stars=.6,clouds=(.35,'#a8e0d8',.7));moon(13.5,11,r=30,c='#fbf6da',s=2.2);sun(16,34,2.6,'#bfe4f4',1.2)
    rz=lambda y:-3.6+2.6*np.sin(y*.16+.7)-y*.1
    f=lambda X,Y:.2*fbm(X*.3,Y*.3,5,1)-.55*np.exp(-((X-rz(Y))/(1.0+.03*np.maximum(Y,0)))**2)*(Y<48);terrain(-60,60,-8,80,.3,f,nm([(.35,'#1d3a1c'),(.65,'#3c6a30')],1.6,7,.95,.6,coords='World'));plane(water('#0e3a40',.05,1.6,.3,.08),60,-.3)
    grass((-17,17,-5.4,20),9500,.24,('#23582a','#6aa848'),f,lambda x,y:abs(x-rz(y))<1.0+.03*max(y,0));petals((-14,14,-5,16),900,('#4a7a34','#8a9a3a'),.07,.02,f,.03)
    M_=nm([(.3,'#12402c'),(.7,'#2c7050')],3,3,.85,0);T_=[conifer(h,M_,seed=i,dens=1.25) for i,h in enumerate((9,11,13))];[setattr(o,'location',(0,-60,-40)) for o in T_]
    for i,(a,b) in enumerate(((-40,420),(30,300),(120,232),(200,200),(300,184),(400,176),(980,184),(1075,214),(1160,262),(1215,300),(1320,236),(1420,250),(1530,300),(1640,380))):inst(T_[i%3],(*at(a,b),-.1),U(0,6),U(.9,1.15))
    for i in range(70):
        x=U(-55,55);y=U(26,62)
        if abs(x-6)<7+(62-y)*.05 and y<62:continue
        inst(T_[i%3],(x,y,0),U(0,6),U(.95,1.4))
    for i in range(26):inst(T_[i%3],(-34+i*2.8+U(-1,1),64+U(-3,6),0),U(0,6),U(.75,1.0))
    gl=[('#6affc0',),('#7ad8ff',),('#c89aff',)]
    for a,b,h,k in((50,846,.42,0),(104,864,.3,0),(152,852,.22,1),(28,600,.42,1),(66,560,.28,0),(1236,770,.36,0),(1264,730,.24,2),(1240,560,.34,1),(1262,520,.22,1),(1440,830,.6,0),(1510,860,.4,2),(1560,790,.5,1),(560,874,.2,0),(610,880,.15,2),(960,876,.2,1)):x,y=at(a,b);z=gz(f,x,y);o=mushroom(gl[k][0],h,False,1.5);o.location=(x,y,z);pt((x,y-.1,z+h*1.35),16*h,gl[k][0],.1,.2)
    for a,b,s in((18,780,1.0),(200,872,.62),(1262,850,.8),(1235,650,.7),(20,470,1.1),(1200,420,1.1),(1380,740,1.2),(1580,660,1.2),(720,882,.5),(300,300,1.6),(1090,320,1.6)):x,y=at(a,b);paproc(x,y,s,gz(f,x,y))
    k=nm([(.35,'#3a5a34'),(.65,'#6a7a74')],3,7,.9,.6)
    for i,(a,b,s) in enumerate(((330,870,.36),(1190,868,.4),(95,690,.4),(1258,470,.4),(420,258,.9),(560,262,.7),(505,236,.8))):rock((*at(a,b),-.05),s,i+3,k)
    b=MB();fl=em('#e8ff8a',14)
    for i in range(64):x=U(-15,15);y=U(-3,24);b.add(sph(.016+.0016*(y+9),6,4),fl,True,(x,y,U(.4,4.6)))
    o=b.obj();o.visible_shadow=False
    return dict(fog=('#5aa8a4',.013,14,0),bloom=.2,vig=.24,exp=.42,sat=1.05)
def s_mordor():
    from sc_d import lavamat
    cam_land(4.6,15,20);sky([(0,'#c04a16'),(.08,'#7a2412'),(.25,'#3a1418'),(1,'#12080e')],1.0,1.05,clouds=[(.75,'#241014',.7),(.45,'#a83a16',1.5)],glow=(-9,8,'#ff7a28',2.0,26))
    rz=lambda y:-5.2+3.2*np.sin(y*.11+.4)-y*.16;rz2=lambda y:9.0-2.4*np.sin(y*.13)+y*.16
    ko=lambda X,Y:np.exp(-((X-rz(Y))/(1.15+.035*np.maximum(Y,0)))**4)+np.exp(-((X-rz2(Y))/(.75+.03*np.maximum(Y,0)))**4)
    f=lambda X,Y:(.5*ridge(X*.16,Y*.16,6,1)+.22*fbm(X*.6,Y*.6,5,4)+smooth(16,60,Y)*9*(ridge(X*.035,Y*.035,6,3)-.12))*(1-np.minimum(1,1.1*ko(X,Y)))-.75*np.minimum(1,ko(X,Y))+smooth(9,17,np.abs(X))*1.6*ridge(X*.12,Y*.12,5,9)*(1-np.minimum(1,ko(X,Y)))
    ro=nm([(.3,'#1c1618'),(.55,'#3c3032'),(.8,'#7a645e')],1.1,11,.8,1.0,.16,coords='World');terrain(-95,95,-8,110,.26,f,ro);la=plane(lavamat(.5,20,.55),130,-.34)
    m=la.data.materials[0]
    # lawa: jasna, płynna, z ciemną skorupą – inny układ niż pęknięcia
    m2=bpy.data.materials.new('lawa');m2.use_nodes=True;t=m2.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;g=N('ShaderNodeNewGeometry');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.55,.22,1);L(g.outputs['Position'],mp.inputs[0]);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=8;n.inputs['Distortion'].default_value=1.4;L(mp.outputs[0],n.inputs['Vector']);r=ramp(t,[(.3,(1,.52,.12)),(.46,(1,.24,.03)),(.56,(.55,.05,.005)),(.64,(.06,.008,.004))]);L(n.outputs[0],r.inputs[0]);e=N('ShaderNodeEmission');e.inputs[1].default_value=2.5;L(r.outputs[0],e.inputs[0]);o=N('ShaderNodeOutputMaterial');L(e.outputs[0],o.inputs[0]);m2['ruch']='woda';la.data.materials[0]=m2
    vx,vy=-24,150
    def vol(X,Y):d=np.hypot(X-vx,Y-vy);a=np.arctan2(Y-vy,X-vx);return np.maximum(-3,60*np.exp(-d/29)*(1+.30*(ridge(a*3.2,d*.035,6,3)-.35))-2.5)*(d>5.5)+(d<=5.5)*39
    terrain(-150,110,84,240,1.3,vol,nm([(.3,'#1c1214'),(.7,'#4c342e')],.12,10,.95,.8,1,coords='World'));lv=MB()
    for k,a in enumerate((-1.05,-1.5,-1.9,-2.3)):
        P=[]
        for d in np.linspace(5,(64,72,58,40)[k],54):aa=a+.13*math.sin(d*.17+k*2)+.05*math.sin(d*.5+k);x,y=vx+d*math.cos(aa),vy+d*math.sin(aa);P.append((x,y,gz(vol,x,y)+.2))
        lv.add(tube(P,[(1.2,1.6,1.1,.8)[k]*(.45+.55*R()) for _ in P],6),em((1,.26,.03),7))
    o=rr(lv.obj(),'woda');o.visible_shadow=False
    # pióropusz: rozżarzone bomby i słup światła
    h=ball((vx,vy+3,46),24,halo('#ff6a1c',2.0,2.4));h.visible_shadow=False;pt((vx,vy-16,58),420000,'#ff6a20',8,.2);bm=MB();k=em((1,.45,.08),16)
    for i in range(120):
        a=U(-.55,.55);v=U(.35,1)**.7;q=U(0,1);P=[(vx+math.sin(a)*46*v*tt,vy-2,41+math.cos(a)*56*v*tt-26*tt*tt) for tt in(q,q+.035,q+.07)];bm.add(tube(P,[.08,.26*(1-.5*q),.05],5),k)
    o=bm.obj();o.visible_shadow=False
    def iglica(x,y,s,sd=0):
        b=MB();mm=nm([(.3,'#171216'),(.7,'#3a2e34')],1.2,8,.7,.5,.05);b.add(lathe([(4.2,0),(3.0,2),(2.4,6),(2.1,14),(2.9,15),(2.6,16.2),(1.7,17.2),(1.35,27),(2.0,28),(1.7,29),(1.0,29.8),(.55,36),(0,40)],9),mm,False)
        for lv_,rr_,hh,nn in((15.6,2.7,3.4,9),(28.6,1.85,3.0,7)):
            for q in np.linspace(0,2*pi,nn+1)[:-1]:b.add(lathe([(.34,0),(.2,hh*.5),(0,hh)],5),mm,False,(rr_*math.cos(q),rr_*math.sin(q),lv_-.4),(-.16*math.sin(q),.16*math.cos(q),0))
        for i in range(9):q=(-.55,.1,.6)[i%3];zz=4+i*2.6;rd=2.55 if zz<15 else 1.7;b.add(box(.3,.25,.95),em('#ff7a24',6),False,(rd*math.sin(q),-rd*math.cos(q)*.98,zz))
        b.obj((x,y,-1),(0,0,sd),s)
    iglica(27,60,.86,.2);iglica(-47,74,.78,1);iglica(43,82,.95,.5);iglica(16,100,.8,.9)
    for i,(a,b,s) in enumerate(((22,850,.8),(120,876,.45),(1230,846,.8),(1262,640,.7),(20,600,.9),(1430,830,1.3),(1560,700,1.4),(90,380,1.5),(1200,370,1.5),(700,884,.3))):x,y=at(a,b);rock((x,y,gz(f,x,y)-.15),s,i,ro,(.75,.75,1.7),4,.6)
    for y in(-3,2,8,16,28):pt((float(rz(y)),y,1.0),130+22*y,'#ff5a18',.8,.2);pt((float(rz2(y)),y,.9),90+18*y,'#ff5a18',.7,.2)
    b=MB();ik=em((1,.2,.02),9)
    for i in range(120):x=U(-15,15);y=U(-3,24);b.add(sph(.014+.0016*(y+9),6,4),ik,True,(x,y,U(.3,6)))
    o=b.obj();o.visible_shadow=False;area((0,6,12),(0,6,0),520,'#ff9a70',12);area((-10,-6,8),(-2,2,0),240,'#ff8a50',5)
    return dict(fog=('#7a2814',.0055,22,0),bloom=.16,vig=.26,exp=.5,sat=1.0)
def s_walentynki():
    cam_table2(1.4);table('#f0d4cc','#c89a94',17,coat=.45,dl=52);Y=16;wall(nm([(.3,'#a83a5c'),(.7,'#c04c70')],.6,4,.85,.1),Y,32);p=MB();W=mat('#fbeee8',.5,Coat_Weight=.2)
    # boazeria i ramki sztukateryjne
    p.add(box(60,.22,.3),W,False,(0,Y-.2,1.1));p.add(box(60,.3,.24),W,False,(0,Y-.24,-1.4))
    for i in range(-5,6):
        x=i*5.2+1.2
        for dx,dz,w,h in((0,7.6,4.2,.12),(0,2.0,4.2,.12),(-2.1,4.8,.12,5.7),(2.1,4.8,.12,5.7)):p.add(box(w,.1,h),W,False,(x,Y-.14,dz))
    p.obj(bevel=.03)
    # serce ze światełek
    hx=pok(610,Y-.6,3.9);H=lambda t,s:(s*16*math.sin(t)**3/17,s*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17)
    for s,c,n in((2.35,'#ff5a80',58),(1.85,'#ffc8a8',46)):
        b=MB()
        for i in range(n):x,z=H(i*2*pi/n,s);b.add(sph(.085,10,7),em(c,11),True,(hx+x,Y-.55,3.9+z))
        b.obj();q=one(tube([(hx+H(t,s)[0],Y-.45,3.9+H(t,s)[1]) for t in np.linspace(0,2*pi,90)],.03,6),mat('#5a2434',.6))
    pt((hx,Y-2.4,3.9),520,'#ff9aa8',1.6,.2);stringlights(((-18,Y-1,5.6),(-6,Y-1,6.2)),22,('#ffd8a8',),12,.075,.7);stringlights(((4.2,Y-1,6.2),(18,Y-1,5.6)),24,('#ffd8a8',),12,.075,.7)
    def roza(x,y,z,s=1,c='#b3122c',rot=None):
        b=MB();m=mat(c,.55,Sheen_Weight=.6,Subsurface_Weight=.12,Subsurface_Scale=.05);n=5
        for k in range(26):
            a=k*2.4;r=.016+.0125*k;w=.1+.0095*k;h=.46-.0035*k;t=.03+.0135*k;Q=[]
            for i in range(n):
                for j in range(4):
                    def pp(u,v):an=a+(u-.5)*w*2/(r+.06);rrr=r+t*v**2.4*.62+.012*math.sin(pi*u*3)*v+.02;return (rrr*math.cos(an),rrr*math.sin(an),h*v**.75*(1-.12*v*v*k/26)+.03*math.sin(pi*u)*v-.02*k/22)
                    Q.append([pp(i/n,j/4),pp((i+1)/n,j/4),pp((i+1)/n,(j+1)/4),pp(i/n,(j+1)/4)])
            b.quads(np.array(Q),m,True)
        b.obj((x,y,z),rot or (U(-.3,.3),U(-.3,.3),U(0,6)),s)
    def lisc(x,y,rz,s=.5,z=.03):
        V=[];n=12
        for i in range(n+1):t=i/n;w=.3*math.sin(pi*t**.8)*(1-.15*t);V+=[(t,-w,.05*math.sin(pi*t)),(t,0,.02+.02*math.sin(pi*t)),(t,w,.05*math.sin(pi*t))]
        one((np.array(V),[(i*3+j,i*3+3+j,i*3+4+j,i*3+1+j) for i in range(n) for j in(0,1)]),leaf('#1f5a2c','#3a8040',.15),(x,y,z),(0,-.1,rz),s)
    # bukiet w wazonie po prawej i drugi w tle po lewej
    def bukiet(x,y,s=1,z=0):
        b=MB();b.add(lathe(pro([(0,0),(.36,0),(.52,.42),(.42,.95),(.3,1.15),(.37,1.32),(.31,1.28),(0,1.05)],6),40),mat('#fdf6f2',.1,Coat_Weight=.9));b.obj((x,y,z),sc=s)
        for i in range(26):
            ph=1.35*math.sqrt((i+.3)/26);a=i*2.4;roza(x+.72*math.sin(ph)*math.cos(a)*s,y+.72*math.sin(ph)*math.sin(a)*s,z+(1.3+.62*math.cos(ph))*s,.6*s,RC(['#c01230','#e0486e','#b80f2a','#f4a4b8','#c01230']),(-ph*math.sin(a),ph*math.cos(a),0))
        for i in range(16):a=i*2.4;lisc(x+.45*s*math.cos(a),y+.45*s*math.sin(a),a,.5*s,z+1.34*s)
    bukiet(*scr(1236,452)[:2],.95);bukiet(pok(1420,12.6,0),12.6,1.7,-.3)
    for px,y,w,h,c,q in((70,11.6,2.2,1.7,'#fbeee8','#c2183c'),(165,10.8,1.7,1.2,'#c2183c','#fbeee8'),(1545,11,1.9,1.4,'#c2183c','#ffd8dc')):giftbox(pok(px,y,0),y,w,h,c,q,U(-.3,.3),-.3)
    for a,b_,h,r in((34,470,1.0,.21),(96,440,.7,.21),(60,560,.5,.2),(1262,600,.55,.18),(330,300,.8,.24)):candle(*scr(a,b_)[:2],0,h,r,120,c='#fdf0ea')
    for a,b_,s,c,r in((180,858,.4,'#c2183c',.2),(262,874,.26,'#f07a98',-.3),(1248,730,.3,'#c2183c',-.2),(1262,672,.2,'#f07a98',.3),(1440,820,.62,'#c2183c',.15),(1535,850,.4,'#f4a0b8',-.3)):x,y,_=scr(a,b_);o=heart(s,.2,c,.18);o.location=(x,y,.05);o.rotation_euler=(.1,0,r)
    for a,b_,s,c in((60,846,.6,'#c01230'),(110,872,.46,'#e0486e'),(520,872,.42,'#c01230'),(590,880,.36,'#f4a4b8'),(1010,874,.42,'#c01230'),(30,690,.5,'#e0486e')):x,y=scr(a,b_)[:2];roza(x,y,.02,s,c);[lisc(x+.2*s*math.cos(q),y+.2*s*math.sin(q),q,.5*s) for q in(.4,2.4,4.2)]
    petals((-9,5.8,-4.8,6),300,('#b80f2a','#e8506e'),.13,.03,h=.03);petals((-9,5.8,-4.8,6),110,('#f7b4c4','#ffdce4'),.11,.03,h=.03)
    area((-5,3,9),(-1,1,0),620,'#ffe0cc',5);area((8,-3,8),(3,0,0),320,'#ffc8d4',4);area((0,6,9),(0,16,5),520,'#ffc4b4',7)
    return dict(exp=.18,bloom=.13,vig=.2,sat=1.03)
# ---------- puszcza, Isengard: ta sama kompozycja co w sc_d.py, ale jaśniej i z większą liczbą planów
import sc_d as _D
def snop(p,q,c,s=.2,w=1.2):
    o=promien(p,q,c,s,w);return o
def s_puszcza():
    d=_D.s_puszcza();f=lambda X,Y:.22*fbm(X*.3,Y*.3,5,1);gl=('#b48aff','#5affa0','#58d8ff')
    for a,b,s in((22,770,1.1),(205,874,.7),(1262,850,.9),(1236,690,.8),(20,480,1.2),(1190,440,1.2),(1370,760,1.3),(1570,650,1.3),(300,330,1.5),(560,300,1.6),(820,300,1.6),(1000,360,1.3)):x,y=at(a,b);paproc(x,y,s,gz(f,x,y),('#1f5a3c','#5aa070'))
    for a,b,h,k in((1240,790,.4,0),(1262,740,.26,2),(1236,590,.36,1),(1420,840,.62,0),(1500,866,.42,1),(1570,800,.5,2),(80,700,.3,0),(330,872,.18,2),(640,878,.18,0),(900,880,.2,1),(520,300,.7,1),(780,280,.7,0)):x,y=at(a,b);o=mushroom(gl[k],h,False,1.5);z=gz(f,x,y);o.location=(x,y,z);pt((x,y-.1,z+h*1.4),18*h,gl[k],.12,.2)
    grass((-15,15,-5.2,16),5200,.2,('#24482c','#5a8a50'),f)
    one(box(260,.2,90),mat('#2a5a4c',1),(0,68,20),smooth=False)
    # smugi księżyca między pniami
    for p,q,c,w in(((-9,24,17),(-14,17,-1),'#9affd8',1.5),((2,28,18),(-2,20,-1),'#a8ffe0',1.7),((13,26,17),(9,18,-1),'#9affd8',1.5)):promien(p,q,c,.075,w)
    sun(-20,42,2.2,'#a8e8d0',4);d.update(fog=('#34665a',.026,12,0),exp=1.1,bloom=.24,vig=.24,sat=1.08);return d
def s_isengard():
    d=_D.s_isengard();area((0,16,16),(0,24,0),900,'#ff9a60',16);area((-12,-4,9),(-2,3,0),300,'#8a90d8',8);area((12,-4,9),(4,3,0),260,'#8a90d8',8);sun(-40,14,.7,'#ff9a6a',4);b=MB();k=em((1,.2,.02),9)
    for i in range(130):x=U(-16,16);y=U(-2,30);b.add(sph(.013+.0015*(y+9),6,4),k,True,(x,y,U(.4,7)))
    o=b.obj();o.visible_shadow=False;d.update(fog=('#5a3230',.0095,20,0),exp=.95,bloom=.2,vig=.24,sat=1.05);return d
