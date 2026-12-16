from props import *
def bokeh(n,cs,y=9,x=(-16,16),z=(0,9),r=(.05,.12),s=(8,22)):
    b={c:MB() for c in cs}
    for i in range(n):c=RC(cs);b[c].add(sph(U(*r),10,6),em(c,U(*s) if False else (s[0]+s[1])/2),True,(U(*x),y+U(-.6,.6),U(*z)))
    for m in b.values():
        if m.V:m.obj()
def daylight(w=1,c='#fff0dc'):
    S_=K.S;wd=bpy.data.worlds.new('w');S_.world=wd;wd.use_nodes=True;g=next(n for n in wd.node_tree.nodes if n.type=='BACKGROUND');g.inputs[0].default_value=(*col(c),1);g.inputs[1].default_value=w
def s_wood():
    cam_table(1.0);table('#a8733e','#6b4020',rough=.4,coat=.2);daylight(.35,'#dfe8f5');area((-9,5,9),(0,1,0),1500,'#ffe9c8',5);area((8,-4,8),(1,1,0),240,'#cfe0ff',5);area((0,16,6),(0,9,2),300,'#ffe0b0',6)
    wall(mat('#b9a88e',.9),13,24);f=mat('#3f5a52',.95,Sheen_Weight=.5);b=MB();b.add(box(13,1.6,2.6,0),f);b.add(box(13,.9,2.6,2.3),f,True,(0,.8,0));[b.add(box(3.9,1.5,.8,2.4),f,True,(q*4.1,-.2,0)) for q in(-1,0,1)];b.obj((-1.5,11,-3.2),bevel=.35,seg=6);one(box(1.9,.6,1.8),mat('#d98a3a',.95,Sheen_Weight=.5),(-5.5,10,1.0),(.3,.2,.1),bevel=.4,seg=6);one(box(1.9,.6,1.8),mat('#c9b48a',.95),(2.6,10,1.0),(.3,-.25,-.1),bevel=.4,seg=6)
    x,y=6.5,11.3;b=MB();b.add(cyl(.06,.06,7,12),BRASS());b.add(lathe([(1.25,6.4),(.75,7.9)],32),em('#ffd9a0',5));b.obj((x,y,-3));pt((x,y,3.6),500,'#ffcf90',.6)
    b=MB();b.add(lathe(pro([(0,0),(.5,0),(.7,.6),(.75,1.2),(.6,1.4)],5),28),mat('#d8d2c4',.6));b.obj((-11,11,-2));t=tree(4.5,('#2f6a35','#5f9c4a'),seed=4,n=24,ls=.3,clump=.9);t.location=(-11,11,-1)
    mug(*scr(60,330)[:2],'#2f5d7c',1.05,2.6);x,y,_=scr(70,470);b=MB();b.add(lathe(pro([(0,.03),(.75,.02),(1.0,.1),(1.02,.14),(.7,.07),(0,.07)],5),48),mat('#efe9dc',.25,Coat_Weight=.5));ck=nm([(.35,'#9a6530'),(.65,'#c98f4e')],4,6,.8,.5,.03);ch=mat('#2a130a',.4)
    for i,(a,c,z,rx) in enumerate(((-.3,.1,.1,0),(.28,.25,.1,0),(.1,-.35,.1,0),(0,.0,.22,.2))):
        b.add(sph(.34,24,12,.28),ck,True,(a,c,z+.06),(rx,0,i));[b.add(sph(.045,8,6),ch,True,(a+U(-.22,.22),c+U(-.22,.22),z+.14)) for _ in range(7)]
    b.obj((x+.1,y,0));die(*scr(985,845)[:2],.5,.5);die(*scr(1080,835)[:2],.5,-.3,vals=(6,4,1));die(*scr(1078,300)[:2],.5,.9,vals=(3,1,5))
    x,y,_=scr(300,858);b=MB();b.add(box(2.4,1.5,.05,0),mat('#f4efdf',.8),False);ln=mat('#9db4cc',.8);[b.add(box(2.1,.012,.004,.051),ln,False,(0,-.55+i*.2,0)) for i in range(6)];b.add(box(.02,1.5,.004,.051),mat('#d98080',.8),False,(-.85,0,0));b.obj((x,y,.0),(0,0,.12));P=MB();P.add(cyl(.055,.055,1.9,6),mat('#e0a81c',.4,Coat_Weight=.3),False);P.add(cyl(.055,.0,.2,6),mat('#e8cfa0',.8),False,(0,0,1.9));P.add(cyl(.018,.0,.07,6),mat('#222222',.6),False,(0,0,2.04));P.add(cyl(.057,.057,.12,6),STEEL(),False,(0,0,-.1));P.add(cyl(.055,.055,.14,10),mat('#d97a7a',.8),True,(0,0,-.22));P.obj((x-.5,y-.2,.11),(pi/2,0,1.15))
    return dict(exp=.1,bloom=.05,vig=.3)
