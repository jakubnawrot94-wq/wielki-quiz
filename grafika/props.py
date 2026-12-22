from kit import *
import kit as K
def rr(o,k):
    """znacznik ruchu: drzewo, trawa, ogien, ognisko, tkanina, woda, zorza"""
    o['ruch']=k;return o
def basis(d):
    d=d/np.linalg.norm(d,axis=-1,keepdims=True);u=np.cross(d,np.array([0,0,1.]));n=np.linalg.norm(u,axis=-1,keepdims=True);u=np.where(n<1e-5,np.array([1.,0,0]),u/np.maximum(n,1e-6));return d,u,np.cross(u,d)
# ---------- drzewa i rosliny
def conifer(h=6,m=None,bark='#3a2a1c',snow=None,dens=1.0,link=True,seed=0):
    rs=np.random.RandomState(seed);m=m or nm([(.3,'#0d2413'),(.7,'#1f4022')],3,3,.8,0,snow=snow,coords='Object');b=MB();b.add(tube([(0,0,0),(0,0,h*.5),(0,0,h)],[h*.022,h*.013,.01],7),mat(bark,.9))
    Q=[];n=int(h*7*dens)+8
    for i in range(n):
        f=(i+.5)/n;z=h*(.1+.9*f);L=h*.25*(1-f)**.85+.05;k=int(7+5*(1-f))
        for j in range(k):
            a=2*pi*(j+rs.rand())/k+i*1.3;l=L*rs.uniform(.75,1.12);ca,sa=math.cos(a),math.sin(a);dr=.22+.3*(1-f);st=max(4,int(l/.11))
            t=np.linspace(0,1,st);px=ca*l*t;py=sa*l*t;pz=z-l*dr*t+l*.18*t*t*t
            for s in(-1,1):
                w=(.06+.28*l*(1-t)*.55+.04)*s;nx=-sa*w+ca*.07;ny=ca*w+sa*.07;tz=-np.abs(w)*.35-.02;hw=.035+.012*h/6
                P=np.stack([px,py,pz],-1);E_=P+np.stack([nx,ny,tz*np.ones(st)],-1);D=np.array([ca*hw,sa*hw,0.02]);Q.append(np.stack([P-D,P+D,E_+D*.5,E_-D*.5],1))
        
    b.quads(np.concatenate(Q),m);return rr(b.obj(link=link),'drzewo')
def branches(h,lv=4,spread=.55,seed=0,r0=None,up=.25,segs=5,kids=3):
    rs=random.Random(seed);out=[];tips=[]
    def go(p,d,l,r,k):
        pts=[p];rad=[r];q=Vector(p);dd=Vector(d)
        for i in range(segs):
            dd=(dd+Vector((rs.uniform(-1,1),rs.uniform(-1,1),rs.uniform(-.4,1)*up*2))*.16).normalized();q=q+dd*l/segs;pts.append(tuple(q));rad.append(r*(1-.42*(i+1)/segs))
        out.append((pts,rad))
        if k<=0:tips.append((tuple(q),tuple(dd)));return
        for j in range(kids if k<lv else kids+1):
            i=rs.randint(2,segs);v=Vector((rs.uniform(-1,1),rs.uniform(-1,1),rs.uniform(-.1,.6))).normalized();go(pts[i],tuple((dd*(1-spread)+v*spread).normalized()),l*rs.uniform(.58,.8),rad[i]*.66,k-1)
    go((0,0,0),(0,0,1),h*.36,r0 or h*.035,lv);return out,tips
def tree(h=6,c=('#3f7a2a','#7fae3a'),bark='#4a3826',lv=4,seed=0,n=26,ls=.13,link=True,leaves=True,clump=.75,tr=.35,spread=.55):
    b=MB();B,tips=branches(h,lv,spread,seed);bm=nm([(.3,bark),(.7,tuple(x*.5 for x in col(bark)))],5,5,.9,.5,.05)
    for p,r in B:b.add(tube(p,r,7 if r[0]>.05 else 4,False),bm)
    if leaves:
        rs=np.random.RandomState(seed);P=np.array([t[0] for t in tips]);N=len(P)*n;c0=np.repeat(P,n,0)+rs.normal(0,clump*h/12,(N,3));a=rs.normal(0,1,(N,3));d,u,v=basis(a);s=ls*rs.uniform(.6,1.3,(N,1));b.quads(np.stack([c0-u*s*.55,c0-v*s*1.1,c0+u*s*.55,c0+v*s*1.1],1),leaf(*c,tr=tr))
    return rr(b.obj(link=link),'drzewo')
def tuft(h=.35,n=16,c=('#3f6b1e','#86a83c'),w=.018,spread=.12,seed=0,bend=.5,link=True):
    rs=np.random.RandomState(seed);Q=[]
    for i in range(n):
        a=rs.uniform(0,2*pi);r=spread*rs.rand()**.5;x,y=r*math.cos(a),r*math.sin(a);b=rs.uniform(0,2*pi);l=h*rs.uniform(.55,1.15);be=bend*rs.uniform(.2,1)*l;dx,dy=math.cos(b),math.sin(b);px,py=-dy*w,dx*w;pr=None
        for k in range(4):
            t0,t1=k/4,(k+1)/4;f=lambda t:np.array([x+dx*be*t*t,y+dy*be*t*t,l*t*(1-.18*t*t)]);W0=np.array([px,py,0])*(1-t0)**.7;W1=np.array([px,py,0])*(1-t1)**.7+1e-4;Q.append([f(t0)-W0,f(t0)+W0,f(t1)+W1,f(t1)-W1])
    return rr(MB().quads(np.array(Q),leaf(*c)).obj(link=link),'trawa')
def grass(area_,n,h=.3,c=('#3f6b1e','#86a83c'),z=None,avoid=None,kinds=3,w=.018,bend=.5,s=(.7,1.3),spread=.12,blades=16):
    x0,x1,y0,y1=area_;P=[[] for _ in range(kinds)];z=z or (lambda x,y:0)
    X=np.random.uniform(x0,x1,n*2);Y=y0+(y1-y0)*np.random.rand(n*2)**1.5;Z=z(X,Y)*np.ones_like(X);k=0
    for x,y,zz in zip(X,Y,Z):
        if avoid and avoid(x,y):continue
        P[k%kinds].append((x,y,zz,U(*s)*(1+max(0,y)*.03)));k+=1
        if k>=n:break
    for i in range(kinds):scatter(tuft(h,blades,c,w,spread,i,bend),P[i])
