# skaly wawozu do Helmowego Jaru (3.48.3): blender -b --factory-startup -P robocze/sceny/helmowy.py -- <skala> <probki>
# zapisuje dwie warstwy (liniowo, RGBA + odleglosc): helmowy_tyl.exr (za twierdza) i helmowy_przod.exr (przed lewa wieza i prawym bokiem baszty); sklada je helmowy_zloz.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *; import lib
W, H, pr, mk = argumenty(); random.seed(5); r = random.Random(5); T0 = time.time(); KR = .30 if W < 1000 else .15
scena(W, H, hor=560, camz=20, lens=28, probki=pr); SC.s.cycles.max_bounces = 3; SC.s.cycles.diffuse_bounces = 2
swiat((.030, .046, .080), (.040, .056, .085), (.010, .014, .020), 1.)
# ksiezyc stoi w przeswicie, wiec swiatlo rozchodzi sie z gory wawozu na obie sciany
def lampa(p, kol, sila, R): punkt(p, kol, sila, R)
lampa((-4, 104, 150), (.62, .78, 1.), 5.2e5, 9); lampa((-10, 20, 120), (.50, .66, 1.), 1.5e5, 14); lampa((-2, 330, 160), (.60, .76, 1.), 5e5, 20)
def facet(x, y, s):
    """skalne plaszczyzny: kazda komorka to nachylona scianka; zwraca (wysokosc -1..1, szczelina 0..1)"""
    ix = np.floor(x).astype(np.int64); iy = np.floor(y).astype(np.int64); d1 = np.full(x.shape, 9.); d2 = np.full(x.shape, 9.); h = np.zeros(x.shape)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            cx = ix + a; cy = iy + b; u = x - cx - _h_(cx, cy, s) ; v = y - cy - _h_(cx, cy, s + 1); d = np.abs(u) * .8 + np.abs(v) * .7 + .5 * np.hypot(u, v); w = (_h_(cx, cy, s + 2) * 2 - 1) * .75 + (_h_(cx, cy, s + 3) * 2 - 1) * 1.05 * u + (_h_(cx, cy, s + 4) * 2 - 1) * .85 * v; m = d < d1; d2 = np.where(m, d1, np.minimum(d2, d)); d1 = np.where(m, d, d1); h = np.where(m, w, h)
    return h, np.exp(-(d2 - d1) / .07)
_h_ = lib._h
def skala(u, h, sd):
    """wypietrzenie sciany w metrach: filary, plyty, polki, drobne odlupki"""
    a = u + 5.5 * (fbm(u / 17 + sd, h / 21, 4, sd) - .5) * 2; b = h + 6 * (fbm(u / 19 + 7, h / 17 + sd, 4, sd + 5) - .5) * 2; k = b + a * .22; R = 0
    for sx, sy, w, e, o in ((25., 70., 7.5, 2.2, 1), (11., 27., 3.6, 1.6, 2), (4.6, 10., 1.6, .9, 3), (1.9, 3.6, .62, .42, 4), (.8, 1.3, .22, .16, 5)):
        f, c = facet(a / sx + sd * 3.7, k / sy + o * 1.3, sd * 31 + o * 7); R = R + w * f - e * c
    p = k / 9.5 + .5 * fbm(a / 13, k / 40, 3, sd + 9); q = p - np.floor(p); R = R + (.45 if sd in (3, 8) else 1.2) * (ss(0, .80, q) - ss(.86, 1., q)) * ss(.35, .7, fbm(a / 15 + 3, k / 22, 3, sd + 12))        # polki
    return R + .55 * (fbm(a / 2.2, k / 2.6, 5, sd + 3) - .5)