def s_felt():
    cam_table(1.0);one(box(30,17,.4),nm([(.3,'#0f5a30'),(.7,'#17743f')],60,4,.98,.5,.01,Sheen_Weight=.6),(0,1.0,-.2),smooth=False);r=wood('#6a3218','#2c1208',.3,.4);one(box(30,1.2,.8),r,(0,7.6,-.1),bevel=.2,seg=6);one(box(30,.5,.5),mat('#1c130e',.5,Coat_Weight=.4),(0,7.0,.1),bevel=.2,seg=5);wall(nm([(.3,'#2a1712'),(.7,'#3d221a')],.8,4,.8,.2),14);daylight(.08,'#8fa0c0')
    for q in(-7,1.5,9):b=MB();b.add(cyl(.03,.03,8,8),BRASS());b.add(lathe([(1.5,0),(.5,.9),(.2,1.1)],36),mat('#1c5a38',.3,Coat_Weight=.6));b.add(cyl(.3,.3,.1,20),em('#ffd79a',40));b.obj((q,11.5,3.6))
    area((-1,1,8.5),(-1,1,0),900,'#ffdca8',3);area((-9,3,6),(-4,2,0),300,'#ffcf90',2);area((7,-4,6),(2,0,0),160,'#ffd0a0',3)
    C=['#b3202c','#1f4fa0','#16161a','#1f8a4c','#e8e2d4']
    for i,(a,b,n) in enumerate(((40,300,9),(95,360,6),(38,430,5),(1060,270,8),(1105,350,11),(1040,390,4),(1105,480,6),(930,848,4),(1010,862,7))):chips(*scr(a,b)[:2],C[i%5],n,.3)
    for i,(a,b,r_,f) in enumerate(((300,858,.25,'p'),(385,850,-.05,'k'),(470,862,-.3,'c'),(80,560,.5,None),(60,640,.2,None))):cardb(*scr(a,b)[:2],r_,face=f,z=.012+.014*i)
    die(*scr(1085,845)[:2],.45,.4,'#b3151f','#ffffff');die(*scr(1120,600)[:2],.45,.9,'#b3151f','#ffffff',vals=(6,1,4));wineglass(*scr(120,215)[:2],1.1,'#c9822c',False);return dict(exp=.15,bloom=.08,vig=.4)
def s_sylwester():
    cam_table2(1.2);K.NOGL[0]=True;one(box(60,27,.4),mat('#07070c',.14,Coat_Weight=.8),(0,2.5,-.2),smooth=False);daylight(.05,'#6070c0')
    sk=[('#ffd9a0','#ffe9c8')]
    for i in range(44):x=-46+i*2.1+U(-.5,.5);h=U(9,16.5);o=skyscraper(U(1.6,2.6),2,h,('#ffd9a0','#bfe0ff'),.5,'#0a0c18',5,.42,.36);o.location=(x,34+U(-4,6),-12)
    def fw(x,z,r,c,y=30,n=90):
        b=MB();m=fade([(0,c),(1,(1,.95,.8))],9,0,((0,1),(1,1)));m=em(c,16)
        for i in range(n):
            a=i*2.399;ph=math.acos(1-2*(i+.5)/n);d=np.array([math.sin(ph)*math.cos(a),math.sin(ph)*math.sin(a)*.5,math.cos(ph)]);P=[tuple(d*r*t+np.array([0,0,-.9*t*t*r*.22])) for t in(.35,.6,.82,1)];b.add(tube(P,[.012*r/2,.03*r/2,.04*r/2,.02*r/2],4),m);b.add(sph(.05*r/2,6,4),em('#fff4d0',30),True,P[-1])
        b.obj((x,y,z))
    [fw(x,z,r,c,44) for x,z,r,c in((-33,6,3.4,'#ffb030'),(-25,8.5,3.0,'#ff4a7a'),(-16,7,3.4,'#5ab8ff'),(-7,8.6,3.0,'#ffd040'),(2,7,3.4,'#50ffb0'),(11,8.6,3.2,'#ff6ab0'),(20,6.2,3.8,'#ffd040'),(29,8.4,3.0,'#b070ff'))]
    area((-4,6,8),(-3,2,0),500,'#ffd080',3);area((6,0,8),(2,0,0),420,'#ffe0b0',4);area((-8,-5,6),(-3,-3,0),200,'#a080ff',3)
    wineglass(*scr(45,500)[:2],1.25);wineglass(*scr(95,440)[:2],1.25);wineglass(*scr(1085,470)[:2],1.2)
    for i,c in enumerate(('#f0c05a','#e8e8f0','#d8456a')):petals((-9,6,-4.8,6),260,mat(c,.25,.8),.06,.01,kind='conf')
    for a,b,c,r_ in((260,856,'#f0c05a',.3),(700,862,'#d83a6a',-.2),(1060,842,'#4a8ae0',.5),(40,620,'#f0c05a',1.2),(1110,640,'#e8e8f0',1.6)):streamer(*scr(a,b)[:2],.0,c,.13,1.5,4,(0,0,r_),.12)
    x,y,_=scr(1085,640);b=MB();b.add(lathe(pro([(0,0),(.8,0),(.86,.08),(.86,.2),(.78,.26)],4),48),GOLD());b.add(cyl(.76,.76,.02,48),mat('#f6f0de',.4),False,(0,0,.18));k=mat('#14100c',.4)
    for i in range(12):a=i*pi/6;b.add(box(.04 if i%3 else .07,.14,.01),k,False,(.63*math.sin(a),.63*math.cos(a),.205),(0,0,-a))
    b.add(prism([(-.03,-.08),(.03,-.08),(0,.36)],.01),k,False,(0,0,.21),(0,0,.03));b.add(prism([(-.022,-.1),(.022,-.1),(0,.58)],.01),k,False,(0,0,.225),(0,0,.5));b.add(torus(.14,.03,20,8),GOLD(),True,(0,1.0,.12));b.obj((x,y,.02),(.0,0,.25),.75)
    for a,b_,c in((130,850,'#f0c05a'),(200,868,'#d8dce8'),(900,862,'#f0c05a')):bauble(*scr(a,b_)[:2],.17,c)
    return dict(exp=.75,bloom=.15,vig=.35)
