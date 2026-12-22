"""Motyw „Zimna pustka” (tundra na skraju tajgi): śnieżna równina, zamarznięte jezioro odbijające niebo, czum z ciepłym światłem, sanie i renifery, rzadkie, powykręcane modrzewie. Jednostka = 1 m, lód z=0.
v/bin/python -W ignore grafika/pustka/tundra.py <katalog> [-w 1600] [-s 16]     Potem zloz.py tundra."""
import sys,os,json;P_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[P_,os.path.dirname(P_)+'/noc']
from scena import *;from zwierz import *
R=json.load(open(P_+'/uklad.json'))['tundra'];F,HO,OKO=R['f'],R['ho'],R['oko'];kit.reset(3018);kamera(F,HO,OKO)
KA=lambda x,y:((x-800)/F,1,(HO-y)/F);_=0
swiat(NB.swiat([(0,'#3f7a86'),(.06,'#2a5a76'),(.2,'#173a5c'),(.5,'#0d2342'),(1,'#081730')],None,0,1024,.01,60),1.75,1.0)
sun(66,20,1.35,'#a8c8f4',3);area((-10,-4,14),(2,14,0),900,'#9cc0f0',12)
def X_(px,Y):return (px-800)/F*Y
SN=nm([(.3,'#d6e4f6'),(.7,'#f2f8ff')],1.1,9,.80,.35,.04,coords='World',Subsurface_Weight=.12,Subsurface_Scale=.15);SD=nm([(.3,'#dce8f8'),(.7,'#eef5ff')],.12,6,.85,.15,.05,coords='World');SC=mat('#eef4ff',.8,Subsurface_Weight=.15,Subsurface_Scale=.08)
def jez(X,Y):      # odległość od brzegu jeziora (<0 – lód)
    le=-6-.42*Y+1.5*np.sin(Y*.27+1)+.7*np.sin(Y*.63);pr=3.2+.25*Y+1.2*np.sin(Y*.31+.5)+.5*np.sin(Y*.8);yn=6.75+.55*np.sin(X*.45+.5)+.22*np.sin(X*1.3)+.012*(X+2)**2;yf=66+5*np.sin(X*.07);return np.maximum(np.maximum(np.maximum(le-X,X-pr),yn-Y),Y-yf)
def teren(X,Y):
    d=jez(X,Y);z=-.35+.42*smooth(-.9,.7,d)+.30*smooth(.3,4.5,d)+.16*fbm(X*.16,Y*.16,5,1)*smooth(0,3,d)+.05*fbm(X*.7,Y*.7,4,2)*smooth(0,1.5,d)
    u=(X*.30+Y*.95+1.2*fbm(X*.25,Y*.25,3,14))/.95;f=u%1;z=z+.085*np.where(f<.75,(f/.75)**1.5,1-(f-.75)/.25)*np.clip(fbm(X*.22,Y*.35,4,17)*1.6+.35,0,1)*smooth(.6,3,d)*smooth(26,14,Y)      # zastrugi – śnieg rzeźbiony wiatrem
    z=z+.70*smooth(4.5,12,X-1-.1*Y)*smooth(17,8.5,Y)+.55*smooth(3.5,10,-X-1-.1*Y)*smooth(16,8,Y)
    z=z+.55*np.exp(-(((X-X_(1248,27.))/6.)**2+((Y-28.5)/5.5)**2));return z+smooth(70,160,Y)*2.2+smooth(120,330,Y)*(8+16*fbm(X*.0065,Y*.006,4,3)+17*np.exp(-((X+170)/75)**2)+12*np.exp(-((X-205)/60)**2))
r=np.random.RandomState(9);SL=[]
def trop(P,rozst,krok,wi):
    Q=spl([(x,y,0) for x,y in P],26);L=0;k=0
    for p,q in zip(Q,Q[1:]):
        p,q=np.array(p),np.array(q);L+=np.linalg.norm(q-p)
        if L>=krok:L=0;d=(q-p)/np.linalg.norm(q-p);n=np.array([-d[1],d[0],0]);k+=1;c=q+n*(rozst if k%2 else -rozst)+r.normal(0,.015,3);SL.append((c[0],c[1],math.atan2(d[1],d[0]),wi))
