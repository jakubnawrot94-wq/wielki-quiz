"""3.35.0: Grabów nad Prosną – rynek im. Władysława Jagiełły zbudowany według planu (OpenStreetMap) i zdjęć po rewitalizacji z 2022 r.
Układ w metrach: (0,0) = środek fontanny, y na północ, x na wschód. Widok z południowej pierzei: z lewej hotel i różowa kamienica,
na wprost północna pierzeja (kamienica z hełmem, dom ze szczytem, biały z czerwonym dachem, dwa niskie pod dachówką, żółty z lukarnami)."""
from props import *
import math
from sc_e import dach,szyba,tynk,choragiew_herb,wieza,flaga
NN=(-37,45);NE=(40,30.5);NA=math.atan2(NE[1]-NN[1],NE[0]-NN[0])      # północna pierzeja
WA=math.radians(81.9);WN=(-36.3,36.3)                                  # zachodnia pierzeja (hotel), liczona od północy
def okn(b,x,y,z,w=.9,h=1.5,ram='#5a3320',op='#f2efe6',par=1,sz=2,gz=0,war=0):
    """okno: ram = kolor stolarki, op = opaska, par = parapet, sz = skrzydła, gz = gzymsik, war = trójkątny naczółek"""
    if op:b.add(box(w+.34,.07,h+.34),mat(op,.75),False,(x,y-.03,z))
    b.add(box(w,.1,h),szyba(),False,(x,y-.045,z));f=mat(ram,.5)
    for q in np.linspace(-w/2+.035,w/2-.035,sz+1):b.add(box(.07,.14,h),f,False,(x+q,y-.05,z))
    for q in(-h/2+.035,h*.2,h/2-.035):b.add(box(w,.14,.07),f,False,(x,y-.05,z+q))
    if par:b.add(box(w+.4,.24,.08),mat(op or ram,.7),False,(x,y-.1,z-h/2-.1))
    if gz:b.add(box(w+.5,.24,.11),mat(op,.7),False,(x,y-.1,z+h/2+.27))
    if war:V,F=prism([(-w/2-.32,0),(w/2+.32,0),(0,.42)],.2,-.1);b.add((V,F),mat(op,.7),False,(x,y-.08,z+h/2+.3),(pi/2,0,0))
def drz(b,x,y,w=1.1,h=2.2,c='#4a2c1a',op='#e6e0d2',sk=0):
    if op:b.add(box(w+.34,.08,h+.2,0),mat(op,.75),False,(x,y-.03,0))
    b.add(box(w,.13,h,0),mat(c,.5),False,(x,y-.04,0))
    if sk:b.add(box(w*.7,.15,h*.45),szyba(),False,(x,y-.045,h*.62))
def luk(b,x,y,z,w,h,c,op):
    """loggia: łukowa wnęka z obramieniem i pełną balustradą"""
    P=[(-w/2,0),(w/2,0),(w/2,h-w/2)]+[(w/2*math.cos(a),h-w/2+w/2*math.sin(a)) for a in np.linspace(0,pi,18)]+[(-w/2,h-w/2)]
    b.add(prism(P,.12,-.06),mat(c,.9),False,(x,y-.02,z),(pi/2,0,0));L_=[(-w/2-.1,0,0),(-w/2-.1,0,h-w/2)]+[((w/2+.1)*math.cos(a),0,h-w/2+(w/2+.1)*math.sin(a)) for a in np.linspace(pi,0,18)]+[(w/2+.1,0,0)]
    b.add(tube(L_,.11,8),mat(op,.7),True,(x,y-.06,z));b.add(box(w*.42,.14,h*.62,0),szyba(),False,(x+w*.12,y-.03,z+.2))
def dom(pt,s,rz,w,d,h,sciana,rys,strona=1,cok='#6a4438',hc=.7):
    """bryła domu: pt+s wzdłuż pierzei to początek frontu; rys(b,y0) dorysowuje elewację (lokalnie x -w/2..w/2, front y0=-d/2)"""
    ux,uy=math.cos(rz),math.sin(rz);cx=pt[0]+ux*(s+w/2)*strona-uy*d/2;cy=pt[1]+uy*(s+w/2)*strona+ux*d/2
    b=MB();b.add(box(w,d,h,0),tynk(sciana),False);b.add(box(w+.1,d+.1,hc,0),mat(cok,.85),False);rys(b,-d/2);return b.obj((cx,cy,0),(0,0,rz))
def gz(b,w,d,z,c,g=.3,t=.16):b.add(box(w+g,d+g,t,z),mat(c,.7),False);b.add(box(w+g*.5,d+g*.5,.12,z-.14),mat(c,.7),False)
def szczyt_b(b,w,d,h,rh,c):
    m=tynk(c)
    for s in(-1,1):b.add((np.array([(s*w/2,-d/2,h),(s*w/2,d/2,h),(s*w/2,0,h+rh*.985)]),[(0,1,2)]),m,False)
def polac(b,x,t,w,h,d,z0,rh,ov=.35,c='#2a3038'):
    """okno połaciowe: t = 0 okap … 1 kalenica"""
    L_=d/2+ov;y=-L_*(1-t);z=z0-ov*rh/(d/2)+(rh+ov*rh/(d/2))*t;a=math.atan2(rh,d/2);b.add(box(w+.2,h+.2,.12),mat(c,.5),False,(x,y,z+.1),(a,0,0));b.add(box(w,h,.16),szyba(),False,(x,y,z+.11),(a,0,0))