def s_swieta():
    cam_table2(1.1);table('#7a4522','#3c1d0c',14);daylight(.06,'#7080b0');wall(nm([(.3,'#6a3a2a'),(.7,'#8a4c38')],1.2,6,.9,.5),17,30)
    # kominek
    b=MB();st=nm([(.3,'#5a4a42'),(.7,'#8a7668')],2,6,.9,.6,.06);b.add(box(1.1,1.4,6,0),st,False,(-2.6,0,0));b.add(box(1.1,1.4,6,0),st,False,(2.6,0,0));b.add(box(6.6,1.6,1.0,5.6),st,False);b.add(box(7.4,2.0,.35,6.6),wood('#5a3018','#2a1208'),False);b.add(box(4.6,.2,6,0),mat('#0c0806',1),False,(0,.8,0));b.obj((6.2,15.6,-2.2),bevel=.08);bonfire(6.2,15.2,-.6,1.5,1900,False,26)
    for i in range(5):x=3.6+i*1.3;b=MB();c=['#b3202c','#2c6a3a','#e8dcc8'][i%3];b.add(tube(spl([(0,0,0),(0,-.02,-.5),(.02,-.03,-.85),(.3,-.05,-1.0)],6),[.2]*13+[.19,.18,.17,.15,.1,.06],12),mat(c,.95,Sheen_Weight=.6));b.add(cyl(.24,.24,.22,16),mat('#f4efe6',1,Sheen_Weight=1),True,(0,0,-.06));b.obj((x,14.4,4.4))
    t=conifer(9.5,nm([(.3,'#0f3018'),(.7,'#24552c')],3,3,.8,0),seed=3,dens=1.3);t.location=(-9.5,15,-2.2);B={}
    for i in range(120):
        z=U(1.2,8.6);r=9.5*.25*(1-z/9.5)**.85;a=U(pi,2*pi);c=RC(['#c81e2c','#f0c05a','#d8dce8','#c81e2c']);B.setdefault(c,MB()).add(sph(U(.11,.17),16,10),mat(c,.12,.8),True,(-9.5+r*math.cos(a),15+r*math.sin(a),z-2.2-r*.18))
    for m in B.values():m.obj()
    L=MB()
    for i in range(260):z=U(.9,9.0);r=9.5*.25*(1-z/9.5)**.85*1.02;a=i*2.4;L.add(sph(.035,8,5),em('#ffcf70',38),True,(-9.5+r*math.cos(a),15+r*math.sin(a),z-2.2-r*.18))
    L.obj();pt((-9.5,12,2),260,'#ffcf80',1.5);area((-1,0,9),(-1,1,0),300,'#ffd8a8',5);area((-8,-3,6),(-3,0,0),160,'#ffc890',3)
    candle(*scr(1080,500)[:2],0,1.0,e=170,stick=True);candle(*scr(45,540)[:2],0,.9,.2,150,c='#b3202c');candle(*scr(95,490)[:2],0,.6,.2,110,c='#f1dcb8')
    for a,b_,c,r in((175,852,'#b3151f',.26),(240,866,'#f0c05a',.2),(120,868,'#d8dce8',.18),(1110,560,'#b3151f',.26),(1095,640,'#f0c05a',.2)):bauble(*scr(a,b_)[:2],r,c)
    branch(*scr(60,862)[:2],.6);branch(*scr(1010,852)[:2],.2,1.1);branch(*scr(30,560)[:2],1.2);giftbox(*scr(1105,842)[:2],.85,.5,'#1f5a34','#c81e2c',.35)
    x,y,_=scr(520,858)[:2]+(0,);gb=nm([(.35,'#8a4a20'),(.65,'#a8622c')],5,5,.8,.3,.02);W=mat('#fbf6ee',.6)
    for k,(dx,r) in enumerate(((0,.1),(1.0,-.3))):
        st=star2d(.36,.09,gb,5,.55);st.location=(x+dx,y,.0);st.rotation_euler=(0,0,r);[one(sph(.028,8,6),W,(x+dx+.24*math.sin(r*-1+i*2*pi/5),y+.24*math.cos(-r+i*2*pi/5),.1)) for i in range(5)]
    cs=MB()
    for i in range(3):a=i*2.1;cs.add(tube([(-.5,0,0),(.5,0,0)],.07,10),nm([(.3,'#6a3418'),(.7,'#96552a')],4,5,.8,.4),True,(0,i*.1-.1,.07+(.1 if i==1 else 0)),(0,0,.08*i))
    cs.obj((*scr(800,862)[:2],0),(0,0,.2));return dict(exp=.95,bloom=.16,vig=.35)
def branch(x,y,rz=0,s=1.0,berries=True):
    b=MB();Q=[];g=leaf('#123a1c','#2c6230',.15)
    for j in range(3):
        a=-.5+j*.55+U(-.1,.1);L=1.0;d=np.array([math.cos(a),math.sin(a),0]);p=np.array([-d[1],d[0],0]);b.add(tube([(0,0,.05),tuple(d*L*.5+np.array([0,0,.09])),tuple(d*L+np.array([0,0,.05]))],[.02,.015,.006],6),mat('#4a3320',.9))
        for k in range(90):
            c=d*L*(.05+.95*k/90)+np.array([0,0,.08])
            for q in range(4):e=d*.1+p*U(-1,1)*.15+np.array([0,0,U(-.3,1)*.12]);w=np.cross(e,[0,0,1]);w=w/np.linalg.norm(w)*.009;Q.append([c-w,c+w,c+e+w*.3,c+e-w*.3])
    b.quads(np.array(Q),g)
    if berries:
        for i in range(5):b.add(sph(.05,14,10),mat('#b3101a',.2,Coat_Weight=.6),True,(U(-.05,.2),U(-.12,.12),U(.1,.17)))
    return b.obj((x,y,0),(0,0,rz),s)