def flower(kind='daisy',c='#ffffff',c2='#f2b705',h=.3,link=True):
    b=MB();g=leaf('#3f7a2a','#5c9a3a');b.add(tube([(0,0,0),(.02,0,h*.5),(0,0,h)],[.012,.01,.008],5),g)
    for s in(-1,1):b.quads(np.array([[(0,0,h*.1),(.03*s,.03,h*.3),(.1*s,0,h*.55),(.03*s,-.03,h*.3)]]),g)
    pm=mat(c,.5,Subsurface_Weight=.15) if isinstance(c,str) else leaf(*c)
    if kind=='tulip':
        for i in range(6):
            a=i*pi/3+.2;r=.0 if i%2 else .006;Q=[];K_=6;Wd=lambda t:.05*math.sin(pi*(t*.86+.1))**.8;f=lambda t:(r+.066*math.sin(pi*(t*.60+.16))-.0,h+.19*t)
            for k in range(K_):
                t0,t1=k/K_,(k+1)/K_;(a0,z0),(a1,z1)=f(t0),f(t1);c_,s_=math.cos(a),math.sin(a)
                for u0,u1 in((-1,0),(0,1)):Q.append([((a0-.014*abs(u))*c_-u*Wd(t)*s_,(a0-.014*abs(u))*s_+u*Wd(t)*c_,z) for (a0,z,t,u) in((a0,z0,t0,u0),(a0,z0,t0,u1),(a1,z1,t1,u1),(a1,z1,t1,u0))])
            b.quads(np.array(Q),pm,True)
    elif kind=='crocus':
        for i in range(6):
            a=i*pi/3;r=.02 if i%2 else .03;Q=[]
            for k in range(4):
                t0,t1=k/4,(k+1)/4;W=lambda t:.035*math.sin(pi*(t*.8+.14));f=lambda t:(r+.05*t**.8,h*.5+.16*t)
                (a0,z0),(a1,z1)=f(t0),f(t1);Q.append([(a0*math.cos(a)-W(t0)*math.sin(a),a0*math.sin(a)+W(t0)*math.cos(a),z0),(a0*math.cos(a)+W(t0)*math.sin(a),a0*math.sin(a)-W(t0)*math.cos(a),z0),(a1*math.cos(a)+W(t1)*math.sin(a),a1*math.sin(a)-W(t1)*math.cos(a),z1),(a1*math.cos(a)-W(t1)*math.sin(a),a1*math.sin(a)+W(t1)*math.cos(a),z1)])
            b.quads(np.array(Q),pm,True)
        b.add(sph(.014,8,6,2),mat(c2,.5),True,(0,0,h*.5+.09))
    else:
        n,L,w=(dict(daisy=(12,.085,.02),poppy=(5,.1,.07),sun=(20,.2,.04),rose=(7,.06,.05)).get(kind));Q=[]
        for i in range(n):
            a=2*pi*i/n;d=np.array([math.cos(a),math.sin(a),0]);p=np.array([-d[1],d[0],0]);c0=np.array([0,0,h]);cu=.25 if kind=='poppy' else .06;Q.append([c0+d*.015-p*w*.4,c0+d*L*.65-p*w+np.array([0,0,L*cu]),c0+d*L+np.array([0,0,L*cu*2]),c0+d*L*.65+p*w+np.array([0,0,L*cu])])
        b.quads(np.array(Q),pm);b.add(sph({'sun':.09}.get(kind,.022),10,6,.5),mat(c2,.7),True,(0,0,h+.008))
    return rr(b.obj(link=link),'trawa')
def flowers(area_,n,specs,z=None,avoid=None,s=(.8,1.3)):
    x0,x1,y0,y1=area_;z=z or (lambda x,y:0)
    for sp in specs:
        P=[]
        while len(P)<n//len(specs):
            x=U(x0,x1);y=y0+(y1-y0)*R()**1.6
            if avoid and avoid(x,y):continue
            P.append((x,y,float(z(np.array([x]),np.array([y]))[0]) if not isinstance(z(np.array([x]),np.array([y])),(int,float)) else z(x,y),U(*s)))
        scatter(flower(*sp),P)
def petals(area_,n,c,s=.06,z=.012,zf=None,h=0,kind='petal'):
    """lezace platki/liscie/konfetti"""
    x0,x1,y0,y1=area_;rs=np.random.RandomState(n);p=np.stack([rs.uniform(x0,x1,n),rs.uniform(y0,y1,n),np.full(n,z)+rs.rand(n)*h],-1)
    if zf:p[:,2]+=zf(p[:,0],p[:,1])
    a=rs.uniform(0,2*pi,n);ss=s*rs.uniform(.6,1.3,n);u=np.stack([np.cos(a),np.sin(a),rs.normal(0,.2,n)],-1)*ss[:,None];v=np.stack([-np.sin(a),np.cos(a),rs.normal(0,.2,n)],-1)*ss[:,None]*(.6 if kind!='conf' else .5)
    Q=np.stack([p-u,p-v,p+u,p+v],1) if kind!='conf' else np.stack([p-u-v,p+u-v,p+u+v,p-u+v],1);b=MB()
    cs=c if isinstance(c,list) else [c]
    for i,q in enumerate(cs):b.quads(Q[i::len(cs)],q if not isinstance(q,(str,tuple)) else leaf(*((q,) if isinstance(q,str) else q),tr=.2))
    return b.obj()
def rock(loc,s=1,seed=0,m=None,sq=(1,1,.7),sub=4,rough=.45):
    m=m or nm([(.3,'#5a5650'),(.7,'#8a857c')],1.5,8,.85,.6,.08);return one(rockvf(seed,sub,rough,sq),m,loc,(0,0,U(0,6)),s,False if sub<3 else True)
def mushroom(c='#b3261a',h=.3,spots=True,glow=0):
    b=MB();b.add(lathe(pro([(0,0),(.045,0),(.035,.1),(.03,.25),(0,.26)],5),14),mat('#e8dcc4',.6,Subsurface_Weight=.2) if not glow else em(c,glow*.35));b.add(lathe(pro([(.0,.21),(.06,.215),(.15,.21),(.155,.235),(.12,.31),(.06,.345),(0,.355)],6),24),mat(c,.35,Coat_Weight=.3) if not glow else em(c,glow))
    if spots:
        for i in range(9):
            a=U(0,6.28);r=U(.02,.12);z=.355-r*r*6.2;b.add(sph(U(.01,.018),8,5,.5),mat('#f4ecdc',.8),True,(r*math.cos(a),r*math.sin(a),z))
    o=b.obj();o.scale=(h/.35,)*3;return o
# ---------- swiatlo: swiece, latarnie, ogien
FL=lambda s=38:em((1,.5,.14),s)
def flame(b,x,y,z,s=1,k=38): b.add(lathe(pro([(0,0),(.04,.04),(.062,.12),(.045,.24),(.016,.37),(0,.44)],6),18),FL(k),True,(x,y,z),sc=s)
def waxm(c='#f1dcb8'): return mat(c,.4,Subsurface_Weight=.5,Subsurface_Scale=.2)
def candle(x,y,z=0,h=.8,r=.145,e=200,stick=False,c='#f1dcb8',light=True):
    b=MB()
    if stick:
        b.add(lathe(pro([(0,0),(.52,.0),(.56,.05),(.5,.1),(.22,.16),(.1,.3),(.15,.42),(.08,.55),(.07,.8),(.14,.92),(.08,1.02),(.2,1.12),(.3,1.16),(.3,1.2),(.16,1.2),(0,1.2)]),48),BRASS(),True,(x,y,z));z+=1.18
    b.add(lathe(pro([(0,0),(r*1.1,0),(r*1.04,.1*h),(r,h*.5),(r*1.02,h*.9),(r*1.06,h),(r*.82,h+.015),(r*.5,h-.05),(0,h-.06)]),28),waxm(c),True,(x,y,z))
    for q in range(3):
        a=U(0,6.28);L=U(.2,.55)*h;b.add(lathe(pro([(0,0),(.035,.03),(.026,L*.5),(.022,L),(0,L+.03)],4),10),waxm(c),True,(x+r*.98*math.cos(a),y+r*.98*math.sin(a),z+h-L))
    o=b.obj();f=MB();k=min(1,r/.12);flame(f,x,y,z+h-.02,k);f=rr(f.obj(),'ogien');f.visible_shadow=False
    if light:pt((x,y,z+h+.26*k),e,(1,.56,.24),.08,.25)
    return o
def BRASS(c='#d9a654',r=.22): return mat(c,r,1)
def GOLD(): return mat('#f0c05a',.25,1)
def STEEL(c='#b8bec8',r=.28): return mat(c,r,1)
def znicz(x,y,c='#b0151a',s=1,e=14,z=0):
    b=MB();g=mat(c,.12,Transmission_Weight=.55,Emission_Color=c,Emission_Strength=1.6,Coat_Weight=.5);b.add(lathe(pro([(0,0),(.16,0),(.18,.06),(.15,.16),(.17,.34),(.13,.46),(.11,.48)],5),20),g);m=BRASS('#c99a4a',.3);b.add(lathe(pro([(.13,.47),(.15,.49),(.12,.56),(.04,.64),(.035,.7),(0,.72)],5),20),m);b.add(lathe([(0,-.01),(.19,-.01),(.19,.03),(0,.03)],20),m);b.add(sph(.05,10,8,1.6),em(c if c!='#f4ead0' else '#ffc060',30),True,(0,0,.2));o=b.obj((x,y,z),(0,0,U(0,6)),s)
    if e:pt((x,y,z+.5*s),e,(1,.45,.2),.15,.2)
    return o
