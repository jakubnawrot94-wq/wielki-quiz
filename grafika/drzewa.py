"""Drzewa i krzaki z bliska (świerk, sosna, brzoza, krzak, paproć) – wspólne dla pociag/las.py i noc/*.py."""
import kit;from kit import *;from props import *
def pf(x,P,o=4,s=0,k0=3):   # szum okresowy w x (okres P)
    t=0;n=0;am=1.
    for i in range(o):
        k=k0*2**i;g=np.random.RandomState(s*31+i).uniform(-1,1,k);u=(np.asarray(x,float)/P%1)*k;j=np.floor(u).astype(int);f=u-j;f=f*f*(3-2*f);t=t+am*(g[j%k]*(1-f)+g[(j+1)%k]*f);n+=am;am*=.5
    return t/n
# ---------------------------------------------------------------- drzewa
def igly(b,Q,m):b.quads(np.concatenate(Q),m)
def poducha(b,c,side,w,hh,m):      # czapa śniegu wzdłuż gałęzi: c – punkty, w – połowa szerokości, hh – grubość
    U_=((-1,-.55),(-.72,.35),(0,.95),(.72,.35),(1,-.55));up=np.array([0,0,1.]);V=np.stack([c+side*(u*w)[:,None]+up*(v*hh)[:,None] for u,v in U_],1);n=len(c);F=[(i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j) for i in range(n-1) for j in range(4)];b.add((V.reshape(-1,3),F),m,True)
def swierk(h=5.,seed=0,gest=1.,dol=.10,m=None,szer=.20,link=False,dr=1.,snieg=None):
    """świerk: piętra opadających gałęzi, na każdej gałązki z igłami; dr – drobność igieł (większa = drobniejsze, do drzew z bliska); snieg – materiał czap śniegu na gałęziach"""
    r=np.random.RandomState(seed);m=m or leaf('#20382c','#3c5a44',.12);b=MB();b.add(tube([(0,0,0),(.01*h,0,h*.5),(0,0,h*1.02)],[h*.018,h*.010,.002],8),nm([(.3,'#2a2019'),(.7,'#4a3a2e')],4,6,.95,.6,.04));Q=[];n=int(17*gest+h*.7)
    for i in range(n):   # piętra: odstęp maleje ku górze
        f=(i/n)**.86;z0=h*(dol+(1-dol)*f);L=h*szer*(1-f)**.92*r.uniform(.86,1.10)+.004*h;k=int(6+6*(1-f))
        for j in range(k):
            a_=2*pi*(j+r.uniform(-.4,.4))/k+i*2.4;l=L*r.uniform(.70,1.12);ca,sa=math.cos(a_),math.sin(a_);z=z0+r.uniform(-.012,.012)*h;op=.42+.30*(1-f)+r.uniform(-.08,.08);st_=.020*h/dr;q=max(4,int(l/st_));t=np.linspace(.10,1,q);px=l*t
            c=np.stack([ca*px,sa*px,z-l*op*t+l*.34*t**2.6],-1);tl=np.minimum(.055*h,l*.42)*(1-t)**.65*(.75+.5*r.rand(q))+.006*h;side=np.array([-sa,ca,0]);out=np.array([ca,sa,0])
            for sg in(-1,1):
                for w_ in range(int(1+dr)):
                    u=w_/max(1,int(dr));e=c+(side*sg*(.86-.30*u)+out*(.50+.25*u))[None]*tl[:,None]+np.stack([0*t,0*t,-tl*(.30+.42*u)],-1);hw=(out*.0095*h/dr+np.array([0,0,.0035*h/dr]))[None];Q.append(np.stack([c-hw,c+hw,e+hw*.10,e-hw*.10],1))
            if snieg:v=np.interp(np.linspace(0,7,q),range(8),r.uniform(.55,1.25,8));poducha(b,c+np.array([0,0,.004*h]),side,np.minimum(.036*h,l*.30)*v*np.clip(np.minimum(t*3.2,(1.06-t)*3.4),.12,1),.0125*h*v*np.clip((1.04-t)*3,.15,1)*(1-.45*f),snieg)
            tip=c[-1:]+(out*.030*h+np.array([0,0,.004*h]))[None];Q.append(np.stack([c[-1:]-side*.006*h,c[-1:]+side*.006*h,tip+side*.001,tip-side*.001],1))
    if snieg:b.add(lathe(pro([(0,-.034*h),(.0085*h,-.028*h),(.0060*h,-.008*h),(0,.014*h)],4),10),snieg,True,(0,0,h*1.0))
    igly(b,Q,m);return b.obj(link=link)