def s_wielkanoc():
    cam_table(1.0);table('#e0cfae','#b8a078',rough=.5,coat=.1);sky([(0,'#e8f4ea'),(.3,'#b8dcf0'),(1,'#7fb8e0')],.8,1);sun(-50,45,3.2,'#fff2d8',3)
    one(box(60,1.2,18),mat('#5a8a34',1),(0,24,-6),smooth=False);[tree_at(x,16+U(-2,3),-7,U(9,12),(('#f7b6d0','#fde3ec') if i%2 else ('#7fae3a','#b8d86a')),i) for i,x in enumerate(np.linspace(-15,15,9))]
    r=mat('#b8c8d8',.9)
    E=[('#e87fa8','#ffffff',0),('#6fb7e8','#fff2b0',1),('#f6c431','#e0603a',2),('#8fd08a','#ffffff',1),('#b58cf0','#f6e27a',0),('#f08a4a','#fff4dc',2)]
    for i,(a,b,s) in enumerate(((190,852,.34),(262,866,.3),(120,868,.28),(930,860,.3),(1005,850,.34),(1085,862,.3),(1110,600,.3),(30,640,.3))):e=E[i%6];egg(*scr(a,b)[:2],*e[:2],s*1.25,e[2],U(0,6))
    def basket(x,y,s=1):
        b=MB();w=nm([(.3,'#8a5a28'),(.7,'#c08a48')],6,4,.8,.3)
        for k in range(9):z=.06+k*.075;R_=.72+.035*k;n=40;b.add(tube([((R_+.035*math.cos(10*2*pi*i/n+k*pi))*math.cos(2*pi*i/n),(R_+.035*math.cos(10*2*pi*i/n+k*pi))*math.sin(2*pi*i/n),z) for i in range(n+1)],.042,7,False),w)
        b.add(torus(1.02,.06,48,10),w,True,(0,0,.74));b.add(tube(spl([(-1.0,0,.74),(-.9,0,1.5),(0,0,1.95),(.9,0,1.5),(1.0,0,.74)],10),.055,10),w);b.add(cyl(.9,.9,.4,24),mat('#7fae3a',1),False,(0,0,.1));b.obj((x,y,0),(0,0,.3),s)
        for i in range(9):a=i*2.4;q=.18*math.sqrt(i)*1.0;e=E[i%6];egg(x+q*s*math.cos(a),y+q*s*math.sin(a),*e[:2],.27*s,e[2],U(0,6),True,(.62+.1*(i<3))*s)
    basket(*scr(62,330)[:2],.95)
    def vase(x,y):
        b=MB();b.add(lathe(pro([(0,0),(.35,0),(.5,.4),(.42,.9),(.28,1.15),(.34,1.3),(.3,1.3),(.24,1.12),(0,1.0)],6),36),mat('#dfe9f2',.15,Coat_Weight=.7));b.obj((x,y,0))
        for i in range(13):
            a=i*2.4;t=U(.1,.5);o=flower('tulip',RC(['#e8487a','#f6c431','#f5f0ea','#b060d0']),'#f2b705',.75);o.location=(x+.1*math.cos(a),y+.1*math.sin(a),1.0);o.rotation_euler=(t*math.sin(-a),t*math.cos(a),0);o.scale=(1.5,)*3
    vase(*scr(1082,330)[:2]);x,y,_=scr(1060,760)
    petals((-9,5,-4.8,6),90,('#f7b6d0','#fde3ec'),.07);return dict(exp=-.35,bloom=.05,vig=.2,sat=1.15)
def tree_at(x,y,z,h,c,i,**k):
    t=tree(h,c,seed=i,n=k.pop('n',44),ls=k.pop('ls',.2),**k);t.location=(x,y,z);return t
def s_walentynki():
    cam_table(.8)
    f=lambda X,Y:.16*np.sin(X*.9+Y*.5+2.4*fbm(X*.22,Y*.22,3,2))*smooth(0,5,np.abs(Y-1)+np.abs(X+.6)*.5)+.1*fbm(X*.5,Y*.5,3,4)-.1;terrain(-18,18,-7,9,.08,f,mat('#d9416e',.32,Sheen_Weight=.8,Coat_Weight=.15));wall(mat('#e88aa8',.9),13);daylight(.25,'#ffd0e0');bokeh(46,['#ffd0a0','#ff9ac0','#fff0e0'],11.5,(-14,14),(-1,7),(.12,.3),(5,9))
    area((-6,4,8),(-2,1,0),900,'#ffe0d8',4);area((6,-3,8),(1,0,0),360,'#ffc0d8',4)
    for a,b,s,c,r in((190,850,.5,'#c2183c',.2),(275,864,.32,'#e8487a',-.3),(1080,850,.46,'#c2183c',-.2),(1000,866,.3,'#f4a0b8',.3),(1110,620,.42,'#e8487a',.4),(38,640,.4,'#c2183c',-.2)):x,y,_=scr(a,b);o=heart(s,.2,c);o.location=(x,y,.06);o.rotation_euler=(.12,0,r)
    for i,(a,b) in enumerate(((70,390),(120,330),(45,460),(1085,470))):candle(*scr(a,b)[:2],0,(.7,1.0,.45,.6)[i],.2,120,c='#fbeee6')
    def rose(x,y,z,s=1,c='#b3122c'):
        b=MB();m=mat(c,.5,Sheen_Weight=.5,Subsurface_Weight=.1)
        for k in range(22):
            a=k*2.4;r=.02+.017*k;w=.09+.011*k;h=.3-.004*k;t=.1+.035*k;Q=[];n=5
            for i in range(n):
                for j in range(4):
                    def p(u,v):ang=a+(u-.5)*w*2/(r+.06);rr=r+t*v*v*.55+.02;return (rr*math.cos(ang),rr*math.sin(ang),h*v**.8+.03*math.sin(pi*u)*v-.02*k/22)
                    Q.append([p(i/n,j/4),p((i+1)/n,j/4),p((i+1)/n,(j+1)/4),p(i/n,(j+1)/4)])
            b.quads(np.array(Q),m,True)
        b.obj((x,y,z),(U(-.4,.4),U(-.4,.4),U(0,6)),s)
    x,y,_=scr(1078,300);b=MB();b.add(lathe(pro([(0,0),(.35,0),(.5,.4),(.4,.9),(.3,1.1),(.36,1.25),(.3,1.2),(0,1.0)],5),32),mat('#fbf2f0',.12,Coat_Weight=.8));b.obj((x,y,0));[rose(x+.42*math.sqrt(i/9)*math.cos(i*2.4)*1.25,y+.42*math.sqrt(i/9)*math.sin(i*2.4)*1.25,1.62-.04*i,.62,RC(['#b3122c','#d8456a','#b3122c'])) for i in range(10)]
    for a,b in((520,858),(600,868),(860,860)):rose(*scr(a,b)[:2],.02,.62)
    petals((-9,5.5,-4.8,6),240,('#a80f28','#e0486a'),.12,.06,h=.06);giftbox(*scr(90,235)[:2],1.2,.9,'#f6dfe4','#c2183c',.3);return dict(exp=.1,bloom=.1,vig=.25)