def komin(b,x,y,z,c='#8a4632'):b.add(box(.6,.6,1.5,z),nm([(.3,c),(.7,'#a55a40')],5,4,.9,.4),False,(x,y,0));b.add(box(.75,.75,.12,z+1.45),mat('#6a5a50',.9),False,(x,y,0))
# ---------- zachodnia pierzeja
def hotel():
    w,d,h,rh=25,11,7.9,4.7;P='#d69a86';K_='#f3e6b8'
    def r(b,y):
        gz(b,w,d,h-.02,'#e9d9a6',.3);b.add(box(w+.12,d+.12,.16,3.95),mat(P,.7),False)
        u=lambda t:-w/2+w*t
        for t in(.225,.44,.525,.64):okn(b,u(t),y,5.9,1.0,1.75,op=P)
        for t in(.065,.90):okn(b,u(t),y,5.85,1.75,1.75,op=P,sz=3)
        for t in(.33,.755):luk(b,u(t),y,4.6,1.9,2.75,'#c9a95c',P);b.add(box(2.5,.75,1.0),mat('#efe0ae',.8),False,(u(t),y-.36,4.72));b.add(box(2.65,.85,.12),mat(P,.7),False,(u(t),y-.36,5.24))
        for t in(.065,.225,.44,.525,.72,.82,.92):okn(b,u(t),y,2.05,1.0,1.65,op=P)
        drz(b,u(.625),y,1.5,2.7,'#8a4a22',P,1)
        a=np.linspace(0,pi,20);V=[];F=[]
        for i,q in enumerate(a):V+=[(u(.625)+1.6*math.cos(q),y-.05,2.75+.95*math.sin(q)),(u(.625)+1.6*math.cos(q),y-1.5,2.55+.95*math.sin(q))]
        for i in range(len(a)-1):F.append((2*i,2*i+1,2*i+3,2*i+2))
        b.add((np.array(V),F),mat('#4a3a34',.25,0,Alpha=.75),True);b.add(tube([(u(.625)+1.6*math.cos(q),y-1.5,2.55+.95*math.sin(q)) for q in a],.05,6),mat('#2a2624',.5))
        dach(b,w,d,h+.1,rh,'#7e382a',.45,'#5f281e');szczyt_b(b,w,d,h,rh,K_)
        for t in(.30,.80):polac(b,u(t),.42,.95,1.5,d,h+.1,rh)
        # lukarna z łukowym daszkiem
        x=u(.57);b.add(box(3.3,3.0,2.5,0),tynk(K_),False,(x,y+1.7,h+.2));Q=[(1.65*math.cos(q),1.0*math.sin(q)) for q in np.linspace(0,pi,20)];b.add(prism(Q,3.0,-1.5),tynk(K_),False,(x,y+1.7,h+2.7),(pi/2,0,0))
        for k in range(1):
            V=[];F=[]
            for i,q in enumerate(np.linspace(-.05,pi+.05,22)):V+=[(x+1.85*math.cos(q),y-.05,h+2.72+1.2*math.sin(q)),(x+1.85*math.cos(q),y+4.4,h+2.72+1.2*math.sin(q))]
            for i in range(21):F.append((2*i,2*i+1,2*i+3,2*i+2))
            b.add((np.array(V),F),nm([(.3,'#7e382a'),(.7,'#5f281e')],3,5,.7,.2),True);b.add(tube([(x+1.75*math.cos(q),y+.12,h+2.7+1.1*math.sin(q)) for q in np.linspace(0,pi,22)],.09,6),mat(P,.7))
        for q in(-.75,.75):okn(b,x+q,y+.2,h+1.65,.85,1.25,op=P)
        b.add(sph(.16,12,8),szyba(),True,(x,y+.2,h+3.15));komin(b,u(.93),1.2,h+rh-1.3)
    o=dom((WN[0],WN[1]),0,WA,w,d,h,K_,r,-1);text('HOTEL',mat('#5a4632',.6),(0,0,0),(pi/2,0,0),.75,.03,.004).matrix_world=Matrix.Translation(o.location)@Matrix.Rotation(WA,4,'Z')@Matrix.Translation((-w/2+w*.50,-d/2-.09,3.52))@Matrix.Rotation(pi/2,4,'X');return o
def rozowa():
    w,d,h=14.5,11,10.9;T_='#d9a8a4'
    def r(b,y):
        u=lambda t:-w/2+w*t;gz(b,w,d,h,'#e6cfd2',.5,.2);b.add(box(w+.3,d+.3,.2,h+.2),mat('#3a3634',.8),False);gz(b,w,d,4.6,'#f2e2e4',.25)
        for t in(.16,.32,.48,.64,.84):
            okn(b,u(t),y,6.7,1.1,2.0,'#8fa3b0','#dcaeaa',war=1);okn(b,u(t),y,9.75,.55,.8,'#4a3a34',None,0,1)
        for t in(.08,.24,.40,.56,.74,.92):b.add(box(1.0,.07,.5),mat(T_,.8),False,(u(t),y-.02,9.75))
        b.add(box(2.6,1.0,.8,4.75),mat('#cbb9a6',.8),False,(u(.52),y-.5,0));b.add(box(2.8,1.1,.12,4.65),mat('#8a7a70',.8),False,(u(.52),y-.5,0))
        for t in(.16,.42):b.add(box(2.5,.12,2.4),szyba(),False,(u(t),y-.03,1.9));b.add(box(2.7,.16,.12),mat('#4a3a34',.6),False,(u(t),y-.05,3.15))
        drz(b,u(.62),y,1.3,2.7,'#3a2620','#e6cfd2',1);okn(b,u(.84),y,2.0,1.1,1.9,'#4a3a34','#dcaeaa')
        for q in(.2,.55,.8):komin(b,u(q),2,h+.2)
    return dom(WN,25,WA,w,d,h,'#ecd6da',r,-1,'#8a6a68')
def zolty_niski():
    w,d,h,rh=13.5,10,3.7,5.3
    def r(b,y):
        u=lambda t:-w/2+w*t
        for t in(.14,.5):b.add(box(2.4,.12,1.9),szyba(),False,(u(t),y-.03,1.75));b.add(box(2.6,.16,.12),mat('#2f5fa8',.6),False,(u(t),y-.05,2.8))
        drz(b,u(.32),y,1.1,2.3,'#3a2c26',None,1);drz(b,u(.72),y,1.1,2.3,'#3a2c26',None,1);okn(b,u(.88),y,1.9,1.1,1.4)
        dach(b,w,d,h,rh,'#54453e',.5,'#40342f');szczyt_b(b,w,d,h,rh,'#e6bc3a');komin(b,u(.7),.8,h+rh-1.1)
    return dom(WN,39.5,WA,w,d,h,'#ecc440',r,-1,'#5a4a40')
# ---------- północna pierzeja
def n1():
    """kamienica z wykuszem i srebrnym hełmem"""
    w,d,h=11.6,11,10.2;C1='#dcd9c8';T_='#f0eddf';S='#a8b0b6'
    def r(b,y):
        u=lambda t:-w/2+w*t;tm=mat(T_,.7)
        for z in(4.0,7.6,h):gz(b,w,d,z,T_,.3 if z<h else .6)
        b.add(box(w+.5,d+.5,.25,h+.14),mat('#4a3c3a',.7),False)
        bx=u(.44)
        for t in(.09,.24,.68,.82,.94):okn(b,u(t),y,5.9,.85,1.9,'#e8e6dc',T_,gz=1);okn(b,u(t),y,8.8,.55,.85,'#4a3a34',T_,0,1)
        b.add(box(2.9,1.0,h-4.0,4.0),tynk(C1),False,(bx,y-.4,0));b.add(box(3.2,1.3,.2,4.0),tm,False,(bx,y-.4,0));b.add(box(3.2,1.2,.18,7.6),tm,False,(bx,y-.4,0));b.add(box(3.3,1.3,.22,h),tm,False,(bx,y-.4,0))
        for q in(-.72,.72):okn(b,bx+q,y-.9,5.9,.8,1.9,'#e8e6dc',T_,gz=1)
        b.add(torus(.34,.09,24,8),tm,True,(bx,y-.92,8.9),(pi/2,0,0));b.add(cyl(.32,.32,.1,20),szyba(),False,(bx,y-.86,8.9),(pi/2,0,0))
        Q=[(1.6*math.cos(q),1.1*math.sin(q)) for q in np.linspace(0,pi,18)];b.add(prism(Q,.4,-.2),tynk(C1),False,(bx,y-.6,h+.2),(pi/2,0,0));b.add(tube([(bx+1.6*math.cos(q),y-.85,h+.2+1.1*math.sin(q)) for q in np.linspace(0,pi,20)],.11,7),tm)
        hm=mat(S,.3,.75);b.add(lathe(pro([(1.55,0),(1.6,.15),(1.3,.55),(1.35,.9),(1.15,1.5),(.6,2.0),(.32,2.25),(.36,2.5),(.12,2.8),(.05,3.4),(0,3.5)],6),32),hm,True,(bx,y+.5,h+.45));b.add(sph(.13,12,8),GOLD(),True,(bx,y+.5,h+4.0));b.add(box(.05,.05,.7,0),hm,False,(bx,y+.5,h+4.0))
        for t,q in((.14,2.4),(.72,3.0)):b.add(box(q,.12,2.5),szyba(),False,(u(t),y-.03,1.9));b.add(box(q+.2,.5,.12),mat('#5a4a44',.6),False,(u(t),y-.2,3.3))
        drz(b,bx,y,1.4,2.8,'#4a342a',T_,1)
        for q,z in((.6,1.6),(.86,2.4)):komin(b,u(q),z,h+.3)
    return dom(NN,0,NA,w,d,h,C1,r,1,'#8c6a5c')
