# Wspolna biblioteka scen: siatki, materialy, rosliny, nieba, render, maski ruchu (ruch-*, zyc-*)
import bpy, math, random, os, sys, json, time
import numpy as np
from mathutils import Vector, Matrix, Euler
import OpenImageIO as oiio

TU = os.path.dirname(os.path.abspath(__file__))
GL = os.path.dirname(os.path.dirname(TU))
PI = math.pi

# ---------- szum ----------
def _h(ix, iy, s):
    n = (ix.astype(np.int64) * 374761393 + iy.astype(np.int64) * 668265263 + s * 1274126177) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
    return ((n ^ (n >> 16)) & 0xffffff) / 16777215.0
def vn(x, y, s=0):
    x = np.asarray(x, float); y = np.asarray(y, float)
    ix = np.floor(x); iy = np.floor(y); fx = x - ix; fy = y - iy
    fx = fx * fx * fx * (fx * (fx * 6 - 15) + 10); fy = fy * fy * fy * (fy * (fy * 6 - 15) + 10)
    a = _h(ix, iy, s); b = _h(ix + 1, iy, s); c = _h(ix, iy + 1, s); d = _h(ix + 1, iy + 1, s)
    return (a + (b - a) * fx) * (1 - fy) + (c + (d - c) * fx) * fy
def fbm(x, y, o=5, s=0, g=.5, l=2.03):
    r = 0; a = 1; t = 0
    for i in range(o):
        r = r + a * vn(x, y, s + i * 17); t += a; a *= g; x = np.asarray(x) * l + 13.7; y = np.asarray(y) * l - 7.3
    return r / t
def ridge(x, y, o=5, s=0, g=.5, l=2.05):
    r = 0; a = 1; t = 0; w = 1
    for i in range(o):
        n = 1 - np.abs(2 * vn(x, y, s + i * 17) - 1); n = n * n * w; w = np.clip(n * 1.6, 0, 1)
        r = r + a * n; t += a; a *= g; x = np.asarray(x) * l + 5.1; y = np.asarray(y) * l + 9.7
    return r / t
def ss(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((v + .055) / 1.055) ** 2.4 if v > .04045 else v / 12.92 for v in c)

# ---------- scena ----------
class S: pass
SC = S(); SC.swiatla = []; SC.hf = None
def scena(W=1600, H=900, hor=430, camz=1.7, lens=28, probki=64):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try: bpy.ops.preferences.addon_enable(module='cycles')
    except Exception: pass
    s = bpy.context.scene; SC.s = s; SC.hor = hor; SC.camz = camz; SC.f = 1600 * lens / 36
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = min(probki, 24)
    s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .035
    s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'
    s.cycles.max_bounces = 6; s.cycles.diffuse_bounces = 3; s.cycles.glossy_bounces = 3; s.cycles.transmission_bounces = 6; s.cycles.transparent_max_bounces = 12
    s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False; s.cycles.sample_clamp_indirect = 4
    s.render.film_transparent = True; s.render.resolution_x = W; s.render.resolution_y = H; s.render.resolution_percentage = 100
    s.render.use_persistent_data = True
    c = bpy.data.cameras.new('kam'); o = bpy.data.objects.new('kam', c); s.collection.objects.link(o); s.camera = o
    o.location = (0, 0, camz); o.rotation_euler = (PI / 2, 0, 0); c.lens = lens; c.sensor_width = 36; c.shift_y = (hor - 450) / 1600; c.clip_end = 5000; c.clip_start = .05
    SC.kam = o; SC.W = W; SC.H = H; SC.swiatla = []; SC.obj = []
    return s
def swiat(gora, hor, dol=None, sila=1.0):
    w = bpy.data.worlds.new('w'); SC.s.world = w; w.use_nodes = True; n = w.node_tree; n.nodes.clear()
    t = n.nodes.new('ShaderNodeTexCoord'); sp = n.nodes.new('ShaderNodeSeparateXYZ'); r = n.nodes.new('ShaderNodeValToRGB'); mp = n.nodes.new('ShaderNodeMapRange')
    b = n.nodes.new('ShaderNodeBackground'); o = n.nodes.new('ShaderNodeOutputWorld')
    n.links.new(t.outputs['Generated'], sp.inputs[0]); n.links.new(sp.outputs[2], mp.inputs[0]); mp.inputs[1].default_value = -1; mp.inputs[2].default_value = 1
    n.links.new(mp.outputs[0], r.inputs[0]); e = r.color_ramp.elements
    e[0].position = .45; e[0].color = (*(dol or hor), 1); e[1].position = .5; e[1].color = (*hor, 1); k = e.new(.85); k.color = (*gora, 1); k = e.new(.62); k.color = (*[(a * .55 + b * .45) for a, b in zip(gora, hor)], 1)
    n.links.new(r.outputs[0], b.inputs[0]); b.inputs[1].default_value = sila; n.links.new(b.outputs[0], o.inputs[0])
def slonce(kier, kol, sila, kat=.6):
    l = bpy.data.lights.new('sl', 'SUN'); l.energy = sila; l.color = kol; l.angle = math.radians(kat); o = bpy.data.objects.new('sl', l); SC.s.collection.objects.link(o)
    o.rotation_euler = (-Vector(kier)).to_track_quat('-Z', 'Y').to_euler(); return o
def punkt(p, kol, sila, r=.05):
    l = bpy.data.lights.new('pt', 'POINT'); l.energy = sila; l.color = kol; l.shadow_soft_size = r; o = bpy.data.objects.new('pt', l); SC.s.collection.objects.link(o); o.location = p; return o
def plama(p, cel, kol, sila, sx, sy=None):
    l = bpy.data.lights.new('ar', 'AREA'); l.energy = sila; l.color = kol; l.size = sx
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = bpy.data.objects.new('ar', l); SC.s.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(cel) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
def grunt(px, py):
    """punkt na ziemi (z=0) widoczny w pikselu (px,py) obrazu 1600x900"""
    y = SC.f * SC.camz / max(py - SC.hor, 1e-3); x = (px - 800) * y / SC.f; return x, y
def nx(px, y): return (px - 800) * y / SC.f
def ekran(p):
    x, y, z = p; return 800 + SC.f * x / y, SC.hor + SC.f * (SC.camz - z) / y