def s_karnawal():
    cam_table2(1.3);K.NOGL[0]=True;one(box(60,25,.4),mat('#4a1668',.35,Coat_Weight=.5),(0,3,-.2),smooth=False);wall(nm([(.3,'#5a1a6a'),(.7,'#7a2a80')],.5,4,.8,.1),18,30);daylight(.2,'#d0a0ff');CC=['#ff3a6a','#ffc21e','#22c8e8','#58d050','#ff7a1e','#b060ff']
    area((-6,3,9),(-2,2,0),900,'#ffe0c0',4);area((7,-2,8),(1,1,0),500,'#ff9ae0',4);area((0,8,9),(0,13,2),900,'#ffb0e0',4);bokeh(40,['#ffd070','#ff80c0','#80e0ff'],17,(-18,18),(0,9),(.12,.25),(6,10))
    for i in range(6):petals((-10,7,-4.9,7.5),130,mat(CC[i],.4),.085,.01,kind='conf')
    for k,(p,q) in enumerate((((-15,13,5.6),(-1,13.5,6.3)),((-1,13.5,6.3),(14,13,5.6)))):
        for i in range(15):t=(i+.5)/15;a=np.array(p)+(np.array(q)-np.array(p))*t;z=a[2]-1.1*4*t*(1-t)*.6;one((np.array([(-.34,0,0),(.34,0,0),(0,0,-.75)]),[(0,1,2)]),mat(CC[(i+k)%6],.7),(a[0],a[1],z),(0,0,U(-.3,.3)),smooth=False)
    for a,b,z,c,s in((35,200,1.4,CC[0],1.0),(105,170,2.0,CC[1],1.0),(150,260,.9,CC[2],.8),(1060,180,1.6,CC[3],1.0),(1120,230,1.2,CC[5],.9),(1020,150,2.4,CC[4],.9)):x,y,_=scr(a,b+250);balloon(x,y,z+.9,c,s)
    for i,(a,b,r_) in enumerate(((200,850,.3),(480,864,-.2),(1040,846,.5),(40,560,1.2),(1105,560,1.5),(760,866,.1))):streamer(*scr(a,b)[:2],0,CC[i],.16,1.7,4,(0,0,r_),.14)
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
        b.quads(np.concatenate(Q),leaf(c2,CC[1]));b.obj((x,y,.02),(.25,0,rz),s)
    mask(*scr(62,640)[:2],'#1f8f8a','#22c8e8',.35,.62);mask(*scr(1090,600)[:2],'#b3202c','#ff3a6a',-.3,.66);return dict(exp=.1,bloom=.1,vig=.3,sat=1.05)
def s_teleturniej():
    cam_land(4.4,17,20);sky([(0,'#0a1444'),(1,'#02040f')],.35,.5);one(box(60,60,.4),mat('#0a1e66',.09,Coat_Weight=.8),(0,14,-.2),smooth=False);B=em('#3f8cff',4);G=em('#ffc83a',6)
    for i in range(1,6):one(torus(2.6*i+1.2,.035,160,6),B if i%2 else em('#ffc83a',5),(0,2.5,.02))
    b=MB();g2=MB();p=mat('#0c1c5c',.25,.3)
    for i in range(17):a=(-64+i*8)*pi/180;r=21;x,y=r*math.sin(a),r*math.cos(a)-3;b.add(box(2.6,.35,8.5,0),p,False,(x,y,0),(0,0,-a));g2.add(box(.1,.4,8.5,0),B if i%2 else G,False,(x+1.45*math.cos(a),y-1.45*math.sin(a),0),(0,0,-a))
    b.obj(bevel=.05);g2.obj()
    for i,(a,t) in enumerate(((-31,'?'),(-20.5,'A'),(-10,'B'),(0,'?'),(10,'C'),(20.5,'D'),(31,'?'))):
        aa=a*pi/180;r=19.5;x,y=r*math.sin(aa),r*math.cos(aa)-3;big=t=='?';one(box(2.5,.25,2.8),mat('#122a9a',.2,Emission_Color='#1a40e0',Emission_Strength=.9),(x,y,4.2),(0,0,-aa),bevel=.2,seg=5,smooth=False);text(t,em('#ffe49a' if big else '#ffffff',8),(x-.17*math.sin(aa),y-.17*math.cos(aa),4.2),(pi/2,0,-aa),2.1);one(torus(1.0,.05,4,6),G,(x,y,7.2),(pi/2,0,-aa))
    L=MB()
    for i in range(70):a=(-68+i*2)*pi/180;L.add(sph(.11,10,8),em('#ffd97a',20),True,(18.8*math.sin(a),18.8*math.cos(a)-3,1.1));L.add(sph(.11,10,8),em('#ffd97a',20),True,(18.8*math.sin(a),18.8*math.cos(a)-3,6.4))
    L.obj()
    for x,c,tx in((-10,'#4a8cff',-6),(-5,'#ffffff',-5.5),(5,'#ffffff',4),(9,'#ff5ac0',6),(0,'#8ab8ff',0)):
        o=one(lathe([(.12,0),(1.5,-13)],28),fade(c,.5,2,((0,0),(.6,.1),(1,.4))),(x,11,13),(0,math.atan2(tx-x,13)*-1,0));o.visible_shadow=False;o.visible_glossy=False;spot((x,10,13),(tx,6,0),5200,c,26,.6)
    def pulpit(x,y,c,rz):b=MB();b.add(prism([(-.9,-.4),(.9,-.4),(.75,.4),(-.75,.4)],1.9),mat('#16246e',.2,.4,Coat_Weight=.6),False);b.add(box(2.1,1.0,.12,1.9),STEEL('#e0e4f0',.15),False);b.add(box(1.2,.05,.7,.8),em(c,4),False,(0,-.42,0));b.add(cyl(.26,.3,.1,28),BRASS(),True,(0,0,2.02));b.add(sph(.24,28,14,.6),em(c,5),True,(0,0,2.12));b.obj((x,y,0),(0,0,rz),bevel=.04)
    pulpit(*at(62,470),'#ff3040',.3);pulpit(*at(1085,500),'#30e070',-.3);area((0,-6,8),(0,0,0),260,'#a0c0ff',6);b=MB();[b.add(sph(.06,12,8),em('#ffd97a',22),True,(*at(40+i*75,868),.08)) for i in range(15)];b.obj();return dict(exp=.25,bloom=.2,vig=.3,fog=('#0a1a5a',.006,18,0))
