from props import *
from sc_a import meadow,bolt
def gz(f,x,y):return float(f(np.array(x,float),np.array(y,float)))
ROCK=lambda a='#5a5a60',b='#8c8c92',s=1.2,w=True:nm([(.3,a),(.7,b)],s,9,.9,.6,.08,coords='World' if w else 'Object')
def clif(x0,x1,y0,y1,h,seed,m,fr=.09,res=.5,fx=None,amp=1.0):
    """skalna sciana: duze, zaokraglone bryly zamiast plaskiej kurtyny"""
    res=res*.7;nx=int((x1-x0)/res)+1;nz=int(h*1.15/res)+1;X,Z=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(0,h*1.15,nz));t=Z/(h*1.15)
    col=np.abs(fbm(X*fr*1.1+Z*.02,Z*fr*.22+seed,3,seed));big=fbm(X*fr*.45,Z*fr*.3,3,seed+7);d=h*.16*amp*(1.9*col**.75+1.6*big)+.55*ridge(X*fr*3.2,Z*fr*1.3,4,seed+3)+.3*fbm(X*.9,Z*.6,4,seed+4);terr=np.round(t*5+.8*fbm(X*.1,X*0+seed,3,seed+2))/5
    Y=y0-d+(.62*t+.38*terr)*(y1-y0)*1.2;top=h*(.74+.5*fbm(X*fr*.9,X*0+seed*3,4,seed+1));over=np.clip((Z-top)/(h*.28),0,1);ZZ=np.where(Z>top,top+(Z-top)*.22,Z);Y=Y+over*over*h*.75
    V=np.stack([X if fx is None else X+fx(Z),Y,ZZ-1],-1).reshape(-1,3);i=np.arange((nz-1)*nx).reshape(nz-1,nx)[:,:-1].ravel();F=np.stack([i,i+1,i+nx+1,i+nx],-1);return one((V,F.tolist()),m,smooth=True)
def ROCKM(a='#5c5a50',b='#98948a',s=1.2,mech='#5c7a2e',prog=.55):return nm([(.3,a),(.7,b)],s,9,.9,.7,.1,coords='World',snow=prog,snowc=mech)
def fall(x,y,z0,z1,w,s=1.4,rz=0,c='#eaf4ff'):
    n=40;m=40;V=[];F=[]
    for j in range(m+1):
        t=j/m
        for i in range(n+1):u=i/n-.5;V.append((u*w*(1+.35*(1-t))+.12*math.sin(u*30+t*4),-.9*(1-t)**.6-.18*abs(math.sin(u*23)),z0+(z1-z0)*t))
    for j in range(m):
        for i in range(n):k=j*(n+1)+i;F.append((k,k+1,k+n+2,k+n+1))
    o=one((np.array(V),F),fade(c,s,2,((0,.5),(.1,.95),(1,.9)),.32,2.5),(x,y,0),(0,0,rz));o.visible_shadow=False;rr(o,'woda')
    b=MB();[b.add(sph(U(.3,.9)*w*.3,12,8),halo(c,s*.35,2.2) if 0 else HZ(c,s*.28),True,(x+U(-.6,.6)*w,y-1.1+U(-.4,.4),z0+U(0,.5))) for _ in range(9)];q=b.obj();q.visible_shadow=False;return o
_hz={}
def HZ(c,s):
    if (c,s) not in _hz or _hz[(c,s)][1]!=id(K.S):_hz[(c,s)]=(halo(c,s,2.4),id(K.S))
    return _hz[(c,s)][0]
def s_shire():
    cam_land(4.2,18,20);sky([(0,'#e2f2f8'),(.15,'#a8daf2'),(.6,'#4fa0dc'),(1,'#2b78c4')],1,1.1,clouds=(.4,'#ffffff',.5));sun(-48,40,4.2,'#fff0d0')
    H_=[(-11.5,10,3.4,5.2),(9.6,12.5,3.3,5),(-21,20,4.2,7),(21,22,4.4,8),(2,30,4.6,9)]
    def f(X,Y):
        z=.1*fbm(X*.3,Y*.3,4,1)+smooth(24,70,Y)*5*(fbm(X*.04,Y*.04,3,3)+.45)
        for hx,hy,h,r in H_:z=np.maximum(z,h*np.exp(-(((X-hx)/r)**2+((Y-hy)/(r*.85))**2)*1.15)*1.0+z*.3)
        return z
    terrain(-90,90,-8,110,.35,f,nm([(.3,'#3c6a1c'),(.7,'#6d9634')],2,6,.95,.4,coords='World'));pa=lambda x,y:abs(x-(1.0+2.2*math.sin(y*.16)))<.75 and y>2
    D=[]
    for i,((hx,hy,h,r),c) in enumerate(zip(H_[:4],('#2a6a3a','#c8a020','#a8321e','#2a5a9a'))):
        x=hx+(1.2 if hx<0 else -1.2);y=hy-r*.80;z=gz(f,x,y)-.05;D.append((x,y));a=.32 if hx<0 else -.32;b=MB();st=nm([(.3,'#8a7a64'),(.7,'#b8a68a')],4,7,.9,.5,.03);w=wood('#8a5a30','#4a2c14',.6,.1)
        b.add(lathe([(1.02,-.4),(1.34,-.4),(1.34,.5),(1.02,.5)],36),st,False,(0,0,1.05),(pi/2,0,0));b.add(cyl(1.02,1.02,.14,40),mat(c,.35,Coat_Weight=.4),False,(0,.06,1.05),(pi/2,0,0));b.add(torus(1.02,.07,40,8),w,True,(0,-.1,1.05),(pi/2,0,0));[b.add(box(.03,.03,1.9),mat('#1a1410',.8),False,(q,-.09,1.05)) for q in(-.5,0,.5)];b.add(sph(.09,14,10),BRASS(),True,(0,-.18,1.05))
        for q in(-2.3,2.3):b.add(lathe([(.42,-.3),(.58,-.3),(.58,.35),(.42,.35)],28),st,False,(q,.1,1.15),(pi/2,0,0));b.add(cyl(.42,.42,.05,28),em('#ffc868',3),False,(q,.12,1.15),(pi/2,0,0));b.add(box(.04,.06,.84),w,False,(q,.04,1.15));b.add(box(.84,.06,.04),w,False,(q,.04,1.15))
        b.add(box(6.2,2.2,2.9,-.3),nm([(.3,'#3c6a1c'),(.7,'#6d9634')],2,6,.95,.4),False,(0,1.3,0));[b.add(box(1.6,.5,.12,0),st,False,(0,-.5-.45*k,.0-.0*k)) for k in range(3)];b.add(box(.5,.5,1.5,2.5),st,False,(1.2,2.0,0));b.obj((x,y,z),(0,0,a))
    grass((-26,26,-5.5,38),26000,.24,('#4f8a24','#9cc24a'),f,lambda x,y:pa(x,y) or any(abs(x-a)<2.9 and -1.4<y-b<2.2 for a,b in D))
    flowers((-20,20,-5.2,16),1700,[('daisy','#ffffff','#f2b705',.3),('daisy','#f6c431','#c8780a',.3),('poppy','#e0563a','#181008',.34),('daisy','#b58cf0','#f2d24a',.3)],f,pa)
    P=np.array([(1.0+2.2*math.sin(y*.16),y) for y in np.linspace(2,40,60)]);z=lambda x:np.array([gz(f,a,b)+.03 for a,b in x]);A=P-[.7,0];B_=P+[.7,0];MB().quads(np.stack([np.c_[A[:-1],z(A[:-1])],np.c_[B_[:-1],z(B_[:-1])],np.c_[B_[1:],z(B_[1:])],np.c_[A[1:],z(A[1:])]],1),nm([(.3,'#a88a5c'),(.7,'#cdb080')],3,6,.95,.4)).obj()
    for i,(x,y,h) in enumerate(((-15,14,6.5),(14.5,17,6),(-25,28,8),(26,30,8),(-6,38,8),(9,40,9))):t=tree(h,('#3f7a2a','#86b440'),seed=i+1,n=44,ls=.17);t.location=(x,y,gz(f,x,y)-.1)
    fe=MB();w=wood('#a08050','#6a4c28',.7,0);[fe.add(box(.12,.12,.9,0),w,False,(*at(a,b),0)) for a,b in((20,600),(75,560),(118,525))];fe.obj();return dict(fog=('#d8ecf5',.005,20,0),bloom=.05,vig=.15)