def lantern(x,y,z=0,s=1,e=60,c=(1,.56,.24),m=None,rz=0):
    b=MB();m=m or mat('#1a1613',.45,.7);b.add(box(.5,.5,.06,0),m,False);b.add(box(.5,.5,.05,.72),m,False);b.add(lathe([(0,1.0),(.06,.98),(.36,.77),(0,.77)],4),m,False,rot=(0,0,pi/4))
    for i in(-1,1):
        for j in(-1,1):b.add(box(.04,.04,.7,.05),m,False,(i*.21,j*.21,0))
    b.add(torus(.08,.014,16,6),m,True,(0,0,1.05),(pi/2,0,0));b.add(cyl(.09,.09,.28,14),waxm(),True,(0,0,.06));flame(b,0,0,.33,.7,30);o=b.obj((x,y,z),(0,0,rz),s)
    if e:pt((x,y,z+.5*s),e,c,.12*s,.2)
    return o
def bonfire(x,y,z=0,s=1,e=900,logs=True,n=16):
    if logs:
        b=MB();w=nm([(.3,'#1a0f08'),(.7,'#4a2c16')],5,5,.9,.5,.05)
        for i in range(9):
            a=i*2*pi/9+U(-.2,.2);b.add(tube([(1.0*math.cos(a),1.0*math.sin(a),0),(.12*math.cos(a+2.8),.12*math.sin(a+2.8),.75)],[.12,.1],9),w)
        for i in range(12):
            a=i*2*pi/12;b.add(rockvf(i,2,.3,(1,1,.7)),nm([(.3,'#4a4744'),(.7,'#77726c')],3,5,.9,.4),False,(1.45*math.cos(a),1.45*math.sin(a),.05),(0,0,i),.24)
        b.obj((x,y,z),sc=s)
    fb=MB();fm=fade([(0,(1,.75,.3)),(.35,(1,.42,.07)),(1,(.9,.1,.01))],9,2,((0,.9),(.5,.75),(1,0)),.3,2.2)
    for i in range(int(n*1.8)):
        a=i*2.4;r=.5*math.sqrt((i+.5)/(n*1.8));h=U(1.1,2.3)*(1-1.15*r);ca,sa=math.cos(a),math.sin(a);lx,ly=U(-.2,.2),U(-.2,.2);w=U(.09,.19)*(1.25-r);P=spl([(r*ca,r*sa,.02),(r*ca*1.15+lx*.5,r*sa*1.15+ly*.5,h*.28),(r*ca*.75+lx,r*sa*.75+ly,h*.62),(r*ca*.35-lx*.5,r*sa*.35-ly*.5,h)],5);m_=len(P);fb.add(tube(P,[w*(.55+.75*math.sin(pi*min(1,k/(m_-1)*1.5)))*(1-(k/(m_-1))**2)+.004 for k in range(m_)],9,False),fm)
    f=rr(fb.obj((x,y,z),sc=s),'ognisko');f.visible_shadow=False;pt((x,y,z+1.0*s),e,(1,.45,.13),.4*s,.3);return f