def s_steampunk():
    cam_table2(1.4);K.NOGL[0]=True;one(box(60,24,.4),nm([(.35,'#4a3018'),(.65,'#6a4a26')],.6,9,.42,.1,.02,.7),(0,2.5,-.2),smooth=False);daylight(.12,'#ffd0a0');M1=BRASS();M2=mat('#b4653a',.28,1);M3=mat('#4a4038',.45,.9)
    r=MB();[r.add(sph(.07,12,6,.6),M1,True,(x,y,.01)) for x in np.arange(-11,9,.85) for y in(-4.55,6.9)];[r.add(sph(.07,12,6,.6),M1,True,(x,y,.01)) for y in np.arange(-5,7,.85) for x in(-8.35,)];r.obj()
    wall(nm([(.3,'#3a2416'),(.7,'#5c3a22')],.7,8,.6,.3,.05,.6),15,30)
    for x,z,R_,m,n in((-9.5,1.6,2.7,M1,22),(-5.4,-.1,1.9,M2,16),(-2.0,1.9,2.2,M3,18),(1.9,.6,1.8,M1,15),(5.2,2.0,2.4,M2,20),(8.8,.3,1.8,M3,15),(-12.4,-1,2.0,M3,16)):o=gear(R_,.35,n,m);o.location=(x*1.25,14.2,z+3.2);o.rotation_euler=(pi/2,U(0,1),0);o.scale=(1.25,)*3
    for P,r_,m in(([(-12,9.6,-1),(-12,9.6,3.6),(-6,9.6,3.8),(0,9.6,3.7)],.28,M2),([(2.5,9.5,5),(2.5,9.5,2.6),(4,9.5,2.2),(10,9.5,2.2)],.22,M1),([(-8.2,9.2,-2),(-8.2,9.2,1),(-7.6,9.2,1.6),(-3,9.2,1.6)],.16,M3)):pipe([(x*1.2,13.4,z+2.6) for x,y,z in P],r_,m)
    area((-5,2,8.5),(-2,3,0),900,'#ffd0a0',3);area((7,-3,7),(1,0,0),420,'#ffb070',3);area((0,7,9),(0,15,4),1500,'#ffc080',5)
    for a,b,s,n,m in((70,540,.72,16,M2),(30,460,.5,12,M1),(40,640,.5,14,M3),(1095,640,.6,14,M1),(1070,850,.62,16,M2),(985,868,.36,11,M3),(200,858,.55,15,M1),(290,872,.32,10,M2)):x,y,_=scr(a,b);o=gear(s,.14,n,m);o.location=(x,y,.03);o.rotation_euler=(0,0,U(0,2))
    x,y,_=scr(105,430);gauge((x,y,1.0),.62,(1.05,0,.3),.7);one(cyl(.12,.16,1.0,18),M2,(x,y+.1,0));x,y,_=scr(1085,520);gauge((x,y,1.1),.7,(1.0,0,-.25),.35);one(cyl(.14,.18,1.1,18),M1,(x,y+.1,0))
    def bulb(x,y,s=1):b=MB();b.add(lathe(pro([(0,0),(.42,0),(.45,.1),(.25,.2),(.2,.4),(0,.42)],5),32),M1);b.add(lathe(pro([(.18,.4),(.22,.6),(.45,1.05),(.36,1.5),(0,1.66)],8),36),glass('#ffe0b0'));b.add(tube([(.1*math.cos(i*1.3)*(1 if i%2 else .6),.1*math.sin(i*1.3),.65+i*.045) for i in range(16)],.014,6),em('#ff9a3a',70));b.obj((x,y,0),sc=s);pt((x,y,1.0*s),130,'#ff9a40',.15,.3)
    bulb(*scr(1060,400)[:2],1.1);bulb(*scr(30,400)[:2],1.0);return dict(exp=1.35,bloom=.1,vig=.36)
