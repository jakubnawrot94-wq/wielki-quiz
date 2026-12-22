"""Wielbłąd i renifer do motywów z pustka/: gładka bryła z siatki wokselowej, nogi według fazy kroku. Jednostka = 1 m, przód w +x, bliższa strona -Y."""
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.dirname(H_)]
import kit;from kit import *;from props import *
def organ(b,m,vox=.035,it=8,dod=None):
    """zlepia bryły z MB w jedną gładką powierzchnię"""
    o=b.obj();o.modifiers.clear();r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox;s=o.modifiers.new('s','SMOOTH');s.factor=.5;s.iterations=it;dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o);me.materials.clear();me.materials.append(m)
    for p in me.polygons:p.use_smooth=True;p.material_index=0
    q=bpy.data.objects.new('zwierz',me);bpy.context.scene.collection.objects.link(q);return q
def noga(b,x,y,bio,kol,st,f,wych,m,rr_,ty=False,zg=.55,sr=.085):
    """bio, kol – wysokość biodra i kolana; f – faza 0–1 (0–.6 podparcie, potem przeniesienie)"""
    f%=1;a=wych*(1-2*f/.6) if f<.6 else -wych+2*wych*(f-.6)/.4;u=max(0,math.sin(pi*(f-.6)/.4)) if f>.6 else 0;L1=bio-kol;L2=kol-.05;a1=a*.8+(.30*u if not ty else -.02+.25*u);k=(x+L1*math.sin(a1),bio-L1*math.cos(a1));a2=a1-(zg*2.0*u if not ty else zg*1.7*u)+(0 if not ty else -.10);p=(k[0]+L2*math.sin(a2),max(.06,k[1]-L2*math.cos(a2)))
    b.add(tube(spl([(x,y,bio),(k[0],y,k[1]),(p[0],y,p[1])],6),list(np.interp(np.linspace(0,1,13),[0,.42,.5,.58,1],[rr_,sr,sr*1.12,sr*.80,sr*.70])),12),m,True);b.add(sph(1,16,10),m,True,(p[0]+.035,y,p[1]-.0),sc=(st,st*.8,st*.55))