# ---------- materialy ----------
_M = {}
def mat(nazwa, kol=(.5, .5, .5), r=.6, met=0., em=None, ems=0., szum=None, bump=None, spec=.5, sss=0., al=None, trans=0., coat=0., kolf=None, dwust=True):
    """szum=(skala, sila, kol2) | bump=(skala, sila, odleglosc[, szczegoly])"""
    if nazwa in _M: return _M[nazwa]
    if isinstance(kol, str): kol = lin(kol)
    m = bpy.data.materials.new(nazwa); _M[nazwa] = m; m.use_nodes = True; t = m.node_tree; N = t.nodes; L = t.links; p = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value = (*kol, 1); p.inputs['Roughness'].default_value = r; p.inputs['Metallic'].default_value = met; p.inputs['Specular IOR Level'].default_value = spec
    if sss: p.inputs['Subsurface Weight'].default_value = sss; p.inputs['Subsurface Radius'].default_value = (.6, .8, 1.); p.inputs['Subsurface Scale'].default_value = .05
    if trans: p.inputs['Transmission Weight'].default_value = trans
    if coat: p.inputs['Coat Weight'].default_value = coat; p.inputs['Coat Roughness'].default_value = .08
    if al is not None: p.inputs['Alpha'].default_value = al
    if em is not None:
        if isinstance(em, str): em = lin(em)
        p.inputs['Emission Color'].default_value = (*em, 1); p.inputs['Emission Strength'].default_value = ems
    tc = None
    def obj():
        nonlocal tc
        if tc is None: tc = N.new('ShaderNodeTexCoord')
        return tc.outputs['Object']
    if szum:
        sk, si, k2 = szum[:3]
        if isinstance(k2, str): k2 = lin(k2)
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sk; n.inputs['Detail'].default_value = 6; n.inputs['Roughness'].default_value = .6
        if len(szum) > 3:
            mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = szum[3]; L.new(obj(), mp.inputs[0]); L.new(mp.outputs[0], n.inputs['Vector'])
        else: L.new(obj(), n.inputs['Vector'])
        rr = N.new('ShaderNodeMapRange'); rr.inputs[1].default_value = .3; rr.inputs[2].default_value = .7; rr.inputs[3].default_value = 0; rr.inputs[4].default_value = si; L.new(n.outputs[0], rr.inputs[0])
        mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*kol, 1); mx.inputs[7].default_value = (*k2, 1); L.new(rr.outputs[0], mx.inputs[0]); L.new(mx.outputs[2], p.inputs['Base Color'])
    if bump:
        sk, si, od = bump[:3]
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sk; n.inputs['Detail'].default_value = bump[3] if len(bump) > 3 else 5; L.new(obj(), n.inputs['Vector'])
        b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = si; b.inputs['Distance'].default_value = od; L.new(n.outputs[0], b.inputs['Height']); L.new(b.outputs[0], p.inputs['Normal'])
    return m
def swiec(nazwa, kol, sila):
    if nazwa in _M: return _M[nazwa]
    if isinstance(kol, str): kol = lin(kol)
    m = bpy.data.materials.new(nazwa); _M[nazwa] = m; m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); o = t.nodes.new('ShaderNodeOutputMaterial'); e.inputs[0].default_value = (*kol, 1); e.inputs[1].default_value = sila; t.links.new(e.outputs[0], o.inputs[0]); return m
def lisc(nazwa, kol, kol2, przesw=.35, r=.55, sk=.8):
    """lisc przeswiecajacy, odcien losowy na egzemplarz i na polozenie"""
    if nazwa in _M: return _M[nazwa]
    if isinstance(kol, str): kol = lin(kol)
    if isinstance(kol2, str): kol2 = lin(kol2)
    m = mat(nazwa, kol, r, szum=(sk, 1, kol2)); t = m.node_tree; N = t.nodes; L = t.links; p = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); o = next(n for n in N if n.type == 'OUTPUT_MATERIAL')
    tr = N.new('ShaderNodeBsdfTranslucent'); a = N.new('ShaderNodeMixShader'); a.inputs[0].default_value = przesw; L.new(p.outputs[0], a.inputs[1]); L.new(tr.outputs[0], a.inputs[2]); L.new(a.outputs[0], o.inputs[0]); tr.inputs[0].default_value = (*[min(1, c * 1.5) for c in kol2], 1); return m
def snieg_mat(nazwa='snieg', kol=(.86, .90, .96), r=.55, b=(1.4, .35, .12), drob=True):
    if nazwa in _M: return _M[nazwa]
    m = mat(nazwa, kol, r, bump=b, sss=.25, spec=.3)
    if drob:
        t = m.node_tree; N = t.nodes; L = t.links; bb = next(n for n in N if n.type == 'BUMP'); tc = next(n for n in N if n.type == 'TEX_COORD')
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 26; n.inputs['Detail'].default_value = 4; L.new(tc.outputs['Object'], n.inputs['Vector']); b2 = N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value = .16; b2.inputs['Distance'].default_value = .02; L.new(n.outputs[0], b2.inputs['Height']); L.new(b2.outputs[0], bb.inputs['Normal'])
    return m
def szklo(nazwa='szklo', kol=(.95, .97, 1), al=.16):
    return mat(nazwa, kol, .05, al=al, spec=.8)

