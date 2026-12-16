from props import *
def inboard(x,y):return False
SANDC=[(.35,'#c79a5e'),(.7,'#e6c48c')]
def s_plaza():
    cam_land(4.2,19,20);sky([(0,'#cfeaf5'),(.12,'#8fcdee'),(.5,'#2f86d0'),(1,'#1b5fae')],.9,1.1,clouds=(.35,'#ffffff',.5));sun(-60,48,4.2,'#fff0d0',1)
    f=lambda X,Y:.07*fbm(X*.5,Y*.5,4,1)+.018*np.sin(Y*5+3*fbm(X*.4,Y*.4,3,2))-.22*smooth(4.5,11,Y+1.2*fbm(X*.12,Y*.05,3,4))*2.2
    terrain(-40,40,-8,24,.11,f,nm(SANDC,9,8,.85,.35,.02,coords='World'))
    w=nm([(.3,'#0f6f86'),(.7,'#1f9fae')],.12,4,.05,.35,.25,0,(1,2.6,1),0,1.1,coords='World',Specular_IOR_Level=.6);plane(w,900,-.16)
    fm=nm([(.45,'#dff3f2'),(.6,'#ffffff')],5,6,.6,.5,.04,coords='World')
    for k,(y0,wd) in enumerate(((7.3,.5),(9.6,.35),(12.5,.3),(17,.35),(24,.5))):
        x=np.linspace(-60,60,700);y=y0+1.1*fbm(x*.12,x*0+k,4,k)+.25*fbm(x*.9,x*0+k,4,k+7);ww=np.maximum(0,wd*(.55+1.3*fbm(x*.45,x*0+k*3,4,k+3)));z=np.full_like(x,-.145);P=np.stack([x,y,z],-1);Q=P+np.stack([0*x,ww,0*x],-1);MB().quads(np.stack([P[:-1],P[1:],Q[1:],Q[:-1]],1),fm).obj()
    palm(*at(45,330),7.5,rz=.5);palm(*at(1075,250),7,rz=2.6,lean=.3);palm(*at(1150,215),9,rz=.3,lean=.2)
    x,y=at(1080,640);umbrella(x+.5,y+.6,2.2,s=1.25,rot=(.12,-.3,0),pole=2.4)
    x,y=at(1075,760);tw=MB();[tw.add(box(.16,1.9,.02,0),mat(['#1f8fb5','#f6f2e8'][i%2],.9,Sheen_Weight=.4),False,(i*.16,0,0)) for i in range(7)];tw.obj((x-.5,y+.3,.07),(0,0,-.25))
    starfish(*at(90,850),.28,rz=.4);starfish(*at(760,862),.2,'#c9503a',1);[shell(*at(a,b),s_,c,U(0,6)) for a,b,s_,c in((200,830,.13,'#e8c9a6'),(262,868,.1,'#e6b7a0'),(540,846,.12,'#ead6bd'),(600,872,.09,'#d8a890'),(905,838,.12,'#f0dcc2'),(30,700,.12,'#e8c9a6'))]
    b=MB();V,F=sph(.42,48,24);b.add((V,F),mat('#ffffff',.25));o=b.obj((*at(420,848),.42),(.5,.4,0));[o.data.materials.append(mat(c,.25,Coat_Weight=.4)) for c in('#e03a3a','#f4c430','#2b8fd6')];o.data.polygons.foreach_set('material_index',[(i//24//8)%6//2+1 if (i//24//8)%2 else 0 for i in range(len(o.data.polygons))])
    return dict(fog=('#bfe3f2',.004,25,0),bloom=.06,vig=.2,exp=-.1)
def meadow(c=('#3f6b1e','#86a83c'),gc=[(.3,'#2f4a18'),(.7,'#55732a')],amp=.1,n=26000,h=.26,f=None,area_=(-26,26,-5.5,34)):
    f=f or (lambda X,Y:amp*fbm(X*.3,Y*.3,4,1)+smooth(14,60,Y)*3.5*(fbm(X*.04,Y*.04,3,3)+.5));terrain(-110,110,-8,130,.8,f,nm(gc,2,6,.95,.4,coords='World'));grass(area_,n,h,c,f);return f
def s_wiosna():
    cam_land(4.0,18,20);sky([(0,'#e6f4fb'),(.15,'#a9dcf5'),(.6,'#4fa3e0'),(1,'#2f7ecb')],1,1.1,clouds=(.45,'#ffffff',.45));sun(-50,42,4,'#fff3d8')
    f=meadow(('#4f8a24','#9cc24a'),[(.3,'#3c6a1c'),(.7,'#6d9634')]);flowers((-20,20,-5.2,18),3600,[('daisy','#ffffff','#f2b705',.3),('tulip','#e8487a','#f2b705',.36),('tulip','#f6c431','#f2b705',.36),('daisy','#f6a3c8','#f2d24a',.28),('crocus','#8d5fd0','#f2a005',.2)],f)
    P=('#f7b6d0','#fde3ec')
    for i,(a,b,h) in enumerate(((20,300,6.5),(150,200,7),(330,178,8),(1010,200,7.5),(1120,280,6.5),(1300,190,8),(1500,260,7),(620,172,8),(820,174,8))):x,y=at(a,b);o=tree(h,P,'#4d3a30',4,i,60,.11,clump=.8,tr=.45);o.location=(x,y,float(f(np.array(x),np.array(y)))-.1)
    petals((-9,9,-5,10),700,('#f7b6d0','#fde3ec'),.05,.2,f,.1)
    return dict(fog=('#d6ecf7',.006,18,0),bloom=.05,vig=.15,exp=.4)
def s_lato():
    cam_land(3.8,17,20);sky([(0,'#ffe9b8'),(.1,'#bfe2f2'),(.45,'#4da3e6'),(1,'#1f6fc4')],1,1.1,clouds=(.3,'#ffffff',.5),glow=(22,15,'#fff0b0',2.5,60));sun(30,26,5,'#ffdf9a')
    f=meadow(('#a8842c','#e6c25a'),[(.3,'#7a5a22'),(.7,'#a8843a')],h=.4,n=24000)
    o2=sunflower();o2.location=(0,-60,-20)
    for a,b in [(x,y) for x in np.linspace(-30,-5.8,30) for y in np.linspace(-2.5,20,24)]+[(x,y) for x in np.linspace(3.7,26,24) for y in np.linspace(4,20,16)]:
        if a<0 and a>-5.2-.75*(b+3.5) or a>0 and a<4.3+.32*(b-2):continue
        x=a+U(-.3,.3);y=b+U(-.3,.3);inst(o2,(x,y,float(f(np.array(x),np.array(y)))),U(-.5,.5)-.15,U(.8,1.15))
    flowers((-4.6,3.8,-5.2,-3.2),60,[('poppy','#d92a1c','#181008',.4),('daisy','#ffffff','#f2b705',.36),('daisy','#5b7fe0','#2f4aa0',.38)],f)
    hb=nm([(.3,'#a67a2c'),(.7,'#e0b85a')],3,9,.9,.8,.05,stretch=(1,14,14))
    for a,b,s in((1040,225,1),(1135,330,1),(1320,215,1),(700,178,1)):x,y=at(a,b);one(cyl(.95*s,.95*s,1.5*s,40),hb,(x,y,.95*s+float(f(np.array(x),np.array(y)))),(pi/2,0,U(-.6,.6)))
    for i,(a,b,h) in enumerate(((500,172,6),(560,171,7),(980,173,7),(1250,172,8),(60,172,8))):x,y=at(a,b);t=tree(h,('#355f22','#6d9436'),seed=i,n=40,ls=.2);t.location=(x,y,float(f(np.array(x),np.array(y))))
    return dict(fog=('#ffe6b0',.006,18,0),bloom=.08,vig=.15)
def sunflower():
    b=MB();g=leaf('#3f7a2a','#5c8f32');b.add(tube(spl([(0,0,0),(.03,0,.7),(0,.02,1.35),(0,-.06,1.6)],6),.022,6),g);Q=[]
    for i in range(6):
        a=i*2.4;z=.3+i*.18;d=np.array([math.cos(a),math.sin(a),.25]);p=np.array([-d[1],d[0],0]);c=np.array([0,0,z]);Q.append([c,c+d*.2-p*.11,c+d*.42+np.array([0,0,-.08]),c+d*.2+p*.11])
    b.quads(np.array(Q),g);hd=MB();Q=[]
    for k in range(2):
        for i in range(22):
            a=2*pi*(i+k*.5)/22;d=np.array([math.cos(a),math.sin(a),0]);p=np.array([-d[1],d[0],0]);z=np.array([0,0,.02*k]);Q.append([d*.13+z,d*.24-p*.035+z,d*(.36-.04*k)+z+np.array([0,0,.05]),d*.24+p*.035+z])
    Vq=np.array(Q);E_=np.array(Euler((1.15,0,0)).to_matrix());b.quads(Vq@E_.T+np.array([0,-.1,1.62]),leaf('#f0a208','#fbc92a'));b.add(sph(.165,20,10,.32),nm([(.3,'#2a1508'),(.7,'#6a3a14')],30,3,.9,1,.02),True,(0,-.1,1.62),(1.15,0,0));return b.obj()
def s_marzanna():
    cam_land(3.8,18,20);sky([(0,'#eaf5f2'),(.2,'#b8e0ee'),(1,'#5aa9da')],1,1.1,clouds=(.5,'#ffffff',.45));sun(-45,36,3.6,'#fff0d4')
    st=lambda X,Y:smooth(1.2,.35,np.abs(X-(4.2+.42*(Y-2)*.9+1.1*np.sin(Y*.35))))
    f=lambda X,Y:.1*fbm(X*.3,Y*.3,4,1)-.5*st(X,Y)+smooth(14,60,Y)*3*(fbm(X*.04,Y*.04,3,3)+.5)
    g=nm([(.42,'#5d7a2c'),(.5,'#7d8f44'),(.53,'#f4f8ff'),(.7,'#ffffff')],.35,6,.9,.4,.04,coords='World');terrain(-70,70,-8,120,.25,f,g);plane(water('#24505a',.05,2,.3,.06),80,-.27)
    sn=lambda x,y:False
    grass((-22,22,-5.5,26),15000,.2,('#5d8a26','#a9c850'),f,lambda x,y:st(x,y)>.2)
    flowers((-18,18,-5.2,14),2600,[('crocus','#8a55d6','#f59b0a',.22),('crocus','#b58cf0','#f59b0a',.22),('crocus','#ffffff','#f59b0a',.22),('crocus','#f6c81e','#f07a05',.2)],f,lambda x,y:st(x,y)>.1,(.9,1.5))
    for i,(a,b,h) in enumerate(((30,290,6),(150,205,7),(380,180,8),(1000,190,7),(1140,235,7),(1400,200,8),(700,174,8))):x,y=at(a,b);t=tree(h,('#a9c94a','#d4e68a'),'#6a5a4a',4,i+3,14,.09,clump=.7);t.location=(x,y,float(f(np.array(x),np.array(y)))-.1)
    for k in range(26):
        y=U(-3.5,12);x=4.2+.42*(y-2)*.9+1.1*math.sin(y*.35)+RC([-1,1])*U(.8,1.15);rock((x,y,-.15),U(.12,.35),k,sub=3)
    return dict(fog=('#dceef2',.006,18,0),bloom=.04,vig=.15)
def s_jesien():
    cam_land(3.6,17,20);sky([(0,'#ffd9a0'),(.2,'#e8a870'),(1,'#6f7fa0')],.8,1,clouds=(.5,'#f0c8a0',.5),glow=(-25,12,'#ffc070',2,30));sun(-28,20,4.6,'#ffb264',2)
    f=lambda X,Y:.12*fbm(X*.3,Y*.3,4,1)+smooth(12,50,Y)*2*(fbm(X*.05,Y*.05,3,3)+.5);terrain(-80,80,-8,90,.4,f,nm([(.35,'#4a2a12'),(.65,'#7a4a20')],2,7,.95,.6,coords='World'))
    L=[('#d9541a','#f09030'),('#c23a14','#e0701c'),('#e8a51c','#f6cf4a'),('#8a3a12','#b8601c')]
    for i,l in enumerate(L):petals((-15,15,-5.5,22),5200,l,.085,.015,f,.05)
    for i,(a,b,h) in enumerate(((10,330,7),(105,235,7.5),(250,190,8.5),(420,175,9),(600,172,8),(800,172,9),(990,185,8.5),(1090,255,7.5),(1160,200,9),(1330,190,9),(1500,220,8))):x,y=at(a,b);t=tree(h,L[i%4],'#3a281c',4,i+20,48,.12,clump=.8,tr=.5);t.location=(x,y,-.1)
    for a,b,s in((95,838,.42),(205,858,.3),(1075,850,.38),(1000,868,.24),(50,560,.4)):pumpkin(*at(a,b),s,RC(['#d2691e','#c85a14','#dd7a22']),U(0,6))
    for a,b in((420,850),(465,868),(700,846)):x,y=at(a,b);o=mushroom('#8a4a20',.34,False);o.location=(x,y,0)
    return dict(fog=('#e8b684',.006,14,0),bloom=.07,vig=.3,sat=1.0)
SNOW=lambda b=.3:nm([(.3,'#dfeaf8'),(.7,'#f6faff')],1.2,8,.75,b,.05,coords='World',Subsurface_Weight=.15,Subsurface_Scale=.2)
def snowman(x,y,s=1,rz=0):
    b=MB();m=SNOW(.2);b.add(sph(.62,40,24),m,True,(0,0,.5));b.add(sph(.44,40,24),m,True,(0,0,1.3));b.add(sph(.3,40,24),m,True,(0,0,1.9));k=mat('#14100e',.5)
    for a in(-.1,.1):b.add(sph(.035,10,8),k,True,(a,-.27,1.98))
    for z in(1.15,1.35,1.52):b.add(sph(.04,10,8),k,True,(0,-.43+abs(z-1.3)*.12,z))
    b.add(lathe([(0,0),(.05,0),(0,.32)],12),mat('#e0701c',.5),True,(0,-.28,1.9),(pi/2,0,0));b.add(cyl(.36,.36,.04,28),k,False,(0,0,2.12));b.add(cyl(.23,.22,.36,28),k,False,(0,0,2.14));b.add(cyl(.232,.231,.07,28),mat('#a51d22',.7),False,(0,0,2.17));r=mat('#b3202c',.85,Sheen_Weight=.5);b.add(torus(.3,.075,36,10),r,True,(0,0,1.66),sc=(1,1,1));b.add(box(.16,.07,.6,-.6),r,False,(.16,-.36,1.66),(.1,.12,0))
    for q in(-1,1):b.add(tube([(q*.38,0,1.4),(q*.75,-.05,1.6),(q*1.0,0,1.85)],.022,6),mat('#3a281c',.9));b.add(tube([(q*.8,-.03,1.64),(q*.98,-.02,1.62)],.014,5),mat('#3a281c',.9))
    return b.obj((x,y,-.05),(0,0,rz),s)
def snowland(n=26,spots=None,moonl=True,amp=.22,seed=0,hmax=9):
    f=lambda X,Y:amp*fbm(X*.22,Y*.22,5,1)+smooth(16,60,Y)*5*(fbm(X*.04,Y*.04,3,3)+.45);terrain(-90,90,-8,110,.3,f,SNOW())
    T_=[conifer(h,snow=.48,seed=i,link=True) for i,h in enumerate((5.5,7,8.5))];[setattr(o,'location',(0,-60,-30)) for o in T_]
    for i,(a,b,s) in enumerate(spots or ((20,330,.9),(95,250,1),(165,205,1.1),(270,185,1),(380,175,1.1),(520,172,1.1),(660,173,1),(800,172,1.1),(930,178,1),(1010,195,1.05),(1090,235,.95),(1170,205,1.1),(1280,190,1.1),(1400,200,1),(1520,190,1.1))):
        x,y=at(a,b);inst(T_[i%3],(x,y,float(f(np.array(x),np.array(y)))-.1),U(0,6),s)
    for i in range(n):
        a=U(-60,60);b=U(34,70);inst(T_[i%3],(a,b,float(f(np.array(a),np.array(b)))-.2),U(0,6),U(.9,1.3))
    return f
def s_zima():
    cam_land(3.8,17,20);sky([(0,'#5f86b8'),(.2,'#274a80'),(1,'#081634')],1.1,.9,stars=.6);f=snowland();moon(17,7.6,r=20,s=2.2);sun(20,32,1.1,'#a9c8ff',1)
    snowman(*at(1085,470),1.15,-.3);lantern(*at(95,600),0,1.0,120);lantern(*at(1000,850),0,.7,60);b=MB()
    for a,bb in((300,850),(360,868),(540,846)):
        x,y=at(a,bb);b.add(sph(.18,24,14,1),SNOW(.2),True,(x,y,.1))
    b.obj();branch_holly(*at(680,858))
    return dict(fog=('#4a6ea6',.012,14,0),bloom=.14,vig=.3,exp=.35)
def branch_holly(x,y,s=1,berries=True):
    b=MB();Q=[];g=leaf('#143a1c','#2c5f2c',.15)
    for j in range(3):
        a=-.5+j*.55+U(-.1,.1);L=.95;d=np.array([math.cos(a),math.sin(a),0]);p=np.array([-d[1],d[0],0]);b.add(tube([(0,0,.05),tuple(d*L*.5+np.array([0,0,.09])),tuple(d*L+np.array([0,0,.05]))],[.02,.015,.006],6),mat('#4a3320',.9))
        for k in range(60):
            t=.06+.94*k/60;c=d*L*t+np.array([0,0,.08])
            for q in range(4):e=d*.09+p*U(-1,1)*.12+np.array([0,0,U(-.3,1)*.1]);w=np.cross(e,[0,0,1]);w=w/np.linalg.norm(w)*.006;Q.append([c-w,c+w,c+e+w*.3,c+e-w*.3])
    b.quads(np.array(Q),g)
    if berries:
        for i in range(5):b.add(sph(.045,14,10),mat('#b3101a',.2,Coat_Weight=.6),True,(U(0,.2),U(-.1,.12),U(.1,.16)))
    return b.obj((x,y,0),(0,0,U(-.4,.4)),s)
def s_gory():
    cam_land(4.2,16,20);sky([(0,'#d4e8f8'),(.15,'#8fc1ea'),(1,'#1f5fb0')],1,1.05,clouds=(.2,'#ffffff',.5));sun(-55,32,4.2,'#fff0dc')
    mountains(70,46,170,1.1,3,nm([(.35,'#3f4652'),(.65,'#77808c')],.09,10,.9,.8,1,coords='World',snow=.5,snowc='#f4f8ff'),80,1.5);f=snowland(34)
    def hut(x,y,rz,s=1):
        b=MB();w=nm([(.3,'#4a2a14'),(.7,'#8a5a30')],3,8,.8,.4,stretch=(1,1,9));[b.add(cyl(.14,.14,4.4,12),w,True,(-2.2,q*1.6,.14+i*.26),(0,pi/2,0)) for i in range(9) for q in(-1,1)];[b.add(cyl(.14,.14,3.6,12),w,True,(q*2.0,1.8,.27+i*.26),(pi/2,0,0)) for i in range(9) for q in(-1,1)];V=[(-2.6,-2.1,2.2),(2.6,-2.1,2.2),(2.6,2.1,2.2),(-2.6,2.1,2.2),(-2.6,0,4.2),(2.6,0,4.2)];V+=[(a,b_,c+.45) for a,b_,c in V];b.add((np.array(V),[(6,7,11,10),(8,9,10,11),(0,1,7,6),(2,3,9,8),(0,4,5,1),(2,5,4,3),(1,5,11,7),(2,8,11,5),(0,6,10,4),(3,4,10,9)]),SNOW(),False);b.add((np.array([(q*2,-1.7,2.2) for q in(-1,)]+[(-2,1.7,2.2),(-2,0,4.1)]),[(0,1,2)]),w,False);b.add((np.array([(2,-1.7,2.2),(2,1.7,2.2),(2,0,4.1)]),[(0,1,2)]),w,False);[b.add(box(.8,.1,.9,.9),em('#ffb050',4),False,(q,-1.76,0)) for q in(-1.1,1.1)];b.add(box(.8,.1,1.7,0),mat('#3a2010',.7),False,(0,-1.76,0));b.add(box(.5,.5,1.6,3),mat('#6a625c',.9),False,(1.1,.6,0));return b.obj((x,y,-.05),(0,0,rz),s)
    hut(*at(1085,262),-.35,1.0);hut(*at(60,250),.5,1)
    b=MB();c=['#d2321e','#2468c8']
    for i in range(2):
        for q in(0,.12):b.add(box(.09,1.9,.03,0),mat(c[i],.2,Coat_Weight=.7),False,(i*.5+q,0,.02+q*.1))
    b.obj((*at(160,850),.04),(0,0,1.2));snowman(*at(1100,610),.9,-.4)
    return dict(fog=('#c6def4',.003,30,0),bloom=.04,vig=.18,exp=-.15)
def s_las():
    cam_land(3.4,15,20);sky([(0,'#2a4a44'),(.25,'#12302c'),(1,'#040d0e')],.9,.8,stars=.35);moon(18.5,8.5,r=20,c='#eef4d8',s=2);sun(20,38,.75,'#b4d8c0',1)
    f=lambda X,Y:.16*fbm(X*.3,Y*.3,5,1);terrain(-60,60,-8,70,.3,f,nm([(.35,'#14200f'),(.65,'#2c3d1c')],2,7,.95,.6,coords='World'));grass((-16,16,-5.4,16),9000,.22,('#1f3a18','#476a2c'),f)
    T_=[conifer(h,nm([(.3,'#0a1c10'),(.7,'#16301c')],3,3,.85,0),seed=i) for i,h in enumerate((8,10,12))];[setattr(o,'location',(0,-60,-40)) for o in T_]
    for i,(a,b) in enumerate(((-10,380),(60,270),(140,215),(220,190),(330,180),(450,172),(590,170),(720,171),(850,171),(960,180),(1030,200),(1120,245),(1180,200),(1290,190),(1420,200),(1540,210))):inst(T_[i%3],(*at(a,b),0),U(0,6),U(.85,1.1))
    for i in range(40):inst(T_[i%3],(U(-45,45),U(26,50),0),U(0,6),U(.9,1.3))
    for a,b,h,c in((70,835,.36,'#7dffb0'),(115,858,.26,'#7dffb0'),(160,842,.2,'#7dffb0'),(1060,838,.34,'#8affc8'),(1015,862,.24,'#8affc8'),(40,520,.4,'#7dffb0'),(1085,560,.4,'#8affc8'),(560,862,.2,'#7dffb0')):x,y=at(a,b);o=mushroom(c,h,False,1.6);o.location=(x,y,0);pt((x,y,h*1.3),3.5*h*4,c,.1,.2)
    b=MB()
    for i in range(60):x=U(-14,14);y=U(-4,22);b.add(sph(.02+.0016*(y+9),6,4),em('#e2ff6a',26),True,(x,y,U(.2,3.2)))
    b.obj();rock((*at(300,850),0),.4,3,nm([(.35,'#2a3a1c'),(.65,'#4a4f48')],3,7,.9,.6));rock((*at(820,858),0),.3,5,nm([(.35,'#2a3a1c'),(.65,'#4a4f48')],3,7,.9,.6))
    return dict(fog=('#1f4038',.03,12,0),bloom=.3,vig=.35,exp=.9)
def s_zorza():
    cam_land(3.8,15,20);sky([(0,'#123a4a'),(.2,'#0a2038'),(1,'#03081a')],1.0,.9,stars=1.1,flat='#1c3f5a');sun(10,40,.55,'#a8e8ff',8);area((0,30,22),(0,0,0),1500,'#4affb0',22)
    f=snowland(20,((15,320,.8),(90,245,.9),(150,210,1),(1030,210,.9),(1110,250,.85),(1190,200,1),(1400,200,1),(1500,215,.9)));mountains(75,20,170,1.4,8,nm([(.35,'#2a3a52'),(.65,'#4a5f7a')],.09,9,.9,.7,1,coords='World',snow=.45,snowc='#cfe4f4'),60,1.5)
    for k,(x0,y0,c,h,s) in enumerate(((-60,150,[(0,'#5affb0'),(.4,'#2af0a0'),(.8,'#7a4ae0'),(1,'#5a2ac0')],26,2.2),(-90,200,[(0,'#4affc0'),(.5,'#20c8a8'),(1,'#8a3ad8')],40,1.4),(-40,120,[(0,'#8affc0'),(.6,'#30e890'),(1,'#3a6ae0')],16,1.6))):
        x=np.linspace(x0*2.2,-x0*2.2,420);y=y0+34*np.sin(x*.022+k)+16*fbm(x*.02,x*0+k,4,k);z0=11+5*fbm(x*.012,x*0+5,3,k);P=np.stack([x,y,z0],-1);Q=P+np.stack([0*x,0*x,h*(.7+.6*fbm(x*.05,x*0,4,k+4))],-1);V=np.concatenate([P,Q]);n=len(x);o=one((V,[(i,i+1,n+i+1,n+i) for i in range(n-1)]),fade(c,s*.42,2,((0,0),(.05,1),(.3,.4),(1,0)),.12,.35));o.visible_shadow=False;o.visible_diffuse=False
    ice=MB()
    for i in range(9):a,b=RC([(U(30,200),U(830,870)),(U(950,1120),U(820,870)),(U(400,800),U(840,875))]);x,y=at(a,b);ice.add(rockvf(i,1,.5,(.6,.6,1.3)),mat('#9fe0f0',.08,Transmission_Weight=.6,IOR=1.31),False,(x,y,.05),(0,0,i),U(.1,.24))
    ice.obj();lantern(*at(75,560),0,1,90);return dict(fog=('#1a3c50',.006,18,0),bloom=.14,vig=.3,exp=.55)
def bolt(p0,p1,seed=0,r=.12,s=60,c='#cfdcff',br=3):
    rs=random.Random(seed);b=MB()
    def go(a,z,r,k):
        P=[Vector(a)];n=14;v=Vector(z)-Vector(a)
        for i in range(1,n+1):j=v.length*.045*(1 if i<n else 0);P.append(Vector(a)+v*i/n+Vector((rs.uniform(-j,j),0,rs.uniform(-j,j)*.4)))
        b.add(tube(P,[r*(1-.6*i/n) for i in range(n+1)],6),em(c,s))
        if k:
            for q in range(3):i=rs.randint(3,n-3);go(P[i],P[i]+Vector((rs.uniform(-.5,.5)*v.length*.5,0,v.z*rs.uniform(.2,.38))),r*.5,k-1)
    go(p0,p1,r,br-1);o=b.obj();o.visible_shadow=False;return o
def s_burza():
    cam_land(5.2,17,20);sky([(0,'#5a6a7c'),(.12,'#333f4e'),(1,'#10151c')],1,1,clouds=[(.75,'#1c232c',.9),(.45,'#48566a',1.6)],glow=(-30,10,'#8fa6d8',1.2,25),flat='#3a4656');sun(-30,40,.9,'#b8c8e8',12)
    X=lambda X,Y:(.95*ridge(X*.11+Y*.03,Y*.17,5,2,.55)+.18*fbm(X*.9,Y*1.3,4,5))*(.45+.9*smooth(2,16,Y))-.35
    w=nm([(.3,'#0c1c24'),(.7,'#17323c')],.3,5,.07,.5,.08,coords='World',Specular_IOR_Level=.7);terrain(-70,70,-8,140,.35,X,w)
    fm=nm([(.5,'#93a6ae'),(.62,'#e6eef0')],4,6,.7,.5,coords='World');n=9000;xs=np.random.uniform(-40,40,n*4);ys=np.random.uniform(-5,50,n*4);zs=X(xs,ys);k=zs>np.quantile(zs,.9);xs,ys,zs=xs[k][:n],ys[k][:n],zs[k][:n];s=np.random.uniform(.05,.28,len(xs));P=np.stack([xs,ys,zs+.03],-1);u=np.stack([s*1.8,s*.2,0*s],-1);v=np.stack([-s*.1,s*.4,s*.12],-1);MB().quads(np.stack([P-u,P-v,P+u,P+v],1),fm).obj()
    rk=nm([(.35,'#15181c'),(.65,'#31363c')],2,8,.35,.8,.08)
    for i,(a,b,s_) in enumerate(((30,845,.9),(150,880,.7),(330,885,.5),(980,880,.6),(1090,850,.95),(1150,700,1.2),(5,620,1.3),(-20,450,1.8),(1110,395,1.7),(1040,360,1.1),(1180,380,2))):x,y=at(a,b);rock((x,y,-.15),s_,i,rk,(1,1,.75),4,.6)
    x,y=at(1085,330);b=MB();b.add(lathe([(0,0),(1.15,0),(.72,6.2),(.95,6.3),(.95,6.5),(0,6.5)],28),mat('#d8d4ca',.7),False)
    for i in range(3):z=.8+i*2;b.add(lathe([(1.16-.0694*z,z),(1.16-.0694*(z+1),z+1)],28),mat('#8f2420',.6),False)
    b.add(cyl(.5,.5,.8,20),em('#ffe6a0',26),False,(0,0,6.5));b.add(lathe([(.72,7.3),(0,8.0)],20),mat('#26211f',.5),False);b.obj((x,y,.8));pt((x,y-1.2,7.9),1500,'#ffdf9a',.4)
    bolt((-34,95,62),(-27,95,2),3,.3,45);bolt((30,120,75),(22,120,2),8,.3,40);pt((-27,80,25),260000,'#b8c8ff',6,.4)
    return dict(fog=('#4a5868',.012,18,0),bloom=.14,vig=.35,exp=.55,sat=.95)
def s_pustynia():
    cam_land(4.2,17,20);sky([(0,'#5a3f6a'),(.12,'#2f2a5c'),(.5,'#10143a'),(1,'#050820')],1.1,1,stars=1.1);moon(17,7.4,r=20,c='#ffeccc',s=2.2);sun(22,24,1.5,'#b8c0ff',1);area((-14,4,6),(0,2,0),500,'#ff9a50',6)
    def f(X,Y):
        d=ridge(X*.035+Y*.012,Y*.05-X*.01,3,4,.35);far=smooth(5,40,Y);return .1*fbm(X*.25,Y*.25,3,1)+.014*np.sin(X*3.2+Y*5.2+4*fbm(X*.3,Y*.3,3,2))+far*9*np.maximum(d-.25,0)
    terrain(-90,90,-8,110,.2,f,nm([(.35,'#b07a48'),(.7,'#d8a468')],6,8,.85,.3,.015,coords='World'))
    def tent(x,y,s,rz,c1='#b8442c',c2='#e8d0a0'):
        b=MB();n=16;V=[(0,0,3.1)];F=[]
        for i in range(n):a=2*pi*i/n;V+=[(1.5*math.cos(a),1.5*math.sin(a),1.9),(2.1*math.cos(a),2.1*math.sin(a),0)]
        ms=[mat(c1,.85,Sheen_Weight=.3),mat(c2,.85,Sheen_Weight=.3)]
        for i in range(n):
            if i in(11,12):b.add((np.array([V[0],V[1+2*i],V[1+2*((i+1)%n)]]),[(0,1,2)]),ms[i%2],False);continue
            j=(i+1)%n;b.add((np.array([V[0],V[1+2*i],V[1+2*j],V[2+2*i],V[2+2*j]]),[(0,1,2),(1,3,4,2)]),ms[i%2],False)
        b.obj((x,y,float(f(np.array(x),np.array(y)))-.05),(0,0,rz),s);pt((x,y,1.2*s),160*s,'#ff9a40',.2)
    tent(*at(75,290),1.2,.3);tent(*at(1085,300),1.15,-.35,'#2f5a8a');palm(*at(1140,255),6.5,rz=2);palm(*at(10,262),7.5,rz=.4);palm(*at(160,225),6,rz=2.4)
    bonfire(*at(1060,560),0,.55,260);lantern(*at(90,840),0,.8,45);lantern(*at(1040,855),0,.65,35)
    rug=MB();cs=['#8a1f24','#d8a040','#1f3a5c','#e6d2a4'];[rug.add(box(2.2-.36*i,1.3-.26*i,.02,0),mat(cs[i%4],.95,Sheen_Weight=.5),False,(0,0,.06+.006*i)) for i in range(4)];rug.obj((*at(330,850),0),(0,0,.12))
    return dict(fog=('#3f3560',.008,20,0),bloom=.2,vig=.35,exp=.75)
def s_nocne():
    cam_land(3.6,14,20);sky([(0,'#24386a'),(.2,'#101e4a'),(1,'#040818')],1.4,1.1,stars=1.8,nebula=[('#5a6ab8',3.0,.22),('#b890c8',4.5,.12)]);moon(18,10,r=20,s=2.2);sun(20,35,2.6,'#a9bcff',1)
    f=lambda X,Y:.12*fbm(X*.3,Y*.3,4,1)+smooth(10,50,Y)*4.5*(fbm(X*.045,Y*.04,4,7)+.35);terrain(-110,110,-8,120,.6,f,nm([(.3,'#16241a'),(.7,'#2a3a24')],2,6,.95,.5,coords='World'));grass((-20,20,-5.5,24),20000,.28,('#24402c','#52704a'),f)
    x,y=at(1085,470);b=MB();w=mat('#e8ecf4',.25,Coat_Weight=.5);k=mat('#1b1f2a',.5,.4);b.add(cyl(.2,.2,1.7,32),w,True,(0,0,0));b.add(cyl(.235,.235,.22,32),k,True,(0,0,1.55));b.add(cyl(.08,.08,.35,20),k,True,(0,0,-.3));b.add(cyl(.05,.05,.8,14),k,True,(.28,0,.3));b.obj((x+.55,y,1.35),(.25,-.95,0));t=MB();[t.add(tube([(0,0,1.75),(.75*math.cos(a),.75*math.sin(a),0)],.04,8),k) for a in(.5,2.6,4.7)];t.add(sph(.13,16,10),k,True,(0,0,1.8));t.obj((x,y,0))
    for i,(a,bb,h) in enumerate(((25,300,6),(110,235,6.5),(1150,215,7),(1300,200,7))):xx,yy=at(a,bb);q=tree(h,('#1f3a24','#35543a'),seed=i,n=40,ls=.17);q.location=(xx,yy,0)
    tn=MB();V=np.array([(-1,-1.3,0),(1,-1.3,0),(0,-1.3,1.5),(-1,1.3,0),(1,1.3,0),(0,1.3,1.5)],float);tn.add((V,[(0,2,5,3),(1,4,5,2),(3,5,4)]),mat('#e08a3a',.8,Emission_Color='#ff8a30',Emission_Strength=.5),False);x,y=at(60,440);tn.obj((x,y,.05),(0,0,.4),1.1);pt((x,y-.2,.6),30,'#ffa040',.2);lantern(*at(95,600),0,.75,50)
    flowers((-8,6,-5,-2),60,[('daisy','#dfe6ff','#f2d24a',.3),('daisy','#a8b4ff','#f2d24a',.28)],f);return dict(fog=('#1f2f5c',.008,20,0),bloom=.16,vig=.3,exp=1.2)
def s_kupala():
    cam_land(3.8,15,20);sky([(0,'#3a4a6e'),(.15,'#1a2a50'),(1,'#060c20')],1.1,1,stars=.8);moon(18.5,8.8,r=18,s=2);sun(20,30,.6,'#a8bcf0',2)
    sh=lambda X,Y:smooth(-1.4,.5,X*.0+(Y-(-2.4))-.0*X)
    f=lambda X,Y:.1*fbm(X*.3,Y*.3,4,1)+.12-.75*smooth(0,1.6,np.minimum(Y+3.0+.5*np.sin(X*.8),(26-Y))*.6)*smooth(-11,-9,X+(Y-2)*.75+3.5)*smooth(13,10,X-(Y-2)*.42)
    terrain(-90,90,-8,90,.3,f,nm([(.35,'#1a2612'),(.65,'#34421e')],2,7,.95,.5,coords='World'));plane(water('#0a1a2c',.03,1.2,.14,.05),90,-.12);A=lambda x,y:float(f(np.array(x),np.array(y)))<.03
    grass((-26,26,-5.4,40),17000,.34,('#274a1e','#5a7f34'),f,A)
    for i,(a,b,h) in enumerate(((30,235,7),(140,200,8),(300,180,8.5),(480,174,9),(650,173,8),(800,173,9),(960,178,8.5),(1080,192,8),(1160,205,8),(1330,190,9),(1500,200,9))):x,y=at(a,b);t=tree(h,('#1c3a20','#3c5c2c'),seed=i+2,n=44,ls=.18);t.location=(x,y,0)
    bonfire(*at(60,470),.05,.8,900);
    def wreath(x,y,z,s=1,e=20):
        b=MB();Q=[];rs=np.random.RandomState(int(abs(x*100)));g=leaf('#2f6a24','#6f9c3a')
        for i in range(150):a=rs.uniform(0,2*pi);r=.5+rs.normal(0,.05);c=np.array([r*math.cos(a),r*math.sin(a),.06+rs.rand()*.08]);d=rs.normal(0,1,3);d=d/np.linalg.norm(d)*.13;p=np.cross(d,[0,0,1])*.4;Q.append([c-d,c-p,c+d,c+p])
        b.quads(np.array(Q),g)
        for i in range(13):a=i*2*pi/13+rs.rand()*.2;c=['#ffffff','#f2c21e','#d9455c','#7a8df0','#f28fb5'][i%5];P_=[];b.add(sph(.03,8,6),mat('#f2b705',.6),True,(.5*math.cos(a),.5*math.sin(a),.2));[P_.append([np.array([.5*math.cos(a),.5*math.sin(a),.19])+np.array(v) for v in((0,0,0),(.05*math.cos(q-.4),.05*math.sin(q-.4),.02),(.1*math.cos(q),.1*math.sin(q),.03),(.05*math.cos(q+.4),.05*math.sin(q+.4),.02))]) for q in np.linspace(0,2*pi,8)[:-1]];b.quads(np.array(P_),mat(c,.6,Subsurface_Weight=.1))
        b.add(cyl(.09,.09,.24,14),waxm(),True,(0,0,.04));b.add(cyl(.2,.2,.04,16),mat('#3a2818',.9),True,(0,0,0));flame(b,0,0,.28,.7,30);b.obj((x,y,z),sc=s);pt((x,y,z+.5*s),e,(1,.55,.22),.08,.4)
    for a,b,s in((1075,430,1.1),(1010,300,1),(1110,650,1.0),(120,690,.9),(420,800,.7),(850,815,.75),(1100,815,.7),(700,200,1.2),(350,215,1.1)):x,y=at(a,b,-.1);wreath(x,y,-.12,s)
    b=MB()
    for i in range(36):b.add(sph(.02+.0015*R()*9,6,4),em('#e2ff6a',26),True,(U(-13,13),U(-4,18),U(.2,2.6)))
    b.obj();return dict(fog=('#22345c',.012,16,0),bloom=.24,vig=.35,exp=.8)