def s_rivendell():
    cam_land(4.6,17,20);sky([(0,'#ffe2b0'),(.2,'#f0c090'),(.5,'#b8b0c8'),(1,'#7a90c0')],1,1,clouds=(.3,'#ffe8cc',.5),glow=(0,12,'#ffd8a0',1.4,20));sun(-35,26,4,'#ffcf90',2);st=nm([(.3,'#cfc4ae'),(.7,'#ece4d2')],1.4,7,.6,.15,.02,coords='World')
    b=MB();[b.add(box(1.56,1.56,.2),st,False,(i*1.6,j*1.6,-.1)) for i in range(-9,10) for j in range(-5,7) if math.hypot(i*1.6*.8,j*1.6-.5)<11.5];b.obj(bevel=.03,seg=2)
    for i in range(1,4):one(torus(3.1*i,.04,120,6),mat('#b8944a',.3,.9),(-.6,1.2,.0))
    PA=[(-19,25,-1,1.2),(20.5,26,-1.2,1.2),(-9.5,45,.2,1.45),(13,47,1.2,1.5)]
    def dol(X,Y):
        u=X+7*fbm(X*.05,Y*.05,3,3);q=Y+9*fbm(X*.045,Y*.045,3,4);a=smooth(11,27,np.abs(u-1))*smooth(6,24,q);c=smooth(47,74,q);k=1-(1-a)*(1-c)
        return -9+k*(13+13*smooth(16,46,np.abs(u-1))+7*fbm(X*.045,Y*.045,3,8))+k*5*(ridge(X*.07,Y*.07,5,2)-.3)+1.1*fbm(X*.12,Y*.12,5,5)
    z=rzezba(-62,64,9.5,92,.36,dol,nm([(.3,'#8a7868'),(.7,'#cdbba4')],.5,9,.9,.7,.1,coords='World',snow=.74,snowc='#7f8a34'),3,2.4,[(a,b,c,3.6*d) for a,b,c,d in PA],1.1);f=lambda X,Y:np.vectorize(z)(X,Y);plane(water('#3a6a7a',.06,1,.3,.1),60,-8.2)
    mountains(112,50,200,2,4,nm([(.35,'#6a6a7a'),(.65,'#9a98a4')],.06,9,.9,.7,1,coords='World',snow=.6),80,1.4)
    for k,(x,y,w) in enumerate(((-27,37,2.6),(-33,30,1.8),(30,38,2.5),(37,32,1.9),(6,72,3.2),(-5,74,2.5))):kaskada(z,x,y,w,-7.9,s=.95,seed=k)
    T3=[tree(5.5,c,'#5a4a3c',4,k+3,30,.2) for k,c in enumerate((('#d9741a','#f0a838'),('#c8a52a','#f0d060'),('#b8501c','#e0802c')))];[setattr(t,'location',(0,-60,-20)) for t in T3];rs=random.Random(7);nn=0
    for _ in range(900):
        x,y=rs.uniform(-42,44),rs.uniform(15,72);h=z(x,y);g=math.hypot(z(x+.8,y)-z(x-.8,y),z(x,y+.8)-z(x,y-.8))/1.6
        if h<-7.6 or g>1.45 or any(math.hypot(x-a,y-b)<4.1*d for a,b,_c,d in PA) or (abs(x)<13 and y<24):continue
        inst(T3[rs.randrange(3)],(x,y,h-.15),rs.uniform(0,6.28),rs.uniform(.5,.95));nn+=1
        if nn>120:break
    wm=mat('#f2ecdf',.4,Coat_Weight=.2);rf=nm([(.3,'#5a7a86'),(.7,'#84a4ac')],6,4,.5,.3)
    def pav(x,y,z,s=1,n=6):
        b=MB();b.add(lathe([(0,0),(3.0,0),(3.0,.35),(0,.35)],n*2),wm,False)
        for i in range(n):
            a=2*pi*i/n+.5;a2=2*pi*(i+1)/n+.5;p=(2.5*math.cos(a),2.5*math.sin(a));q=(2.5*math.cos(a2),2.5*math.sin(a2));b.add(lathe(pro([(.2,.35),(.15,.6),(.12,2.2),(.13,3.2),(.22,3.5)],4),12),wm,True,(*p,0));P=[(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,3.0+1.5*math.sin(pi*t)**.65) for t in np.linspace(0,1,14)];b.add(tube(P,.09,7),wm)
        b.add(lathe(pro([(3.1,4.4),(2.6,4.8),(1.5,5.8),(.5,7.2),(.08,8.6),(0,9.2)],6),n*4),rf);b.add(torus(3.05,.1,40,7),GOLD(),True,(0,0,4.42));b.obj((x,y,z),sc=s);pt((x,y,z+2.2*s),160*s*s,'#ffcf80',.4,.2)
    pav(*at(52,395),0,.95);pav(*at(1096,395),0,.95);[pav(*p) for p in PA]
    br=MB();P=[(x,27+0*x,1.2+2.2*math.cos((x-1)/14*pi/2)) for x in np.linspace(-13,15,30)];br.add(tube(P,.35,8),wm);[br.add(tube([(p[0],27,p[2]),(p[0],27,p[2]+.9)],.06,6),wm) for p in P[::2]];br.add(tube([(a,b_,c+.95) for a,b_,c in P],.07,6),wm);br.obj()
    for i,(x,y,h) in enumerate(((-14,17,7),(14,17,7.5),(-26,21,8),(27,21,8))):t=tree(h,(('#d9741a','#f0a838'),('#c8a52a','#f0d060'),('#b8501c','#e0802c'))[i%3],'#5a4a3c',4,i+2,46,.17);t.location=(x,y,gz(f,x,y)-.2)
    for a,b in((60,850),(1080,845)):lantern(*at(a,b),0,.75,45,m=mat('#d8cdb0',.4,.3));petals((-13,13,-5.3,12),420,('#d9741a','#f0c048'),.085,.012);return dict(fog=('#f0d0a0',.003,20,0),bloom=.09,vig=.22,exp=-.05,sat=1.12)
def cobble(a='#3a3a40',b='#62626a',rr=(.25,.7),x=20,y0=-6,y1=26):
    m=nm([(.3,a),(.7,b)],1.2,6,.6,.3,.02,rr=rr,coords='World');B=[];rs=np.random.RandomState(4);o=one(rockvf(2,2,.12,(1,.8,.34)),m,(0,-70,-9));P=[]
    for j,y in enumerate(np.arange(y0,y1,.52)):
        for i,xx in enumerate(np.arange(-x-max(0,y)*.5,x+max(0,y)*.5,.62)):P.append((xx+(j%2)*.31+rs.uniform(-.05,.05),y+rs.uniform(-.05,.05),-.1,.36*rs.uniform(.86,1.06)))
    scatter(o,P);plane(mat('#1c1c20',.95),80,-.08)
def s_bree():
    cam_land(3.8,16,20);sky([(0,'#2a3350'),(.2,'#161d38'),(1,'#060a18')],1,1,stars=.8,clouds=(.35,'#1c2440',.7));sun(25,38,.7,'#a0b4e8',2);cobble();T_=('#d8c8a4','#c8b48c','#d0c0a0','#b8a684')
    for i,(x,y,rz,w,h,fl) in enumerate(((-15.5,7,1.05,6,6,2),(-14.5,15.5,.9,6,6.5,2),(13,9.5,-1.05,6,6,2),(13.5,17.5,-.9,6,6.4,2),(-7.5,25,.2,7,6.8,2),(1,28,0,7,6,2),(9,26,-.2,6.5,7,2),(-24,24,.5,7,6,2),(25,26,-.5,7,6,2),(24,12,-.9,6,6,2))):o=house(w,5,h,3.6,T_[i%4],RC(['#4a2a20','#3a2c28','#5a3424']),3,.72,'#33200f',True,False,fl) if 0 else house(w,5,h,3.6,T_[i%4],RC(['#4a2a20','#3a2c28','#5a3424']),3,.72,'#33200f',False,fl,'#ffb050',5);o.location=(x,y,0);o.rotation_euler=(0,0,rz)
    def post(x,y,s=1,sign=None):
        b=MB();w=wood('#4a3018','#241408',.7,0);b.add(box(.16,.16,3.2,0),w,False);b.add(box(1.0,.12,.12,3.0),w,False,(.42,0,0));b.obj((x,y,0),sc=s);lantern(x+.78*s,y,2.05*s,.75*s,110)
        if sign:b=MB();b.add(box(1.2,.1,.8),wood('#6a4020','#3a200e',.6,.1),False);b.add(box(1.28,.14,.08),BRASS(),False,(0,0,.4));b.obj((x-.75*s,y,2.2*s),sc=s);one(MB and sph(.16,16,8,.5),GOLD(),(x-.75*s,y-.08,2.25*s));b=MB();b.add(box(1.5,.1,.1),w,False);b.obj((x-.7*s,y,2.95*s),sc=s)
    post(*at(70,560),1,True);post(*at(1062,560),1);post(*at(150,330),1);post(*at(980,320),1)
    def barrel(x,y,s=1,z=0):b=MB();b.add(lathe(pro([(0,0),(.42,0),(.52,.5),(.42,1.0),(.38,1.0),(.38,.95),(0,.95)],5),28),wood('#7a4e28','#3e2410',.55,.1,(6,6,.6)));[b.add(torus(q[0],.025,28,6),STEEL('#5a5a60',.5),True,(0,0,q[1])) for q in((.455,.16),(.51,.4),(.51,.62),(.455,.86))];b.obj((x,y,z),(0,0,U(0,6)),s)
    barrel(*at(52,850),.62);barrel(*at(105,838),.62);barrel(*at(1090,845),.62);barrel(*at(1104,660),.9);barrel(*at(38,680),.9);mug2(*at(1015,862),.4);lantern(*at(150,862),0,.6,35);lantern(*at(960,866),0,.5,25);return dict(fog=('#262e4a',.012,14,0),bloom=.2,vig=.3,exp=1.1)