KORA=lambda:nm([(.3,'#332a24'),(.55,'#655446'),(.75,'#8c7864')],3.5,9,.95,.9,.09,0,(2.4,2.4,.5),.6)
def sosna(h=11.,seed=0,link=False):
    r=np.random.RandomState(seed);b=MB();P=[(r.uniform(-.05,.05)*k,0,h*k/6) for k in range(7)];b.add(tube(spl(P,6),[.24-.13*i/36 for i in range(37)],18),KORA());m=mat('#4a382c',.95)
    for i in range(16):
        z=h*r.uniform(.16,.8);a_=r.uniform(0,2*pi);l=r.uniform(.2,1.1);d=np.array([math.cos(a_),math.sin(a_),r.uniform(-.25,.35)]);p=np.array([0,0,z]);b.add(tube(spl([tuple(p),tuple(p+d*l*.5+[0,0,-.03]),tuple(p+d*l+[0,0,r.uniform(-.15,.1)])],4),[.035,.032,.028,.025,.02,.016,.012,.008,.004],6),m)
    return b.obj(link=link)
def sosna_cala(h=9.5,seed=0,link=False):
    """sosna z koroną: goły pień, w górnej części konary z kępami igieł"""
    r=np.random.RandomState(seed);b=MB();P=[(r.uniform(-.04,.04)*k,0,h*k/6) for k in range(7)];S=spl(P,6);b.add(tube(S,[.15-.115*i/36 for i in range(37)],14),KORA());m=mat('#5a4234',.95);ig=leaf('#263c30','#4a6248',.12);Q=[]
    for i in range(30):
        f=r.uniform(.50,1.) if i>5 else r.uniform(.30,.5);p=np.array(S[int(f*36)]);a_=r.uniform(0,2*pi);l=(1.75-1.25*max(0,f-.5)/.5)*r.uniform(.55,1.) if i>5 else r.uniform(.2,.6);d=np.array([math.cos(a_),math.sin(a_),r.uniform(.12,.55)]);e=p+d*l+[0,0,.10*l];b.add(tube(spl([tuple(p),tuple(p+d*l*.5-[0,0,.05]),tuple(e)],5),[.035*(1-.85*q/10) for q in range(11)],6),m)
        if i<=5:continue
        for k in range(5):
            c=p+(e-p)*r.uniform(.55,1.05)+r.normal(0,.16,3)*[1,1,.5]
            for q in range(70):
                v=r.normal(0,1,3);v[2]=abs(v[2])*.6+.1;v/=np.linalg.norm(v);w=np.cross(v,r.normal(0,1,3));w/=np.linalg.norm(w)+1e-6;L_=r.uniform(.13,.27);Q.append(np.array([[c-w*.010,c+w*.010,c+v*L_+w*.003,c+v*L_-w*.003]]))
    igly(b,Q,ig);return b.obj(link=link)