def wielblad(f=0,lad=1,lezy=False,siersc=None):
    """lad: 0 – bez, 1 – sakwy i zwinięte kobierce, 2 – jeździec; f – faza kroku"""
    m=siersc or nm([(.3,'#7a5634'),(.7,'#b08858')],3,8,.95,.4,.03,Sheen_Weight=.4);b=MB();dz=-.92 if lezy else .03*math.cos(4*pi*f)
    B=[(-.98,.0,1.44,.16),(-.80,0,1.46,.30),(-.35,0,1.52,.41),(.15,0,1.52,.44),(.55,0,1.48,.40),(.86,0,1.45,.27)];b.add(tube(spl([p[:3] for p in B],6),list(np.interp(np.linspace(0,5,31),range(6),[p[3] for p in B])),20),m,True,(0,0,dz));b.add(sph(1,24,16),m,True,(-.10,0,1.93+dz),sc=(.40,.21,.34))
    ko=.04*math.sin(4*pi*f);S=[(.74,0,1.45,.25),(1.05,0,1.16,.20),(1.38,0,1.22,.155),(1.58,0,1.62,.125),(1.64+ko,0,2.02,.115)];b.add(tube(spl([p[:3] for p in S],6),list(np.interp(np.linspace(0,4,25),range(5),[p[3] for p in S])),16),m,True,(0,0,dz));b.add(tube(spl([(1.58+ko,0,2.10),(1.78+ko,0,2.13),(2.0+ko,0,2.06),(2.17+ko,0,1.99)],5),list(np.interp(np.linspace(0,3,16),range(4),[.115,.125,.095,.085])),14),m,True,(0,0,dz));b.add(sph(.075,12,8),m,True,(2.17+ko,0,1.965+dz));[b.add(sph(1,10,8),m,True,(1.60+ko,q*.10,2.24+dz),sc=(.035,.025,.075)) for q in(-1,1)]
    if lezy:
        for x in(.55,-.70):
            for y in(-.30,.30):b.add(tube(spl([(x,y,.52),(x+.42,y,.20),(x-.10,y*1.1,.09)],6),list(np.linspace(.16,.075,13)),12),m,True)
    else:
        for x,ty in((.60,0),(-.74,1)):
            for y,ff in((-.21,0),(.21,.5)):noga(b,x,y,1.36,.74,.105,f+ff+(.06 if ty else 0),.40,m,.17,ty,.5)
    o=[organ(b,m,.032,7)];b=MB();b.add(tube(spl([(-1.0,0,1.50),(-1.14,0,1.25),(-1.10,0,.98)],5),[.035]*10+[.05],8),m,True,(0,0,dz))
    cz=nm([(.35,'#7e1f22'),(.5,'#b0383a'),(.62,'#d8a24a')],7,2,.9,.3,.01,0,(1.2,6,1.2));gr=mat('#23507a',.9);sk=nm([(.3,'#5a3a22'),(.7,'#7e5634')],3,7,.7,.4,.02);zl=mat('#d8a848',.4,.6)
    if lad and not lezy:
        n=16;V=[];F=[]
        for i in range(9):
            x=-.62+.98*i/8
            for j in range(n+1):q=-1.55+3.1*j/n;hh=.47+(.17*math.exp(-((x+.10)/.33)**2)*max(0,math.cos(q))**1.5)*2.0;V.append((x,math.sin(q)*(.46+.02*(j%2)),1.52+dz+math.cos(q)*hh-(.34*max(0,abs(q)-1.1))))
        F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(8) for j in range(n)];b.add((np.array(V),F),cz,True)
        for y in(-.52,.52):b.add(sph(1,18,12,1),sk if y<0 else sk,True,(-.12,y,1.36+dz),sc=(.40,.17,.30));b.add(cyl(.12,.12,.9,16),gr,True,(-.56,y*.98,1.74+dz),(0,pi/2,0));b.add(torus(.12,.018,16,6),zl,True,(-.36,y*.98,1.74+dz),(0,pi/2,0));b.add(torus(.12,.018,16,6),zl,True,(.14,y*.98,1.74+dz),(0,pi/2,0))
        for i in range(9):x=-.6+.115*i;b.add(cyl(.012,.03,.12,8),zl,True,(x,-.47,1.02+dz))
    b.add(torus(.13,.018,18,6),cz,True,(1.57+ko,0,1.72+dz),(0,.35,0));b.add(tube(spl([(2.10+ko,0,2.02),(1.75,0,1.42),(1.30,0,1.62),(.35,0,1.95)],6),.010,5),cz,True,(0,0,dz))
    if lad==2:
        sz=nm([(.3,'#c8bca4'),(.7,'#efe6d2')],3,5,.95,.4,.03);b.add(lathe(pro([(0,0),(.26,0),(.28,.16),(.21,.42),(.15,.58),(0,.62)],5),20),sz,True,(-.02,0,2.22+dz));b.add(sph(.115,16,10,1.1),mat('#5a3a28',.7),True,(.02,0,2.93+dz));b.add(sph(1,18,12),sz,True,(-.015,0,2.99+dz),sc=(.145,.14,.115));b.add(tube([(.03,-.2,2.66),(.28,-.16,2.42),(.44,-.05,2.36)],[.06,.05,.035],8),sz,True,(0,0,dz));b.add(tube(spl([(.05,-.18,2.30),(.30,-.36,2.02),(.26,-.44,1.62)],5),[.085]*6+[.06]*5,10),sz,True,(0,0,dz))
    o.append(b.obj());return o
