"""Plansza 3D (3.28.0): wspólne narzędzia – kamera z góry, światło, złoto, emalia, ikony kategorii.
Jednostki: 1 = 10 px planszy (viewBox 560), środek planszy w (0,0), y do góry."""
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit as K
from props import *
from kit import *
KOL=["#2f7fd8","#e11d9a","#ffd60a","#8b5a2b","#2fa86a","#ff7a00"]
CIP=['<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3.2 3.2 3.2 14.8 0 18M12 3c-3.2 3.2-3.2 14.8 0 18"/>','<path d="M3.5 4.5c2.6 1.3 5.4 1.3 8 0v6a4 4 0 0 1-8 0z"/><path d="M12.5 8.5c2.6 1.3 5.4 1.3 8 0v6a4 4 0 0 1-8 0"/><path d="M6 8h.01M9 8h.01M6.2 11.6c.9.7 2 .7 2.9 0M15 12.5h.01M18 12.5h.01M15.1 16.4c.9-.7 2-.7 2.9 0" stroke-width="2.6"/>','<path d="M3 21h18M5 18h14M3.5 6.5h17L12 2.5z"/><path d="M6.5 6.5v11.5M10.2 6.5v11.5M13.8 6.5v11.5M17.5 6.5v11.5"/>','<path d="M12 3a9 9 0 1 0 0 18c1.4 0 2-.9 2-1.8 0-1.1-1-1.5-1-2.6 0-1 .8-1.6 1.8-1.6H17a4 4 0 0 0 4-4C21 6.6 17 3 12 3z"/><path d="M7.5 11.5h.01M9.5 7.2h.01M14.5 7h.01M17.2 10.5h.01" stroke-width="3.2"/>','<path d="M9 3h6M10 3v6.2L4.6 18.4A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.4-2.6L14 9.2V3"/><path d="M6.8 15h10.4"/>','<circle cx="12" cy="12" r="9"/><path d="M12 8l3.8 2.8-1.4 4.4H9.6l-1.4-4.4z"/><path d="M12 3v5M15.8 10.8l4.6-1.5M14.4 15.2l2.8 3.9M9.6 15.2l-2.8 3.9M8.2 10.8L3.6 9.3"/>']
def wezly():
    """pola planszy: te same wzory co w game/index.html (N)"""
    return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'plansza_pola.json')))
def P(x,y,z=0): return ((x-280)/10,(280-y)/10,z)
def ikona(k,s=1.0,r=.115,n=14):
    """ikona kategorii jako okrągłe wałki; s = bok kratki 24 w jednostkach; zwraca listę (V,F)"""
    import svgelements as sv,re
    out=[];f=s/24
    d=sv.SVG.parse(__import__('io').StringIO('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">'+CIP[k]+'</svg>'))
    for e in d.elements():
        if not isinstance(e,sv.Shape):continue
        w=float(e.values.get('stroke-width') or 2.0)/2.0;p=sv.Path(e)
        for sub in p.as_subpaths():
            q=sv.Path(sub);L=q.length();m=max(2,int(L*2.2)+1);pts=[q.point(i/(m-1)) for i in range(m)];V=[((a.x-12)*f,(12-a.y)*f) for a in pts]
            if L<.1:out.append(T(sph(r*w,16,10,.8),(V[0][0],V[0][1],0)));continue
            zam=math.hypot(V[0][0]-V[-1][0],V[0][1]-V[-1][1])<1e-3
            C_=[V[0]]
            for a in V[1:]:
                if math.hypot(a[0]-C_[-1][0],a[1]-C_[-1][1])>.02*s/2.6:C_.append(a)
            if zam and len(C_)>2:C_=C_[:-1] if math.hypot(C_[0][0]-C_[-1][0],C_[0][1]-C_[-1][1])<.02 else C_;C_=C_+[C_[0],C_[1]]
            out.append(tube([(a,b,0) for a,b in C_],r*w,n))
            for a in((C_[0],C_[-1]) if not zam else (C_[0],)):out.append(T(sph(r*w*(1.04 if zam else 1),16 if zam else 12,10 if zam else 8),(a[0],a[1],0)))   # w zamkniętym kształcie kulka zakrywa miejsce sklejenia (były tam czarne kropki)
    return out
def ikona_w_polu(k,s,r,kat,bok,luz):
    """ikona stoi prosto, a kafelek jest obrócony o kat: środkuje ją w obróconym kwadracie o boku bok i w razie potrzeby zmniejsza, żeby z odstępem luz nie weszła na ramkę (zgłoszenie Jakuba 22.12.2026)"""
    L=ikona(k,s,r);X=np.concatenate([np.asarray(v,float)[:,:2] for v,_ in L]);c,q=math.cos(kat),math.sin(kat);R=np.array([[c,-q],[q,c]]);U=X@R
    lo,hi=U.min(0),U.max(0);p=min(1,(bok/2-luz)/((hi-lo).max()/2));d=-R@((lo+hi)/2)*p
    return [(np.asarray(v,float)*p+np.array([d[0],d[1],0]),f) for v,f in L]
def zloto(c='#e8b84a',r=.2): return mat(c,r,1)
def emalia(c,k=1.0,**kw):
    q=dict(Coat_Weight=1.0,Coat_Roughness=.04,Specular_IOR_Level=.5);q.update(kw);return mat(tuple(v*k for v in H(c)),.34,0,**q)