trop([(X_(1360,4.9),4.9),(X_(1392,7.5),7.5),(X_(1330,12),12.),(X_(1236,17),17.),(X_(1262,22),22.),(X_(1250,26),26.)],.11,.50,1.);trop([(X_(-60,5.6),5.6),(X_(300,5.3),5.3),(X_(700,5.5),5.5),(X_(1080,5.4),5.4),(X_(1400,6.4),6.4),(X_(1470,10.),10.),(X_(1420,17),17.),(X_(1400,25),25.)],.12,.62,.72)
def terenS(X,Y):
    z=teren(X,Y);dz=np.zeros_like(z)
    for x,y,a_,k in SL:
        m=(np.abs(X-x)<.4)&(np.abs(Y-y)<.4)
        if m.any():dx,dy=X[m]-x,Y[m]-y;u=dx*math.cos(a_)+dy*math.sin(a_);v=-dx*math.sin(a_)+dy*math.cos(a_);q=(u/(.15*k))**2+(v/(.085*k))**2;dz[m]+=-.085*k*np.exp(-q**1.5)+.02*k*np.exp(-((np.sqrt(q)-1.45)/.38)**2)
    return z+dz
g=lambda x,y:float(teren(np.array(float(x)),np.array(float(y))))
terrain(-16,16,2.3,20,.05,terenS,SN);terrain(-22,22,19.95,44,.14,terenS,SN);terrain(-60,60,43.9,72,.4,teren,SD);terrain(-46,-15.9,6,20.1,.15,teren,SN);terrain(15.9,46,6,20.1,.15,teren,SN);terrain(-60,-21.9,19.9,44,.3,teren,SN);terrain(21.9,60,19.9,44,.3,teren,SN);terrain(-330,330,71,470,1.7,teren,SD)
# lód: ciemna, gładka tafla z pęknięciami i nawianym śniegiem
def lod():
    m=bpy.data.materials.new('lod');m.use_nodes=True;t=m.node_tree;b=kit._bsdf(m);N=t.nodes.new;L=t.links.new;ge=N('ShaderNodeNewGeometry');b.inputs['Roughness'].default_value=.06;b.inputs['IOR'].default_value=1.31;b.inputs['Specular IOR Level'].default_value=.5
    def szum(sc,st,det=6,dist=0):mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;n.inputs['Distortion'].default_value=dist;L(ge.outputs['Position'],mp.inputs[0]);L(mp.outputs[0],n.inputs['Vector']);return n.outputs[0]
    baza=ramp(t,[(.3,'#04141e'),(.7,'#0a2c3a')]);L(szum(.35,(1,1,1)),baza.inputs[0]);v=N('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=.27;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.55,1);L(ge.outputs['Position'],mp.inputs[0]);wa=N('ShaderNodeMix');wa.data_type='VECTOR';wa.inputs[0].default_value=.22;L(mp.outputs[0],wa.inputs[4]);n3=N('ShaderNodeTexNoise');n3.inputs['Scale'].default_value=.8;n3.inputs['Detail'].default_value=5;L(ge.outputs['Position'],n3.inputs['Vector']);sk=N('ShaderNodeVectorMath');sk.operation='SCALE';sk.inputs[3].default_value=9;L(n3.outputs['Color'],sk.inputs[0]);L(sk.outputs[0],wa.inputs[5]);L(wa.outputs[1],v.inputs['Vector'])
    pe=ramp(t,[(0,(.62,.80,.90)),(.012,(.22,.42,.52)),(.035,(0,0,0))]);L(v.outputs['Distance'],pe.inputs[0]);ad=N('ShaderNodeMix');ad.data_type='RGBA';ad.blend_type='ADD';ad.inputs[0].default_value=.55;L(baza.outputs[0],ad.inputs[6]);L(pe.outputs[0],ad.inputs[7])
    s=ramp(t,[(.55,(0,0,0)),(.63,(1,1,1))]);L(szum(.16,(1,2.6,1),9,.4),s.inputs[0]);mx=N('ShaderNodeMix');mx.data_type='RGBA';L(s.outputs[0],mx.inputs[0]);L(ad.outputs[2],mx.inputs[6]);mx.inputs[7].default_value=(.80,.88,.96,1);L(mx.outputs[2],b.inputs['Base Color']);ro=N('ShaderNodeMapRange');ro.inputs[3].default_value=.05;ro.inputs[4].default_value=.8;L(s.outputs[0],ro.inputs[0]);L(ro.outputs[0],b.inputs['Roughness']);return m
one((np.array([(-60,5,0),(60,5,0),(60,74,0),(-60,74,0)],float),[(0,1,2,3)]),lod(),smooth=False)
# ================= czum: stożek z żerdzi i skór, w środku ogień
CX,CY=X_(1248,27.5),27.5;CZ_=g(CX,CY)-.06;H_c,RC=4.1,2.15;zer=nm([(.3,'#4a3828'),(.7,'#86694a')],2,8,.85,.5,.02,0,(6,6,.6));b=MB()
for i in range(18):q=i*2*pi/18+.1;d=np.array([math.cos(q),math.sin(q),0]);b.add(tube([tuple(d*RC+[0,0,-.05]),tuple(-d*.34+[0,0,H_c+.62+.12*math.sin(i*2.3)])],[.045,.028],8),zer)
b.obj((CX,CY,CZ_))
def plaszcz(q0,q1,dz0,dz1,m,k=1.,n=60,sn=False):
    V=[];F_=[];nz=16
    for i in range(n+1):
        q=q0+(q1-q0)*i/n
        for j in range(nz+1):t=dz0+(dz1-dz0)*j/nz;rr=RC*(1-t)*k+.10*(1-t)+.03+.035*math.sin(q*9)*(1-t)+.02*math.sin(q*23+t*8)*(1-t);V.append((rr*math.cos(q),rr*math.sin(q),t*H_c+(.03*math.sin(q*13) if j==nz else 0)))
    F_=[(i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1) for i in range(n) for j in range(nz)];o=one((np.array(V),F_),m,(CX,CY,CZ_));s=o.modifiers.new('g','SOLIDIFY');s.thickness=.035;return o
sko=nm([(.30,'#6a4c34'),(.5,'#96724e'),(.72,'#b8946a')],1.1,9,.9,.5,.03,0,(2,2,1),Transmission_Weight=.0,Subsurface_Weight=.35,Subsurface_Scale=.4);sk2=nm([(.30,'#7a5a40'),(.55,'#a8845c'),(.75,'#c8a67c')],1.4,9,.9,.5,.03,0,(2,2,1),Subsurface_Weight=.35,Subsurface_Scale=.4);DR=-pi/2-.38      # wejście zwrócone lekko w lewo, do widza
plaszcz(DR+.30,DR+2*pi-.30,.0,.52,sko);plaszcz(DR+.20,DR+2*pi-.20,.46,.86,sk2,1.03)
for t,h_ in((.40,.05),(.44,.03),(.80,.04)):      # haftowane pasy
    m_=nm([(.38,'#b02a24'),(.47,'#f0e0b8'),(.54,'#1f4a7a'),(.62,'#e0a838')],9,0,.9,.2,.01);V=[];n=90
    for i in range(n+1):q=DR+.34+(2*pi-.68)*i/n;rr=RC*(1-t)*(1.03 if t>.46 else 1)+.10*(1-t)+.085+.035*math.sin(q*9)*(1-t);V+=[(rr*math.cos(q),rr*math.sin(q),t*H_c-h_),(rr*math.cos(q),rr*math.sin(q),t*H_c+h_)]
    one((np.array(V),[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]),m_,(CX,CY,CZ_))
b=MB();b.add(box(1.02,.02,1.75,.05),em('#ffa448',2.3),False,(0,0,0));d=np.array([math.cos(DR),math.sin(DR)]);rd=RC*.74;b.obj((CX+d[0]*(rd-.55),CY+d[1]*(rd-.55),CZ_),(-.0,0,DR+pi/2));plaszcz(DR+.16,DR+.40,.0,.47,sk2,1.05,8)
pt((CX,CY-.3,CZ_+1.1),420,'#ff9a42',.25);area((CX+d[0]*rd,CY+d[1]*rd,CZ_+1.0),(CX+d[0]*7,CY+d[1]*7,CZ_-.5),150,'#ffa048',.8)
V=[];n=70      # śnieg na północnym stoku i u podstawy
for i in range(n+1):
    q=i*2*pi/n
    for u,h in((.02,.34+.10*math.sin(q*5)),(.22,.24),(.55,.06),(.9,-.10)):V.append(((RC+.02+u*(.9+.2*math.sin(q*3)))*math.cos(q),(RC+.02+u*(.9+.2*math.sin(q*3)))*math.sin(q),h if abs((q-DR+pi)%(2*pi)-pi)>.42 else min(h,.02)))
one((np.array(V),[(i*4+j,i*4+j+1,(i+1)*4+j+1,(i+1)*4+j) for i in range(n) for j in range(3)]),SN,(CX,CY,CZ_))
KO=(CX,CY,CZ_+H_c+.45)
# sanie (narty) z ładunkiem, zapas drewna, narty wbite w śnieg, latarenka
dw=wood('#8a6238','#5a3c20',.6);b=MB()
for q in(-1,1):b.add(tube(spl([(-1.25,q*.34,.05),(.7,q*.34,.05),(1.15,q*.34,.14),(1.42,q*.33,.42)],7),.035,8),dw);[b.add(tube([(x,q*.34,.05),(x-.05,q*.27,.46)],.024,7),dw) for x in(-1.0,-.35,.3,.85)]
[b.add(box(2.15,.10,.03,.45),dw,False,(-.1,-.27+i*.135,0)) for i in range(5)];b.add(sph(1,20,12),sko,True,(-.35,0,.66),sc=(.72,.30,.24));b.add(sph(1,20,12),sk2,True,(.42,0,.60),sc=(.34,.28,.17));[b.add(tube(spl([(x,-.32,.46),(x,-.22,.86),(x,.0,.93),(x,.22,.86),(x,.32,.46)],4),.012,5),mat('#b03028',.8),True) for x in(-.75,-.35,.05)];b.add(sph(1,18,8),SC,True,(-.35,.04,.86),sc=(.55,.20,.07));x,y=X_(1392,24.5),24.5;b.obj((x,y,g(x,y)-.02),(0,0,.18),1.05,bevel=.005)
b=MB();
for i in range(26):k=i%7;w=i//7;b.add(cyl(.085,.08,1.0,12),zer,True,(-.6+k*.18+.09*(w%2),0,.08+w*.155),(pi/2,0,0))
b.add(sph(1,18,8),SC,True,(-.05,-.5,.70),sc=(.62,.55,.07));x,y=X_(1150,29.5),29.5;b.obj((x,y+.5,g(x,y)),(0,0,-.2));b=MB();x,y=X_(1182,26.),26.;[b.add(tube(spl([(q,0,-.3),(q*1.1,.0,1.5),(q*1.12,-.05,1.85),(q*1.12,-.22,2.02)],6),.032,7),dw,sc=(1,1,1)) for q in(-.10,.10)];b.obj((x,y,g(x,y)),(.10,.06,0))
def latarenka(x,y,z,s=1.,en=60):
    zla=mat('#1c2226',.45,.6);b=MB();b.add(lathe(pro([(0,0),(.075,0),(.080,.02),(.06,.03),(0,.03)],4),24),zla,True);b.add(lathe(pro([(0,.21),(.075,.21),(.06,.235),(.03,.26),(0,.262)],4),24),zla,True)
    for i in range(4):q=i*pi/2+.4;b.add(tube([(.064*math.cos(q),.064*math.sin(q),.02),(.064*math.cos(q),.064*math.sin(q),.215)],.004,6),zla)
    b.add(tube([(.05*math.cos(q),0,.255+.07*math.sin(q)) for q in np.linspace(0,pi,14)],.004,6),zla);b.obj((x,y,z),(0,0,.3),s);one(lathe(pro([(0,.03),(.030,.05),(.036,.10),(.018,.16),(0,.185)],6),20),em('#ffbe6a',16),(x,y,z),sc=s);pt((x,y-.02,z+.13*s),en,'#ffa654',.05)
LT=(X_(1300,24.),24.);LT=(*LT,g(*LT)-.03);latarenka(*LT,2.2,120)
# renifery
for i,(px,Y,pz_,rz,s) in enumerate(((1330,31.,0,2.9,1.),(1452,27.,1,.25,1.02),(1512,29.5,0,.5,1.),(1568,33,2,2.6,.96),(1112,37.,0,3.05,1.),(1052,43,1,.05,1.),(972,49,0,.1,.95),(1424,39,1,3.05,.95))):o=razem(renifer(pz_,i));x=X_(px,Y);o.location=(x,Y,g(x,Y)-.05);o.rotation_euler=(0,0,rz);o.scale=(s*1.12,)*3
# ================= tajga: rzadkie, powykręcane modrzewie i karłowate świerki, w głębi ciemny pas lasu
LS_=leaf('#1a322c','#2e4a3c',.08);SW=[szer(swierk(h,40+i,1.15,.02,LS_,szer=w,snieg=SC)) for i,(h,w) in enumerate(((5.,.155),(6.5,.125),(4.,.18),(8.,.115)))]
def modrzew(h=5.,seed=0):      # bez igieł, przygięty wiatrem
    r=np.random.RandomState(seed);b=MB();ko=nm([(.3,'#2e2622'),(.7,'#6a5a4e')],5,8,.95,.9,.03,0,(3,3,.6));P=[(0,0,-.2)];d=np.array([.10,0,1.])
    for i in range(8):P.append(tuple(np.array(P[-1])+d/np.linalg.norm(d)*h/7.6));d=d+np.array([r.uniform(-.13,.20),r.uniform(-.1,.1),0])
    S=spl(P,5);n=len(S);b.add(tube(S,list(np.linspace(.080*h/5,.010,n)),9),ko)
    for i in range(int(62*h/5)):
        t=r.uniform(.20,.98);k=int(t*(n-1));p=np.array(S[k]);a_=r.uniform(0,2*pi);l=h*(.05+.20*(1-t)**.8)*r.uniform(.6,1.15);e=p+np.array([math.cos(a_)*l+.22*l,math.sin(a_)*l,l*r.uniform(-.10,.34)]);m_=(p+e)/2+[0,0,-.06*l];T_=spl([tuple(p),tuple(m_),tuple(e)],5);b.add(tube(T_,list(np.linspace(.022*(1.1-t)*h/5+.004,.003,len(T_))),5),ko);c=np.array(T_[1:]);dd=e-p;sd=np.array([-dd[1],dd[0],0]);sd/=np.linalg.norm(sd)+1e-6;poducha(b,c+[0,0,.008],sd,.018*np.linspace(1,.4,len(c))*h/5+.004,.022*np.linspace(1,.4,len(c))*h/5+.003,SC)
        for j in range(3):q=np.array(T_[r.randint(3,len(T_))]);f=q+np.array([r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.3,.7)])*l*.30;b.add(tube([tuple(q),tuple(f)],[.005,.002],4),ko)
    return szer(b.obj())