def rockmat():
    m = mat('skala', '#3d434a', .50, szum=(.16, .85, '#23272c'), bump=(1.5, .9, .28, 9), spec=.55); t = m.node_tree; N = t.nodes; L = t.links; p = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); mx = next(n for n in N if n.type == 'MIX'); tc = next(n for n in N if n.type == 'TEX_COORD'); bm = next(n for n in N if n.type == 'BUMP')
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.55, .55, .06); L.new(tc.outputs['Object'], mp.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.; n.inputs['Detail'].default_value = 7; L.new(mp.outputs[0], n.inputs['Vector']); a = N.new('ShaderNodeMapRange'); a.inputs[1].default_value = .45; a.inputs[2].default_value = .68; a.inputs[4].default_value = .60; L.new(n.outputs[0], a.inputs[0]); m2 = N.new('ShaderNodeMix'); m2.data_type = 'RGBA'; L.new(a.outputs[0], m2.inputs[0]); L.new(mx.outputs[2], m2.inputs[6]); m2.inputs[7].default_value = (*lin('#15181b'), 1)   # mokre zacieki
    g = N.new('ShaderNodeNewGeometry'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'], sp.inputs[0]); n3 = N.new('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value = .5; n3.inputs['Detail'].default_value = 6; L.new(tc.outputs['Object'], n3.inputs['Vector']); ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .7; L.new(n3.outputs[0], ad.inputs[0]); L.new(sp.outputs[2], ad.inputs[2]); z_ = N.new('ShaderNodeMapRange'); z_.inputs[1].default_value = .72; z_.inputs[2].default_value = .98; L.new(ad.outputs[0], z_.inputs[0]); m3 = N.new('ShaderNodeMix'); m3.data_type = 'RGBA'; L.new(z_.outputs[0], m3.inputs[0]); L.new(m2.outputs[2], m3.inputs[6]); m3.inputs[7].default_value = (*lin('#2f3a22'), 1); L.new(m3.outputs[2], p.inputs['Base Color'])   # mech i trawa na polkach
    ro = N.new('ShaderNodeMapRange'); ro.inputs[3].default_value = .34; ro.inputs[4].default_value = .95; L.new(z_.outputs[0], ro.inputs[0]); L.new(ro.outputs[0], p.inputs['Roughness']); return m
RM = rockmat(); LAS = [swierk(k, 0., h, R, 20, ('#0f1d16', '#1d3324')) for k, h, R in ((1, 6.5, 1.3), (2, 5.2, 1.2), (3, 8., 1.5))]; WAR = {'tyl': [], 'przod': []}
def sciana(war, P, hmax, sd, strona, pochyl, dol=-6, gest=1., sk=1., drzew=0, szczyt=None):
    """pionowa sciana wzdluz lamanej P (x,y); strona: 1 = normalna w prawo od kierunku, -1 = w lewo; szczyt(u) - wysokosc grani w metrach"""
    P = np.asarray(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; L = d[-1]; n = int(L / (KR * gest)); m = int((hmax - dol) / (KR * gest)); u = np.linspace(0, L, n); j = np.exp(-(np.linspace(-3, 3, max(5, int(n * 9 / L)) | 1)) ** 2); j /= j.sum(); q = len(j) // 2
    X, Y = [np.convolve(np.pad(np.interp(u, d, P[:, i]), q, mode='reflect', reflect_type='odd'), j, 'valid') for i in (0, 1)]; tx = np.gradient(X, u); ty = np.gradient(Y, u); nn = np.hypot(tx, ty); nxv = strona * ty / nn; nyv = -strona * tx / nn
    top = np.full(n, float(hmax)) if szczyt is None else szczyt(u); U, V = np.meshgrid(u, np.linspace(0, 1, m), indexing='ij'); Hh = dol + V * (top[:, None] - dol); D = skala(U / sk, Hh / sk, sd) * sk
    if szczyt is not None: D = D - 14 * sk * ss(.72, 1., V) ** 2
    D = D + 7 * ss(26, dol, Hh) ** 2 - pochyl * np.clip(Hh, 0, None)                    # osypisko u podnoza, pochylenie ku gorze
    A = np.stack([X[:, None] + nxv[:, None] * D, Y[:, None] + nyv[:, None] * D, Hh + .25 * D], -1); i = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)[None]).ravel(); F = np.stack([i, i + m, i + m + 1, i + 1], -1); F = F if strona > 0 else F[:, ::-1]
    o = stawiaj(quadmesh('sciana%d' % sd, A.reshape(-1, 3), F, [RM])); WAR[war].append(o)
    if drzew:   # sosny na polkach
        e = np.cross(A[2:, 1:-1] - A[:-2, 1:-1], A[1:-1, 2:] - A[1:-1, :-2]) * strona; nz = e[..., 2] / (np.linalg.norm(e, axis=-1) + 1e-9); bl = rozmyj(nz, 2.5 / (KR * gest) * .35); I, J = np.where(bl > np.quantile(bl, .975)); q = random.Random(sd)
        for k in range(drzew): a = q.randrange(len(I)); p = A[I[a] + 1, J[a] + 1]; WAR[war].append(stawiaj(LAS[q.randrange(3)], (p[0], p[1], p[2] - .5), (q.uniform(-.06, .06), q.uniform(-.06, .06), q.random() * 6), q.uniform(.45, 1.) * sk ** .5))
grzbiet = lambda a, b, L, s: (lambda u: a + (b - a) * u / L + 26 * (fbm(u / 21 + s, u * 0, 4, s) - .5) + 9 * (ridge(u / 9 + s, u * 0, 3, s) - .4))
sciana('przod', [(-86, 26), (-60, 46), (-42, 62), (-28, 78), (-20.5, 90), (-20, 101), (-28, 116), (-46, 130)], 105, 3, 1, .05, drzew=16)
sciana('przod', [(96, 48), (68, 61), (49.5, 75), (43, 87), (48, 98), (64, 110)], 105, 8, -1, .13, drzew=8)
sciana('tyl', [(120, 92), (86, 108), (58, 116), (36, 120), (20, 124), (13, 134), (14, 150), (30, 172)], 130, 12, -1, .07, drzew=14)
sciana('tyl', [(-120, 170), (-66, 184), (-38, 196), (-26, 212), (-28, 236), (-50, 270)], 120, 17, 1, .10, gest=2.2, sk=1.5, drzew=10, szczyt=grzbiet(118, 62, 190, 4))
sciana('tyl', [(150, 210), (80, 222), (36, 232), (16, 246), (18, 280), (50, 320)], 130, 22, -1, .10, gest=2.2, sk=1.6, drzew=10, szczyt=grzbiet(150, 78, 200, 9))
print('OBIEKTY', len(bpy.data.objects), 'budowa', round(time.time() - T0), 's', flush=True)
for war, inne in (('tyl', 'przod'), ('przod', 'tyl')):
    for o in WAR[war]: o.visible_camera = True
    for o in WAR[inne]: o.visible_camera = False
    renderuj('helmowy_' + war, (60, 300), 'LINEAR')