def otoczenie(sila=1.0,cieplo=0):
    """studio: jasny softbox u góry-lewej, ciemniejszy dół – daje połysk na krawędziach"""
    w=bpy.data.worlds.new('w');K.S.world=w;w.use_nodes=True;t=w.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');s=N('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],s.inputs[0])
    a=N('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=-.42;L(s.outputs[0],a.inputs[0]);b=N('ShaderNodeMath');b.operation='MULTIPLY_ADD';b.inputs[1].default_value=.55;L(s.outputs[1],b.inputs[0]);b.inputs[2].default_value=.5;L(b.outputs[0],a.inputs[2])
    r=ramp(t,[(0,(.05,.05,.07)),(.36,(.26,.25,.27)),(.5,(.82,.80,.77)),(.66,(1.7,1.66,1.6)),(.8,(2.1,2.05,1.95)),(1,(1.1,1.1,1.15))]);L(a.outputs[0],r.inputs[0]);g=N('ShaderNodeBackground');L(r.outputs[0],g.inputs[0]);g.inputs[1].default_value=.5*sila;o=N('ShaderNodeOutputWorld');L(g.outputs[0],o.inputs[0])
def swiatla(k=1.0,el=48,ang=9): sun(-38,el,2.6*k,'#fff6e6',ang)
def kamera(bok):
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=bok;c.clip_end=200;o=bpy.data.objects.new('c',c);K.C.objects.link(o);o.location=(0,0,60);K.S.camera=o
def cien():
    o=one((np.array([(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],float),[(0,1,2,3)]),mat('#808080',1),smooth=False);o.is_shadow_catcher=True;return o
def zdjecie(px,spp,out,alpha=True,exp=0,look='None',vt='Standard'):
    S=K.S;S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=spp;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=5;cy.diffuse_bounces=2;cy.glossy_bounces=3;cy.sample_clamp_indirect=3;cy.caustics_reflective=False;cy.caustics_refractive=False
    w,h=px if hasattr(px,'__len__') else (px,px);S.render.resolution_x=w;S.render.resolution_y=h;S.render.resolution_percentage=100;S.render.film_transparent=alpha;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA' if alpha else 'RGB';S.render.image_settings.compression=15
    S.view_settings.view_transform=vt;S.view_settings.look=look;S.view_settings.exposure=exp;S.render.filepath=out
    fd=os.dup(1);dn=os.open('/dev/null',os.O_WRONLY);os.dup2(dn,1)
    try:bpy.ops.render.render(write_still=True)
    finally:os.dup2(fd,1)
def rbox(w,l,h,r,n=6,z=0):
    """prostopadłościan o zaokrąglonych narożach w rzucie"""
    p=[]
    for cx,cy,a0 in((w/2-r,l/2-r,0),(-w/2+r,l/2-r,90),(-w/2+r,-l/2+r,180),(w/2-r,-l/2+r,270)):
        for i in range(n+1):a=math.radians(a0+90*i/n);p.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return prism(p,h,z)

def poduszka(w,l,h,r,wyp=.22,n=22,z=0):
    """szkliwo: zaokrąglony kwadrat z wypukłym wierzchem (łagodny połysk zamiast płaskiej barwy)"""
    ks=[0,.1,.2,.32,.44,.56,.68,.79,.88,.95,1.0];F=[];pie=[];V=[(0,0,z+h+wyp)]
    base=rbox(w,l,1,r,6)[0];m=len(base)//2;obw=base[:m,:2];R0=min(w,l)/2
    for f in ks[1:]:
        t=f**1.7;pie.append(len(V))
        for x,y in obw:d=math.hypot(x,y);cx,cy=x/d*R0,y/d*R0;V.append(((cx*(1-t)+x*t)*f,(cy*(1-t)+y*t)*f,z+h-.1*max(0,(f-.88)/.12)**2+wyp*(1-f**2.2)))
    pie.append(len(V));V+=[(x,y,z) for x,y in obw]
    F+=[(0,pie[0]+i,pie[0]+(i+1)%m) for i in range(m)]
    for a,b in zip(pie,pie[1:]):F+=[(a+i,b+i,b+(i+1)%m,a+(i+1)%m) for i in range(m)]
    return np.array(V,float),F

def klin(a0,a1,r0,r1,h,wyp,m,z=0,n=14,k=9):
    """trójkącik: wycinek koła z wypukłym wierzchem i zaokrąglonym brzegiem"""
    V=[];F=[];odst=.05*r1
    def pt(u,v):   # u: 0..1 kąt, v: 0..1 promień; margines stały od krawędzi
        r=r0+(r1-r0)*v;mg=min(.46,odst/max(r,1e-3)/(a1-a0));a=a0+(a1-a0)*(mg+(1-2*mg)*u);return r*math.cos(a),r*math.sin(a)
    for i in range(n+1):
        for j in range(k+1):
            u,v=i/n,j/k;x,y=pt(u,v);e=min(u,1-u,)*2*max(.25,v);e=min(e,(1-v)*1.6,v*2.2+.0);V.append((x,y,z+h+wyp*(1-(1-min(1,e*1.9))**2.2)))
    for i in range(n):
        for j in range(k):F.append((i*(k+1)+j,(i)*(k+1)+j+1,(i+1)*(k+1)+j+1,(i+1)*(k+1)+j))
    m0=len(V);R_=[(i,0) for i in range(n+1)]+[(n,j) for j in range(1,k+1)]+[(i,k) for i in range(n-1,-1,-1)]+[(0,j) for j in range(k-1,0,-1)];
    for i,j in R_:x,y,_=V[i*(k+1)+j];V.append((x,y,z))
    L=len(R_)
    for q in range(L):i,j=R_[q];i2,j2=R_[(q+1)%L];F.append((i*(k+1)+j,m0+q,m0+(q+1)%L,i2*(k+1)+j2))
    return one((np.array(V),F),m)