def n2():
    """dom ze szczytem (rok budowy na fasadzie)"""
    w,d,h=14.4,11,9.0;C1='#e6d2c2';T_='#f6efdc'
    def r(b,y):
        u=lambda t:-w/2+w*t;tm=mat(T_,.7);x0=u(.42);W2=3.45
        for z in(4.1,h):gz(b,w,d,z,T_,.35 if z<h else .6)
        dach(b,w,d,h+.15,1.7,'#5a3a38',.3,'#48302e')
        # szczyt: łuk pośrodku, wklęsłe spływy po bokach
        L_=[(-W2-1.7,0),(W2+1.7,0),(W2+1.5,.35)]+[(W2+1.5-1.7*math.sin(q),.35+1.75*(1-math.cos(q))) for q in np.linspace(.15,pi/2,8)]+[(W2-.55,2.5)]+[((W2-.75)*math.cos(q),2.6+1.75*math.sin(q)) for q in np.linspace(0,pi,22)]+[(-W2+.55,2.5)]+[(-(W2+1.5-1.7*math.sin(q)),.35+1.75*(1-math.cos(q))) for q in np.linspace(pi/2,.15,8)]+[(-W2-1.5,.35)]
        b.add(prism(L_,.5,-.25),tynk(C1),False,(x0,y+.22,h+.1),(pi/2,0,0));b.add(tube([(x0+p,y-.06,h+.12+q) for p,q in L_[2:]],.13,8),tm)
        for q in(-1,1):b.add(box(.5,.22,h-4.2+2.6,4.2),tm,False,(x0+q*(W2-.55),y-.05,0));b.add(box(.75,.34,.22,h+2.5),tm,False,(x0+q*(W2-.55),y-.05,0))
        for q in(u(.012),u(.985)):b.add(box(.4,.2,h-4.2,4.2),tm,False,(q,y-.04,0))
        for q in(-.36,.36):b.add(prism([(-.2,0),(.2,0),(.2,.62)]+[(.2*math.cos(a),.62+.2*math.sin(a)) for a in np.linspace(0,pi,10)]+[(-.2,.62)],.14,-.07),mat('#2c2622',.7),False,(x0+q,y-.04,h+1.5),(pi/2,0,0))
        b.add(lathe([(0,0),(.42,0),(.42,.1),(0,.1)],24),tm,False,(x0,y-.02,h+3.3),(pi/2,0,0))
        zl=mat('#d8cf5a',.6);zi=mat('#7a8a3a',.6)
        for t in(.065,.168,.42,.69,.82):
            okn(b,u(t),y,6.75,.95 if t!=.42 else 1.15,2.5,'#4a2c1c',None,1);b.add(box(.42,.12,2.2),zl,False,(u(t)-.24,y-.06,6.7));b.add(box(.36,.12,2.2),zi,False,(u(t)+.24,y-.06,6.7))
        for t in(.065,.168,.42,.69,.82):b.add(box(1.15,.08,.42),tm,False,(u(t),y-.02,8.35))
        b.add(box(3.4,.14,2.9),szyba(),False,(u(.15),y-.03,1.95));b.add(box(3.6,.2,.35),mat('#5a3a2c',.6),False,(u(.15),y-.06,3.5))
        b.add(box(2.6,.14,3.0,0),wood('#6a4426','#3a2212'),False,(x0,y-.03,0));b.add(box(2.9,.2,.3),mat('#3a2a26',.6),False,(x0,y-.06,3.2))
        rd=mat('#c8322a',.55);b.add(box(4.6,.14,.55),rd,False,(u(.77),y-.05,3.45));b.add(box(2.0,.14,2.3),szyba(),False,(u(.66),y-.03,1.85));b.add(box(2.2,.15,2.3),rd,False,(u(.86),y-.03,1.85));b.add(box(1.7,.17,1.0),mat('#e9d8cc',.6),False,(u(.86),y-.03,1.7))
        for q in(.2,.9):komin(b,u(q),3,h+1.2)
    return dom(NN,11.6,NA,w,d,h,C1,r,1,'#8c6a5c')
def n3():
    """biały dom z czerwonym dachem i trójkątną facjatą"""
    w,d,h,rh=13.4,10.5,7.9,5.0;R_='#8c3024'
    def r(b,y):
        u=lambda t:-w/2+w*t;gz(b,w,d,h-.02,'#ece9e0',.3)
        for t in(.16,.39,.61,.85):okn(b,u(t),y,6.0,1.05,1.3,'#7a4426',None,1)
        for t in(.16,.85):okn(b,u(t),y,2.0,1.5,1.5,'#7a4426',None,1)
        drz(b,u(.52),y,1.4,2.6,'#2e241f',None);drz(b,u(.68),y,1.3,2.4,'#8a4a26',None,1)
        dach(b,w,d,h+.1,rh,R_,.45,'#6e1e18');szczyt_b(b,w,d,h,rh,'#fbfaf6')
        x=u(.5);W2=2.6;b.add(prism([(-W2,0),(W2,0),(W2,.9),(0,2.9),(-W2,.9)],3.4,-1.7),tynk('#fbfaf6'),False,(x,y+2.1,h+.35),(pi/2,0,0))
        for q in(-1,1):b.add((np.array([(x+q*(W2+.45),y-.05,h+.95),(x,y-.05,h+3.5),(x,y+5.0,h+3.5),(x+q*(W2+.45),y+3.2,h+.95)]),[(0,1,2,3)]),nm([(.3,R_),(.7,'#6e1e18')],3,5,.7,.2),False);b.add(tube([(x+q*(W2+.45),y-.08,h+.93),(x,y-.08,h+3.48)],.1,7),mat('#7a2018',.6))
        for q in(-.8,.8):okn(b,x+q,y+.38,h+1.55,.8,1.05,'#7a4426',None,1)
        for t in(.14,.84):polac(b,u(t),.36,.9,1.3,d,h+.1,rh)
        for q in(.42,.62):komin(b,u(q),.9,h+rh-1.0,'#8a7a70')
    return dom(NN,26,NA,w,d,h,'#fbfaf6',r,1,'#8a8478')
def niski(s,w,h,rh,sc,okna,drzwi,c1='#d9632a',c2='#b84a1e',cok='#8a8478',lu=0,ram='#5a3320'):
    d=9.5
    def r(b,y):
        u=lambda t:-w/2+w*t
        for t,ww in okna:okn(b,u(t),y,1.95,ww,1.35,ram,'#f6f2e8' if sc!='#f8f6f0' else None,1,2 if ww<1.6 else 3)
        for t,c in drzwi:drz(b,u(t),y,1.15,2.3,c,'#f2ece0',1)
        dach(b,w,d,h,rh,c1,.45,c2);szczyt_b(b,w,d,h,rh,sc);komin(b,u(.55),.7,h+rh-1.0,'#b0a698')
        for i in range(lu):
            x=u((.3,.74)[i]);b.add(box(2.2,3.2,1.7,0),tynk('#f3ead0'),False,(x,y+2.6,h+1.2));b.add(prism([(-1.1,0),(1.1,0),(0,1.0)],3.2,-1.6),tynk('#f3ead0'),False,(x,y+2.6,h+2.9),(pi/2,0,0));okn(b,x,y+1.0,h+2.15,1.2,1.15,'#5a3320',None,1)
            for q in(-1,1):b.add((np.array([(x+q*1.5,y+.6,h+2.62),(x,y+.6,h+4.1),(x,y+5.2,h+4.1),(x+q*1.5,y+4.0,h+2.62)]),[(0,1,2,3)]),mat(c2,.75),False);b.add(tube([(x+q*1.5,y+.58,h+2.6),(x,y+.58,h+4.08)],.08,6),mat('#4a1a18',.6))
        for t in(.25,.8):polac(b,u(t),.3,.6,.7,d,h,rh) if not lu else None
    return dom(NN,s,NA,w,d,h,sc,r,1,cok,.5)