# ---------- budowniczy siatek ----------
class B:
    def __init__(s): s.v = []; s.f = []; s.m = []; s.mats = []; s.sm = []
    def mi(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def add(s, v, f, m, sm=True, T=None):
        o = len(s.v); k = s.mi(m)
        if T is not None: v = [T @ Vector(p) for p in v]
        s.v += [tuple(p) for p in v]; s.f += [tuple(o + i for i in q) for q in f]; s.m += [k] * len(f); s.sm += [sm] * len(f)
    def box(s, c, sz, m, rot=None, T=None):
        x, y, z = [a / 2 for a in sz]; v = [Vector((i * x, j * y, k * z)) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
        if rot: R = Euler(rot).to_matrix(); v = [R @ p for p in v]
        v = [p + Vector(c) for p in v]
        s.add(v, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m, False, T)
    def tube(s, pts, rad, m, n=10, cap=True, T=None, sm=True):
        pts = [Vector(p) for p in pts]; k = len(pts); v = []; f = []
        if not hasattr(rad, '__len__'): rad = [rad] * k
        d0 = (pts[1] - pts[0]).normalized(); u = d0.orthogonal().normalized()
        for i, p in enumerate(pts):
            d = (pts[min(i + 1, k - 1)] - pts[max(i - 1, 0)]).normalized(); u = (u - d * u.dot(d)).normalized(); w = d.cross(u)
            for j in range(n): a = 2 * PI * j / n; v.append(p + (u * math.cos(a) + w * math.sin(a)) * rad[i])
        for i in range(k - 1):
            for j in range(n): f.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
        s.add(v, f, m, sm, T)
        if cap: s.add(v[:n], [tuple(range(n))[::-1]], m, False, T); s.add(v[-n:], [tuple(range(n))], m, False, T)
    def cyl(s, a, b, r0, r1, m, n=14, cap=True, T=None): s.tube([a, b], [r0, r1], m, n, cap, T)
    def grid(s, P, m, zu=False, zv=False, T=None, sm=True, mf=None):
        P = np.asarray(P, float); a, b = P.shape[:2]; o = len(s.v)
        v = P.reshape(-1, 3)
        if T is not None: v = [T @ Vector(p) for p in v]
        s.v += [tuple(p) for p in v]
        for i in range(a if zu else a - 1):
            for j in range(b if zv else b - 1):
                s.f.append((o + i * b + j, o + ((i + 1) % a) * b + j, o + ((i + 1) % a) * b + (j + 1) % b, o + i * b + (j + 1) % b)); s.m.append(s.mi(mf(i, j) if mf else m)); s.sm.append(sm)
    def lathe(s, prof, m, n=32, c=(0, 0, 0), mf=None, T=None, a0=0, a1=2 * PI):
        pel = abs(a1 - a0 - 2 * PI) < 1e-6; A = [a0 + (a1 - a0) * i / (n if pel else n - 1) for i in range(n)]
        P = [[(c[0] + r * math.cos(a), c[1] + r * math.sin(a), c[2] + z) for r, z in prof] for a in A]; s.grid(P, m, zu=pel, T=T, mf=mf)
    def ball(s, c, r, m, n=20, sc=(1, 1, 1), T=None, zak=0, seed=0):
        k = n // 2 + 1; a = 2 * PI * np.arange(n)[:, None] / n; b = PI * np.arange(k)[None] / (k - 1); d = np.stack([np.sin(b) * np.cos(a), np.sin(b) * np.sin(a), np.cos(b) * np.ones_like(a)], -1); q = np.full((n, k), float(r))
        if zak: q = r * (1 + zak * (fbm(d[..., 0] * 1.7 + d[..., 2] * 1.3 + 9, d[..., 1] * 1.7 - d[..., 2] * .9 + 9, 4, seed) - .5) * 2)
        s.grid(d * q[..., None] * np.array(sc) + np.array(tuple(c)), m, zu=True, T=T)
    def ob(s, nazwa='o', loc=(0, 0, 0), rot=(0, 0, 0), sc=1, bevel=0., kat=40, **k):
        me = s.mesh(nazwa, kat); return stawiaj(me, loc, rot, sc, bevel=bevel, **k)
    def mesh(s, nazwa='m', kat=40):
        me = bpy.data.meshes.new(nazwa); me.from_pydata(s.v, [], s.f)
        for m in s.mats: me.materials.append(m)
        me.polygons.foreach_set('material_index', np.array(s.m, np.int32)); me.polygons.foreach_set('use_smooth', np.array(s.sm, bool)); me.update()
        try: me.set_sharp_from_angle(angle=math.radians(kat))
        except Exception: pass
        return me
def stawiaj(me, loc=(0, 0, 0), rot=(0, 0, 0), sc=1, wiatr=0., woda=0., zyc=None, bevel=0., nazwa=None):
    o = bpy.data.objects.new(nazwa or me.name, me); SC.s.collection.objects.link(o); o.location = loc; o.rotation_euler = rot if hasattr(rot, '__len__') else (0, 0, rot); o.scale = sc if hasattr(sc, '__len__') else (sc, sc, sc)
    o['w'] = float(wiatr); o['g'] = float(woda); o['z'] = list(zyc) if zyc else [0., 0., 0.]
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(35)
    return o
def quadmesh(nazwa, V, F, mats, sm=True, mi=None):
    """szybkie siatki numpy: V (n,3), F (m,4)"""
    me = bpy.data.meshes.new(nazwa); V = np.asarray(V, np.float32); F = np.asarray(F, np.int32); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, F.shape[1], dtype=np.int32))
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('use_smooth', np.full(len(F), sm))
    if mi is not None: me.polygons.foreach_set('material_index', np.asarray(mi, np.int32))
    me.update(calc_edges=True); me.validate(); return me
def teren(hf, m, y0=.6, y1=400, ny=420, nx_=520, zap=.78, zyc=None, woda=0., nazwa='teren'):
    SC.hf = hf; y = np.geomspace(y0, y1, ny); u = np.linspace(-1, 1, nx_); X = u[None, :] * (y[:, None] * zap + 1.2); Y = np.repeat(y[:, None], nx_, 1); Z = hf(X, Y)
    V = np.stack([X, Y, Z], -1).reshape(-1, 3); i = np.arange(ny - 1)[:, None] * nx_ + np.arange(nx_ - 1)[None, :]; i = i.ravel(); F = np.stack([i, i + 1, i + nx_ + 1, i + nx_], -1)
    return stawiaj(quadmesh(nazwa, V, F, [m]), zyc=zyc, woda=woda)
def z(x, y): return float(SC.hf(np.array([x]), np.array([y]))[0])