MO_=[modrzew(h,i) for i,h in enumerate((5.4,4.2,6.2,3.2))]
for i,(k,px,Y,s) in enumerate(((2,30,15.5,1.05),(0,104,20.,1.05),(1,-22,13.,1.1),(3,172,24.,1.1),(0,214,33,1.),(1,64,30,1.15),(2,-60,24,1.2),(3,300,46,1.2),(1,1590,18.,1.15),(2,1648,21,1.2),(0,1536,42,1.),(3,1470,50,1.3))):x=X_(px,Y);inst(MO_[k],(x,Y,g(x,Y)-.05),i*1.1-.4 if i%2 else .1*i,s)
for i,(k,px,Y,s) in enumerate(((0,146,27.,.82),(1,18,26.,1.),(2,238,40.,.9),(3,-40,36,1.),(2,90,38,1.1),(1,186,52,1.),(0,1612,29,1.1),(3,1650,34,1.1),(2,1560,48,1.),(1,1500,60,1.),(2,1070,66,.9),(0,1120,68,1.),(1,520,74,.9),(2,470,76,.8),(3,398,72,.9),(0,340,68,1.),(2,20,15.4,.40),(0,1580,10.8,.30),(2,1500,12.6,.26))):x=X_(px,Y);inst(SW[k],(x,Y,g(x,Y)-.08),i*1.7,s)
rs=np.random.RandomState(4);SD_=[szer(swierk(h,70+i,.7,.02,LS_,szer=w,snieg=SC)) for i,(h,w) in enumerate(((8.,.13),(10.,.11),(6.5,.15)))]
for i in range(1500):
    Y=float(rs.uniform(84,330));px=rs.uniform(-120,1720);x=X_(px,Y);ge_=float(fbm(np.array(x*.011),np.array(Y*.010),4,31));
    if ge_<(.02 if Y>150 else .16)-.25*(abs(px-800)>620):continue
    inst(SD_[int(rs.randint(0,3))],(x,Y,g(x,Y)-.2),rs.uniform(0,6.28),rs.uniform(.55,1.1))