def mug2(x,y,s=1):b=MB();w=wood('#8a5a30','#4a2c14',.6,.1,(5,5,.6));b.add(lathe(pro([(0,0),(.4,0),(.42,.5),(.38,1.0),(.33,1.0),(.33,.8),(0,.8)],5),26),w);[b.add(torus(.42,.03,26,6),STEEL('#6a6a70',.4),True,(0,0,q)) for q in(.18,.78)];b.add(tube(spl([(.4,0,.75),(.7,0,.75),(.7,0,.25),(.4,0,.25)],6),.06,8),w);b.add(sph(.34,20,10,.45),mat('#f6eeda',.8),True,(0,0,.95));b.obj((x,y,0),sc=s)
def s_lorien():
    cam_land(3.6,14,20);sky([(0,'#3a5a6a'),(.3,'#1a3248'),(1,'#081220')],1,.9,stars=.6);f=lambda X,Y:.14*fbm(X*.3,Y*.3,5,1);terrain(-70,70,-8,80,.35,f,nm([(.35,'#1c2c24'),(.65,'#3a4c30')],2,7,.95,.5,coords='World'));grass((-18,18,-5.4,20),11000,.2,('#2c4a34','#5c8054'),f);bark=nm([(.3,'#9aa4ac'),(.7,'#d4dce0')],1.2,8,.55,.35,.05,stretch=(1,1,.25))
    L_=MB();g=leaf('#e0a820','#f8d860',.5)
    def mal(x,y,r,h=34):
        b=MB();n=9
        pr=[(r*2.1,0),(r*1.45,.6),(r*1.12,1.8),(r,5),(r*.85,14),(r*.6,h)];b.add(lathe(pro(pr,6),28),bark)
        for i in range(n):a=2*pi*i/n+U(-.2,.2);b.add(tube(spl([(r*.9*math.cos(a),r*.9*math.sin(a),1.6),(r*1.6*math.cos(a),r*1.6*math.sin(a),.45),(r*2.9*math.cos(a+.15),r*2.9*math.sin(a+.15),-.12)],6),[r*.34*(1-.5*k/13) for k in range(13)],8),bark)
        for i in range(6):
            a=U(0,6.28);z=U(4.6,11);P=spl([(r*.7*math.cos(a),r*.7*math.sin(a),z),((r+2)*math.cos(a),(r+2)*math.sin(a),z+1.2),((r+5)*math.cos(a+.2),(r+5)*math.sin(a+.2),z+1.4)],6);b.add(tube(P,[.28*r*(1-.8*k/len(P)) for k in range(len(P))],7),bark);e=np.array(P[-1]);N=260;c=e+np.random.normal(0,1,(N,3))*[2.0,2.0,.8]+[x,y,0];D,u,v=basis(np.random.normal(0,1,(N,3)));s=.2;L_.quads(np.stack([c-u*s*.5,c-v*s,c+u*s*.5,c+v*s],1),g)
        b.obj((x,y,0))
        if r>.8:
            for k in range(16):a=-pi/2+(k-8)*.3;z=1.8+k*.42;one(box(.5,.9,.08),mat('#c8ccc4',.5),((x+(r+.35)*math.cos(a)),y+(r+.35)*math.sin(a),z),(0,0,a)) if abs(k-8)<7 else None
    for i,(a,b,r) in enumerate(((8,400,1.0),(118,290,.95),(255,215,.9),(430,190,.9),(640,180,.8),(830,190,.9),(985,262,.95),(1102,350,1.05),(1240,250,.95),(1430,240,1),(330,172,.8),(730,170,.8))):mal(*at(a,b),r)
    for i in range(26):mal(U(-50,50),U(32,60),U(.6,.9),34) if i<14 else None
    rr(L_.obj(),'drzewo');petals((-13,13,-5.4,16),900,('#e0a820','#f8d860'),.08,.02,f,.03)
    for a,b,z in((60,430,3.2),(150,300,4),(1060,420,3.4),(1120,330,4.4),(960,280,3.6),(230,240,4.6),(560,230,4),(40,520,2.6),(1095,560,2.4)):
        x,y=at(a,b);c='#9ad8ff';q=MB();q.add(lathe(pro([(0,0),(.14,.06),(.2,.24),(.12,.42),(0,.5)],5),14),em(c,9));q.add(tube([(0,0,.5),(0,0,3)],.008,4),STEEL());q.obj((x,y,z));pt((x,y-.3,z+.2),150,c,.3)
    for a,b in((55,850),(110,866),(1080,846),(1020,866),(560,866)):x,y=at(a,b);q=MB();[q.add(lathe(pro([(0,0),(.012,0),(.01,.16+.03*j),(0,.18+.03*j)],3),5),leaf('#4a7a4a'),True,(.06*math.cos(j*2),.06*math.sin(j*2),0)) for j in range(5)];[q.add(star2(.07),mat('#f6fbff',.5,Emission_Color='#d0ecff',Emission_Strength=1.4),False,(.06*math.cos(j*2),.06*math.sin(j*2),.2+.03*j)) for j in range(5)];q.obj((x,y,0),sc=1.5)
    area((0,10,14),(0,10,0),2600,'#ffcf70',16);area((-9,0,7),(-6,10,2),500,'#ffd890',5);return dict(fog=('#3c5458',.014,16,0),bloom=.22,vig=.28,exp=.95)
def star2(r):return prism([((r if i%2==0 else r*.4)*math.sin(i*pi/6),(r if i%2==0 else r*.4)*math.cos(i*pi/6)) for i in range(12)],.01)
def s_moria():
    cam_land(4.4,15,20);daylight0(.03,'#4a5a8a');st=nm([(.3,'#23252c'),(.7,'#4a4d58')],1,9,.45,.4,.04,coords='World',rr=(.2,.6));b=MB();[b.add(box(2.14,2.14,.2),st,False,(i*2.2,j*2.2,-.1)) for i in range(-12,13) for j in range(-4,30)];b.obj(bevel=.03,seg=2);ps=nm([(.3,'#2c2e36'),(.7,'#5c5f6a')],.9,9,.7,.4,.05)
    def pil(x,y,r=1.1,h=17):b=MB();b.add(box(3.4*r,3.4*r,.5,0),ps,False);b.add(box(2.8*r,2.8*r,.6,.5),ps,False);b.add(box(2.4*r,2.4*r,.5,1.1),ps,False);b.add(cyl(1.05*r,.98*r,h,8),ps,False,(0,0,1.6),(0,0,pi/8));[b.add(box(2.3*r,2.3*r,.3,z),ps,False) for z in(5.4,10.4)];[b.add(box((2.3+.5*k)*r,(2.3+.5*k)*r,.6,h-1.8+.6*k),ps,False) for k in range(4)];b.obj((x,y,0),bevel=.05,seg=2)
    for j in range(8):
        for s in(-1,1):pil(s*(10.6),5+j*8.2);pil(s*(19.5),5+j*8.2)
    for j in range(8):
        for s in(-1,1):
            x,y=s*10.6,5+j*8.2
            if j<5:q=MB();q.add(lathe(pro([(0,0),(.1,.1),(.3,.5),(.34,.6),(0,.5)],4),14),STEEL('#3a3430',.5));q.obj((x-s*1.6,y-1.4,3.4));bonfire(x-s*1.6,y-1.5,3.75,.42,420,False,7)
    one(box(60,.5,20,0),ps,(0,70,0),smooth=False);fire=area((0,66,2),(0,40,6),13000,'#ff5a18',14);q=one(quad(26,9),fade([(0,(1,.5,.1)),(1,(.8,.08,.01))],3.0,1,((0,1),(.5,.5),(1,0)),.4,.25),(0,66,0),(pi/2,0,0));q.visible_shadow=False
    for a,b_,s in((55,852,.6),(1085,846,.55),(1010,866,.3),(140,868,.3),(1110,640,.8),(30,640,.7)):rock((*at(a,b_),0),s,int(a),ps,(1,.9,.7),3,.5)
    def chest(x,y,rz,s=1):b=MB();w=wood('#5a3418','#2a1608',.6,.1);b.add(box(1.3,.8,.6,0),w,False);b.add(lathe([(.4,-.65),(.4,.65)],20),w,False,(0,0,.6),(0,pi/2,0));[b.add(box(.1,.86,.64,0),BRASS(),False,(q,0,0)) for q in(-.5,0,.5)];b.obj((x,y,0),(0,0,rz),s);[coin(x+U(-.9,.9),y-.6+U(-.5,.1),.09,'#f0c05a') for _ in range(16)]
    chest(*at(1080,700),-.4,.9);area((0,-5,9),(0,4,0),220,'#7a90d8',8);area((-6,0,8),(0,3,0),160,'#ffb070',4);return dict(fog=('#3a1c10',.012,18,0),bloom=.2,vig=.38,exp=1.0)