# ---------- rosliny ----------
def swierk(seed=0, snieg=.7, h=6., R=1.55, pieter=24, kol=('#16301f', '#2c5136'), nazwa=None):
    rnd = random.Random(seed); b = B(); igl = lisc('igly' + kol[0], kol[0], kol[1], .12, .7, 1.3); kora = mat('kora', '#3a2a1e', .9, bump=(9, .6, .05)); sn = snieg_mat('sniegd', (.88, .92, .98), .6, (3, .3, .05), False)
    b.tube([(0, 0, -.3), (0, 0, h * .5), (0, 0, h * .97)], [h * .025, h * .016, .012], kora, 8)
    for i in range(pieter):
        t = i / (pieter - 1); zz = h * (.09 + .90 * t ** .93); rr = R * (1 - t) ** .86 + .05; nb = max(5, int(15 - 8 * t)); a0 = rnd.random() * 6.3
        for j in range(nb):
            a = a0 + 2 * PI * j / nb + rnd.uniform(-.16, .16); L = rr * rnd.uniform(.80, 1.10); ca, sa = math.cos(a), math.sin(a); op = rnd.uniform(.30, .46) + .10 * (1 - t); K = 6
            def P(u, w, dz=0): x = u * L; return (ca * x - sa * w, sa * x + ca * w, zz + dz + .10 * L * math.sin(u * 2.2) - op * L * u * u)
            V = []; F = []; szer = L * .13 + .02
            for k in range(K + 1): u = k / K; w = szer * (1 - u) ** .7 * .55 + .004; V += [P(u, -w), P(u, w)]
            for k in range(K): F.append((2 * k, 2 * k + 2, 2 * k + 3, 2 * k + 1))
            for k in range(K):
                u = (k + .35) / K; dl = L * .34 * (1 - u * .62) * rnd.uniform(.8, 1.15); g = .055 * L + .008
                for sg in (-1, 1):
                    o = len(V); V += [P(u, 0), P(u + .10, 0), P(min(1.05, u + .16 + dl * .55 / L), sg * dl, -g * 1.6), P(u + dl * .42 / L, sg * dl * .72, -g)]; F.append((o, o + 1, o + 2, o + 3))
                    o = len(V); V += [P(u, 0), P(u + .09, 0), P(u + .10, sg * dl * .35, -.16 * L - .03), P(u + .02, sg * dl * .30, -.13 * L - .02)]; F.append((o, o + 1, o + 2, o + 3))
            b.add(V, F, igl, False)
            if snieg and rnd.random() < snieg + .12 * t:
                u0 = rnd.uniform(.10, .30); u1 = rnd.uniform(.84, 1.02); V = []; F = []; q = 5; gr = L * .055 + .018
                for k in range(q + 1):
                    u = u0 + (u1 - u0) * k / q; w = szer * (1.35 - .75 * u) * math.sin(PI * min(1, .12 + .88 * (k + .25) / (q + .4))) ** .6 * rnd.uniform(.85, 1.2) + .006
                    V += [P(u, -w, -.01), P(u, -w * .5, gr * .8), P(u, w * .5, gr * .8), P(u, w, -.01)]
                for k in range(q):
                    for e in range(3): F.append((4 * k + e, 4 * k + 4 + e, 4 * k + 5 + e, 4 * k + 1 + e))
                b.add(V, F, sn, True)
    return b.mesh(nazwa or f'swierk{seed}')
def palma(seed=0, h=5.2, wyg=1.1, kol=('#234f1a', '#5a8a34')):
    rnd = random.Random(seed); b = B(); kora = mat('korap', '#7a5f42', .9, szum=(6, .7, '#4a3726'), bump=(14, .5, .04)); li = lisc('lp' + kol[0], kol[0], kol[1], .22, .38, 1.6); si = mat('sucha', '#a07c48', .85)
    pts = []; rad = []; n = 42
    for i in range(n): u = i / (n - 1); pts.append((wyg * u ** 1.7, .10 * math.sin(u * 3), h * u)); rad.append((.17 - .075 * u + .10 * math.exp(-u * 14)) * (1.10 if i % 2 else .95))
    b.tube(pts, rad, kora, 12); top = Vector(pts[-1])
    for k in range(5): a = k * 1.3; b.ball(top + Vector((math.cos(a) * .15, math.sin(a) * .15, -.16)), .105, mat('kokos', '#4a3220', .7), 10)
    nl = 16
    for q in range(nl):
        a = q * 2.39996 + rnd.uniform(-.2, .2); w = q / (nl - 1); el = 1.05 - 1.35 * w + rnd.uniform(-.1, .1); L = rnd.uniform(2.35, 2.95) * (h / 5.2) ** .4; ca, sa = math.cos(a), math.sin(a); st = 26; p = Vector(top); d = el; P = []; k = 2.0 + .9 * w
        for i in range(st + 1): P.append((p.copy(), d)); ds = L / st; p += Vector((ca * math.cos(d) * ds, sa * math.cos(d) * ds, math.sin(d) * ds)); d -= k / st * (1.25 - .4 * i / st)
        b.tube([x[0] for x in P], [.024 * (1 - i / st) + .004 for i in range(st + 1)], li, 5); V = []; F = []; m = 40; sz = Vector((-sa, ca, 0))
        for i in range(m):
            u = .10 + .90 * i / (m - 1); e = u * st; i0 = min(st - 1, int(e)); c = P[i0][0].lerp(P[i0 + 1][0], e - i0); dd = P[i0][1]; ax = Vector((ca * math.cos(dd), sa * math.cos(dd), math.sin(dd))); up = ax.cross(sz) * -1; dl = .66 * math.sin(PI * min(1, .16 + .84 * u) ** .8) ** .7 * (h / 5.2) ** .3 + .06
            for sg in (-1, 1):
                k2 = rnd.uniform(.85, 1.1); D = (sz * sg * .86 + ax * .48 + up * .10).normalized() * dl * k2; g = Vector((0, 0, -1)) * dl * rnd.uniform(.20, .42); w0 = ax * .0125; o = len(V)
                V += [c - w0, c + w0, c + D * .5 + w0 * 1.5 + g * .18, c + D * .5 - w0 * 1.5 + g * .18, c + D + g + w0 * .15, c + D + g - w0 * .15]; F += [(o, o + 1, o + 2, o + 3), (o + 3, o + 2, o + 4, o + 5)]
        b.add(V, F, li if w < .93 else si, False)
    return b.mesh(f'palma{seed}')
def drzewo(seed=0, h=5., kol=('#1d3a16', '#3f6a26'), lisci=9000, roz=1.5):
    rnd = random.Random(seed); b = B(); kora = mat('korad', '#3d2d20', .92, bump=(7, .7, .06)); li = lisc('ld' + kol[0], kol[0], kol[1], .35, .5, .7); kon = []
    def gal(p, d, L, r, g):
        P = [p.copy()]; R = [r]; q = p.copy(); dd = d.copy()
        for i in range(5): dd = (dd + Vector((rnd.uniform(-.2, .2), rnd.uniform(-.2, .2), rnd.uniform(-.06, .16)))).normalized(); q = q + dd * L / 5; P.append(q.copy()); R.append(r * (1 - .13 * (i + 1)))
        b.tube(P, R, kora, 8 if g < 2 else 5, cap=False)
        if g >= 2: kon.extend(P[2:])
        if g < 3:
            for i in range(4 if g < 2 else 3): a = rnd.random() * 6.3; e = Vector((math.cos(a), math.sin(a), rnd.uniform(.05, .8))).normalized(); gal(P[rnd.randint(3, 5)], (dd * .5 + e * roz * .6).normalized(), L * rnd.uniform(.62, .82), r * .48, g + 1)
    gal(Vector((0, 0, -.2)), Vector((.05, 0, 1)), h * .36, h * .036, 0); V = []; F = []
    for i in range(lisci):
        c = Vector(rnd.choice(kon)) + Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, .8))) * h * .052; s = h * rnd.uniform(.011, .021); a = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized(); e = a.orthogonal().normalized(); o = len(V); V += [c - a * s, c + e * s * .55, c + a * s, c - e * s * .55]; F.append((o, o + 1, o + 2, o + 3))
    b.add(V, F, li, False); return b.mesh(f'drzewo{seed}')
