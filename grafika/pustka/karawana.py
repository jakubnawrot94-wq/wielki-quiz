"""Karawana do motywu „Pustka pod gwiazdami”: osiem faz kroku wielbłąda z ładunkiem, osiem z jeźdźcem i przewodnik z latarnią (rzut z boku) → arkusz.
v/bin/python -W ignore grafika/pustka/karawana.py <katalog> [-s 40]     kraj-wydmy.webp, uklad.json (do wbudowane/kraj-wydmy.json: arkusz, droga po grzbiecie, gwiazdy, układ nieba)"""
import sys,os,json;P_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[P_,os.path.dirname(P_)+'/noc',os.path.dirname(P_)+'/pociag']
from scena import *;from zwierz import *;from barwy import agx;from PIL import Image
PPM=40;N_=8;E={}
def start():
    kit.reset(5);swiat(NB.swiat([(0,'#4a4a62'),(.06,'#33385c'),(.22,'#1c2348'),(.5,'#111836'),(1,'#0b1026')],None,0,512,.9,2000),1.5,1.);sun(-86,20,2.3,'#a9c0f4',2);area((4,-8,2),(0,0,1.4),70,'#ffb060',3)
def rend(n,x0,x1,z0,z1):
    import OpenEXR;S=kit.S;w,h=x1-x0,z1-z0;W,Hh=round(w*PPM),round(h*PPM);c=cam(((x0+x1)/2,-40,(z0+z1)/2),((x0+x1)/2,0,(z0+z1)/2),50);c.data.type='ORTHO';c.data.ortho_scale=max(w,h);kit.render(16,9,1,A.out+'/_p',dict(bloom=0));S.render.film_transparent=True;S.cycles.samples=A.s*2;S.render.resolution_x=W;S.render.resolution_y=Hh;p=A.out+f'/{n}.exr';S.render.filepath=p;fd=os.dup(1);dn=os.open('/dev/null',os.O_WRONLY);os.dup2(dn,1)
    try:bpy.ops.render.render(write_still=True)
    finally:os.dup2(fd,1)
    with OpenEXR.File(p,separate_channels=True) as f:ch={k:np.array(c.pixels) for k,c in f.channels().items()}
    g=lambda s:next(v for k,v in ch.items() if k.endswith(s));os.remove(p);al=np.clip(g('Combined.A'),0,1)[...,None];c=np.maximum(np.stack([g('Combined.R'),g('Combined.G'),g('Combined.B')],-1)/np.maximum(al,1e-3),0);E[n]=np.concatenate([np.clip(agx(c*2**.80),0,1),al],-1).astype(np.float32)
def czlowiek(f):
    b=MB();sz=nm([(.3,'#28406a'),(.7,'#3c5c8c')],3,5,.95,.4,.03);bi=nm([(.3,'#c8bca4'),(.7,'#efe6d2')],3,5,.95,.4,.03);sk=mat('#5a3a28',.7);u=2*pi*f
    for q,ph in((-1,0),(1,pi)):a_=.42*math.sin(u+ph);kn=(.05+.40*math.sin(a_)*.5,q*.09,.46);p=(.42*math.sin(a_)*2.0*.5+.02,q*.09,.05+.05*max(0,math.cos(u+ph)));b.add(tube(spl([(0,q*.08,.86),kn,p],5),[.075]*5+[.05]*6,9),bi,True)
    b.add(lathe(pro([(.0,.34),(.25,.35),(.20,.70),(.15,.98),(.19,1.28),(.13,1.44),(0,1.47)],5),20),sz,True,(0,0,0),(0,.05,0));b.add(sph(.10,16,10,1.12),sk,True,(.09,0,1.60));b.add(sph(1,18,12),bi,True,(.06,0,1.66),sc=(.135,.13,.105));b.add(tube(spl([(-.02,0,1.62),(-.14,.02,1.42),(-.17,.02,1.18)],4),[.05,.05,.05,.045,.04,.035,.03,.02,.01],8),bi,True)
    b.add(tube(spl([(.04,-.17,1.34),(.18,-.24,1.14),(.42,-.22,1.18)],5),[.06]*5+[.04]*6,9),sz,True);b.add(tube([(.52,-.2,.02),(.44,-.22,1.95)],.016,7),mat('#6a4a2e',.8));b.add(lathe([(0,0),(.05,0),(.055,.02),(.05,.16),(.02,.22),(0,.22)],10),em('#ffbe6a',9),True,(.46,-.22,1.62));return b.obj()
for i in range(N_):
    for n,l in(('w',1),('j',2)):start();wielblad(i/N_,l);rend(f'{n}{i}',-1.4,2.4,-.02,3.2 if l==2 else 2.62)
    start();czlowiek(i/N_);rend(f'c{i}',-.5,.75,-.02,2.05);print(i,flush=True)
W=1024;x=y=2;hr=0;P={}
for n in sorted(E,key=lambda n:(-E[n].shape[0],n)):
    h,w=E[n].shape[:2]
    if x+w+2>W:x=2;y+=hr+2;hr=0
    P[n]=[x,y,w,h];x+=w+2;hr=max(hr,h)
I=np.zeros((y+hr+2,W,4),np.float32)
for n,(x,y,w,h) in P.items():I[y:y+h,x:x+w]=E[n]
Image.fromarray((np.clip(I,0,1)*255+.5).astype(np.uint8)).save(A.out+'/kraj-wydmy.webp','WEBP',quality=84,method=6,exact=True);print(I.shape,os.path.getsize(A.out+'/kraj-wydmy.webp')//1024,'kB')
json.dump(dict(p={k:[P[f'{k}{i}'] for i in range(N_)] for k in 'wjc'},ppm=PPM,sklad=[['c',0],['j',0],['w',.3],['w',.62],['j',.1],['w',.45],['w',.8]],odstep=50),open(A.out+'/uklad.json','w'),separators=(',',':'))