# ---------- drobiazgi
def lofts(S_,M_=20,e=3.2):
    """bryła rozpięta na owalnych przekrojach: (x, z0, z1, pół szerokości dołem, górą)"""
    V=[];F=[];K_=len(S_)
    for x,z0,z1,h0,h1 in S_:
        for j in range(M_):
            a=2*pi*j/M_;c,s=math.cos(a),math.sin(a);y=math.copysign(abs(c)**(2/e),c);z=math.copysign(abs(s)**(2/e),s);t=(z+1)/2;V.append((x,y*(h0+(h1-h0)*t),z0+(z1-z0)*t))
    for i in range(K_-1):
        for j in range(M_):F.append((i*M_+j,(i+1)*M_+j,(i+1)*M_+(j+1)%M_,i*M_+(j+1)%M_))
    return np.array(V),F+[tuple(range(M_)),tuple(range((K_-1)*M_,K_*M_))[::-1]]
def sp3(S_,n=5):return [tuple(p) for p in spl(S_,n)]
def auto(x,y,rz,c,typ=0,s=1):
    """samochód osobowy: 0 hatchback, 1 kombi, 2 sedan; przód w +x"""
    m=mat(c,.22,.35 if c not in('#f2f2f0','#c42420') else .05,Coat_Weight=1,Coat_Roughness=.04);g=mat('#0c1116',.05,0,Specular_IOR_Level=.9,Coat_Weight=.6);k=mat('#17181a',.7);b=MB()
    b.add(lofts(sp3([(-2.08,.42,.78,.62,.60),(-2.0,.27,.93,.80,.74),(-1.5,.22,1.0,.87,.79),(-.4,.21,1.0,.885,.80),(.7,.21,.985,.88,.79),(1.35,.22,.90,.86,.74),(1.85,.27,.74,.77,.64),(2.06,.38,.6,.6,.52)]),28,3.6),m)
    if typ==0:cab=[(-1.93,.86,.96,.70,.66),(-1.72,.86,1.22,.76,.60),(-1.25,.86,1.44,.79,.59),(-.45,.86,1.5,.80,.61),(.15,.86,1.46,.80,.60),(.7,.86,1.24,.78,.60),(1.18,.86,.95,.72,.62)]
    elif typ==1:cab=[(-2.0,.86,.98,.72,.68),(-1.86,.86,1.34,.77,.60),(-1.5,.86,1.47,.79,.60),(-.45,.86,1.5,.80,.61),(.15,.86,1.46,.80,.60),(.7,.86,1.24,.78,.60),(1.18,.86,.95,.72,.62)]
    else:cab=[(-1.62,.86,.98,.70,.64),(-1.15,.86,1.28,.76,.60),(-.7,.86,1.42,.79,.60),(-.2,.86,1.44,.80,.61),(.25,.86,1.4,.80,.60),(.75,.86,1.2,.78,.60),(1.2,.86,.95,.72,.62)]
    C_=sp3(cab);b.add(lofts(C_,28,4.5),g);z_=lambda q:np.interp(q,[p[0] for p in C_],[p[2] for p in C_]);h_=lambda q:np.interp(q,[p[0] for p in C_],[p[4] for p in C_])
    a,e=(-1.35,.22) if typ<2 else (-.85,.3);a=-1.78 if typ==1 else a
    b.add(lofts([(q,z_(q)-.10,z_(q)+.012,h_(q)+.075,h_(q)-.02) for q in np.linspace(a,e,12)],28,5),m)            # dach w kolorze nadwozia
    for q in(-1,1):
        pl=[(1.12,q*.74,.93),(.72,q*.665,1.22),(.18,q*.625,1.425)];b.add(tube(pl,.035,6),m)
        r0=(-1.86,q*.69,.98) if typ<2 else (-1.55,q*.69,.98);r1=(a,q*.615,z_(a)-.05);b.add(tube([r0,((r0[0]+r1[0])/2-.04,q*.66,(r0[2]+r1[2])/2+.03),r1],.06,6),m);b.add(tube([(-.42,q*.79,.98),(-.46,q*.64,1.43)],.04,6),k)
        b.add(sph(.1,12,8,.7),m,True,(.82,q*.93,1.0),sc=(.8,1,1))
        for w in(-1.28,1.27):b.add(cyl(.375,.375,.06,24),k,False,(w,q*.862,.33),(-q*pi/2,0,0));b.add(cyl(.32,.3,.2,24),mat('#1c1d1f',.85),True,(w,q*.74 if q>0 else -.74,.32),(-q*pi/2,0,0));b.add(cyl(.2,.17,.03,20),mat('#b4b8bc',.3,.8),True,(w,q*.935,.32),(-q*pi/2,0,0))
        b.add(sph(.15,14,8,.55),mat('#eef4fa',.08,0,Emission_Color='#ffffff',Emission_Strength=.25),True,(1.8,q*.56,.66),(0,.35,q*.5),(1.3,.9,.8));b.add(sph(.14,14,8,.8),mat('#a81018',.15,0,Coat_Weight=1),True,(-1.98,q*.62,.82),(0,0,0),(.55,.9,1.2))
    b.add(box(.03,.5,.12),mat('#f4f4f0',.5),False,(-2.09,0,.6));b.add(box(.03,.5,.11),mat('#f4f4f0',.5),False,(2.075,0,.44));b.add(box(.05,.8,.14),k,False,(2.03,0,.58));return b.obj((x,y,0),(0,0,rz),s)
def latarnia(x,y,rz=0,h=5.3,dwa=0,s=1):
    """wysoka czarna latarnia z pastorałem i kloszem-kulą, jak na rynku"""
    k=mat('#14171a',.4,.6);b=MB();b.add(lathe(pro([(0,0),(.24,0),(.24,.14),(.15,.24),(.17,.75),(.11,.95),(.08,1.15),(.07,1.9),(.095,1.95),(.06,2.05),(.05,h*.78),(.075,h*.785),(.042,h*.8),(.036,h),(0,h)],4),16),k)
    for sg in((1,-1) if dwa else (1,)):
        P=[(0,0,h-.15)]+[(sg*(.46-.46*math.cos(a)),0,h+.5*math.sin(a)) for a in np.linspace(0,pi,16)]+[(sg*.92,0,h-.22)];b.add(tube(P,.036,8),k);b.add(tube(spl([(sg*.02,0,h-.9),(sg*.2,0,h-.45),(sg*.42,0,h-.12),(sg*.6,0,h-.2),(sg*.56,0,h-.42),(sg*.4,0,h-.4),(sg*.42,0,h-.26)],4),.018,6),k)
        b.add(lathe(pro([(.05,.25),(.1,.16),(.24,.03),(.36,-.12),(.37,-.17),(.3,-.15),(0,-.1)],4),24),k,True,(sg*.92,0,h-.36));b.add(sph(.22,20,12,.98),mat('#fbf8ee',.25,Subsurface_Weight=.4,Emission_Color='#fff4d8',Emission_Strength=.3),True,(sg*.92,0,h-.6))
    return b.obj((x,y,0),(0,0,rz),s)