def kepa(seed=0, n=70, h=.32, R=.20, kol=('#1c3a14', '#4d7a2a'), szer=.007):
    rnd = random.Random(seed); b = B(); li = lisc('tr' + kol[0], kol[0], kol[1], .4, .5, 5); V = []; F = []
    for i in range(n):
        a = rnd.random() * 6.3; r = R * rnd.random() ** .5; x, y = r * math.cos(a), r * math.sin(a); L = h * rnd.uniform(.5, 1.15); k = rnd.random() * 6.3; pr = rnd.uniform(.08, .5) * L; w = szer * rnd.uniform(.7, 1.3); e = (-math.sin(k) * w, math.cos(k) * w); d = (math.cos(k) * pr, math.sin(k) * pr); o = len(V)
        for u in (0, .4, .75, 1.0): q = u * u; s = (1 - u) ** .6 + .05; V += [(x + d[0] * q - e[0] * s, y + d[1] * q - e[1] * s, L * u * (1 - .12 * u)), (x + d[0] * q + e[0] * s, y + d[1] * q + e[1] * s, L * u * (1 - .12 * u))]
        for j in range(3): F.append((o + 2 * j, o + 2 * j + 1, o + 2 * j + 3, o + 2 * j + 2))
    b.add(V, F, li, False); return b.mesh(f'kepa{seed}{kol[0]}')
def kamien(seed=0, m=None, sc=(1, 1, .7), n=26, zak=.42):
    b = B(); b.ball((0, 0, 0), 1, m or mat('kamien', '#6a6660', .9, szum=(2, .8, '#45413c'), bump=(5, .7, .1)), n, sc, zak=zak, seed=seed); return b.mesh(f'kamien{seed}')

# ---------- rekwizyty ----------
def latarnia(x, y, sc=1., rot=.4, sila=30, kol=(1, .62, .26), zz=None, sw=True, metal=None):
    """latarenka ze swieca, stoi na ziemi; h ok. 0.52*sc"""
    m = metal or mat('latm', '#2a2016', .42, met=.85); g = szklo('szlat', (1, .9, .7), .10); w = mat('swieca', '#f3e6cc', .5, em=(1, .55, .2), ems=.9); fl = swiec('plomyk', (1, .55, .16), 60); b = B(); s = .115
    b.box((0, 0, .02), (.30, .30, .04), m); b.box((0, 0, .055), (.25, .25, .03), m)
    for i in (-1, 1):
        for j in (-1, 1): b.box((i * s, j * s, .21), (.018, .018, .30), m)
    for zz_ in (.075, .355):
        for i in (-1, 1): b.box((i * s, 0, zz_), (.016, .23, .016), m); b.box((0, i * s, zz_), (.23, .016, .016), m)
    b.add([(-.16, -.16, .365), (.16, -.16, .365), (.16, .16, .365), (-.16, .16, .365), (-.045, -.045, .455), (.045, -.045, .455), (.045, .045, .455), (-.045, .045, .455)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)], m, False)
    b.cyl((0, 0, .455), (0, 0, .485), .028, .02, m, 10); b.tube([(.05 * math.cos(a), 0, .525 + .05 * math.sin(a)) for a in np.linspace(-PI / 2, 1.5 * PI, 18)], .007, m, 6, False)
    b.cyl((0, 0, .07), (0, 0, .19), .036, .034, w, 14)
    for i in (-1, 1): b.box((i * s, 0, .21), (.003, .21, .26), g); b.box((0, i * s, .21), (.21, .003, .26), g)
    zz = z(x, y) if zz is None else zz; b.ob('latarnia', (x, y, zz - .01), rot, sc)
    f = B(); f.ball((0, 0, 0), .017, fl, 10, (1, 1, 2.3)); f.ob('plomyk', (x, y, zz + .235 * sc), 0, sc); punkt((x, y, zz + .27 * sc), kol, sila * sc * sc, .035 * sc)
    if sw: SC.swiatla.append(((x, y, zz + .235 * sc), 'lat', .30 * sc))
def paczka(x, y, a, h, kol, wst, rot=0, zz=None, m2=None):
    k = lin(kol) if isinstance(kol, str) else kol; p = mat('pap' + str(kol), k, .42, coat=.25); r = mat('wst' + str(wst), wst, .28, met=.35, coat=.4); b = B(); b.box((0, 0, h / 2), (a, a, h * .98), p); b.box((0, 0, h * .93), (a * 1.05, a * 1.05, h * .16), p)
    b.box((0, 0, h / 2), (a * .15, a * 1.012, h), r); b.box((0, 0, h / 2), (a * 1.012, a * .15, h), r); b.box((0, 0, h * .932), (a * .152, a * 1.065, h * .172), r); b.box((0, 0, h * .932), (a * 1.065, a * .152, h * .172), r)
    for i in range(6):
        t = i * PI / 3 + .3; e = .24 * a; P = []
        for u in np.linspace(0, 1, 11): q = u * 2 * PI; rr = e * math.sin(q / 2) ** .8 * (1.0); hh = e * .62 * math.sin(q) ; P.append([(math.cos(t) * rr - math.sin(t) * w, math.sin(t) * rr + math.cos(t) * w, h * 1.015 + max(0, .02 * a) + abs(hh) * (1 if u < .5 else .35)) for w in (-.055 * a, .055 * a)])
        b.grid(P, r)
    b.ball((0, 0, h * 1.03 + .03 * a), .06 * a, r, 10); zz = z(x, y) if zz is None else zz; return b.ob('paczka', (x, y, zz - .01), rot, 1, bevel=a * .012)