def s_szachy():
    cam_table2(1.6,24,23,6.4);K.NOGL[0]=True;m=bpy.data.materials.new('ch');m.use_nodes=True;t=m.node_tree;b=K._bsdf(m);N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');c=N('ShaderNodeTexChecker');c.inputs['Scale'].default_value=1;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.62,.62,.0);mp.inputs['Location'].default_value=(.01,.01,.5);L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],c.inputs['Vector']);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.9;n.inputs['Detail'].default_value=10;n.inputs['Distortion'].default_value=2.2;L(tc.outputs['Object'],n.inputs['Vector']);r1=ramp(t,[(.4,'#e8dcc4'),(.5,'#c9b48f'),(.54,'#efe6d2')]);r2=ramp(t,[(.42,'#1e120c'),(.5,'#5a3a26'),(.53,'#24160f')]);L(n.outputs[0],r1.inputs[0]);L(n.outputs[0],r2.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';L(c.outputs['Fac'],mx.inputs[0]);L(r1.outputs[0],mx.inputs[6]);L(r2.outputs[0],mx.inputs[7]);L(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.12;b.inputs['Coat Weight'].default_value=.4
    one(box(50,50,.4),m,(0,12,-.2),smooth=False);daylight(.14,'#b0c0e0');wall(wood('#5a3420','#24120a',.5,.1,(1,1,1)),18);area((-8,4,10),(-1,2,0),1700,'#ffe2b8',3);area((8,-2,8),(1,2,0),380,'#b8c8ff',4);area((0,13,10),(0,17,2),700,'#ffc080',4)
    W=mat('#efe2c6',.18,Coat_Weight=.6,Subsurface_Weight=.08);D=nm([(.3,'#1a0f0a'),(.7,'#3a2216')],2,6,.16,0,Coat_Weight=.7)
    for k,x in zip('rnbqkbnr',np.arange(-9.5,10,2.4)):chess(k,D,x*1.35,14.5,2.4,0 if x<0 else pi);chess('p',D,x*1.35,11.6,1.9)
    for kd,mt,a,b,s in(('k',W,55,520,1.25),('p',W,30,640,1.1),('q',D,1095,540,1.15),('p',D,1125,690,1.0),('r',W,1050,420,1.2),('b',W,110,420,1.2),('p',W,1095,880,.95),('p',D,60,890,.95)):x,y,_=scr(a,b);chess(kd,mt,x,y,s,.5)
    x,y,_=scr(300,862);o=chess('p',W,x,y,.85);o.rotation_euler=(0,pi/2*.93,.4);o.location=(x,y,.33);x,y,_=scr(860,866);o=chess('n',D,x,y,.8);o.rotation_euler=(pi/2*.93,0,.4);o.location=(x,y,.3);return dict(exp=.55,bloom=.05,vig=.36)
def snowg(amp=.1):
    f=lambda X,Y:amp*fbm(X*.4,Y*.4,5,1);terrain(-60,60,-8,70,.2,f,nm([(.3,'#dfeaf8'),(.7,'#f6faff')],1.2,8,.75,.3,.05,coords='World',Subsurface_Weight=.15,Subsurface_Scale=.2));return f
def stall(x,y,rz,c='#a51d22',s=1):
    b=MB();w=wood('#6a4024','#3a1e0e',.7,0);[b.add(box(.14,.14,2.5,0),w,False,(q*1.6,p*.9,0)) for q in(-1,1) for p in(-1,1)];b.add(box(3.4,1.9,1.0,0),w,False);b.add(box(3.6,2.1,.1,1.0),w,False);b.add(box(3.3,.08,1.5,1.0),w,False,(0,.9,0))
    V=[(-2.0,-1.4,2.35),(2.0,-1.4,2.35),(2.0,1.3,2.35),(-2.0,1.3,2.35),(-2.0,0,3.5),(2.0,0,3.5)];sn=mat('#f2f7ff',.8);n=10
    for i in range(n):a=-2.0+4.0*i/n;q=a+4.0/n;m=mat(c if i%2 else '#f2ead8',.85);b.add((np.array([(a,-1.4,2.35),(q,-1.4,2.35),(q,0,3.4),(a,0,3.4)]),[(0,1,2,3)]),m,False);b.add((np.array([(a,1.3,2.35),(q,1.3,2.35),(q,0,3.4),(a,0,3.4)]),[(3,2,1,0)]),m,False);b.add((np.array([(a,-1.4,2.35),(q,-1.4,2.35),((a+q)/2,-1.42,2.05)]),[(0,1,2)]),m,False)
    b.add(tube([(-2.05,0,3.45),(2.05,0,3.45)],.16,10),sn)
    for i in range(16):b.add(sph(U(.09,.15),12,8),mat(RC(['#c81e2c','#f0c05a','#2c7a3c','#d8dce8','#b5713a']),.3,Coat_Weight=.4),True,(U(-1.5,1.5),U(-.9,.2),1.18))
    L=[b.add(sph(.07,10,8),em('#ffc860',34),True,(-1.9+i*.38,-1.46,2.12)) for i in range(11)];o=b.obj((x,y,0),(0,0,rz),s);pt((x+.3*math.sin(rz),y-.4*s,1.95*s),240*s,'#ffb860',.3);return o