# pierwszy plan: kępki suchej trawy, głazy z porostem, tyczka
KR=[]
for i in range(3):
    b=MB();rk=np.random.RandomState(i);w=mat('#8a7a5c',.95)
    for j in range(60):a_=rk.uniform(0,6.28);l=rk.uniform(.18,.50);e=np.array([math.cos(a_)*l*.35+.10*l,math.sin(a_)*l*.35,l]);b.add(tube(spl([(rk.uniform(-.05,.05),rk.uniform(-.05,.05),0),tuple(e*.5),tuple(e)],3),[.0045,.004,.0035,.003,.0025,.002,.001],4),w)
    KR.append(szer(b.obj()))
for i,(px,Y,s) in enumerate(((150,5.6,.9),(206,5.9,.7),(94,5.9,.8),(330,6.2,.6),(1420,8.8,1.1),(1466,9.2,.8),(1540,8.2,1.),(1348,10.6,.8),(560,6.2,.5),(700,5.9,.6),(1010,6.2,.55),(60,16.,1.2),(1490,16,1.1),(1180,6.4,.6))):x=X_(px,Y);inst(KR[i%3],(x,Y,g(x,Y)-.02),i*1.3,s)
gz=nm([(.3,'#3a4048'),(.7,'#7a828c')],3,8,.9,.7,.04,snow=.55)
for i,(px,Y,s) in enumerate(((262,6.1,.17),(1500,8.8,.30),(1452,8.5,.13),(300,6.3,.09),(812,6.3,.13),(842,6.4,.07))):x=X_(px,Y);rock((x,Y,g(x,Y)+.02),s,i,gz)
rzut=lambda p:[round(800+F*p[0]/p[1],1),round(HO+F*(OKO-p[2])/p[1],1)]
json.dump(dict(dym=rzut(KO),wejscie=rzut((CX+d[0]*rd,CY+d[1]*rd,CZ_+.9)),latarenka=rzut((LT[0],LT[1],LT[2]+.28)),czum=rzut((CX,CY,CZ_+1.4))),open(A.out+'/rzut-tundra.json','w'))
renderuj('tundra')
if not A.maska:      # maska lodu: lód świeci, reszta zasłania
    for o in list(bpy.data.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    kit.S.world.node_tree.nodes.clear();cz=em('#000000',0)
    for me in bpy.data.meshes:
        for i,m in enumerate(me.materials):
            if m and m.name=='lod':t=m.node_tree;b=kit._bsdf(m);b.inputs['Emission Color'].default_value=(1,1,1,1);ln=b.inputs['Roughness'].links[0].from_node;inv=t.nodes.new('ShaderNodeMapRange');inv.inputs[1].default_value=.05;inv.inputs[2].default_value=.8;inv.inputs[3].default_value=1;inv.inputs[4].default_value=0;t.links.new(ln.outputs[0],inv.inputs[0]);t.links.new(inv.outputs[0],b.inputs['Emission Strength']);b.inputs['Specular IOR Level'].default_value=0
            else:me.materials[i]=cz
    A.s=8;renderuj('lod')