# ---------- niebo (numpy, liniowo) ----------
class Niebo:
    def __init__(s, W, H):
        s.W = W; s.H = H; s.k = W / 1600; yy, xx = np.mgrid[0:H, 0:W]; s.X = xx / s.k; s.Y = yy / s.k; s.I = np.zeros((H, W, 3)); s.gw = []; s.ks = None
    def grad(s, st):
        ys = [a for a, _ in st]; K = np.array([lin(c) if isinstance(c, str) else c for _, c in st]); y = s.Y[:, 0]
        for c in range(3): s.I[:, :, c] = np.interp(y, ys, K[:, c])[:, None]
    def blask(s, x, y, r, kol, sila, sx=1., sy=1.):
        kol = np.array(lin(kol) if isinstance(kol, str) else kol); d2 = ((s.X - x) / sx) ** 2 + ((s.Y - y) / sy) ** 2; s.I += (sila / (1 + d2 / (r * r)) ** 1.5)[..., None] * kol
    def gwiazdy(s, n, seed=1, dol=430, jas=1., dro=None):
        r = np.random.default_rng(seed); x = r.random(n) * 1600; y = r.random(n) ** 1.05 * dol; L = np.minimum(6., .10 * (1 - r.random(n)) ** -.62) * jas; T = r.random(n)
        if dro is not None: # zageszczenie w Drodze Mlecznej
            m = int(n * 1.3); x2 = r.random(m) * 1600; y2 = r.random(m) * dol; w = dro(x2, y2); o = r.random(m) < w; x = np.r_[x, x2[o]]; y = np.r_[y, y2[o]]; L = np.r_[L, .55 * np.minimum(3., .10 * (1 - r.random(o.sum())) ** -.55) * jas]; T = np.r_[T, r.random(o.sum())]
        L = L * (1 - .75 * ss(dol * .55, dol, y)); k = s.k
        for a, c, l, t in zip(x, y, L, T):
            q = .62 + .22 * min(3, l); R = int(math.ceil(q * 3.2 * k)) + 1; cx, cy = a * k, c * k; x0, x1, y0, y1 = max(0, int(cx) - R), min(s.W, int(cx) + R + 1), max(0, int(cy) - R), min(s.H, int(cy) + R + 1)
            if x0 >= x1 or y0 >= y1: continue
            gx = np.arange(x0, x1) + .5 - cx; gy = np.arange(y0, y1) + .5 - cy; g = np.exp(-(gx[None] ** 2 + gy[:, None] ** 2) / (2 * (q * k * .62) ** 2)); kol = np.array((1, .82, .62) if t < .16 else ((.70, .82, 1.) if t > .55 else (1, .97, .92))); s.I[y0:y1, x0:x1] += (g * l)[..., None] * kol
        s.gw += list(zip(x, y, L))
    def droga(s, x0, y0, kat, szer, sila, kol=('#8a7ab0', '#c8a888'), seed=5):
        ca, sa = math.cos(kat), math.sin(kat); u = (s.X - x0) * ca + (s.Y - y0) * sa; v = -(s.X - x0) * sa + (s.Y - y0) * ca; q = fbm(s.X / 190, s.Y / 190, 6, seed); v2 = v + (q - .5) * szer * 1.1; g = np.exp(-(v2 / szer) ** 2); n1 = fbm(s.X / 95 + 7, s.Y / 95, 6, seed + 3); c = np.exp(-(v2 / (szer * .42)) ** 2); pyl = ss(.42, .62, fbm(u / 120 + 3, v / 46, 6, seed + 9)) * np.exp(-((v2 - szer * .05) / (szer * .38)) ** 2)
        a = g * (.45 + .9 * n1) * (1 - .72 * pyl); b = c * (.4 + .9 * n1) * (1 - .85 * pyl); s.I += sila * (a[..., None] * np.array(lin(kol[0])) + .8 * b[..., None] * np.array(lin(kol[1])))
        return lambda x, y: np.exp(-(((-(x - x0) * sa + (y - y0) * ca)) / szer) ** 2) * .9
    def ksiezyc(s, x, y, r, sila=5., kol=(1, .96, .86), pos=(.32, .42, .75), sp=.05):
        d = np.hypot(s.X - x, s.Y - y); m = ss(r + .7, r - .7, d); u = (s.X - x) / r; v = (s.Y - y) / r; w = np.sqrt(np.clip(1 - u * u - v * v, 0, 1)); n = fbm(u * 1.9 + 4, v * 1.9 + 4, 5, 77); mo = 1 - .42 * ss(.47, .62, n); k = fbm(u * 6 + 1, v * 6, 4, 78); mo *= .90 + .2 * k; T = (mo * (.55 + .45 * w ** .6))[..., None] * np.array(kol) * sila; s.I = s.I * (1 - m[..., None]) + T * m[..., None]; s.ks = (x, y, r)
        P = np.array(pos); s.I += (1 - m)[..., None] * P * (sp * (3.2 / (1 + (d / (r * 1.5)) ** 2) ** 1.6 + .75 / (1 + (d / (r * 5)) ** 2) ** 1.3))[..., None]
    def zorza(s, kurt, seed=3):
        """kurt: lista (y_podstawy(x), wysokosc, sila, kolory(dol,srodek,gora), fala)"""
        A = np.zeros((s.H, s.W, 3)); y = s.Y[:, 0]
        for q, (yb, wys, sila, kol, fala) in enumerate(kurt):
            K = [np.array(lin(c)) for c in kol]; n = 5200; t = np.linspace(0, 1, n); x = -160 + 1920 * t; fx = x + fala * (fbm(t * 9, t * 0 + q * 3.1, 3, seed + q) - .5) * 2 + fala * .5 * np.sin(t * 34 + q); yy = yb(x) + 26 * (fbm(t * 13 + 5, t * 0 + q, 3, seed + 20 + q) - .5) * 2
            pr = .35 + .65 * ss(.30, .72, fbm(t * 80, t * 0 + q * 1.7, 3, seed + 40 + q)); pr *= .45 + .75 * fbm(t * 260, t * 0 + q, 2, seed + 50 + q); en = ss(.24, .62, fbm(t * 6 + 2, t * 0 + q * 2.3, 2, seed + 60 + q)) * ss(0, .06, t) * ss(1, .94, t); hh = wys * (.55 + .9 * fbm(t * 30, t * 0 + q, 3, seed + 70 + q)); xi = fx * s.k
            for i in range(n):
                a = xi[i]; j = int(math.floor(a)); fr = a - j
                if j < 0 or j + 1 >= s.W: continue
                d = yy[i] - y; e = np.where(d >= 0, np.exp(-d / (hh[i] * .42)), np.exp(-(d / 20.) ** 2)); u = np.clip(d / hh[i], 0, 2); w = (e * pr[i] * en[i] * sila * 1600 / n)[:, None]; c = K[0] * np.clip(1 - u * 2.6, 0, 1)[:, None] + K[1] * np.clip(np.minimum(u * 2.6, 2.1 - u * 1.7), 0, 1)[:, None] + K[2] * ss(.45, 1.25, u)[:, None]; A[:, j] += w * c * (1 - fr); A[:, j + 1] += w * c * fr
        A = rozmyj(A, 1.6 * s.k); s.I += A + .55 * rozmyj(A, 26 * s.k) + .35 * rozmyj(A, 90 * s.k); s.A = A.sum(2)
    def chmury(s, hor, pok, kol, cien, seed=2, sk=1., wys=1., dol=1., ost=.16, gora=0, kierunek=(-.5, -.8)):
        """obloki w perspektywie; pok 0..1 pokrycie"""
        y = np.clip((hor - s.Y) / 900, .012, 1); gl = .30 / (y + .035); u = (s.X - 800) / 900 * gl * 2.2 * sk; v = gl * 3.4 * sk * wys
        f = lambda a, b: fbm(a, b, 7, seed, .53); n = f(u, v); n2 = f(u + kierunek[0] * .10, v + kierunek[1] * .10); a = ss(1 - pok, 1 - pok + ost, n) * ss(4, 42, hor - s.Y) * (1 if not gora else ss(gora, gora + 120, s.Y)); j = np.clip(.5 + (n - n2) * 5.2 - (n - (1 - pok)) * .9, 0, 1); K = np.array(lin(kol) if isinstance(kol, str) else kol); C = np.array(lin(cien) if isinstance(cien, str) else cien); c = C + (K - C) * j[..., None]; a = (a * dol)[..., None]; s.I = s.I * (1 - a) + c * a; s.ch = a[..., 0]