def lawka(x,y,rz,s=1):
    """pomarańczowobrązowa ławka z żeliwnymi nogami"""
    b=MB();w=wood('#d0672a','#a04a1a',.4,.3);k=mat('#15181a',.4,.7)
    for q in range(5):b.add(box(1.9,.085,.045,.45),w,False,(0,-.2+q*.105,0))
    for q in range(5):b.add(box(1.9,.045,.085,.56+q*.108),w,False,(0,.27+q*.03,0))
    for q in(-.78,.78):b.add(tube(spl([(q,-.28,0),(q,-.22,.42),(q,.2,.43),(q,.28,.6),(q,.42,1.08)],5),.03,7),k);b.add(tube(spl([(q,.4,0),(q,.22,.2),(q,.2,.43)],4),.03,7),k);b.add(tube(spl([(q,-.24,.43),(q,-.28,.68),(q,.1,.7),(q,.3,.68)],5),.022,6),k)
    return b.obj((x,y,0),(0,0,rz),s,bevel=.008)
def stol(x,y,rz):
    b=MB();w=wood('#d0672a','#a04a1a',.4,.3);k=mat('#15181a',.4,.7)
    for q in range(6):b.add(box(1.5,.11,.05,.72),w,False,(0,-.3+q*.12,0))
    for q in(-.5,.5):b.add(tube([(q,-.25,0),(q,0,.7)],.03,6),k);b.add(tube([(q,.25,0),(q,0,.7)],.03,6),k)
    b.obj((x,y,0),(0,0,rz),bevel=.008);c,s=math.cos(rz),math.sin(rz);lawka(x+s*.95,y-c*.95,rz+pi,.85);lawka(x-s*.95,y+c*.95,rz,.85)
def kula(x,y,r,c,c2,n=420,seed=0,kw=None):
    """mała kula bukszpanu albo kępka wrzosu"""
    rs=np.random.RandomState(seed+int(abs(x*37+y*11))%997);d=rs.normal(0,1,(n,3));d/=np.linalg.norm(d,axis=1)[:,None];p=d*r*rs.uniform(.8,1.05,(n,1));p[:,2]=np.maximum(p[:,2]*(.95 if not kw else .7)+r*(.8 if not kw else .5),.01);D,u,v=basis(rs.normal(0,1,(n,3))*.6+d);q=r*.16*rs.uniform(.7,1.3,(n,1));return np.stack([p-u*q*.7,p-v*q*1.2,p+u*q*.7,p+v*q*1.2],1)+np.array([x,y,.08])
def drzewko(x,y,h=4.2,seed=0,pal=1,c=('#4f8a2c','#93bd4a'),n=20,cl=.8):
    t=tree(h,c,'#6a5444',4,seed,n*2,.095,clump=cl,tr=.4,spread=.42);t.location=(x,y,0)
    if pal:
        b=MB();m=mat('#e0c07a',.7);P=[(x+.62*math.cos(a),y+.62*math.sin(a)) for a in(.5,2.6,4.7)]
        for p in P:b.add(cyl(.05,.045,1.9,10),m,True,(p[0],p[1],0))
        for i in range(3):p,q=P[i],P[(i+1)%3];b.add(tube([(p[0],p[1],1.78),(q[0],q[1],1.78)],.035,6),m)
        b.obj()
def fontanna():
    """biały basen o średnicy 8,5 m, kula na postumencie, strumienie z obrzeża do środka i pióropusz pośrodku"""
    W=nm([(.3,'#e4e2da'),(.7,'#fbfaf6')],1.0,7,.55,.12,.02);R0=4.25;b=MB()
    b.add(lathe(pro([(R0+.02,0),(R0+.06,.1),(R0+.02,.2),(R0-.02,.3),(R0+.10,.42),(R0+.12,.56),(R0-.02,.68),(R0+.0,.76),(R0+.16,.86),(R0+.18,.98),(R0+.06,1.06),(R0-.32,1.06),(R0-.36,.98),(R0-.36,.2)],4),120),W)
    b.add(lathe(pro([(0,.3),(.62,.3),(.62,.55),(.5,.62),(.5,.8),(.58,.9),(.5,1.0),(.5,1.2),(.58,1.3),(.46,1.42),(.42,1.55),(.3,1.62),(0,1.64)],4),40),W);b.add(sph(.46,40,24),W,True,(0,0,2.02));b.obj()
    one(lathe([(0,.80),(R0-.34,.80)],100),water('#1f5f72',.05,2.4,.5,.06))
    wd=fade('#f2faff',1.0,2,((0,.85),(.6,.8),(1,.6)),.2,8);q=MB();rs=np.random.RandomState(5)
    for i in range(44):
        a=2*pi*(i+.5)/44;P=[]
        for t in np.linspace(0,1,14):r=(R0-.55)*(1-.70*t);z=.85+4*2.15*t*(1-t)*(1-.18*t);P.append((r*math.cos(a),r*math.sin(a),z))
        q.add(tube(P,[.02+.028*t for t in np.linspace(0,1,14)],6),wd)
        for _ in range(9):t=rs.uniform(.45,1);r=(R0-.55)*(1-.70*t);q.add(sph(rs.uniform(.015,.035),6,4),wd,True,(r*math.cos(a)+rs.normal(0,.05),r*math.sin(a)+rs.normal(0,.05),.85+4*2.15*t*(1-t)*(1-.18*t)-abs(rs.normal(0,.12))))
    for i in range(26):
        a=i*2.4;l=rs.uniform(.12,.5);H_=rs.uniform(1.5,2.4);P=[(l*t*math.cos(a),l*t*math.sin(a),2.45+H_*(1-(1-t*1.25)**2)-.35*max(0,t-.8)) for t in np.linspace(0,1,9)];q.add(tube(P,[.034*(1-.55*t) for t in np.linspace(0,1,9)],6),wd)
    for _ in range(260):q.add(sph(rs.uniform(.012,.034),6,4),wd,True,(rs.normal(0,.26),rs.normal(0,.26),2.6+abs(rs.normal(.9,.7))))
    for _ in range(420):a=rs.uniform(0,2*pi);r=abs(rs.normal(1.15,.25));q.add(sph(rs.uniform(.02,.05),6,4),wd,True,(r*math.cos(a),r*math.sin(a),.84+abs(rs.normal(0,.1))))
    o=q.obj();o.visible_shadow=False;rr(o,'woda')