def daylight0(w,c):
    wd=bpy.data.worlds.new('w');K.S.world=wd;wd.use_nodes=True;g=next(n for n in wd.node_tree.nodes if n.type=='BACKGROUND');g.inputs[0].default_value=(*col(c),1);g.inputs[1].default_value=w
def lavamat(th=.5,s=9,sc=.22):
    m=bpy.data.materials.new('lv');m.use_nodes=True;t=m.node_tree;b=K._bsdf(m);N=t.nodes.new;L=t.links.new;g=N('ShaderNodeNewGeometry');v=N('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=sc;n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.5;n.inputs['Detail'].default_value=6;a=N('ShaderNodeVectorMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=(2.6,2.6,0);L(n.outputs['Color'],a.inputs[0]);L(g.outputs['Position'],a.inputs[2]);L(g.outputs['Position'],n.inputs['Vector']);L(a.outputs[0],v.inputs['Vector']);r=ramp(t,[(0,(1,.42,.07)),(.010,(1,.15,.01)),(.024,(.08,.006,0)),(.045,(0,0,0))]);L(v.outputs['Distance'],r.inputs[0]);L(r.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=s*.3;m['ruch']='woda'
    n2=N('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=2;n2.inputs['Detail'].default_value=9;L(g.outputs['Position'],n2.inputs['Vector']);r2=ramp(t,[(.3,'#120c0b'),(.7,'#332623')]);L(n2.outputs[0],r2.inputs[0]);L(r2.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85;bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=.08;L(n2.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);return m
def s_mordor():
    cam_land(4.2,15,20);sky([(0,'#7a2a10'),(.12,'#3a140e'),(1,'#0c0606')],.9,1,clouds=[(.7,'#1a0c0a',.8),(.3,'#5a1e10',1.4)],glow=(-6,9,'#ff5a18',2.2,40));f=lambda X,Y:.2*fbm(X*.4,Y*.4,6,1)+smooth(18,50,Y)*3*(ridge(X*.05,Y*.05,5,3)+.3);terrain(-90,90,-8,100,.25,f,lavamat());ro=nm([(.3,'#1a1211'),(.7,'#40302c')],1.5,9,.9,.7,.08)
    def vol(X,Y):d=np.hypot(X+22,(Y-165));return np.maximum(0,52*np.exp(-d/30)*(1+.18*ridge(np.arctan2(Y-165,X+22)*4,d*.04,5,3))-2)*(d>5)+(d<=5)*40
    terrain(-140,100,90,250,1.6,vol,nm([(.3,'#140d0c'),(.7,'#3a2824')],.1,9,.95,.7,1,coords='World'),False);lv=MB()
    for k,a in enumerate((-1.2,-1.55,-1.95)):
        P=[]
        for d in np.linspace(5,70,50):aa=a+.12*math.sin(d*.16+k*2);x,y=-22+d*math.cos(aa),165+d*math.sin(aa);P.append((x,y,gz(vol,x,y)+.3))
        lv.add(tube(P,[1.3*(.35+.65*R()) for _ in P],6),em((1,.2,.02),14))
    o=rr(lv.obj(),'woda');o.visible_shadow=False;h=ball((-22,168,52),30,halo('#ff5a14',2.2,2.6));h.visible_shadow=False;pt((-22,150,60),300000,'#ff5a18',8,.2)
    def spire(x,y,s):b=MB();m=mat('#0c0a0c',.6);b.add(lathe([(3.4,0),(2.4,3),(2.0,14),(2.7,15),(2.4,16),(1.5,17),(1.2,27),(1.8,28),(.9,29),(.5,36),(0,38)],7),m,False);[b.add(lathe([(.5,0),(.25,4),(0,7)],5),m,False,(2.2*math.cos(a),2.2*math.sin(a),15),(.2*math.sin(a)*-1,.2*math.cos(a),0)) for a in np.linspace(0,2*pi,7)[:-1]];[b.add(box(.35,.2,.9),em('#ff5a18',8),False,(1.9*math.sin(q),-1.9*math.cos(q),6+i*3.2)) for i,q in enumerate((-.3,.25,-.1,.35))];b.obj((x,y,-1),sc=s)
    spire(25.5,62,.82);spire(-52,90,.7);spire(50,100,.9)
    for i,(a,b,s) in enumerate(((45,850,.75),(150,872,.4),(1090,846,.7),(1000,868,.34),(20,560,1.2),(1115,540,1.1),(90,360,1.6),(1060,350,1.5),(480,870,.25),(760,870,.28))):rock((*at(a,b),-.05),s,i,ro,(.8,.8,1.5),3,.6)
    area((0,8,10),(0,4,0),700,'#ff8a58',10);return dict(fog=('#4a1a0e',.006,20,0),bloom=.16,vig=.36,exp=.55)
def s_rohan():
    cam_land(4.0,17,20);sky([(0,'#f6ecd4'),(.15,'#c8dcea'),(.6,'#6aa0d4'),(1,'#3a74b8')],1,1.1,clouds=(.45,'#ffffff',.45));sun(-40,30,4.4,'#ffe6b8');H_=lambda X,Y:7.5*np.exp(-(((X-15.5)/9)**2+((Y-38)/8)**2));f=lambda X,Y:.1*fbm(X*.3,Y*.3,4,1)+smooth(14,60,Y)*3.2*(fbm(X*.04,Y*.04,3,3)+.4)+H_(X,Y);terrain(-110,110,-8,130,.7,f,nm([(.3,'#6a5c28'),(.7,'#a89648')],2,6,.95,.4,coords='World'));grass((-28,28,-5.5,44),30000,.36,('#8a7a30','#d8c468'),f,bend=1.0);mountains(120,50,230,1.8,7,nm([(.35,'#3c4658'),(.65,'#667084')],.06,10,.9,.8,1,coords='World',snow=.66),90,1.5)
    th=nm([(.3,'#a8842c'),(.7,'#e0bc58')],3,8,.9,.7,.05,stretch=(8,1,1));w=wood('#7a4a24','#3e2210',.6,.1)
    def hall(x,y,s,rz=0):
        z=gz(f,x,y);b=MB();b.add(box(9,5,2.6,-1),w,False);V=[(-5.2,-3.3,1.4),(5.2,-3.3,1.4),(5.2,3.3,1.4),(-5.2,3.3,1.4),(-5.4,0,5.2),(5.4,0,5.2)];V+=[(a,c,d+.3) for a,c,d in V];b.add((np.array(V),[(6,7,11,10),(8,9,10,11),(0,1,7,6),(2,3,9,8),(0,4,5,1),(2,5,4,3),(1,5,11,7),(2,8,11,5),(0,6,10,4),(3,4,10,9)]),th,False);[b.add((np.array([(q*4.5,-2.5,1.5),(q*4.5,2.5,1.5),(q*4.5,0,4.6)]),[(0,1,2)]),w,False) for q in(-1,1)]
        for q in(-1,1):
            for r_ in(-1,1):b.add(tube([(q*5.35,0,5.3),(q*5.6,r_*.9,6.4),(q*5.8,r_*1.0,6.9)],[.12,.1,.04],7),GOLD())
        [b.add(cyl(.18,.18,2.6,10),GOLD(),True,(q,-2.9,-1)) for q in np.linspace(-4.2,4.2,6)];[b.add(box(.6,.1,.9,0),em('#ffc060',3),False,(q,-2.52,0)) for q in(-2.6,0,2.6)];b.obj((x,y,z+.6),(0,0,rz),s)
    hall(15.5,38,1.0,.25);[hall(x,y,s,r) for x,y,s,r in((10.5,31,.4,.6),(20.5,32,.42,-.3),(8.5,36,.36,.9),(23,38,.4,-.5))]
    def banner(x,y,c,s=1,rz=0):
        b=MB();b.add(cyl(.045,.035,4.2,10),w);b.add(sph(.1,14,10),GOLD(),True,(0,0,4.25));n=16;V=[];F=[]
        for i in range(n+1):
            for j in range(7):u=i/n;V.append((.05+u*1.9,.16*math.sin(u*7+j*.35)*u,4.05-j*.2*(1-.15*u)-.12*u))
        for i in range(n):
            for j in range(6):F.append((i*7+j,(i+1)*7+j,(i+1)*7+j+1,i*7+j+1))
        b.add((np.array(V),F),mat(c,.8,Sheen_Weight=.4));b.add(cyl(.28,.28,.02,24),mat('#f0ead8',.7),False,(.95,-.02,3.4),(pi/2,0,0));b.obj((x,y,0),(0,0,rz),s)
    banner(*at(48,520),'#2a6a3a',1.05,.15);banner(*at(1050,470),'#2a6a3a',1.0,.1);banner(*at(140,330),'#2a6a3a',1)
    for i,(a,b,s) in enumerate(((50,856,.35),(1085,850,.4),(1010,868,.2),(1115,640,.5))):rock((*at(a,b),0),s,i,ROCK('#6a6660','#a09a90'),(1,.9,.7),4,.5)
    flowers((-10,8,-5.2,4),260,[('daisy','#ffffff','#f2b705',.36)],f);return dict(fog=('#d8dce0',.0016,30,0),bloom=.06,vig=.17)
def s_gondor():
    cam_land(4.4,16,20);sky([(0,'#ffd8b0'),(.15,'#e0b0b8'),(.5,'#8a90c8'),(1,'#4a5aa0')],1,1,clouds=(.35,'#ffe4d0',.5),glow=(-40,8,'#ffc890',1.6,14));sun(-52,24,4.2,'#ffd8ac',2);st=nm([(.35,'#c8c8d0'),(.65,'#eeeef2')],.8,8,.35,.12,.02,coords='World',rr=(.15,.5));b=MB();[b.add(box(2.16,2.16,.2),st,False,(i*2.2,j*2.2,-.1)) for i in range(-9,10) for j in range(-4,7)];b.obj(bevel=.03,seg=2);W=nm([(.3,'#c8c4bc'),(.7,'#f4f1ea')],.5,8,.7,.25,.05)
    mountains(95,64,240,1.8,11,nm([(.35,'#2c2e44'),(.65,'#565874')],.06,10,.9,.8,1,coords='World',snow=.72),90,1.5,None,-9);terrain(-160,160,18,100,2,lambda X,Y:-7+fbm(X*.04,Y*.04,4,2)*3,nm([(.35,'#6a6a44'),(.65,'#98945e')],.2,8,.95,.5,coords='World'))
    def city(x,y,s):
        b=MB();n=7
        for k in range(n):
            r=15-1.95*k;z=k*2.5;b.add(lathe([(0,z+2.5),(r-.5,z+2.5),(r-.5,z+2.9),(r,z+2.9),(r,z),(0,z)][::-1],64),W,False);[b.add(box(.3,.35,.4,z+2.9),W,False,((r-.1)*math.cos(a),(r-.1)*math.sin(a),0),(0,0,a)) for a in np.linspace(-pi,0,int(r*3.2))]
            for i in range(int(30-2.6*k)):a=U(-pi,0);q=r-U(.9,1.7);h=U(.7,1.7);w=U(.5,.9);b.add(box(w,w,h,z+2.5),W,False,(q*math.cos(a),q*math.sin(a),0),(0,0,a));b.add(lathe([(w*.75,0),(0,w*.8)],4),mat('#6a7a92',.6),False,(q*math.cos(a),q*math.sin(a),z+2.5+h),(0,0,a+pi/4));b.add(box(.16,.05,.22),em('#ffd080',5),False,((q+w*.52)*math.cos(a),(q+w*.52)*math.sin(a),z+3.0),(0,0,a+pi/2)) if R()<.6 else None
            for i in range(5):a=U(-pi+.2,-.2);b.add(cyl(.55,.5,4.2,14),W,False,(r*math.cos(a),r*math.sin(a),z));b.add(lathe([(.7,0),(0,1.3)],14),mat('#6a7a92',.6),False,(r*math.cos(a),r*math.sin(a),z+4.2))
        V,F=prism([(0,-15.6),(1.4,-13.5),(1.8,4),(-1.8,4),(-1.4,-13.5)],17,0);b.add((V,F),W,False);b.add(lathe([(1.3,17.5),(1.0,20),(.85,27),(1.15,27.6),(1.1,28.4),(.7,28.6),(.5,31),(0,34)],20),W,False);b.obj((x,y,-7),sc=s)
    city(22,60,1.0);city(30,58,.96) if 0 else None
    def tre(x,y,s=1):t=tree(4.2,('#ffffff','#f0f0fa'),'#d8d4cc',4,3,40,.1);t.location=(x,y,0);t.scale=(s,)*3;b=MB();b.add(lathe([(1.4,0),(1.4,.45),(1.2,.45),(1.2,.25),(0,.25)],40),W,False);b.obj((x,y,0))
    tre(*at(62,470),1.15)
    for a,b_ in((1092,520),(125,330),(1150,330)):
        x,y=at(a,b_);q=MB();q.add(cyl(.05,.04,4.6,10),STEEL());q.add(sph(.1,14,10),GOLD(),True,(0,0,4.65));n=14;V=[];F=[]
        for i in range(n+1):
            for j in range(8):u=i/n;V.append((.05+u*1.5,.14*math.sin(u*7+j*.3)*u,4.45-j*.24-.08*u))
        for i in range(n):
            for j in range(7):F.append((i*8+j,(i+1)*8+j,(i+1)*8+j+1,i*8+j+1))
        q.add((np.array(V),F),mat('#15171f',.8,Sheen_Weight=.4));kl=lambda u,v,e=-.035:(.05+u*1.5,.14*math.sin(u*7+v/.24*.3)*u+e,4.45-v-.08*u)
        for L_ in([(.5,1.45),(.49,1.2),(.5,.95),(.5,.6)],[(.49,1.1),(.40,.9),(.31,.8),(.25,.62)],[(.5,1.1),(.6,.9),(.69,.8),(.75,.62)],[(.5,.9),(.43,.7),(.40,.45)],[(.5,.9),(.57,.7),(.60,.45)],[(.5,1.45),(.42,1.53)],[(.5,1.45),(.58,1.53)]):
            for e in(-.035,.035):q.add(tube([kl(u,v,e) for u,v in L_],.022,6),mat('#f4f4fa',.5))
        for u,v in((.25,.58),(.75,.58),(.40,.4),(.60,.4),(.5,.53),(.33,.74),(.67,.74)):
            for e in(-.035,.035):q.add(sph(.05,10,6,.9),mat('#f4f4fa',.5),True,kl(u,v,e))
        rr(q.obj((x,y,0)),'tkanina')
    bl=MB();[bl.add(lathe(pro([(0,0),(.2,0),(.1,.1),(.17,.45),(.09,.75),(.16,.85),(0,.9)],4),14),W,True,(x,12.6,0)) for x in np.arange(-22,23,.75)];bl.add(box(46,.4,.16,.9),W,False,(0,12.6,0));bl.obj()
    for a,b_ in((55,852),(1090,850)):x,y=at(a,b_);q=MB();q.add(lathe(pro([(0,0),(.3,0),(.14,.12),(.36,.5),(.42,.56),(.3,.5),(0,.45)],5),26),W);q.obj((x,y,0),sc=.8);t=tuft(.35,60,('#4a7a3a','#8ab45a'),.015,.2);t.location=(x,y,.36);[setattr(fl,'location',(x+U(-.2,.2),y+U(-.2,.2),.32)) for fl in [flower('daisy','#ffffff','#f2d24a',.26) for _ in range(5)]]
    return dict(fog=('#d8b0b8',.0012,30,0),bloom=.08,vig=.22,exp=-.15)
def s_ithilien():
    cam_land(4.0,17,20);sky([(0,'#eaf4ea'),(.2,'#b8dce8'),(1,'#4f98d0')],1,1.05,clouds=(.35,'#ffffff',.5));sun(-40,38,4.2,'#fff0c8',1.5);pond=lambda X,Y:smooth(1.15,.8,np.hypot((X-7.6)/4.6,(Y-9.0)/5.4));st=lambda X,Y:smooth(1.1,.5,np.abs(X-(6.2-.2*(Y-3)-.5*np.sin(Y*.9))))*smooth(6,4,Y);f=lambda X,Y:.12*fbm(X*.3,Y*.3,4,1)-.75*np.maximum(pond(X,Y),st(X,Y)*.7)+smooth(18,60,Y)*3*(fbm(X*.05,Y*.05,3,3)+.4);A=lambda x,y:max(float(pond(np.array(x),np.array(y))),float(st(np.array(x),np.array(y))))>.15
    terrain(-90,90,-8,110,.25,f,nm([(.3,'#35601c'),(.7,'#628a30')],2,6,.95,.4,coords='World'));plane(water('#1c5a5a',.04,1.4,.25,.05),30,-.28);grass((-24,24,-5.5,34),24000,.26,('#3f7a24','#8ab844'),f,A);flowers((-18,18,-5.2,18),2300,[('daisy','#ffffff','#f2b705',.3),('crocus','#7a6af0','#f2d24a',.24),('daisy','#f6c431','#c8780a',.28),('poppy','#e8487a','#f6e07a',.32)],f,A)
    ro=ROCKM('#5c5a50','#a09c90',.8,'#5f8a2e',.5);rs=random.Random(5)
    for k in range(74):
        t=k/74;x=2.2+21*rs.random();h_=6.2*math.sin(min(1,max(0,(x-1.2)/6))*pi/2)*(1-.25*max(0,(x-15)/8));z=h_*rs.random();s=rs.uniform(1.1,2.3)
        if abs(x-9.2)<2.0 and z>.8:z=rs.uniform(0,1);
        rock((x,16.8+z*.42+rs.uniform(-.5,.9)+(1.6 if abs(x-9.2)<1.9 else 0),z-.3),s,k%12,ro,(1.15,.95,.8),4,.4)
    for x,s in((7.0,1.7),(11.6,1.8),(8.6,1.5),(10.1,1.5)):rock((x,17.6,5.3),s,int(x),ro,(1.2,1,.6),4,.35)
    fall(9.2,15.6,-.2,5.6,1.9,1.0);fall(11.1,15.5,-.2,4.6,.7,.9)
    for k in range(9):xx=3.2+2.3*k;t=tree(U(2.6,4.2),('#3f7a2a','#86b440'),seed=k+40,n=40,ls=.15);t.location=(xx,18.6+U(0,1.5),5.0+U(-.6,.6))
    for k in range(34):a=U(0,2*pi);rock((7.6+4.7*math.cos(a)*U(.95,1.1),9+5.5*math.sin(a)*U(.95,1.1),-.15),U(.18,.6),k%9,ro,(1,.9,.7),3,.5)
    def col_(x,y,h,rz=0,fallen=False):
        b=MB();m=nm([(.35,'#b8b2a0'),(.65,'#e0dac8')],1.4,8,.8,.4,.04);V=[];n=40;b.add(box(1.2,1.2,.25,0),m,False);pr=lambda z:.42*(1-.12*z/h);K_=10
        for j in range(K_+1):z=h*j/K_;V+=[((pr(z)-(.04 if i%2 else 0))*math.cos(2*pi*i/n),(pr(z)-(.04 if i%2 else 0))*math.sin(2*pi*i/n),z+.25+(0 if j<K_ else .3*math.sin(i*.5))) for i in range(n)]
        F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(K_) for i in range(n)]+[tuple(range(K_*n,K_*n+n))];b.add((np.array(V),F),m,False);b.add(torus(.46,.1,36,8),m,True,(0,0,.32));o=b.obj((x,y,gz(f,x,y)),(0,0,rz));
        if fallen:o.rotation_euler=(pi/2*.97,0,rz);o.location.z+=.4
    col_(*at(55,470),4.2);col_(*at(130,330),5);col_(*at(20,330),3.2);col_(*at(160,870),2.2,1.2,True)
    for i,(a,b,h) in enumerate(((5,300,7),(170,230,8),(330,190,9),(520,178,9),(700,176,8.5),(1165,230,8),(1300,210,9),(1480,230,9),(880,178,9),(1010,185,9))):x,y=at(a,b);t=tree(h,('#2f6a2a','#79a83c'),seed=i+1,n=46,ls=.17);t.location=(x,y+(6 if a>800 else 0),gz(f,x,y))
    return dict(fog=('#dceee0',.005,18,0),bloom=.06,vig=.17)
def s_przystanie():
    cam_land(4.2,15,20);sky([(0,'#ffc890'),(.08,'#f0a0a0'),(.3,'#8a78b8'),(1,'#2c3a78')],1,1,clouds=(.4,'#f8b8a8',.55),glow=(4,3,'#ffd8a0',2.6,60));sun(4,11,3.2,'#ffc088',2);w=woda([(.3,'#2a3a5a'),(.7,'#3a4a6a')],.2,4,.06,.35,.1,0,(1,2.8,1),0,1.0,coords='World',Specular_IOR_Level=.7);plane(w,900,-.9);st=nm([(.35,'#8a8c98'),(.65,'#b8bac4')],1,8,.55,.25,.03,coords='World',rr=(.25,.6));b=MB();[b.add(box(1.96,1.96,.9),st,False,(i*2.0,j*2.0,-.45)) for i in range(-9,10) for j in range(-4,5)];b.obj(bevel=.04,seg=2)
    ro=ROCKM('#4a4a5c','#8a8a9e',.4,'#6a6a58',.62);
    def lad(X,Y):
        u=X+6*fbm(X*.05,Y*.05,3,6);q=Y+8*fbm(X*.05,Y*.05,3,9);a=np.maximum(smooth(-25,-52,u),smooth(29,56,u))*smooth(50,72,q)
        return -4+a*(34+9*fbm(X*.03,Y*.03,3,2))+a*8*(ridge(X*.06,Y*.06,5,4)-.3)
    rzezba(-100,108,46,120,.5,lad,nm([(.3,'#5a5868'),(.7,'#9a96a8')],.4,9,.9,.7,.15,coords='World',snow=.9,snowc='#7a7a62'),5,2.8,(),1.2)
    W=mat('#e8e6ea',.45,Coat_Weight=.2)
    def twr(x,y,h,s=1,z=-1):b=MB();b.add(lathe([(1.5,0),(1.15,1),(1.0,h*.8),(1.35,h*.86),(1.35,h*.92),(.9,h*.94),(.8,h*1.1),(0,h*1.5)],20),W,False);[b.add(box(.3,.1,.9),em('#ffd890',6),False,(1.08*math.sin(q),-1.08*math.cos(q),h*(.25+.14*i))) for i,q in enumerate((-.4,.3,-.1,.4))];b.obj((x,y,z),sc=s)
    twr(-21,48,13);twr(-27,55,18);twr(-33,50,11);twr(27,52,15);twr(34,58,20);twr(22.5,60,10)
    def ship(x,y,rz,s=1):
        b=MB();hm=mat('#ded6c8',.35,Coat_Weight=.4);n=40;V=[];F=[];m=12
        for i in range(n+1):
            t=-1+2*i/n;wd=1.25*(1-abs(t)**2.4)+.02;kl=-.75*(1-abs(t)**3);sh=.55+1.5*abs(t)**3.2
            for j in range(m+1):a=-pi/2+pi*j/m;V.append((t*5.2,wd*math.sin(a),sh+(kl-sh)*math.cos(a)**.8))
        for i in range(n):
            for j in range(m):F.append((i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1))
        b.add((np.array(V),F),hm);b.add(tube(spl([(5.0,0,1.9),(5.6,0,3.0),(5.2,0,3.9),(4.7,0,3.6),(5.0,0,3.3)],7),[.2-.0045*k for k in range(29)],8),hm);b.add(tube(spl([(-5.0,0,1.9),(-5.6,0,3.0),(-5.3,0,3.6)],7),[.2-.008*k for k in range(15)],8),hm);b.add(cyl(.11,.07,8.2,12),wood('#8a6238','#4a3018',.5,.1));V=[];F=[];p,q=12,14
        for i in range(p+1):
            for j in range(q+1):u=i/p-.5;v=j/q;ww=3.6*(1-.35*v);V.append((.2+1.0*math.sin(pi*(u+.5))*math.sin(pi*v*.9+.15),u*ww,2.0+v*5.6))
        for i in range(p):
            for j in range(q):F.append((i*(q+1)+j,(i+1)*(q+1)+j,(i+1)*(q+1)+j+1,i*(q+1)+j+1))
        b.add((np.array(V),F),mat('#f6f0e6',.8,Emission_Color='#ffd8b8',Emission_Strength=.12));b.obj((x,y,-.75),(0,0,rz),s);pt((x,y-1,1.5),60,'#ffcf80',.3)
    ship(13.4,15,.75,1.15);ship(-17,26,-.5,1.0)
    for a,b_ in((45,600),(110,420),(1100,600),(1045,420)):x,y=at(a,b_);q=MB();q.add(lathe(pro([(0,0),(.22,0),(.12,.2),(.07,.5),(.06,2.4),(.14,2.5),(0,2.52)],4),14),W);q.add(sph(.19,16,10,1.3),em('#ffe0a0',12),True,(0,0,2.74));q.add(lathe([(.2,2.95),(0,3.3)],10),W);q.obj((x,y,0));pt((x,y-.35,2.7),110,'#ffcf80',.2)
    def rope(x,y,s):b=MB();[b.add(torus(.34-.05*k,.05,30,8),mat('#a88a5c',.95),True,(0,0,.05+.05*k)) for k in range(4)];b.obj((x,y,0),sc=s)
    rope(*at(60,856),.9);rope(*at(1080,850),.85);gullm=mat('#f4f2f0',.7);g=MB()
    for x,y,z in((-9,30,8.5),(-5,36,10),(6,40,9.5),(16,34,10.5),(-16,40,12)):
        for q in(-1,1):g.add((np.array([(0,-.25,0),(0,.25,0),(q*.8,.1,.35),(q*.8,-.15,.35),(q*1.6,-.25,.1)]),[(0,1,2,3),(3,2,4)]),gullm,False,(x,y,z))
    g.obj();return dict(fog=('#e0a098',.004,26,0),bloom=.12,vig=.24,exp=.1)
def s_isengard():
    cam_land(4.2,15,20);sky([(0,'#6a4030'),(.15,'#3a2a30'),(1,'#100e16')],.8,1,clouds=[(.65,'#1e181c',.8)],glow=(0,5,'#ff7a30',1.1,14));g=nm([(.35,'#2c2420'),(.65,'#52443a')],1.2,9,.9,.6,.06,coords='World');terrain(-100,100,-8,100,.3,lambda X,Y:.12*fbm(X*.4,Y*.4,6,1),g);k=nm([(.3,'#0c0c10'),(.7,'#24242c')],.8,8,.3,.2,.03,stretch=(1,1,.3));mountains(100,44,230,1.8,5,nm([(.35,'#2a2628'),(.65,'#4c4648')],.06,9,.95,.8,1,coords='World'),80,1.4)
    def orth(x,y,s):
        b=MB();n=4
        for a in range(4):
            q=pi/4+a*pi/2;b.add(lathe([(1.6,0),(1.25,4),(1.05,16),(1.15,17)],8),k,False,(1.25*math.cos(q),1.25*math.sin(q),0));b.add(lathe([(.9,17),(.55,20),(0,24)],4),k,False,(1.5*math.cos(q),1.5*math.sin(q),0))
        b.add(box(3.2,3.2,17.4,0),k,False);b.add(box(4.6,4.6,.5,16.8),k,False);[b.add(box(.28,.1,1.0),em('#ffb050',7),False,(q,-2.2 if abs(q)<.5 else -2.0,z)) for q,z in((-.3,5),(.35,8),(-.2,11),(.3,14))];b.obj((x,y,0),(0,0,.0),s)
    orth(-2,44,1.0) if 0 else orth(17.6,42,1.0)
    rg=MB();[rg.add(box(3.2,1.4,3.4+.4*(i%2),0),k,False,(34*math.sin(a),34*math.cos(a)+16,0),(0,0,-a)) for i,a in enumerate(np.linspace(-1.5,1.5,32))];rg.obj()
    def pit(x,y,r,e=500):
        b=MB();n=26;[b.add(rockvf(i%6,2,.35,(1,1,.6)),g,False,(x+r*1.12*math.cos(2*pi*i/n),y+r*1.12*math.sin(2*pi*i/n),.05),(0,0,i),.26*r**.5) for i in range(n)];b.obj();q=one(cyl(r,r,.05,40),nm([(.4,(1,.12,.01)),(.6,(1,.5,.08))],1.5,5,1,0,Emission_Color='#ff5a14',Emission_Strength=9,coords='World'),(x,y,.0));bonfire(x,y,.05,r*.8,e,False,12)
    for a,b,r in((62,470,1.0),(150,320,1.2),(1085,520,1.0),(1030,330,1.2),(300,262,1.3),(560,240,1.3),(820,250,1.3),(1250,300,1.2),(1450,330,1.2)):pit(*at(a,b),r,330)
    def scaf(x,y,s,rz):
        b=MB();w=wood('#3e2a18','#1c1008',.9,0)
        for q in(-1,1):
            for r_ in(-1,1):b.add(cyl(.09,.08,5,7),w,False,(q*1.1,r_*1.1,0))
            for z in(1.6,3.2,4.8):b.add(box(2.5,.12,.12),w,False,(0,q*1.1,z));b.add(box(.12,2.5,.12),w,False,(q*1.1,0,z));b.add(box(3.0,.1,.1),w,False,(0,q*1.1,z-.8),(0,.6*q,0))
        b.add(box(2.4,2.4,.1,3.25),w,False);b.obj((x,y,0),(0,0,rz),s)
    scaf(*at(40,340),1,.3);scaf(*at(1110,340),1,-.3);scaf(*at(380,250),1,.2);st=MB();w=nm([(.3,'#3a2a1c'),(.7,'#6a4e34')],4,6,.9,.5)
    for a,b in((55,852),(150,868),(1080,848),(1000,868),(30,640),(1115,660)):x,y=at(a,b);s=U(.2,.32);st.add(lathe([(s*1.5,0),(s*1.1,s*.5),(s,s*1.5),(0,s*1.5)],12),w,False,(x,y,0));st.add(cyl(s*.85,s*.85,.01,12),mat('#b08a5c',.9),False,(x,y,s*1.5))
    st.obj();area((0,0,10),(0,3,0),320,'#a8a0d0',9);return dict(fog=('#4a3028',.012,18,0),bloom=.2,vig=.36,exp=.75)
def s_helmowy():
    cam_land(4.0,15,20);sky([(0,'#3a4658'),(.2,'#222b3a'),(1,'#0a0e16')],1,1,clouds=[(.7,'#161c28',.8)],glow=(-30,9,'#7a90c0',.8,20));sun(-30,40,.9,'#a8bce8',6);st=nm([(.3,'#34383f'),(.7,'#646a74')],1,9,.5,.5,.04,rr=(.12,.55),coords='World');b=MB();[b.add(box(1.76,1.16,.2),st,False,(i*1.8+(j%2)*.9,j*1.2,-.1)) for i in range(-20,21) for j in range(-6,30)];b.obj(bevel=.04,seg=2);ws=nm([(.3,'#3a3e46'),(.7,'#6c727c')],.9,9,.7,.5,.05)
    ro=ROCK('#2c3038','#5c626c',.3);clif(-90,-22,48,66,44,3,ro,.06,.8);clif(24,90,48,66,46,8,ro,.06,.8);clif(-40,50,72,84,40,5,ro,.06,.9)
    w=MB();[w.add(box(3.0,1.6,6.2,0),ws,False,(-24+i*3.02,30+.02*(i-8)**2,0)) for i in range(17)];[w.add(box(.9,1.9,1.1,6.2),ws,False,(-25+i*1.5,30+.005*(i-16)**2,0)) for i in range(34)];w.obj(bevel=.05,seg=2)
    tower(4.2,14,'#6a707a',None,wins=9,lit=.8,wc='#ffb050').location=(16.5,33,0);tower(2.4,20,'#6a707a',None,wins=8,lit=.8).location=(21.5,37,0);tower(2.0,10,'#6a707a',None,wins=5,lit=.8).location=(-21,31,0)
    def torch(x,y,z=0,s=1,e=260,h=2.4):
        b=MB();b.add(cyl(.07,.06,h,8),wood('#4a3018','#241408',.8,0));b.add(lathe(pro([(.05,0),(.12,.05),(.2,.3),(.17,.32)],3),12),STEEL('#3a3430',.5),True,(0,0,h-.15));b.obj((x,y,z),sc=s);bonfire(x,y,z+(h+.05)*s,.34*s,e,False,7)
    torch(*at(60,520));torch(*at(130,360));torch(*at(1090,520));torch(*at(1030,350));[torch(-22+i*6.1,29.2+.02*(i*2-8)**2,5.4,1,420,1.6) for i in range(8)]
    def shield(x,y,c,rz,s=1):b=MB();b.add(lathe(pro([(0,.22),(.2,.2),(.6,.1),(.72,0),(.68,-.02),(0,.14)],5),40),mat(c,.5));b.add(torus(.7,.04,40,8),STEEL('#8a8a90',.35));b.add(sph(.15,18,10,.7),BRASS(),True,(0,0,.22));[b.add(sph(.035,8,6),BRASS(),True,(.56*math.cos(a),.56*math.sin(a),.13)) for a in np.linspace(0,2*pi,9)[:-1]];b.obj((x,y,.1),(.12,0,rz),s)
    shield(*at(70,856),'#2a5a34',.4,.62);shield(*at(1085,850),'#2a5a34',-.2,.62)
    def sword(x,y,rz,s=1):b=MB();b.add(prism([(-.05,0),(.05,0),(.045,1.7),(0,1.9),(-.045,1.7)],.02,-.01),STEEL('#c8ccd4',.15),False);b.add(box(.5,.07,.07),BRASS(),False);b.add(cyl(.03,.03,.34,10),mat('#3a2014',.8),True,(0,-.36,0),(-pi/2,0,0));b.add(sph(.06,12,8),BRASS(),True,(0,-.4,0));b.obj((x,y,.06),(0,0,rz),s)
    sword(*at(160,860),-1.35,.8);sword(*at(1010,858),1.4,.8);return dict(fog=('#2c3648',.012,16,0),bloom=.2,vig=.36,exp=.95)
def s_puszcza():
    cam_land(3.4,14,20);sky([(0,'#22332a'),(.3,'#121d18'),(1,'#050a08')],1,.8);f=lambda X,Y:.22*fbm(X*.3,Y*.3,5,1);terrain(-60,60,-8,70,.25,f,nm([(.35,'#161a10'),(.65,'#2e3420')],2,8,.95,.7,.05,coords='World'));petals((-14,14,-5.5,18),1600,('#4a3a1c','#6a5a2a'),.085,.015,f,.04);bk=nm([(.3,'#14110d'),(.7,'#3a3226')],2,9,.95,.8,.08,stretch=(1,1,.3))
    def tw(x,y,r,h=16,sd=0):
        rs=random.Random(sd);b=MB();P=[(0,0,-.3)];px=py=0
        for k in range(1,9):px+=rs.uniform(-.5,.5)*r;py+=rs.uniform(-.4,.4)*r;P.append((px,py,h*k/8))
        Q=spl(P,5);b.add(tube(Q,[r*(1.45 if k==0 else 1.2-.55*k/len(Q)) for k in range(len(Q))],14),bk)
        for i in range(8):a=2*pi*i/8+rs.uniform(-.3,.3);L=r*rs.uniform(2.4,4);b.add(tube(spl([(r*.8*math.cos(a),r*.8*math.sin(a),1.0),(L*.55*math.cos(a+.2),L*.55*math.sin(a+.2),.32),(L*math.cos(a-.1),L*math.sin(a-.1),-.12)],5),[r*.36*(1-.65*k/10) for k in range(11)],7),bk)
        for i in range(7):
            q=Q[rs.randint(len(Q)//3,len(Q)-4)];a=rs.uniform(0,6.28);L=rs.uniform(2,5);b.add(tube(spl([q,(q[0]+L*.5*math.cos(a),q[1]+L*.5*math.sin(a),q[2]+rs.uniform(-.2,1)),(q[0]+L*math.cos(a+.5),q[1]+L*math.sin(a+.5),q[2]+rs.uniform(-.6,1.2))],5),[r*.22*(1-.85*k/10) for k in range(11)],6),bk)
        b.obj((x,y,0))
    for i,(a,b,r) in enumerate(((0,420,.75),(105,320,.7),(1075,400,.72),(1150,330,.75),(230,240,.65),(420,205,.65),(640,190,.6),(850,200,.65),(985,255,.65),(1300,290,.7),(1480,300,.75),(320,180,.6),(740,175,.6))):tw(*at(a,b),r,16,i)
    for i in range(24):tw(U(-40,40),U(27,48),U(.45,.75),16,i+40)
    wm=mat('#dfe8e4',.6,Emission_Color='#bcd8cc',Emission_Strength=.16)
    def web(c,R_,rot,n=11):
        b=MB();A=[2*pi*i/n+U(-.08,.08) for i in range(n)];[b.add(tube([(0,0,0),(R_*1.15*math.cos(a),R_*1.15*math.sin(a),0)],.007,4),wm) for a in A]
        for k in range(1,11):q=R_*k/10;[b.add(tube([(q*math.cos(A[i]),q*math.sin(A[i]),0),(q*.93*math.cos((A[i]+A[(i+1)%n]+(2*pi if i==n-1 else 0))/2),q*.93*math.sin((A[i]+A[(i+1)%n]+(2*pi if i==n-1 else 0))/2),-.0),(q*math.cos(A[(i+1)%n]),q*math.sin(A[(i+1)%n]),0)],.005,3),wm) for i in range(n)]
        b.obj(c,rot)
    x,y=at(62,430);web((x,y,2.6),1.5,(pi/2,0,.3));x,y=at(1115,470);web((x,y,2.5),1.4,(pi/2,0,-.3));x,y=at(190,300);web((x,y,4),2,(pi/2,0,.2))
    for a,b,h,c in((55,848,.42,'#5affa0'),(105,866,.3,'#5affa0'),(150,850,.22,'#5affa0'),(1085,844,.4,'#4ae0c0'),(1030,866,.28,'#4ae0c0'),(980,854,.2,'#4ae0c0'),(30,600,.5,'#5affa0'),(1105,620,.46,'#4ae0c0'),(500,868,.2,'#5affa0'),(760,866,.22,'#4ae0c0'),(160,400,.5,'#5affa0'),(1040,470,.5,'#4ae0c0')):x,y=at(a,b);o=mushroom(c,h,False,1.5);o.location=(x,y,gz(f,x,y));pt((x,y-.1,h*1.4),16*h,c,.12,.2)
    b=MB()
    for a,b_,z in((150,330,2.6),(700,250,3),(960,300,2.4),(360,240,3.2),(1200,320,3)):
        x,y=at(a,b_);[b.add(sph(.05,8,6),em('#ffe23a',26),True,(x+q,y,z)) for q in(-.11,.11)]
    b.obj();sun(10,55,.8,'#8ac0a0',10);area((0,0,11),(0,3,0),260,'#6ab090',8);return dict(fog=('#1c3028',.032,11,0),bloom=.28,vig=.36,exp=1.15)
def s_emynmuil():
    cam_land(4.0,15,20);sky([(0,'#8a86a0'),(.2,'#5a5876'),(1,'#23223a')],1,.95,clouds=(.55,'#6a6884',.8));moon(18.4,8.5,r=18,c='#f0eef8',s=1.8);sun(20,32,1.9,'#c8ccf0',3);
    def mul(X,Y):
        v=fbm(X*.22,Y*.3,4,1)*2.6+.35*fbm(X*.9,Y*.9,3,6);te=np.floor(v)+smooth(.3,.75,v-np.floor(v));m=np.maximum(smooth(15,30,Y),smooth(11,20,np.abs(X)-.22*np.maximum(Y,0)))
        r=np.clip(ridge((X+3*fbm(X*.1,Y*.1,3,4))*.085,(Y+3*fbm(X*.1,Y*.1,3,5))*.085,5,13,.5)*.75+.32,0,2)**2.6
        return .30*te+.16*ridge(X*.55,Y*.55,5,2)+m*(13.5*r+1.2*smooth(20,60,Y))
    g=nm([(.35,'#3e3c4a'),(.65,'#6c6a7a')],1.1,10,.9,.8,.08,coords='World');z_=rzezba(-62,62,-8,78,.2,mul,g,4,3.4,(),.9,lambda X,Y:smooth(17,9,np.hypot(X*.8,Y-1)));f=lambda X,Y:np.vectorize(z_)(X,Y);k=nm([(.35,'#3a3846'),(.65,'#706e80')],.5,10,.9,.7,.1,coords='World')
    for i,(a,b,s) in enumerate(((50,848,.55),(150,868,.28),(1085,846,.55),(1000,868,.28),(30,640,.6),(1110,640,.65),(480,870,.18),(760,870,.2))):rock((*at(a,b),gz(f,*at(a,b))-.1*s),s,i,k,(.9,.8,1.1),4,.6)
    P=spl([(0,0,.03),(.5,.2,.05),(.3,.6,.04),(-.3,.5,.05),(-.4,0,.04),(.1,-.3,.06),(.8,-.2,.05),(1.5,.1,.04),(2.2,-.1,.04)],8);one(tube(P,.028,7),mat('#c8ccd4',.6,Sheen_Weight=.5,Emission_Color='#c0c8e0',Emission_Strength=.12),(*at(260,862),gz(f,*at(260,862))+.1),sc=.8);t=tree(3.4,bark='#2a2630',seed=5,leaves=False,lv=4,spread=.6);t.location=(*at(1060,560),gz(f,*at(1060,560))-.05);return dict(fog=('#77748e',.024,12,0),bloom=.1,vig=.28,exp=.55)
def s_bagna():
    cam_land(3.8,14,20);sky([(0,'#5a6a58'),(.2,'#38473e'),(1,'#121a18')],1,.9,clouds=(.55,'#2c3830',.8));f=lambda X,Y:.42*fbm(X*.22,Y*.28,4,3)+.05*fbm(X*1.2,Y*1.2,4,5)-.02;terrain(-70,70,-8,80,.2,f,nm([(.35,'#1e2212'),(.65,'#3c4022')],1.5,8,.9,.6,.05,coords='World'));plane(water('#0c1814',.03,1.6,.12,.03),80,-.02);A=lambda x,y:gz(f,x,y)<.0;sun(10,40,.8,'#b8d0b0',10)
    grass((-20,20,-5.5,26),9000,.4,('#4a5428','#8a8a4a'),f,A,bend=.9);re=tuft(1.5,14,('#5a6230','#9a9450'),.016,.25,3,.25);P=[]
    while len(P)<420:
        x,y=U(-18,18),U(-5,24);z=gz(f,x,y)
        if -.12<z<.06 and not(abs(x+.6)<4.2+.35*y and y<8):P.append((x,y,min(z,0),U(.7,1.3)))
    scatter(re,P);ct=MB();[ct.add(tube([(.1*math.cos(i*2),.1*math.sin(i*2),0),(.16*math.cos(i*2),.16*math.sin(i*2),1.3+.1*i)],.012,5),mat('#6a7038',.9)) for i in range(4)];[ct.add(cyl(.04,.04,.3,10),mat('#4a2a14',.95),True,(.16*math.cos(i*2),.16*math.sin(i*2),1.2+.1*i)) for i in range(4)];scatter(ct.obj(),P[::4])
    for i,(a,b,h) in enumerate(((20,400,7),(120,300,8),(1100,360,7.5),(1010,262,8),(260,225,9),(1300,300,9),(700,200,8),(500,205,9),(1450,280,8))):t=tree(h,bark='#1e1c16',seed=i+8,leaves=False,lv=4,spread=.62);t.location=(*at(a,b),-.1)
    for a,b,z in((90,620,.5),(45,480,.6),(1085,560,.55),(1040,420,.7),(1105,760,.4),(130,862,.22),(980,866,.22),(560,868,.2),(250,300,.9),(780,280,.9),(600,250,1),(1200,330,.8),(1400,420,.7)):
        x,y=at(a,b);c=RC(['#8affc0','#a8ffe0']);s=.6 if b>800 else 1;pt((x,y,z+.2),34*s,c,.15,.5).visible_glossy=False
    for a,b,r_ in((200,852,.3),(880,860,-.2)):x,y=at(a,b);one(tube(spl([(-.9,0,.05),(0,.1,.14),(.9,-.1,.02)],6),[.1,.12,.13,.13,.13,.12,.12,.11,.1,.09,.08,.07,.05],9),nm([(.3,'#2a2418'),(.7,'#4e4630')],4,6,.9,.6),(x,y,0),(0,0,r_))
    return dict(fog=('#4e6052',.026,10,0),bloom=.24,vig=.34,exp=.75)