def rozmyj(A, s):
    """gauss przez FFT z odbiciem na brzegach"""
    p = int(min(s * 3.2, min(A.shape[:2]) - 2)) + 1; P = np.pad(A, ((p, p), (p, p)) + ((0, 0),) * (A.ndim - 2), mode='reflect' if p < min(A.shape[:2]) else 'edge'); h, w = P.shape[:2]; g = np.exp(-2 * (PI * s) ** 2 * (np.fft.fftfreq(h)[:, None] ** 2 + np.fft.rfftfreq(w)[None] ** 2))
    if A.ndim == 3: R = np.stack([np.fft.irfft2(np.fft.rfft2(P[..., c]) * g, s=(h, w)) for c in range(A.shape[2])], -1)
    else: R = np.fft.irfft2(np.fft.rfft2(P) * g, s=(h, w))
    return R[p:p + A.shape[0], p:p + A.shape[1]]

# ---------- render i skladanie ----------
TMP = os.path.join(os.environ.get('TEMP', '.'), 'claude', 's', '459679849379', 'scratchpad', 'rend'); os.makedirs(TMP, exist_ok=True)
def exr(p):
    i = oiio.ImageInput.open(p); R = []; n = []; k = 0
    while i.seek_subimage(k, 0): sp = i.spec(); R.append(np.asarray(i.read_image(k, 0, 0, sp.nchannels, 'float'), np.float64).reshape(sp.height, sp.width, -1)); n += list(sp.channelnames); k += 1
    i.close(); return np.concatenate(R, -1), n
def _render(p, wielo):
    s = SC.s; im = s.render.image_settings
    try: im.media_type = 'MULTI_LAYER_IMAGE' if wielo else 'IMAGE'
    except Exception: pass
    im.file_format = 'OPEN_EXR_MULTILAYER' if wielo else 'OPEN_EXR'; im.color_depth = '32'
    if not wielo: im.color_mode = 'RGBA'
    s.render.filepath = p; bpy.ops.render.render(write_still=True)
def renderuj(nazwa, mgla=(20, 200), pot='LINEAR'):
    s = SC.s; vl = s.view_layers[0]; vl.use_pass_mist = True
    if s.world is None: s.world = bpy.data.worlds.new('w')
    s.world.mist_settings.start = mgla[0]; s.world.mist_settings.depth = mgla[1]; s.world.mist_settings.falloff = pot; p = os.path.join(TMP, nazwa + '.exr'); t = time.time(); (os.environ.get('POWTORZ') and os.path.exists(p)) or _render(p, True); print('RENDER', nazwa, round(time.time() - t, 1), 's'); a, n = exr(p)
    ch = lambda e: a[..., next(i for i, c in enumerate(n) if c.endswith(e))]
    return np.stack([ch('Combined.R'), ch('Combined.G'), ch('Combined.B')], -1), np.clip(ch('Combined.A'), 0, 1), np.clip(next(a[..., i] for i, c in enumerate(n) if 'Mist' in c), 0, 1)
def maska(nazwa, pole, w, h):
    """szybki przebieg: kolor obiektu = dane; pole 'ruch' -> (wiatr*wysokosc, woda, 0), 'zyc' -> (sila, faza, rodzaj)"""
    s = SC.s; m = bpy.data.materials.new('mk_' + pole); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); oi = t.nodes.new('ShaderNodeObjectInfo'); e = t.nodes.new('ShaderNodeEmission'); o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], o.inputs[0])
    if pole == 'ruch':
        tc = t.nodes.new('ShaderNodeTexCoord'); sx = t.nodes.new('ShaderNodeSeparateXYZ'); sc = t.nodes.new('ShaderNodeSeparateColor'); cc = t.nodes.new('ShaderNodeCombineColor'); mu = t.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; pw = t.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.3
        t.links.new(tc.outputs['Generated'], sx.inputs[0]); t.links.new(sx.outputs[2], pw.inputs[0]); t.links.new(oi.outputs['Color'], sc.inputs[0]); t.links.new(sc.outputs[0], mu.inputs[0]); t.links.new(pw.outputs[0], mu.inputs[1]); t.links.new(mu.outputs[0], cc.inputs[0]); t.links.new(sc.outputs[1], cc.inputs[1]); t.links.new(cc.outputs[0], e.inputs[0])
    else: t.links.new(oi.outputs['Color'], e.inputs[0])
    for ob in s.objects:
        if ob.type == 'MESH': ob.color = (ob['w'], ob['g'], 0, 1) if pole == 'ruch' else (*ob['z'], 1)
    vl = s.view_layers[0]; vl.material_override = m; st = (s.cycles.samples, s.render.resolution_x, s.render.resolution_y, s.cycles.use_denoising, s.cycles.pixel_filter_type, s.cycles.filter_width, s.cycles.use_adaptive_sampling, s.cycles.max_bounces)
    s.cycles.samples = 8 if pole == 'ruch' else 1; s.render.resolution_x = w; s.render.resolution_y = h; s.cycles.use_denoising = False; s.cycles.pixel_filter_type = 'BOX'; s.cycles.use_adaptive_sampling = False; s.cycles.max_bounces = 0; p = os.path.join(TMP, nazwa + '_' + pole + '.exr'); _render(p, False); a, n = exr(p); ii = [n.index(c) for c in 'RGBA']; a = a[..., ii]
    vl.material_override = None; s.cycles.samples, s.render.resolution_x, s.render.resolution_y, s.cycles.use_denoising, s.cycles.pixel_filter_type, s.cycles.filter_width, s.cycles.use_adaptive_sampling, s.cycles.max_bounces = st
    return a