def brzoza(h=9.,seed=0,link=False):
    r=np.random.RandomState(seed);b=MB();bi=nm([(.36,'#1a1614'),(.42,'#d4d0c6'),(.7,'#f2efe6')],2.6,7,.75,.25,.02,0,(.35,.35,2.6),1.1);lean=r.uniform(-.06,.06);P=[(lean*h*(k/6)**1.6*2+r.uniform(-.04,.04),0,h*k/6) for k in range(7)];S=spl(P,6);b.add(tube(S,[.135-.085*i/36 for i in range(37)],16),bi);m=mat('#3a2e28',.9);lm=leaf('#5a6a3a','#8a944e',.3);Q=[]
    for i in range(46):
        k=int(r.uniform(.24,.98)*36);p=np.array(S[k]);a_=r.uniform(0,2*pi);l=r.uniform(.45,1.5)*(1.15-.5*k/36);d=np.array([math.cos(a_),math.sin(a_),r.uniform(.7,1.7)]);zw=r.uniform(.15,.6);j=lambda:r.normal(0,.05,3)*l
        c=spl([tuple(p),tuple(p+d*l*.42+j()),tuple(p+d*l*.78*np.array([1,1,.92])+j()),tuple(p+d*l*np.array([1.08,1.08,.80])+j()-[0,0,zw*.35*l])],5);n=len(c);b.add(tube(c,[.013*(1-.9*q/(n-1))+.002 for q in range(n)],5),m)
        for q in range(int(4+l*4)):     # zwisające witki z listkami
            u=np.array(c[r.randint(n//3,n)]);L_=r.uniform(.25,.85);w0=np.array([r.normal(0,.12),r.normal(0,.12),-1.]);t_=[tuple(u+w0*L_*x_+np.array([math.cos(a_),math.sin(a_),0])*.10*math.sin(x_*2.2)) for x_ in(0,.35,.7,1)];b.add(tube(t_,[.004,.0035,.003,.002],4,False),m)
            for _ in range(int(16*L_/.5)):
                e=np.array(t_[r.randint(0,4)])+w0*L_*r.uniform(-.15,.15)+r.normal(0,.028,3);s=r.uniform(.013,.028);v=r.normal(0,1,3);v/=np.linalg.norm(v);w=np.cross(v,[0,0,1.]);w/=np.linalg.norm(w)+1e-6;Q.append(np.array([[e-v*s,e+w*s*.6,e+v*s,e-w*s*.6]]))
    igly(b,Q,lm);return b.obj(link=link)
def krzak(s=1.,seed=0,link=False):
    r=np.random.RandomState(seed);b=MB();lm=leaf('#33452a','#66743c',.25);Q=[]
    for i in range(22):
        a_=r.uniform(0,2*pi);l=s*r.uniform(.5,1.1);d=np.array([math.cos(a_)*.6,math.sin(a_)*.6,1.]);p=d*l;b.add(tube([(0,0,0),tuple(p*.6),tuple(p)],[.018*s,.012*s,.004*s],5),mat('#3a2e26',.9))
        for q in range(46):
            e=p*r.uniform(.35,1.05)+r.normal(0,.13*s,3);z=r.uniform(.04,.085)*s;v=r.normal(0,1,3);v/=np.linalg.norm(v);w=np.cross(v,r.normal(0,1,3));w/=np.linalg.norm(w)+1e-6;Q.append(np.array([[e-v*z,e+w*z*.6,e+v*z,e-w*z*.6]]))
    igly(b,Q,lm);return b.obj(link=link)
def paproc(s=1.,seed=0,link=False):
    r=np.random.RandomState(seed);b=MB();Q=[]
    for i in range(11):
        a_=r.uniform(0,2*pi);l=s*r.uniform(.6,1.1);ca,sa=math.cos(a_),math.sin(a_);t=np.linspace(0,1,18);c=np.stack([ca*l*t*.85,sa*l*t*.85,l*(.95*t-.75*t*t)],-1);w=np.array([-sa,ca,0]);ln=.26*l*np.sin(pi*np.clip(t*.92+.06,0,1))**.8
        for sg in(-1,1):e=c+w[None]*sg*ln[:,None]+np.array([ca,sa,0])[None]*ln[:,None]*.45-np.array([0,0,1])[None]*ln[:,None]*.25;d=np.array([ca,sa,0])*.018*s;Q.append(np.stack([c-d,c+d,e+d*.2,e-d*.2],1))
    igly(b,Q,leaf('#2f4a26','#5c7a38',.3));return b.obj(link=link)
def trawa_(h=.5,seed=0):return tuft(h,26,('#4a5a30','#8a8c50'),.012,.22,seed,.6,False)
# ---------------------------------------------------------------- render pasa