def plytki(P,w,pas=.36,z=.03,d=.42,jasny=('#a9aaa8','#c8c8c4'),kr=1):
    """chodnik z szarych płyt z dwoma ciemnymi pasami i ciemnym krawężnikiem"""
    P=np.array(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(2,int(L[-1]/d));m=[nm([(.3,jasny[0]),(.7,jasny[1])],3,6,.8,.25,.02,coords='World'),nm([(.3,'#9a9b98'),(.7,'#bcbcb8')],3,6,.8,.25,.02,coords='World')];e=mat('#4c5054',.8);kw=mat('#83868a',.85);b=MB();rs=np.random.RandomState(int(abs(P[0][0]*7+P[-1][1]*13))%9973);k=max(5,int(round(w/.24)))
    f=lambda s:np.array([np.interp(s,L,P[:,0]),np.interp(s,L,P[:,1])]);D=L[-1]/n
    for i in range(n):
        p0,p1=f(i*D),f((i+1)*D);q0=f(max(0,i*D-.4));q1=f(min(L[-1],(i+1)*D+.4));n0=f(min(L[-1],i*D+.4))-q0;n1=q1-f(max(0,(i+1)*D-.4))
        n0=np.array([-n0[1],n0[0]])/np.hypot(*n0);n1=np.array([-n1[1],n1[0]])/np.hypot(*n1);g=.012/D
        for j in range(k):
            t0,t1=(j/k-.5)*w+.008,((j+1)/k-.5)*w-.008;tm=(t0+t1)/2;h=z+rs.uniform(0,.006);A,B_=p0+(p1-p0)*g,p1-(p1-p0)*g
            c=[(*(A+n0*t0),h),(*(B_+n1*t0),h),(*(B_+n1*t1),h),(*(A+n0*t1),h)];b.quads([c],e if abs(abs(tm)-w*pas)<w/k*.75 else m[rs.randint(2)])
        if kr:
            for s in(-1,1):b.quads([[(*(p0+n0*s*w/2),z+.03),(*(p1+n1*s*w/2),z+.03),(*(p1+n1*s*(w/2+.1)),z+.03),(*(p0+n0*s*(w/2+.1)),z+.03)][::s]],kw)
    # podsypka pod płytami (ciemne fugi)
    V=[];F=[]
    for i in range(n+1):
        p=f(i*D);q=f(min(L[-1],i*D+.4))-f(max(0,i*D-.4));q=np.array([-q[1],q[0]])/np.hypot(*q);V+=[(*(p+q*w/2),z-.012),(*(p-q*w/2),z-.012)]
    for i in range(n):F.append((2*i,2*i+1,2*i+3,2*i+2))
    b.add((np.array(V),F),mat('#6c6e6c',.95),False);b.obj()
def plat(P,m,z):return one((np.array([(x,y,z) for x,y in P],float),[tuple(range(len(P)))]),m,smooth=False)
def dist_l(x,y,Q):
    m=1e9
    for (x0,y0),(x1,y1) in zip(Q[:-1],Q[1:]):
        dx,dy=x1-x0,y1-y0;t=max(0,min(1,((x-x0)*dx+(y-y0)*dy)/(dx*dx+dy*dy+1e-9)));m=min(m,math.hypot(x-x0-t*dx,y-y0-t*dy))
    return m
def wew(x,y,P):
    c=False
    for (x0,y0),(x1,y1) in zip(P,P[1:]+P[:1]):
        if (y0>y)!=(y1>y) and x<(x1-x0)*(y-y0)/(y1-y0)+x0:c=not c
    return c
def korona(x,y,h,seed=0,c=('#3a6a26','#6f9a3a')):
    """odległe drzewo: gęsta, zaokrąglona korona z kilku kęp"""
    rs=np.random.RandomState(400+seed);b=MB();gm=mat(tuple(q*.55 for q in col(c[0])),.95);Q=[]
    b.add(cyl(.45,.3,h*.45,8),mat('#4a3a2c',.9),True)
    for k in range(11):
        a=k*2.4;t=rs.uniform(0,1);r=h*rs.uniform(.17,.24);q=np.array([h*.25*math.cos(a)*(1-.55*t),h*.25*math.sin(a)*(1-.55*t),h*(.46+.40*t)]);b.add(sph(r*.93,16,10),gm,True,tuple(q))
        d=rs.normal(0,1,(330,3));d/=np.linalg.norm(d,axis=1)[:,None];p=q+d*r*rs.uniform(.88,1.06,(330,1));D,u,v=basis(rs.normal(0,1,(330,3))*.55+d);w=.30*rs.uniform(.7,1.3,(330,1));Q.append(np.stack([p-u*w*.8,p-v*w,p+u*w*.8,p+v*w],1))
    b.quads(np.concatenate(Q),leaf(*c,tr=.25));b.obj((x,y,0))
def inwalida(x,y,rz,s=1):
    """biały symbol wózka na niebieskim miejscu parkingowym"""
    m=mat('#f2f2ee',.8);b=MB();pas=lambda P,w:[b.quads([[(p[0]-n[0],p[1]-n[1],0),(q[0]-n[0],q[1]-n[1],0),(q[0]+n[0],q[1]+n[1],0),(p[0]+n[0],p[1]+n[1],0)]],m) for p,q in zip(P[:-1],P[1:]) for d in [np.array(q)-np.array(p)] for n in [np.array([-d[1],d[0]])/np.hypot(*d)*w/2]]
    b.add(lathe([(0,0),(.15,0)],20),m,False,(-.12,1.0,0));pas([(-.12,.78),(-.08,.2),(.38,.2),(.62,-.36),(.8,-.28)],.13);pas([(-.1,.5),(.3,.5)],.1);pas([(.0+.52*math.cos(a),-.12+.52*math.sin(a)) for a in np.linspace(math.radians(125),math.radians(345),24)],.12);b.obj((x,y,.05),(0,0,rz),s)
def s_grabow():
    CX,CY,CH=-9.0,-25.0,10.6;KU=math.radians(-1.3);cam((CX,CY,CH),(CX+10*math.sin(KU),CY+10*math.cos(KU),CH-10*math.tan(math.radians(16.7))),25.7)
    sky([(0,'#d6ebf7'),(.07,'#a5d2f2'),(.25,'#5ea8e6'),(1,'#2468bc')],1,1.12,clouds=[(.60,'#ffffff',.55)]);sun(146,40,4.4,'#ffeccb',1.0)
    asf=nm([(.3,'#4d5054'),(.7,'#5f6266')],1.2,8,.9,.2,.02,coords='World');plane(asf,220,0);chod=nm([(.3,'#a4a5a2'),(.7,'#c2c2bd')],2.2,7,.85,.3,.02,coords='World')
    n_=(math.cos(NA),math.sin(NA));fn=lambda s,o:(NN[0]+n_[0]*s+n_[1]*o,NN[1]+n_[1]*s-n_[0]*o)      # s wzdłuż pierzei, o = odsunięcie na południe
    w_=(math.cos(WA),math.sin(WA));fw=lambda s,o:(WN[0]-w_[0]*s+w_[1]*o,WN[1]-w_[1]*s-w_[0]*o)      # s na południe, o = na wschód
    # ---- wyspa: trawnik, ścieżki, plac wokół fontanny
    OB=[(-20.3,24.6),(-6,18.0),(6,12.0),(15.5,7.3),(19.3,3.6),(21.0,-1.5),(21.2,-9),(19.6,-13.6),(16.0,-15.6),(11.5,-14.6),(4,-12.9),(-8,-10.6),(-18,-8.9),(-22.6,-7.2),(-23.6,-3.6),(-22.6,6),(-21.4,17),(-20.9,22.8)]
    O2=[tuple(q) for q in spl(OB+[OB[0]],6)];plat(O2[:-1],nm([(.35,'#446c1e'),(.65,'#5f8a30')],.5,8,.95,.4,.04,coords='World'),.02);plytki(O2,2.2,.36,.045)
    S1=[(-4.2,4.9),(-18.6,22.0)];S2=[(2.9,5.7),(6.1,11.0)];S3=[(6.2,-2.0),(18.7,-11.6)];S4=[(-2.2,-6.0),(-4.0,-10.6)];S5=[(-6.4,-1.0),(-22.4,-4.2)];SS=(S1,S2,S3,S4,S5)
    for q in SS:plytki([tuple(p) for p in spl(q,8)],2.0,.33,.05)
    b=MB();cm=[nm([(.3,'#a4a5a2'),(.7,'#c4c4c0')],3,6,.8,.25,.02,coords='World'),nm([(.3,'#969794'),(.7,'#b6b6b2')],3,6,.8,.25,.02,coords='World')];e=mat('#4c5054',.8);rs=np.random.RandomState(2)
    one(lathe([(4.1,.04),(6.75,.04)],96),mat('#6c6e6c',.95))
    for r in np.arange(4.42,6.7,.25):
        n=int(2*pi*r/.42)
        for i in range(n):a0,a1=2*pi*(i+.03)/n,2*pi*(i+.97)/n;b.quads([[(r*math.cos(a0),r*math.sin(a0),.06),((r+.235)*math.cos(a0),(r+.235)*math.sin(a0),.06),((r+.235)*math.cos(a1),(r+.235)*math.sin(a1),.06),(r*math.cos(a1),r*math.sin(a1),.06)]],e if r<4.6 or 6.1<r<6.35 else cm[rs.randint(2)])
    b.obj()
    # rabata: biały grys, bukszpany, wrzosy i ławki w pięciu łukach między ścieżkami
    AN=sorted(math.atan2(q[0][1]+(q[-1][1]-q[0][1])*.06,q[0][0]+(q[-1][0]-q[0][0])*.06)%(2*pi) for q in SS);gr=nm([(.35,'#d8d6ce'),(.6,'#ffffff')],14,6,.9,.9,.05,coords='World');kb=mat('#8b8e90',.85);bz=[];wr=[[],[]]
    for i,a in enumerate(AN):
        a0,a1=a+.185,(AN[(i+1)%5]-a)%(2*pi)+a-.185;T_=np.linspace(a0,a1,40);V=[];F=[]
        for t in T_:V+=[(6.72*math.cos(t),6.72*math.sin(t),.07),(8.25*math.cos(t),8.25*math.sin(t),.07)]
        for j in range(39):F.append((2*j,2*j+1,2*j+3,2*j+2))
        one((np.array(V),F),gr);one(tube([(8.28*math.cos(t),8.28*math.sin(t),.05) for t in T_],.07,6),kb);one(tube([(6.7*math.cos(t),6.7*math.sin(t),.05) for t in T_],.06,6),kb)
        am=(a0+a1)/2;lawka(7.15*math.cos(am),7.15*math.sin(am),am-pi/2)
        for t in np.arange(a0+.09,a1-.05,.2):
            if abs(t-am)*7.1>1.35:bz.append(kula(7.2*math.cos(t),7.2*math.sin(t),.27,0,0,520))
        for j,t in enumerate(np.arange(a0+.05,a1-.02,.115)):wr[j%2].append(kula(7.88*math.cos(t),7.88*math.sin(t),.2,0,0,240,j,1))
    rr(MB().quads(np.concatenate(bz),leaf('#4c7a1e','#a8b83a',.25)).obj(),'drzewo');MB().quads(np.concatenate(wr[0]),leaf('#c02a5c','#f07a9c',.25)).obj();MB().quads(np.concatenate(wr[1]),leaf('#d8447a','#e8d05a',.25)).obj()
    fontanna()
    TA=[(-20.6,7.2),(-13.4,8.6),(-12.6,15.4),(-20.4,17.0)]
    plat(TA,chod,.06);stol(-18.2,10.0,.2);stol(-15.0,12.6,.2)
    def poza(x,y):
        r=math.hypot(x,y)
        return r<8.4 or not wew(x,y,OB) or dist_l(x,y,OB+[OB[0]])<1.25 or any(dist_l(x,y,q)<1.12 for q in SS) or wew(x,y,TA)
    grass((-23,21,-15,25),34000,.085,('#48741f','#7fa03e'),None,poza,3,.016,.5,(.7,1.2),.13,14);flowers((-23,12,-12,14),110,[('daisy','#ffffff','#f2b705',.1)],None,poza,(.5,.8))
    # ---- chodniki przy domach, miejsca parkingowe, pasy
    plat([fn(-1,0),fn(81,0),fn(81,3.6),fn(-1,3.6)],chod,.08);plat([fw(-1.5,0),fw(54,0),fw(54,3.8),fw(-1.5,3.8)],chod,.08)
    bi=mat('#eceae4',.8);cz=mat('#a8443a',.85);ln=MB()
    def linia(p,q,sz=.13,m=bi,z=.03):
        p,q=np.array(p),np.array(q);d=q-p;d=d/np.hypot(*d);n=np.array([-d[1],d[0]])*sz/2;ln.quads([[(*(p-n),z),(*(q-n),z),(*(q+n),z),(*(p+n),z)]],m)
    for s in np.arange(27,79,2.75):linia(fn(s,3.7),fn(s+1.3,8.6))
    for s in np.arange(1,50,2.7):linia(fw(s,3.9),fw(s+1.0,8.7))
    for y in np.arange(-5,20,2.75):x=-23.9 if y<4 else -22.6;linia((x-.2,y),(x-5.2,y-1.0))
    for i in range(9):linia(fn(21.5,9.6+i*.0+i*.95),fn(17.0,9.6+i*.95),.5,bi if i%2 else cz)
    plat([(-23.2,20.3),(-28.0,19.4),(-28.4,23.2),(-23.5,24.0)],mat('#2f62c8',.8),.035);[linia((-13.2+i*2.75,-11.3-i*.42),(-9.6+i*2.75,-17.6-i*.42)) for i in range(-2,8)];inwalida(-25.8,21.6,1.35,.95)
    for q in([(-23.2,20.3),(-28.0,19.4),(-28.4,23.2),(-23.5,24.0)],):[linia(q[i],q[(i+1)%4],.13,bi,.045) for i in range(4)]
    ln.obj()
    for p,q in(((12,20.4),(33,10.6)),):plytki([p,q],1.3,.5,.1,.6,kr=0)
    # ---- samochody
    KA=['#f2f2f0','#1d2024','#8d9296','#c42420','#2a4a7a','#b8bcc0','#40464c','#7a1a22','#f2f2f0','#2c6a5c','#8d9296','#1d2024'];rs=np.random.RandomState(8);k=0
    for s in np.arange(27,79,2.75):
        k+=1
        if rs.rand()<.80:x,y=fn(s+2.05,6.0);auto(x,y,NA+pi/2+.25*0+math.radians(-15)*-1,KA[k*5%12],k%3)
    for s in np.arange(1,50,2.7):
        k+=1
        if rs.rand()<.72:x,y=fw(s+1.9,6.2);auto(x,y,WA+pi/2+math.radians(12),KA[k*7%12],k%3)
    for y in np.arange(-5,17,2.75):
        k+=1
        if rs.rand()<.62:x=-23.9 if y<4 else -22.6;auto(x-2.9,y+.95,math.radians(11),KA[k*5%12],k%3)
    for j,s in enumerate(np.arange(3,20,3.0)):
        p=np.array([12,20.4])+np.array([21,-9.8])/23.2*s;auto(p[0]+1.35,p[1]+2.9,math.radians(-25-90+180-12),KA[(j*5+3)%12],j%3)
    # ---- domy
    hotel();rozowa();zolty_niski();n1();n2();n3()
    niski(39.4,12.8,3.7,4.7,'#f0dcc4',((.13,1.5),(.78,1.7)),((.46,'#4a2418'),),'#c4683a','#a4502c');niski(52.2,14.6,3.7,5.7,'#f8f6f0',((.12,1.1),(.62,1.0),(.9,1.0)),((.3,'#5a2c1a'),(.48,'#7a3a1e')),'#ca602c','#aa4a22');niski(66.8,13.2,4.7,6.4,'#f2dc94',((.1,1.8),(.9,1.6)),((.36,'#3a2c26'),(.62,'#5a3320')),'#6a2430','#54202a',lu=2)
    # ulica Kaliska i dalsza zabudowa
    dom((-62,49.5),0,math.radians(-7),22,9,4.0,'#e8a486',lambda b,y:([okn(b,q,y,2.1,1.3,1.5) for q in(-8,-4.5,2.5,6)],drz(b,-1,y,1.6,2.6,'#4a2c1a'),dach(b,22,9,4.0,4.6,'#d9632a',.4,'#b84a1e'),szczyt_b(b,22,9,4,4.6,'#e8a486')))
    for x,y,rz,w,d,h,rh,c,r_ in((-52,66,-.1,12,9,6.6,4,'#b06a50','#8a4230'),(-38,72,.05,14,10,7.5,4.2,'#e6dcc8','#9a4030'),(-19,68,-.15,16,9,6.8,4.4,'#d8ccb4','#7a3a2c'),(2,66,-.2,18,10,6.5,4.4,'#c8d8cc','#8a3a2c'),(24,61,-.2,16,9,6.2,4.5,'#e8d8b8','#c0562a'),(46,56,-.2,18,10,6.5,4.6,'#dcd0ba','#8a4230'),(66,44,-.25,16,10,7,4.6,'#f0e2c0','#a04430'),(-66,30,1.4,18,10,7,4.6,'#e6dac0','#8a4230'),(-62,4,1.42,16,10,6.5,4.4,'#d8ccb4','#7a3a2c')):
        b=MB();b.add(box(w,d,h,0),tynk(c),False);dach(b,w,d,h,rh,r_,.4);szczyt_b(b,w,d,h,rh,c);[okn(b,q,-d/2,h*.66,.9,1.4) for q in np.linspace(-w/2+1.6,w/2-1.6,int(w/2.8))];komin(b,w*.2,.5,h+rh-1);b.obj((x,y,0),(0,0,rz))
    wieza(-60,66,.86,.35,14.5)                                                                                   # klasztor za hotelem
    b=MB();dk=mat('#2c3036',.6,.3);b.add(box(4,4,17,0),tynk('#c9a890'),False);b.add(lathe([(2.5,0),(1.5,2.2),(.12,12),(0,12.4)],8),dk,False,(0,0,17));b.add(sph(.2,10,8),GOLD(),True,(0,0,29.6));b.obj((-1.5,101,0),(0,0,.3))   # ciemna iglica za białym domem
    # ---- latarnie, herb, znaki
    for x,y,rz,h,dw in((2.6,13.6,pi*.9,5.3,0),(-8.6,-1.9,pi*.95,5.3,0),(-12.0,18.8,-.3,5.3,0),(9.4,-2.9,pi*.8,5.3,0),(-21.2,2.4,pi,5.3,0)):latarnia(x,y,rz,h,dw)
    for s in(18,36,58,74):latarnia(*fn(s,3.2),NA,5.6,1)
    for s in(9,31):latarnia(*fw(s,3.2),WA,5.6,1)
    def herb_r(x,y,rz=0,s=1.0):
        k=mat('#17191b',.5,.5);b=MB();[b.add(cyl(.05,.05,3.3*s,10),k,True,(q,0,0)) for q in(-.85*s,.85*s)];b.add(box(1.7*s,.05,.28*s),mat('#7a1e1c',.6),False,(0,0,3.15*s));b.obj((x,y,0),(0,0,rz));choragiew_herb(x-.56*s*1.12*math.cos(rz),y-.56*s*1.12*math.sin(rz)-.03,1.12*s,rz,top=2.62)
    herb_r(-19.7,-1.2,-.35,1.35);herb_r(-15.6,20.2,0,1.0)
    def znak(x,y,c,h=2.6,r=0):b=MB();b.add(cyl(.035,.035,h,8),mat('#a8acb0',.4,.6),True);b.add(box(.62,.04,.62),mat(c,.4),False,(0,-.04,h-.1));b.obj((x,y,0),(0,0,r))
    znak(-24.6,-6.0,'#2a6ad0');znak(*fn(33,4.0),'#2a6ad0');znak(*fn(60,4.0),'#2a6ad0')
    # ---- drzewa: kuliste przy domach, młode z palikami na skwerze
    for i,s in enumerate((21.5,36.4,47.5,61.0,72)):drzewko(*fn(s,2.4),4.7,31+i,0,('#5a8a2c','#9abf48'),30,.62)
    for i,s in enumerate((4.2,19.5,28,37)):drzewko(*fw(s,2.6),4.6,41+i,0,('#4f8a2c','#8fbd4a'),30,.62)
    for i,(x,y,h) in enumerate(((-13.6,3.4,4.3),(-9.0,13.0,4.0),(-1.6,13.6,4.0),(11.8,4.4,4.2),(-17.4,-5.9+1.6,4.4),(10.2,-8.8,4.2),(15.2,-3.4,4.2))):drzewko(x,y,h,51+i,1)
    for i in range(30):korona(-95+i*6.8+U(-2,2),U(84,108),U(11,16.5),i)
    # gołębie na ścieżce
    def golab(x,y,rz,s=.8,je=0):
        b=MB();g=mat('#8a93a0',.75);c=mat('#59636f',.7);b.add(lathe(pro([(0,-.34),(.05,-.3),(.1,-.18),(.145,0),(.135,.14),(.08,.25),(0,.29)],5),18),g,True,(0,0,.24),(0,pi/2-.32,0));P=[(.2,0,.3),(.27,0,.38),(.29,0,.48)] if not je else [(.2,0,.28),(.31,0,.24),(.36,0,.13)];Q=spl(P,4);b.add(tube(Q,np.linspace(.085,.05,len(Q)),10),mat('#3f6258',.35,.35),True);h=P[-1];b.add(sph(.06,14,10),c,True,h);b.add(lathe([(.016,0),(0,.06)],8),mat('#2c2c2c',.5),True,(h[0]+.05,0,h[2]-.005),(0,pi/2+.2,0))
        for q in(-1,1):b.add(sph(.13,16,8,.32),g,True,(-.06,q*.115,.27),(q*1.35,.2,0),(1.75,1,1));b.add(box(.2,.015,.022),c,False,(-.12,q*.142,.27),(0,.28,0));b.add(tube([(.02,q*.05,.14),(.03,q*.05,.01),(.08,q*.05,.005)],.011,5),mat('#c4563a',.6))
        b.add(box(.26,.13,.022),c,False,(-.4,0,.14),(0,-.28,0));b.obj((x,y,.06),(0,0,rz),s)
    for x,y,rz,j in((-3.2,-8.2,.5,0),(-3.9,-8.9,2.4,1),(-2.6,-9.0,-.4,0)):golab(x,y,rz,.8,j)
    return dict(fog=('#cfe2f0',.0014,40,0),bloom=.04,vig=.14,exp=.10,sat=1.04)