_ocio = None
def agx(I, eks=1., look=None):
    global _ocio
    import PyOpenColorIO as O
    if _ocio is None:
        c = os.path.join(bpy.utils.resource_path('LOCAL'), 'datafiles', 'colormanagement', 'config.ocio'); _ocio = O.Config.CreateFromFile(c)
    lk = look or 'AgX - Medium High Contrast'; t = O.DisplayViewTransform(src='Linear Rec.709', display='sRGB', view='AgX'); g = O.GroupTransform()
    try: _ocio.getLook(lk).getName(); g.appendTransform(O.LookTransform(src='Linear Rec.709', dst='Linear Rec.709', looks=lk))
    except Exception: pass
    g.appendTransform(t); p = _ocio.getProcessor(g).getDefaultCPUProcessor(); A = np.ascontiguousarray(np.clip(I * eks, 0, None), np.float32).copy(); p.applyRGB(A); return np.clip(A, 0, 1).astype(np.float64)
def nasyc(A, s, kontr=1.):
    g = (A @ np.array([.2126, .7152, .0722]))[..., None]; A = g + (A - g) * s; return np.clip((A - .5) * kontr + .5, 0, 1)
def sklad(rgb, a, mist, niebo, mgla_kol, mgla_sila=.6, mgla_wykl=1., poswiata=(1.2, .10)):
    f = (mist ** mgla_wykl * mgla_sila)[..., None]; K = np.asarray(mgla_kol); K = K if K.ndim == 3 else np.array(lin(mgla_kol) if isinstance(mgla_kol, str) else mgla_kol)[None, None]
    A = a[..., None]; I = rgb * (1 - f) + K * f * A + niebo * (1 - A); pr, si = poswiata; k = rgb.shape[1] / 1600; J = np.clip(I - pr, 0, 40); L = np.minimum(1, 14 / (J.max(2) + 1e-6))[..., None]; J = J * L
    if si: I = I + si * (.55 * rozmyj(J, 5 * k) + .30 * rozmyj(J, 16 * k) + .22 * rozmyj(J, 48 * k))
    return I
def zapisz(A, p, jak=88):
    h, w = A.shape[:2]; sp = oiio.ImageSpec(w, h, 3, 'uint8'); sp.attribute('compression', 'webp:%d' % jak); o = oiio.ImageOutput.create(p); o.open(p, sp); o.write_image((np.clip(A, 0, 1) * 255 + .5).astype(np.uint8)); o.close()
def zapisz_bezstrat(A, p):
    h, w = A.shape[:2]; im = bpy.data.images.new('m', w, h, alpha=False, float_buffer=False); im.colorspace_settings.name = 'sRGB'; P = np.ones((h, w, 4), np.float32); P[..., :3] = np.round(np.clip(A, 0, 1) * 255) / 255; im.pixels.foreach_set(P[::-1].ravel()); im.file_format = 'WEBP'; im.save(filepath=p, quality=100); bpy.data.images.remove(im)

TYP = lambda t: (t + .5) / 15.94
def maski(nazwa, N, kat, a1600, chm=0., zorza=False, lampy=True, gwiazd=True, dod=None):
    """zapisuje ruch-<nazwa>.webp (480x270) i zyc-<nazwa>.webp (640x720), wypisuje wspolrzedne swiatel"""
    r = maska(nazwa, 'ruch', 480, 270); M = r[..., :3].copy(); M[..., 2] = ((r[..., 3] < .02) & (chm > 0)) * 1.; zapisz_bezstrat(M, os.path.join(kat, 'ruch-' + nazwa + '.webp'))
    q = maska(nazwa, 'zyc', 640, 360); L = q[..., :3].copy(); nb = q[..., 3] < .5; F = np.zeros((360, 640, 3)); F[..., :2] = 128 / 255
    yy, xx = np.mgrid[0:360, 0:640]; xx = xx * 2.5 + 1.25; yy = yy * 2.5 + 1.25; rng = np.random.default_rng(4)
    if zorza and hasattr(N, 'A'):
        A = N.A[::max(1, N.H // 360), ::max(1, N.W // 640)][:360, :640]; g = ss(.02, .30, A / (np.percentile(A, 99) + 1e-6)); o = nb & (g > .03); L[o] = np.stack([g[o] * .92, np.full(o.sum(), .5), np.full(o.sum(), TYP(6))], -1)
    if gwiazd:
        for x, y, l in N.gw:
            if l < .22: continue
            i, j = int(y / 2.5), int(x / 2.5)
            if 0 <= i < 360 and 0 <= j < 640 and nb[i, j] and L[i, j, 0] < .3:
                fa = rng.random(); L[max(0, i - 1):i + 2, max(0, j - 1):j + 2] = np.where(nb[max(0, i - 1):i + 2, max(0, j - 1):j + 2, None], np.array([.55, fa, TYP(12)]), L[max(0, i - 1):i + 2, max(0, j - 1):j + 2])
    if N.ks: x, y, R = N.ks; d = np.hypot(xx - x, yy - y); o = nb & (d < R * 2.6); L[o] = np.stack([.16 * ss(R * 2.6, R * .8, d[o]), np.full(o.sum(), .3), np.full(o.sum(), TYP(5))], -1)
    SW = []
    for (p, rodz, R) in SC.swiatla:
        x, y = ekran(p); rp = SC.f * R / p[1]; fa = float(rng.random()); d = np.hypot((xx - x) / (rp * 1.1), (yy - y) / (rp * 1.5)); o = (d < 1) & (L[..., 0] < .02) & ~nb; L[o] = np.stack([.62 * (1 - ss(.35, 1, d[o])), np.full(o.sum(), fa), np.full(o.sum(), TYP(8))], -1); SW.append([round(x), round(y), max(4, round(rp * .42)), rodz])
    if dod is not None: dod(L, F, nb, xx, yy)
    zapisz_bezstrat(np.concatenate([L, F], 0), os.path.join(kat, 'zyc-' + nazwa + '.webp')); print('SWIATLA', nazwa, json.dumps(SW)); return SW

def argumenty():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; k = float(a[0]) if a else .4; pr = int(a[1]) if len(a) > 1 else 24; mk = len(a) > 2 and a[2] == 'maski'
    W = int(round(1600 * k / 2) * 2); H = int(round(900 * k / 2) * 2); return W, H, pr, mk
WYJ = os.path.join(os.path.dirname(TU), 'nowe_tla'); os.makedirs(WYJ, exist_ok=True)