def renifer(poza=0,seed=0,skala=1.):
    """poza: 0 – stoi z podniesioną głową, 1 – skubie śnieg, 2 – patrzy w bok"""
    r=np.random.RandomState(seed);m=nm([(.3,'#4e4238'),(.6,'#8a7a68'),(.75,'#c8bca8')],1.6,7,.95,.5,.03,Sheen_Weight=.4);ja=nm([(.3,'#b0a490'),(.7,'#e4dccc')],2,6,.95,.4,.03);b=MB()
    B=[(-.62,0,.98,.10),(-.50,0,.99,.20),(-.15,0,.98,.26),(.22,0,.97,.265),(.50,0,1.0,.21)];b.add(tube(spl([p[:3] for p in B],6),list(np.interp(np.linspace(0,4,25),range(5),[p[3] for p in B])),18),m,True)
    for x,ty in((.36,0),(-.44,1)):
        for y in(-.13,.13):noga(b,x+r.uniform(-.05,.05),y,.88,.46,.062,r.uniform(.16,.44),.16,m,.10,ty,.4,.045)
    o=[organ(b,m,.022,6)];b=MB();H=[(.66,1.42),(.62,.62),(.64,1.34)][poza];gl=(.92,1.46) if poza!=1 else (.98,.30);y1=.0 if poza!=2 else -.16
    S=[(.46,0,1.05),(.62,0,1.18 if poza!=1 else .92),(H[0]+.10,y1*.4,H[1])];b.add(tube(spl(S,7),list(np.linspace(.19,.095,15)),14),ja,True);g0=np.array([H[0]+.08,y1*.4,H[1]+.03]);d=np.array([gl[0]-H[0],y1*1.6,gl[1]-H[1]-.06]);d=d/np.linalg.norm(d);d=(np.array([.93,y1*1.5,-.36]) if poza!=1 else np.array([.55,0,-.83]));d/=np.linalg.norm(d)
    b.add(tube(spl([tuple(g0-d*.05),tuple(g0+d*.10),tuple(g0+d*.24),tuple(g0+d*.36)],5),list(np.interp(np.linspace(0,3,16),range(4),[.085,.10,.070,.052])),14),m,True);b.add(sph(.048,12,8),mat('#1a1412',.5),True,tuple(g0+d*.38));o.append(organ(b,ja,.018,5));b=MB();ro=nm([(.3,'#6a5642'),(.7,'#a8927a')],5,6,.7,.4,.01);up=np.array([-d[2],0,d[0]]) if poza!=1 else np.array([.55,0,.62]);up/=np.linalg.norm(up)
    for q in(-1,1):
        P=[g0+up*.07+[0,q*.05,0],g0+up*.24+[-.16,q*.16,0],g0+up*.52+[-.20,q*.27,0],g0+up*.80+[.0,q*.24,0],g0+up*.92+[.14,q*.16,0]];b.add(tube(spl([tuple(p) for p in P],6),list(np.linspace(.022,.008,25)),7),ro,True)
        for i,(t,l) in enumerate(((1,.22),(2,.16),(3,.20),(3.6,.13))):p=np.array(P[int(t)]);b.add(tube([tuple(p),tuple(p+up*l*.7+[.09*(1 if i%2 else -.5),q*.05,0]),tuple(p+up*l+[.14*(1 if i%2 else -.7),q*.05,0])],[.013,.010,.005],6),ro,True)
        b.add(sph(1,10,6),m,True,tuple(g0+up*.05+np.array([-.05,q*.13,0])),sc=(.03,.075,.03))
    b.add(sph(.06,10,8),ja,True,(-.66,0,1.0));o.append(b.obj());return o
def razem(obs,name='z'):
    """łączy części w jeden prototyp do inst()"""
    c=bpy.context;bpy.ops.object.select_all(action='DESELECT')
    for o in obs:o.select_set(True)
    c.view_layer.objects.active=obs[0];bpy.ops.object.join();obs[0].name=name;return obs[0]
