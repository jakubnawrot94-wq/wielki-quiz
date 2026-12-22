"""Wspólne dla noc/jezioro.py i noc/laka.py: kamera bez pochylenia (F, HO), niebo z niebo.py jako światło i odbicia, render z przezroczystym tłem i głębią."""
import sys,os,argparse,time;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)]
import kit;from kit import *;from props import *;from drzewa import *;import niebo as NB
a=argparse.ArgumentParser();a.add_argument('out');a.add_argument('-w',type=int,default=1600);a.add_argument('-s',type=int,default=16);a.add_argument('--maska',action='store_true');A=a.parse_args();os.makedirs(A.out,exist_ok=True)
def kamera(F,HO,OKO,cx=800):
    c=cam((0,0,OKO),(0,10,OKO),F/1600*36);c.data.shift_x=(800-cx)/1600;c.data.shift_y=-(450-HO)/1600;c.data.clip_start=.05;return c
def swiat(im,sila=1.,wid=1.):
    """panorama z niebo.swiat: sila – światło rozproszone, wid – jasność w odbiciach"""
    h,w=im.shape[:2];I=bpy.data.images.new('niebo',w,h,float_buffer=True);I.colorspace_settings.name='Linear Rec.709';I.pixels.foreach_set(np.concatenate([im[::-1],np.ones((h,w,1),np.float32)],-1).ravel().astype(np.float32));I.pack()
    q=bpy.data.worlds.new('w');kit.S.world=q;q.use_nodes=True;t=q.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;e=N('ShaderNodeTexEnvironment');e.image=I;b1=N('ShaderNodeBackground');b2=N('ShaderNodeBackground');L(e.outputs[0],b1.inputs[0]);L(e.outputs[0],b2.inputs[0]);b1.inputs[1].default_value=sila;b2.inputs[1].default_value=wid
    lp=N('ShaderNodeLightPath');mx=N('ShaderNodeMixShader');L(lp.outputs['Is Glossy Ray'],mx.inputs[0]);L(b1.outputs[0],mx.inputs[1]);L(b2.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputWorld');L(mx.outputs[0],o.inputs[0])
def renderuj(n):
    if A.maska:kit.maska(A.out+'/'+n);print('maska',n);return
    import OpenEXR;S=kit.S;kit.render(16,9,1,A.out+'/_p',dict(bloom=0));S.render.film_transparent=True;S.view_layers[0].use_pass_mist=True;S.world.mist_settings.start=0;S.world.mist_settings.depth=500;S.world.mist_settings.falloff='LINEAR';S.cycles.samples=A.s;S.cycles.max_bounces=6;S.cycles.transparent_max_bounces=24;S.render.resolution_x=A.w;S.render.resolution_y=A.w*9//16;p=A.out+f'/{n}.exr';S.render.filepath=p;fd=os.dup(1);dn=os.open('/dev/null',os.O_WRONLY);os.dup2(dn,1);t=time.time()
    try:bpy.ops.render.render(write_still=True)
    finally:os.dup2(fd,1)
    with OpenEXR.File(p,separate_channels=True) as f:ch={k:np.array(c.pixels) for k,c in f.channels().items()}
    g=lambda s:next(v for k,v in ch.items() if k.endswith(s));al=g('Combined.A');z=g(next(k for k in ch if 'ist' in k));z=(z-(1-al))/np.maximum(al,1e-3)*500      # odległość wygładzona na krawędziach (przebieg Mist)
    np.savez_compressed(A.out+f'/{n}.npz',a=np.stack([g('Combined.R'),g('Combined.G'),g('Combined.B'),al],-1).astype(np.float16),z=np.clip(z,0,500).astype(np.float16));os.remove(p);print(n,round(time.time()-t),'s',flush=True)
def szer(ob,r=1):ob.location=(0,-60,-60);return ob