def ball(loc,r,m,seg=48): return one(sph(r,seg,seg//2),m,loc)
def moon(az,el,d=900,r=22,c='#f3ecd4',s=3,gl=True):
    a=math.radians(az);b=math.radians(el);p=(d*math.sin(a)*math.cos(b),d*math.cos(a)*math.cos(b),d*math.sin(b));m=bpy.data.materials.new('mo');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;tc=N('ShaderNodeTexCoord');n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.09;n.inputs['Detail'].default_value=7;t.links.new(tc.outputs['Object'],n.inputs['Vector']);q=col(c);rr=ramp(t,[(.36,tuple(x*.45 for x in q)),(.6,q)]);t.links.new(n.outputs[0],rr.inputs[0]);e=N('ShaderNodeEmission');e.inputs[1].default_value=s;t.links.new(rr.outputs[0],e.inputs[0]);o=N('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);ob=ball(p,r,m,64);ob.visible_shadow=False
    if gl:h=ball(tuple(x*1.3 for x in p),r*1.3*7.5,halo(c,s*.13,9),64);h.visible_shadow=False
    return ob
# ---------- przedmioty
def giftbox(x,y,w=1,h=.8,c='#b3202c',r='#f0c05a',rz=0,z=0,d=None,bow=True):
    d=d or w;b=MB();m=mat(c,.38,Coat_Weight=.35);q=mat(r,.3,.35,Sheen_Weight=.3);b.add(box(w,d,h*.82,0),m,False);b.add(box(w*1.06,d*1.06,h*.24,h*.78),m,False);b.add(box(w*1.075,w*.15,h*1.0,.004),q,False);b.add(box(w*.15,d*1.075,h*1.0,.004),q,False);b.add(box(w*1.08,w*.15,.012,h*1.02-.003),q,False);b.add(box(w*.15,d*1.08,.012,h*1.02-.003),q,False)
    o=b.obj((x,y,z),(0,0,rz),bevel=.02*w)
    if bow:
        k=MB()
        for i in range(6):
            a=i*pi/3+.3;L=w*.3;pts=[(0,0,0),(L*.6*math.cos(a),L*.6*math.sin(a),L*.55),(L*1.05*math.cos(a),L*1.05*math.sin(a),L*.4),(L*.7*math.cos(a),L*.7*math.sin(a),L*.06),(0,0,.0)];P=np.array(spl(pts,6));s=np.array([-math.sin(a),math.cos(a),0])*w*.07;k.quads(np.stack([P[:-1]-s,P[:-1]+s,P[1:]+s,P[1:]-s],1),q,True)
        k.add(sph(w*.06,12,8),q,True,(0,0,w*.05));k.obj((x,y,z+h*1.02),(0,0,rz))
    return o
def bauble(x,y,r=.3,c='#b3151f',z=None,rough=.12):
    b=MB();b.add(sph(r,40,24),mat(c,rough,.75,Coat_Weight=.6));b.add(cyl(r*.2,r*.2,r*.2,16),GOLD(),True,(0,0,r*.97));b.add(torus(r*.1,r*.02,14,6),GOLD(),True,(0,0,r*1.26),(pi/2,0,0));return b.obj((x,y,r if z is None else z),(U(-.9,.9),U(-.6,.6),U(0,6)))
def heart(s=.4,h=.14,c='#c2183c',rough=.25):
    P=[];n=40
    for i in range(n):
        t=2*pi*i/n;P.append((16*math.sin(t)**3/17*s,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17*s))
    return one(prism(P,h),mat(c,rough,Coat_Weight=.6,Coat_Roughness=.05) if not hasattr(c,'node_tree') else c,bevel=min(h*.45,s*.2),seg=5,smooth=False)
def egg(x,y,c='#e87fa8',c2='#ffffff',s=.3,kind=0,rz=0,lay=True,z=0):
    m=bpy.data.materials.new('egg');m.use_nodes=True;t=m.node_tree;b=K._bsdf(m);b.inputs['Roughness'].default_value=.22;b.inputs['Coat Weight'].default_value=.5;N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord')
    if kind==0: w=N('ShaderNodeTexWave');w.bands_direction='Z';w.inputs['Scale'].default_value=2.2;w.inputs['Distortion'].default_value=0;f=w.outputs[0];thr=.55
    elif kind==1: w=N('ShaderNodeTexVoronoi');w.inputs['Scale'].default_value=5;w.inputs['Randomness'].default_value=.25;f=w.outputs[0];thr=.32
    else: w=N('ShaderNodeTexWave');w.bands_direction='Z';w.wave_profile='TRI';w.inputs['Scale'].default_value=1.6;w.inputs['Distortion'].default_value=3;w.inputs['Detail'].default_value=0;f=w.outputs[0];thr=.5
    L(tc.outputs['Object'],w.inputs['Vector']);r=ramp(t,[(0,c),(thr,c2)],'CONSTANT');L(f,r.inputs[0]);L(r.outputs[0],b.inputs['Base Color']);pr=[(.5*math.sin(i*pi/24)*(1+.13*math.cos(i*pi/24)),-.68*math.cos(i*pi/24)) for i in range(25)];return one(lathe(pr,40),m,(x,y,z+s*(.5 if lay else .66)),(pi/2*.96 if lay else 0,0,rz),s)
def mug(x,y,c='#2f5d7c',s=1,rz=0,drink='#2a1308'):
    b=MB();m=mat(c,.25,Coat_Weight=.6);b.add(lathe(pro([(0,0),(.36,0),(.4,.04),(.4,.5),(.4,.86),(.385,.88),(.36,.86),(.36,.3),(.34,.1),(0,.08)],6),48),m);P=spl([(.39,0,.68),(.62,0,.72),(.7,0,.45),(.6,0,.2),(.39,0,.2)],8);b.add(tube(P,.055,10),m);b.add(cyl(.362,.362,.02,40),mat(drink,.08,Coat_Weight=.8),True,(0,0,.72));return b.obj((x,y,0),(0,0,rz),s)
def wineglass(x,y,s=1,drink='#f0c24a',flute=True,z=0):
    b=MB();g=glass('#ffffff');p=[(0,0),(.3,.005),(.28,.02),(.05,.05),(.028,.2),(.028,.75)]
    p+= [(.05,.82),(.13,1.0),(.155,1.4),(.135,1.85),(.128,1.85),(.146,1.4),(.12,1.02),(0,.86)] if flute else [(.1,.8),(.32,1.0),(.36,1.35),(.27,1.75),(.26,1.75),(.345,1.35),(.3,1.02),(0,.86)]
    b.add(lathe(pro(p,5),36),g);q=[(0,.88),(.115,1.03),(.142,1.35),(.14,1.55),(0,1.55)] if flute else [(0,.88),(.29,1.04),(.335,1.28),(0,1.28)];b.add(lathe(q,36),mat(drink,.02,Transmission_Weight=.85,IOR=1.33));return b.obj((x,y,z),sc=s)
def coin(x,y,r=.22,c='#f0c05a',z=0,n=1):
    b=MB();zz=0
    for i in range(n):b.add(lathe([(0,0),(r,0),(r,.045),(r*.88,.045),(r*.86,.036),(0,.036)],32),mat(c,.28,1),False,(U(-.02,.02),U(-.02,.02),zz),(0,0,U(0,6)));zz+=.047
    return b.obj((x,y,z))
def chips(x,y,c,n=6,r=.3,z=0):
    b=MB();zz=0
    for i in range(n):
        ox,oy=U(-.025,.025),U(-.025,.025);b.add(cyl(r,r,.07,40),mat(c,.42),False,(ox,oy,zz));b.add(cyl(r*.62,r*.62,.004,32),mat('#f2ecdf',.5),False,(ox,oy,zz+.07));b.add(cyl(r*.52,r*.52,.005,32),mat(c,.42),False,(ox,oy,zz+.072));a0=U(0,6)
        for k in range(6):
            a=a0+k*pi/3;b.add(box(.05,.16,.074,0),mat('#f2ecdf',.5),False,(ox+(r-.022)*math.cos(a),oy+(r-.022)*math.sin(a),zz-.001),(0,0,a))
        zz+=.078
    return b.obj((x,y,z),bevel=.008,seg=2)
def cardb(x,y,rz=0,c='#8f1d22',z=.01,face=None,tilt=0):
    """karta: rewers albo prosty awers (pik/kier)"""
    w,h=.95,1.35;P=[];rr=.07
    for cx,cy,a0 in((w/2-rr,h/2-rr,0),(-w/2+rr,h/2-rr,pi/2),(-w/2+rr,-h/2+rr,pi),(w/2-rr,-h/2+rr,1.5*pi)):P+=[(cx+rr*math.cos(a0+i*pi/8),cy+rr*math.sin(a0+i*pi/8)) for i in range(5)]
    b=MB();b.add(prism(P,.012),mat('#f7f3ea',.45),False)
    if face is None:
        b.add(prism([(u*.88,v*.91) for u,v in P],.003,.012),nm([(.0,c),(.3,c),(.34,'#e9d9b8'),(.4,c)],9,0,.45,0,kind='voronoi',Coat_Weight=.2),False)
    else:
        m=mat('#b3151f' if face in 'kc' else '#15151a',.5);n=32
        def sym(s,ox,oy,f=1):
            if face=='k':q=[(16*math.sin(2*pi*i/n)**3/17*s,(13*math.cos(2*pi*i/n)-5*math.cos(4*pi*i/n)-2*math.cos(6*pi*i/n)-math.cos(8*pi*i/n))/17*s) for i in range(n)]
            elif face=='c':q=[(0,s),(s*.7,0),(0,-s),(-s*.7,0)]
            else:q=[(-16*math.sin(2*pi*i/n)**3/17*s,-(13*math.cos(2*pi*i/n)-5*math.cos(4*pi*i/n)-2*math.cos(6*pi*i/n)-math.cos(8*pi*i/n))/17*s) for i in range(n)];b.add(prism([(0,-s*.1),(s*.35,-s*1.1),(-s*.35,-s*1.1)],.003,.012),m,False,(ox,oy,0),(0,0,0 if f>0 else pi))
            b.add(prism([(a*f,c_*f) for a,c_ in q],.003,.012),m,False,(ox,oy,0))
        sym(.26,0,0);sym(.08,-.36,.5);sym(.08,.36,-.5,-1)
    return b.obj((x,y,z),(0,tilt,rz))
def die(x,y,s=.6,rz=0,c='#f4e6c8',pip='#e06a0c',z=0,glow=0,vals=(5,3,2)):
    b=MB();b.add(box(s,s,s),mat(c,.28,Coat_Weight=.5),False);o=b.obj((x,y,z+s/2),(0,0,rz),bevel=s*.16,seg=5);q=MB();h=s/2;d=s*.25;pm=em(pip,glow) if glow else mat(pip,.3)
    L={1:[(0,0)],2:[(-d,d),(d,-d)],3:[(-d,-d),(0,0),(d,d)],4:[(-d,-d),(-d,d),(d,-d),(d,d)],5:[(-d,-d),(-d,d),(d,-d),(d,d),(0,0)],6:[(-d,-d),(-d,0),(-d,d),(d,-d),(d,0),(d,d)]}
    for a,c_ in L[vals[0]]:q.add(sph(s*.1,20,10,.22),pm,True,(a,c_,h))
    for a,c_ in L[vals[1]]:q.add(sph(s*.1,20,10,.22),pm,True,(a,-h,c_),(pi/2,0,0))
    for a,c_ in L[vals[2]]:q.add(sph(s*.1,20,10,.22),pm,True,(-h,a,c_),(0,pi/2,0))
    for a,c_ in L[6]:q.add(sph(s*.1,20,10,.22),pm,True,(h,a,c_),(0,pi/2,0))
    q.obj(parent=o);return o
def star2d(r=.3,h=.08,m=None,n=5,k=.45): return one(prism([((r if i%2==0 else r*k)*math.sin(i*pi/n),(r if i%2==0 else r*k)*math.cos(i*pi/n)) for i in range(2*n)],h),m or GOLD(),smooth=False,bevel=h*.2)
def streamer(x,y,z,c,r=.18,L=3,n=5,rot=(0,0,0),w=.1,flat=True):
    t=np.linspace(0,1,n*14);a=t*n*2*pi;rr=r*(1-.4*t);P=np.stack([t*L,rr*np.cos(a),rr*np.sin(a)+r],-1);W=np.array([w/2,0,0]);return MB().quads(np.stack([P[:-1]-W,P[:-1]+W,P[1:]+W,P[1:]-W],1),mat(c,.35,Coat_Weight=.3),True).obj((x,y,z),rot)
def balloon(x,y,z,c,s=1):
    b=MB();b.add(lathe(pro([(0,-.6),(.05,-.58),(.28,-.35),(.46,.05),(.4,.4),(.2,.58),(0,.62)],8),40),mat(c,.12,Coat_Weight=.9,Subsurface_Weight=.15));b.add(lathe([(0,-.58),(.05,-.68),(0,-.66)],12),mat(c,.3));b.add(tube(spl([(0,0,-.66),(.08,.05,-1.3),(-.06,0,-2.2)],8),.007,4),mat('#dddddd',.6));return b.obj((x,y,z),(U(-.15,.15),U(-.15,.15),0),s)
def gear(r=1,t=.2,n=16,m=None,hole=.2,spokes=5):
    b=MB();m=m or BRASS();P=[]
    for i in range(n):
        for q,k in((0,.87),(.18,.87),(.3,1),(.6,1),(.72,.87)):a=2*pi*(i+q)/n;P.append((r*k*math.cos(a),r*k*math.sin(a)))
    inner=[(r*.66*math.cos(math.atan2(y,x)),r*.66*math.sin(math.atan2(y,x))) for x,y in P];k=len(P);V=[(x,y,0) for x,y in P]+[(x,y,t) for x,y in P]+[(x,y,0) for x,y in inner]+[(x,y,t) for x,y in inner];F=[]
    for i in range(k):j=(i+1)%k;F+=[(i,j,k+j,k+i),(k+i,k+j,3*k+j,3*k+i),(2*k+j,2*k+i,3*k+i,3*k+j),(j,i,2*k+i,2*k+j)]
    b.add((np.array(V),F),m,False)
    for i in range(spokes):a=2*pi*i/spokes;b.add(box(r*.6,r*.13,t*.7,t*.15),m,False,(r*.4*math.cos(a),r*.4*math.sin(a),0),(0,0,a))
    b.add(lathe([(r*hole*.5,-t*.2),(r*hole*1.2,-t*.2),(r*hole*1.2,t*1.2),(r*hole*.5,t*1.2)],28),m,False);return b.obj(bevel=.012*r,seg=2)
def pipe(P,r=.15,m=None,fl=True,s=10):
    b=MB();m=m or mat('#b4653a',.3,1);Q=spl(P,s);b.add(tube(Q,r,18),m)
    if fl:
        for p,q in((Q[0],Q[1]),(Q[-1],Q[-2])):
            d=Vector(q)-Vector(p);e=d.to_track_quat('Z','Y').to_euler();b.add(cyl(r*1.45,r*1.45,r*.5,20),BRASS(),False,tuple(p),tuple(e))
    return b.obj()
def gauge(loc,r=.5,rot=(0,0,0),v=.6):
    b=MB();b.add(lathe(pro([(0,0),(r,0),(r*1.08,.1),(r*1.08,.2),(r*.95,.24),(r*.9,.2)],5),40),BRASS());b.add(cyl(r*.92,r*.92,.02,40),mat('#f1e6cc',.5),False,(0,0,.14));k=mat('#1a1410',.5)
    for i in range(21):a=-.75*pi+1.5*pi*i/20;L=.16 if i%5==0 else .08;b.add(box(.018*r*2,L*r,.004),k,False,(r*.76*math.sin(a),r*.76*math.cos(a),.163),(0,0,-a))
    a=-.75*pi+1.5*pi*v;b.add(prism([(-.04*r,-.1*r),(.04*r,-.1*r),(0,.68*r)],.01),mat('#a31515',.4),False,(0,0,.17),(0,0,-a));b.add(cyl(.08*r,.08*r,.04,16),BRASS(),False,(0,0,.16));return b.obj(loc,rot)
def chess(kind,m,x,y,s=1,rz=0,z=0):
    base=[(0,0),(.42,0),(.44,.06),(.4,.12),(.42,.17),(.34,.24),(.24,.3)]
    T_={'p':base+[(.15,.55),(.13,.72),(.24,.78),(.14,.82),(.2,.9),(.235,1.02),(.19,1.15),(.08,1.22),(0,1.23)],'r':base+[(.2,.6),(.19,1.0),(.29,1.06),(.31,1.12),(.31,1.42),(.22,1.42),(.22,1.28),(0,1.28)],'b':base+[(.16,.7),(.13,1.1),(.26,1.17),(.14,1.22),(.2,1.34),(.23,1.48),(.16,1.68),(.05,1.8),(.07,1.86),(.04,1.92),(0,1.93)],'q':base+[(.18,.8),(.14,1.35),(.28,1.43),(.15,1.5),(.2,1.65),(.3,1.95),(.22,1.9),(.1,1.97),(.07,2.02),(.08,2.08),(0,2.14)],'k':base+[(.19,.8),(.15,1.45),(.3,1.53),(.16,1.6),(.22,1.8),(.3,2.08),(.14,2.17),(0,2.2)]}
    b=MB()
    if kind=='n':
        b.add(lathe(pro(base+[(.26,.36),(0,.37)],4),40),m);out=[(-.2,.34),(.22,.34),(.24,.6),(.18,.85),(.24,1.1),(.2,1.38),(.08,1.58),(.02,1.72),(-.04,1.6),(-.16,1.52),(-.36,1.28),(-.46,1.12),(-.4,1.02),(-.26,1.06),(-.12,1.06),(-.16,.85),(-.24,.6)];p=[(a,c) for a,_,c in spl([(a,0,c) for a,c in out]+[(-.2,0,.34)],3)][:-1];V,F=prism(p,.24,-.12);b.add((V,F),m,False,rot=(pi/2,0,0));return b.obj((x,y,z),(0,0,rz),s,bevel=.05,seg=4)
    b.add(lathe(pro(T_[kind],5),40),m)
    if kind=='k':b.add(box(.07,.07,.32,2.17),m,False);b.add(box(.24,.07,.07,2.32),m,False)
    if kind=='q':
        for i in range(8):b.add(sph(.05,12,8),m,True,(.29*math.cos(i*pi/4),.29*math.sin(i*pi/4),1.96))
    if kind=='r':
        for i in range(6):b.add(box(.11,.1,.14,1.4),m,False,(.265*math.cos(i*pi/3),.265*math.sin(i*pi/3),0),(0,0,i*pi/3))
    return b.obj((x,y,z),(0,0,rz),s)
def shell(x,y,s=.2,c='#e8c9a6',rz=0):
    V=[];F=[];n=22
    for i in range(n+1):
        a=-1.15+2.3*i/n;rr=1+.05*(i%2)
        for j in range(7):t=j/6;V.append((t*math.sin(a)*rr,t*math.cos(a)*rr,.34*math.sin(pi*min(1,t*.9+.08))*(1+.12*(i%2))*math.cos(a*.8)))
    for i in range(n):
        for j in range(6):F.append((i*7+j,(i+1)*7+j,(i+1)*7+j+1,i*7+j+1))
    return one((np.array(V),F),nm([(.3,c),(.7,'#f6ead8')],6,3,.35,0,Coat_Weight=.3),(x,y,.0),(0,0,rz),s,False)
def starfish(x,y,s=.4,c='#d9622b',rz=0):
    V=[(0,0,.22)];n=60;F=[]
    for k,(f,z) in enumerate(((.35,.2),(.7,.12),(1,0))):
        for i in range(n):a=2*pi*i/n;r=(.36+.64*abs(math.cos(2.5*a))**2.2);V.append((r*f*math.cos(a),r*f*math.sin(a),z*(1.1-r*.4)))
    for i in range(n):
        j=(i+1)%n;F.append((0,1+i,1+j));F+=[(1+k*n+i,1+(k+1)*n+i,1+(k+1)*n+j,1+k*n+j) for k in range(2)]
    return one((np.array(V),F),nm([(.3,c),(.7,'#f0a468')],9,3,.6,.6,.03),(x,y,0),(0,0,rz),s)
def palm(x,y,h=6,s=1,lean=.25,rz=0,c=('#2f6b2a','#6fa33c'),n=13,dark=False):
    b=MB();P=spl([(0,0,0),(h*lean*.25,0,h*.35),(h*lean*.7,0,h*.72),(h*lean,0,h)],8);b.add(tube(P,[.2*(1-.4*i/len(P))*(1.0+.12*(i%2)) for i in range(len(P))],10),nm([(.3,'#4a3722'),(.7,'#8a6d48')],4,4,.9,.5) if not dark else mat('#050308',1));tp=np.array(P[-1]);Q=[]
    for i in range(n):
        a=2*pi*i/n+U(-.15,.15);L=h*U(.42,.55);el=U(.1,.75);d=np.array([math.cos(a),math.sin(a),0]);pr=None;K_=26
        for k in range(K_):
            t=k/(K_-1);p=tp+d*L*t*(1-.15*t)+np.array([0,0,L*(el*t-.95*t*t)]);wd=.30*L*math.sin(pi*min(1,t*.86+.1))**.7;s_=np.array([-d[1],d[0],0])
            for q in(-1,1):e=p+s_*q*wd+d*wd*.45+np.array([0,0,-wd*.45]);hw=d*L/K_*.42;Q.append([p-hw,p+hw,e+hw*.15,e-hw*.15])
    b.quads(np.array(Q),leaf(*c) if not dark else mat('#050308',1));return rr(b.obj((x,y,0),(0,0,rz),s),'drzewo')
def pumpkin(x,y,s=.5,c='#d2691e',rz=0):
    n=72;k=18;V=[];F=[]
    for i in range(n):
        a=2*pi*i/n;l=1-.13*abs(math.cos(a*5))**.6*0-.14*(1-abs(math.sin(a*5))**.45)
        for j in range(k+1):p=pi*j/k;V.append((math.sin(p)*l*math.cos(a),math.sin(p)*l*math.sin(a),-.72*math.cos(p)*(1-.16*math.exp(-(p-pi)**2*5))+.0))
    for i in range(n):
        for j in range(k):F.append((i*(k+1)+j,((i+1)%n)*(k+1)+j,((i+1)%n)*(k+1)+j+1,i*(k+1)+j+1))
    b=MB();b.add((np.array(V),F),nm([(.3,c),(.7,'#e88a34')],3,4,.42,.15,Coat_Weight=.2));b.add(tube(spl([(0,0,.58),(.03,0,.78),(.16,.04,.98)],5),[.12,.1,.09,.08,.075,.07,.07,.07,.07,.08,.08],8),mat('#5c5a2c',.8));return b.obj((x,y,.68*s),(0,0,rz),s)
def umbrella(x,y,z,c=('#c22a2a','#f3efe6'),s=1,rot=(0,0,0),pole=2.2,n=8):
    b=MB();ms=[mat(q,.6,Sheen_Weight=.2) for q in c]
    for i in range(n):
        V=[];F=[]
        for a_ in range(5):
            a=2*pi*(i+a_/4)/n
            for j in range(7):t=j/6;r=t*(1-.05*math.sin(a_/4*pi)*t);V.append((r*math.cos(a),r*math.sin(a),.42*(1-t**1.8)))
        for a_ in range(4):
            for j in range(6):F.append((a_*7+j,(a_+1)*7+j,(a_+1)*7+j+1,a_*7+j+1))
        b.add((np.array(V),F),ms[i%len(ms)])
    b.add(cyl(.025,.025,pole,10),mat('#e8e2d4',.4),True,(0,0,.45-pole));return b.obj((x,y,z),rot,s)
# ---------- architektura
def win(w=1.2,h=1.5,c='#ffb956',s=6): return em(c,s)
def house(w=4,d=4,h=3,rh=2.2,wall='#d8c8a8',roof='#5a2c20',wins=2,lit=.7,timber=None,snow=False,floors=1,wc='#ffb050',ws=5,door=True,chim=True):
    b=MB();wm=nm([(.3,wall),(.7,tuple(min(1,x*.78) for x in col(wall)))],2,6,.9,.3);rm=nm([(.3,roof),(.7,tuple(x*.55 for x in col(roof)))],6,4,.8,.6,.06,stretch=(1,6,1));tm=mat(timber or '#3a2616',.8);b.add(box(w,d,h,0),wm,False);ov=.45;nu,nv=12,16;jit=U(-.1,.1)
    def dach(du,off,ns=0):
        V=[]
        for a in range(nu+1):
            u=-1+2*a/nu
            for c in range(nv+1):
                v=-1+2*c/nv;q=1-math.sqrt(v*v+.006);z=h-.12+(rh+.1)*(.35*q+.65*q**1.55)+.16*abs(v)**6*(1 if du==0 else .6)-.14*rh*.5*(1-u*u)*.5+jit*u*.3+off
                if ns:z+=ns*(.5+float(fbm(np.array(u*2.1+w*3),np.array(v*2.3+h),3,5)))*(1-.55*abs(v)**8)*(1-.5*abs(u)**8)
                V.append((u*(w/2+ov+du),v*(d/2+ov+du),z))
        return V
    def plat(A,B,m,sm=True):
        n=len(A);V=A+B;F=[];k=nv+1
        for a in range(nu):
            for c in range(nv):q=a*k+c;F+=[(q,q+k,q+k+1,q+1),(n+q+1,n+q+k+1,n+q+k,n+q)]
        for a in range(nu):F+=[(a*k,n+a*k,n+(a+1)*k,(a+1)*k),((a+1)*k+nv,n+(a+1)*k+nv,n+a*k+nv,a*k+nv)]
        for c in range(nv):F+=[(c+1,n+c+1,n+c,c),(nu*k+c,n+nu*k+c,n+nu*k+c+1,nu*k+c+1)]
        b.add((np.array(V),F),m,sm)
    plat(dach(0,.16),dach(0,0),rm)
    if snow:plat(dach(.06,.2,.34),dach(.02,.12),mat('#eef4ff',.75,Subsurface_Weight=.1))
    for s in(-1,1):
        pr=[(v*d/2,h-.12+(rh+.1)*(.35*(1-abs(v))+.65*(1-abs(v))**1.55)) for v in np.linspace(-1,1,13)];V=[(s*w/2,-d/2,h-.15)]+[(s*w/2,y_,z_) for y_,z_ in pr]+[(s*w/2,d/2,h-.15)];b.add((np.array(V),[tuple(range(len(V)))]),wm,False)
    if timber:
        for x in np.linspace(-w/2,w/2,wins*2+1):b.add(box(.14,.08,h,0),tm,False,(x,-d/2-.02,0))
        for z in [.05]+[h*(k+1)/floors-.1 for k in range(floors)]:b.add(box(w+.1,.1,.16,z-.05),tm,False,(0,-d/2-.02,0))
        for s in(-1,1):
            for y in(-d/2,0,d/2):b.add(box(.08,.14,h,0),tm,False,(s*(w/2+.02),y,0))
            b.add(box(.1,d,.16,h-.15),tm,False,(s*(w/2+.02),0,0))
    for f in range(floors):
        zc=h/floors*(f+.55)
        for i in range(wins):
            x=-w/2+w*(i+.5)/wins
            if door and f==0 and i==wins//2:
                b.add(box(.95,.1,1.9,0),mat('#4a2a16',.6),False,(x,-d/2-.04,0));continue
            on=R()<lit;b.add(box(.8,.06,min(1.1,h/floors*.5)),em(wc,ws*U(.6,1.2)) if on else mat('#141a24',.1),False,(x,-d/2-.03,zc))
            for q in(-.42,0,.42):b.add(box(.06,.1,min(1.2,h/floors*.55)),tm,False,(x+q,-d/2-.05,zc))
            for q in(-1,0,1):b.add(box(.9,.1,.06),tm,False,(x,-d/2-.05,zc+q*min(1.2,h/floors*.55)/2))
        for s in(-1,1):
            on=R()<lit;b.add(box(.06,.8,min(1.1,h/floors*.5)),em(wc,ws*U(.6,1.2)) if on else mat('#141a24',.1),False,(s*(w/2+.03),0,zc))
    if chim:b.add(box(.6,.6,rh+.7,h),nm([(.3,'#6a3a2a'),(.7,'#8a5440')],5,4,.9,.4),False,(w*.28,d*.12,0))
    return b.obj()
def tower(r=1.5,h=8,c='#b8b2a6',top='cone',roof='#3a4a6a',wins=5,lit=.5,wc='#ffb050',cren=True,n=32,ws=6):
    b=MB();m=nm([(.3,c),(.7,tuple(x*.7 for x in col(c)))],2.5,7,.9,.5,.05);b.add(lathe([(0,0),(r*1.12,0),(r*1.0,h*.08),(r*.92,h*.85),(r*1.14,h*.9),(r*1.14,h),(r*.95,h),(r*.95,h*.97),(0,h*.97)],n),m,False)
    if cren:
        k=int(r*7)
        for i in range(k):a=2*pi*i/k;b.add(box(.22,.3,.4,h),m,False,(r*1.05*math.cos(a),r*1.05*math.sin(a),0),(0,0,a))
    if top=='cone':b.add(lathe([(0,h+r*2.6),(r*.2,h+r*2),(r*1.25,h+.1),(0,h+.1)],n),nm([(.3,roof),(.7,tuple(x*.6 for x in col(roof)))],5,4,.7,.4),False)
    for i in range(wins):
        a=-pi/2+U(-1.1,1.1);z=h*U(.2,.8);q=em(wc,ws) if R()<lit else mat('#0c0e14',.3);b.add(box(.28,.1,.62),q,False,(r*.99*math.cos(a),r*.99*math.sin(a),z),(0,0,a+pi/2))
    return b.obj()
def skyscraper(w,d,h,wc=('#ffd9a0','#9fd8ff'),lit=.45,base='#0c0f18',s=4,dz=.5,dx=.42):
    """budynek z siatka swiecacych okien w materiale"""
    key=('sk',str(wc),lit,base,s)
    if key not in K._M:
        m=bpy.data.materials.new('sk');m.use_nodes=True;t=m.node_tree;b=K._bsdf(m);N=t.nodes.new;L=t.links.new;b.inputs['Base Color'].default_value=(*col(base),1);b.inputs['Roughness'].default_value=.3
        g=N('ShaderNodeTexCoord');oi=N('ShaderNodeObjectInfo');sp=N('ShaderNodeSeparateXYZ');L(g.outputs['Object'],sp.inputs[0]);nn=N('ShaderNodeSeparateXYZ');L(g.outputs['Normal'],nn.inputs[0])
        def M(op,a,b_=None):
            n=N('ShaderNodeMath');n.operation=op
            for i,q in enumerate((a,b_)):
                if q is None:continue
                if isinstance(q,(int,float)):n.inputs[i].default_value=q
                else:L(q,n.inputs[i])
            return n.outputs[0]
        ax=M('ABSOLUTE',nn.outputs[0]);u=M('ADD',M('MULTIPLY',sp.outputs[0],M('SUBTRACT',1,ax)),M('MULTIPLY',sp.outputs[1],ax));ux=M('DIVIDE',u,dx);uz=M('DIVIDE',sp.outputs[2],dz);cx=M('FLOOR',ux);cz=M('FLOOR',uz);fx=M('FRACT',ux);fz=M('FRACT',uz)
        inr=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',fx,.18),M('LESS_THAN',fx,.82)),M('MULTIPLY',M('GREATER_THAN',fz,.25),M('LESS_THAN',fz,.8)));cb=N('ShaderNodeCombineXYZ');L(cx,cb.inputs[0]);L(cz,cb.inputs[1]);L(M('ADD',M('MULTIPLY',oi.outputs['Random'],97),ax),cb.inputs[2]);wn=N('ShaderNodeTexWhiteNoise');L(cb.outputs[0],wn.inputs['Vector']);on=M('LESS_THAN',wn.outputs['Value'],lit);sc=N('ShaderNodeSeparateColor');L(wn.outputs['Color'],sc.inputs[0]);r=ramp(t,[(0,wc[0]),(.7,wc[-1])],'CONSTANT');L(sc.outputs[1],r.inputs[0]);L(r.outputs[0],b.inputs['Emission Color']);L(M('MULTIPLY',M('MULTIPLY',M('MULTIPLY',inr,on),M('LESS_THAN',M('ABSOLUTE',nn.outputs[2]),.5)),M('MULTIPLY',M('ADD',sc.outputs[2],.25),s)),b.inputs['Emission Strength']);K._M[key]=m
    return one(box(w,d,h,0),K._M[key],smooth=False)
def neon(P,c,s=9,r=.045,loc=(0,0,0),rot=(0,0,0),sc=1,closed=False,smooth_=False):
    Q=spl(P,8) if smooth_ else list(P)
    if closed:Q=Q+[Q[0]]
    o=one(tube(Q,r,10),em(c,s),loc,rot,sc);return o
def text(s,m,loc,rot=(pi/2,0,0),size=1,ext=.04,bev=.01,align='CENTER'):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=size;c.extrude=ext;c.bevel_depth=bev;c.align_x=align;c.align_y='CENTER';o=bpy.data.objects.new('t',c);K.C.objects.link(o);c.materials.append(m);o.location=loc;o.rotation_euler=rot
    for f in('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',):
        if os.path.exists(f):c.font=bpy.data.fonts.load(f,check_existing=True)
    return o
EROZJA_C=r"""
#include <math.h>
#include <stdlib.h>
static unsigned q=12345;static float rn(){q^=q<<13;q^=q>>17;q^=q<<5;return (q&0xffffff)/16777216.f;}
void osyp(float*h,int W,int H,int n,float T){for(int k=0;k<n;k++){int r=k&1;for(int a=1;a<H-1;a++){int j=r?H-1-a:a;for(int b=1;b<W-1;b++){int i=r?W-1-b:b;float*p=h+j*W+i;const int o[4]={1,-1,W,-W};for(int q=0;q<4;q++){float d=p[0]-p[o[q]]-T;if(d>0){p[0]-=d*.25f;p[o[q]]+=d*.25f;}}}}}}
void erozja(float*h,int W,int H,int n,unsigned seed){q=seed*2654435761u+1;const int R=2;
 for(int k=0;k<n;k++){float x=rn()*(W-3)+1,y=rn()*(H-3)+1,dx=0,dy=0,v=1,w=1,s=0;
  for(int l=0;l<64;l++){int i=x,j=y;float u=x-i,t=y-j;float*p=h+j*W+i;float a=p[0],b=p[1],c=p[W],d=p[W+1];
   float gx=(b-a)*(1-t)+(d-c)*t,gy=(c-a)*(1-u)+(d-b)*u,z=a*(1-u)*(1-t)+b*u*(1-t)+c*(1-u)*t+d*u*t;
   dx=dx*.08f-gx*.92f;dy=dy*.08f-gy*.92f;float L=sqrtf(dx*dx+dy*dy);if(L<1e-6f)break;dx/=L;dy/=L;x+=dx;y+=dy;if(x<3||y<3||x>=W-4||y>=H-4)break;
   int i2=x,j2=y;float u2=x-i2,t2=y-j2;float*p2=h+j2*W+i2;float z2=p2[0]*(1-u2)*(1-t2)+p2[1]*u2*(1-t2)+p2[W]*(1-u2)*t2+p2[W+1]*u2*t2,dz=z2-z;
   float cap=fmaxf(-dz,.01f)*v*w*5.f;
   if(s>cap||dz>0){float e=dz>0?fminf(dz,s):(s-cap)*.3f;s-=e;p[0]+=e*(1-u)*(1-t);p[1]+=e*u*(1-t);p[W]+=e*(1-u)*t;p[W+1]+=e*u*t;}
   else{float e=fminf((cap-s)*.3f,-dz);float sum=0;for(int m=-R;m<=R;m++)for(int o=-R;o<=R;o++){float f=R+.5f-sqrtf(m*m+o*o);if(f>0)sum+=f;}
    for(int m=-R;m<=R;m++)for(int o=-R;o<=R;o++){float f=R+.5f-sqrtf(m*m+o*o);int X=i+o,Y=j+m;if(f>0&&X>=0&&Y>=0&&X<W&&Y<H)h[Y*W+X]-=e*f/sum;}s+=e;}
   v=sqrtf(fmaxf(v*v-dz*1.5f,0.f));w*=.985f;}}}
"""
_ER=[]
def erozja(Z,n,seed=1,T=1.7):
    """krople wody zlobia w gorach zleby i granie"""
    import ctypes,subprocess,tempfile
    if not _ER:
        d=tempfile.mkdtemp();open(d+'/e.c','w').write(EROZJA_C);subprocess.check_call(['gcc','-O3','-ffast-math','-shared','-fPIC',d+'/e.c','-o',d+'/e.so','-lm']);_ER.append(ctypes.CDLL(d+'/e.so'))
    a=np.ascontiguousarray(Z,np.float32).copy();_ER[0].osyp(a.ctypes.data_as(ctypes.c_void_p),a.shape[1],a.shape[0],80,ctypes.c_float(T));_ER[0].erozja(a.ctypes.data_as(ctypes.c_void_p),a.shape[1],a.shape[0],int(n),ctypes.c_uint(seed+1));return a
def rzezba(x0,x1,y0,y1,res,fn,m,seed=1,T=3.2,pads=(),krople=1.2,bez=None):
    """wyrzezbiony teren (zleby, granie, polki pod budynki); zwraca funkcje wysokosci z(x,y)"""
    H_={}
    def f(X,Y):
        k=X[0,1]-X[0,0];Z0=fn(X,Y)*np.ones_like(X);Z=erozja(Z0/k,X.size*krople,seed,T)*k
        if bez is not None:w=bez(X,Y);Z=Z0*w+Z*(1-w)
        for a,b,c,r in pads:w=smooth(r*1.75,r,np.hypot(X-a,Y-b));Z=Z*(1-w)+c*w
        H_['z']=Z;return Z
    terrain(x0,x1,y0,y1,res,f,m,True);Z=H_['z']
    def z(x,y):
        a=np.clip((x-x0)/(x1-x0)*(Z.shape[1]-1),0,Z.shape[1]-1.001);b=np.clip((y-y0)/(y1-y0)*(Z.shape[0]-1),0,Z.shape[0]-1.001);i,j=int(a),int(b);u,v=a-i,b-j;return float((Z[j,i]*(1-u)+Z[j,i+1]*u)*(1-v)+(Z[j+1,i]*(1-u)+Z[j+1,i+1]*u)*v)
    return z
def kaskada(z,x,y,w=1.2,zk=-8,c='#eaf4ff',s=1.0,n=400,seed=1):
    """wodospad splywajacy po skale najstromsza droga"""
    P=[];vx=vy=0
    for i in range(n):
        h=z(x,y);P.append((x,y,h))
        if h<zk:break
        e=.5;gx=(z(x+e,y)-z(x-e,y))/(2*e);gy=(z(x,y+e)-z(x,y-e))/(2*e);vx=vx*.6-gx*.4;vy=vy*.6-gy*.4;L=math.hypot(vx,vy) or 1;x+=vx/L*.22;y+=vy/L*.22
    if len(P)<8:return
    P=np.array(P);k=np.ones(7)/7
    for a in range(2):P[3:-3,a]=np.convolve(P[:,a],k,'valid')
    P[:,2]=np.maximum.reduce([P[:,2]]+[np.r_[P[j:,2],np.full(j,P[-1,2])] for j in(1,2,3)]);m=10;V=[];F=[];rs=np.random.RandomState(seed)
    for i,p in enumerate(P):
        d=P[min(i+2,len(P)-1),:2]-P[max(0,i-2),:2];d=d/(np.hypot(*d) or 1);q=np.array([-d[1],d[0]]);ww=w*(.55+.75*i/len(P))*(1+.22*math.sin(i*.21+seed))
        for j in range(m+1):u=j/m-.5;V.append((p[0]+q[0]*u*ww,p[1]+q[1]*u*ww-.12,max(p[2],z(p[0]+q[0]*u*ww,p[1]+q[1]*u*ww))+.16+.10*math.sin(j*2.1+i*.13)))
    for i in range(len(P)-1):
        for j in range(m):k=i*(m+1)+j;F.append((k,k+1,k+m+2,k+m+1))
    o=one((np.array(V),F),fade(c,s,2,((0,.75),(.5,.9),(1,.8)),.30,3.2),(0,0,0));o.visible_shadow=False;rr(o,'woda');return P
def mountains(y,h,w=260,res=1.6,seed=0,m=None,dep=60,sharp=1.6,x0=None,base=-1,fr=.018):
    m=m or nm([(.35,'#4a4f58'),(.65,'#7a7f88')],.05,9,.9,.6,.8,coords='World',snow=.62)
    def f(X,Y):
        t=(Y-y)/dep;env=np.sin(np.clip(t,0,1)*pi)**.8;wx=X+9*fbm(X*.03,Y*.03,3,seed+31);wy=Y+9*fbm(X*.03,Y*.03,3,seed+32)
        r=np.clip(ridge(wx*fr,wy*fr,5,seed,.46)*.6+.45,0,2)**sharp;r=r*(1+.13*ridge(wx*fr*7,wy*fr*7,5,seed+5));Z=env*r*h
        k=X[0,1]-X[0,0];return base+erozja(Z/k,X.size*1.1,seed)*k
    return terrain(-w,w,y,y+dep,res*.34,f,m,True)
def stringlights(P,n=24,cs=('#ffcf70',),s=14,r=.05,sag=.6,e=0):
    p0,p1=np.array(P[0],float),np.array(P[1],float);b=MB();Q=[]
    for i in range(n+1):t=i/n;q=p0+(p1-p0)*t-np.array([0,0,sag*4*t*(1-t)]);Q.append(tuple(q))
    b.add(tube(Q,.012,5),mat('#1a1a1a',.8))
    for i,q in enumerate(Q[1:-1]):b.add(sph(r,12,8,1.2),em(cs[i%len(cs)],s),True,(q[0],q[1],q[2]-.07))
    return b.obj()
def table(c1='#7a4a22',c2='#3a1e0b',n=9,w=1.35,z=0,y0=-6.1,back=None,dl=26,**k):
    m=wood(c1,c2,**k)
    for i in range(n):one(box(dl,w,.4),m,(U(-.6,.6),y0+i*(w+.01),z-.2),bevel=.018,smooth=False)
def wall(m,y=10,h=20,w=60,z=-6): return one(box(w,.2,h,0),m,(0,y,z),smooth=False)
def flatfield(zf,x0=-5.5,x1=3,y0=-6,y1=9): return zf
def at(px,py,z=0):
    if py>=420:return scr(px,py,z)[:2]
    t=(420-py)/250;D=12+24*t**1.2;o=K.S.camera;bpy.context.view_layer.update();M=o.matrix_world.to_3x3();f=M@Vector((0,0,-1));p=o.matrix_world.translation;g=(Vector((f.x,f.y,0))).normalized();q=p+g*D;dep=(Vector((q.x,q.y,0))-p).dot(f);return p.x+(px/1600-.5)*36/o.data.lens*dep,q.y