def s_jarmark():
    cam_land(4.0,17,20);sky([(0,'#3a4a7a'),(.2,'#1c2a58'),(1,'#080e28')],1.1,1,stars=.7);snowg();sun(30,35,.8,'#a0b8f0',3)
    stall(*at(58,440),.45);stall(*at(1092,455),-.4,'#1f6a3c');stall(*at(130,330),.3,'#1f4f8a');stall(*at(1010,320),-.25,'#a51d22');stall(*at(1400,360),-.3);stall(*at(450,300),.1,'#1f6a3c');stall(*at(760,300),-.05,'#1f4f8a')
    for i,x in enumerate(np.linspace(-26,26,11)):o=house(4.6,4,U(6,8),3,RC(['#c9a878','#b87a5a','#a8b0a0','#d8c0a0']),'#4a2a22',3,.65,'#3a2416',True,2);o.location=(x,31+U(-1,2),0);o.rotation_euler=(0,0,U(-.05,.05))
    t=conifer(9,nm([(.3,'#0f3018'),(.7,'#24552c')],3,3,.8,0),seed=2,dens=1.3,snow=.55);t.location=(-1,22,0);L={c:MB() for c in('#ffcf70','#ff4a4a','#5ab0ff')}
    for i in range(300):z=U(.9,8.6);r=9*.25*(1-z/9)**.85*1.03;a=U(pi,2*pi);c=RC(list(L));L[c].add(sph(.07,8,5),em(c,34),True,(-1+r*math.cos(a),22+r*math.sin(a),z-r*.18))
    [m.obj() for m in L.values()];st=star2d(.6,.12,em('#ffd860',20));st.location=(-1,22,9.4);st.rotation_euler=(pi/2,0,0)
    stringlights(((-13,9,5.6),(-1,17,6.2)),34,('#ffcf70',),30,.09,.5);stringlights(((-1,17,6.2),(11,9,5.6)),34,('#ffcf70',),30,.09,.5)
    lantern(*at(150,855),0,.75,70);lantern(*at(985,852),0,.75,70);giftbox(*at(1080,850),.6,.45,'#b3202c','#f0c05a',.4,.04);giftbox(*at(62,862),.5,.4,'#1f6a3c','#f2ead8',.2,.04);branch(*at(560,860),.1,.8);return dict(fog=('#3a4a80',.01,16,0),bloom=.2,vig=.3,exp=.55)
def s_mikolajki():
    cam_land(4.0,16,20);sky([(0,'#3a5488'),(.25,'#16285c'),(1,'#060c26')],1.1,1,stars=1);moon(17.5,7.2,r=26,s=2.2);f=snowg(.14);sun(20,32,1.2,'#a9c0ff',1)
    for i,x in enumerate(np.linspace(-25,25,10)):o=house(4.8,4.4,U(3.4,4.4),3,RC(['#b8643c','#c9a878','#8a5a48']),'#3a2a2a',3,.85,'#3a2416',True);o.location=(x,24+U(-2,3),0);o.rotation_euler=(0,0,U(-.2,.2))
    def sack(x,y,s=1):
        b=MB();m=mat('#8f1420',.9,Sheen_Weight=.6);b.add(lathe(pro([(0,0),(.8,0),(1.05,.5),(.95,1.2),(.6,1.6),(.75,1.85),(.6,1.8),(0,1.6)],6),36),m);b.add(torus(.62,.06,30,8),GOLD(),True,(0,0,1.6));b.obj((x,y,0),sc=s)
        for i,(dx,dy,w,c,r) in enumerate(((-.25,0,.5,'#1f6a3c','#f0c05a'),(.28,.1,.42,'#1f4fa0','#f2ead8'),(0,-.25,.36,'#f0c05a','#b3202c'))):giftbox(x+dx*s,y+dy*s,w*s,w*s,c,r,i,(1.65+.08*i)*s)
    def boot(x,y,rz,s=1):
        b=MB();m=mat('#5a2a14',.3,Coat_Weight=.5);b.add(tube(spl([(0,0,1.15),(0,0,.5),(0,-.05,.28),(0,-.42,.2),(0,-.62,.18)],6),[.27,.27,.26,.26,.26,.26,.25,.25,.25,.25,.25,.25,.24,.24,.24,.24,.23,.23,.23,.22,.21,.2,.17,.12,.06][:25],18),m);b.add(box(.5,1.05,.08,0),mat('#1c120c',.6),False,(0,-.25,0));b.add(torus(.28,.1,28,10),mat('#f6f2ea',1,Sheen_Weight=1),True,(0,0,1.14));b.obj((x,y,0),(0,0,rz),s);cane(x+.05,y,1.0*s,s*.7);giftbox(x-.08*s,y+.05*s,.24*s,.3*s,'#c81e2c','#f0c05a',.3,1.12*s)
    def cane(x,y,z,s=1,rot=(0,.15,0)):
        P=spl([(0,0,0),(0,0,.8),(.06,0,1.05),(.22,0,1.1),(.34,0,.95),(.34,0,.82)],8);b=MB();n=len(P)
        for i in range(n-1):b.add(tube([P[i],P[i+1]],.055,10),mat('#c81e2c' if (i//2)%2 else '#f8f4ee',.15,Coat_Weight=.6))
        b.obj((x,y,z),rot,s)
    sack(*at(70,450),1.05);boot(*at(1070,560),-.5,1.1);boot(*at(1112,600),-.2,1.1);C=[('#b3202c','#f0c05a'),('#1f6a3c','#f2ead8'),('#1f4fa0','#f0c05a'),('#f0c05a','#b3202c'),('#f2ead8','#b3202c')]
    for i,(a,b,w) in enumerate(((60,858,.55),(128,848,.42),(1080,845,.6),(1010,862,.45),(945,868,.34),(1110,700,.5),(1040,420,.9),(1100,390,1.0),(28,600,.5))):giftbox(*at(a,b),w,w*U(.7,1),*C[i%5],U(0,1.5),.03)
    for a,b,r in((430,862,.4),(470,868,-.5)):x,y=at(a,b);cane(x,y,.07,.75,(pi/2,.0,r))
    T_=[conifer(h,snow=.48,seed=i) for i,h in enumerate((6,7.5))];[setattr(o,'location',(0,-60,-30)) for o in T_];[inst(T_[i%2],(*at(a,b),0),U(0,6),1) for i,(a,b) in enumerate(((150,250),(20,300),(980,245),(1130,270),(1250,240),(300,220)))];lantern(*at(112,640),0,.8,80);lantern(*at(1000,560),0,.8,80);return dict(fog=('#34508c',.01,16,0),bloom=.16,vig=.3,exp=.55)
