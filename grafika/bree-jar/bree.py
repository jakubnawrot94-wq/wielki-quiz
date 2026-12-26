# Bree (3.48.3): ciasna, blotnista uliczka w deszczowa noc. blender -b --factory-startup -P robocze/sceny/bree.py -- <skala> <probki> [maski]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *; import lib
W, H, pr, mk = argumenty(); random.seed(7); r = random.Random(21); MALO = W < 1000; T0 = time.time()
scena(W, H, hor=500, camz=1.62, lens=29, probki=pr)
swiat((.020, .030, .055), (.045, .055, .075), (.012, .012, .014), 1.7)
slonce((.35, -.55, .76), (.55, .70, 1.), .55, 14)
# ---------- ziemia: bloto z koleinami, kaluze
LX = lambda y: -.95 + .55 * np.sin(np.asarray(y, float) * .16 + .5) - .0042 * np.clip(np.asarray(y, float) - 9, 0, 99) ** 2       # srodek uliczki
def hf(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float); d = x - LX(y) + .22 * (fbm(y * .5, y * 0 + 2, 3, 4) - .5); q = (fbm(x * .55 + 4, y * .42, 4, 1) - .5) * .34 + (fbm(x * 2.6, y * 2.2, 4, 2) - .5) * .085 + (ridge(x * 4.5, y * 3.2, 3, 9) - .4) * .014
    for s in (-.62, .62): q = q - .13 * np.exp(-((d - s) / .13) ** 2) + .055 * np.exp(-((np.abs(d - s) - .24) / .10) ** 2)
    return q + .045 * ss(.9, 2.6, np.abs(d)) - .02
def blotmat():
    m = mat('bloto', '#1c130c', .55, szum=(1.6, .9, '#33241a'), bump=(17, .9, .035, 8), spec=.6); t = m.node_tree; N = t.nodes; L = t.links; p = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); tc = next(n for n in N if n.type == 'TEX_COORD'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.3; n.inputs['Detail'].default_value = 7; L.new(tc.outputs['Object'], n.inputs['Vector']); mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .36; mr.inputs[2].default_value = .64; mr.inputs[3].default_value = .16; mr.inputs[4].default_value = .62; L.new(n.outputs[0], mr.inputs[0]); L.new(mr.outputs[0], p.inputs['Roughness']); return m
teren(hf, blotmat(), 2.2, 60, 420 if MALO else 800, 420 if MALO else 640, zap=.75)
WODA = mat('kaluza', '#17100a', .11, bump=(5, .10, .02, 3), spec=.9); b = B(); b.add([(-30, 1, -.048), (30, 1, -.048), (30, 60, -.048), (-30, 60, -.048)], [(0, 1, 2, 3)], WODA, False); b.ob('kaluze', woda=.30, zyc=(.42, .5, TYP(7)))
# ---------- materialy
def brud(nazwa, kol, k2, r_=.8, sk=1.5, bump=(8, .5, .03), **k):
    """material z zaciekami z gory na dol i blotem przy ziemi (wysokosc w swiecie)"""
    m = mat(nazwa, kol, r_, szum=(sk, 1., k2), bump=bump, **k); t = m.node_tree; N = t.nodes; L = t.links; p = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); mx = next(n for n in N if n.type == 'MIX'); tc = next(n for n in N if n.type == 'TEX_COORD')
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (5.5, 5.5, .55); L.new(tc.outputs['Object'], mp.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.; n.inputs['Detail'].default_value = 7; L.new(mp.outputs[0], n.inputs['Vector']); a = N.new('ShaderNodeMapRange'); a.inputs[1].default_value = .42; a.inputs[2].default_value = .70; a.inputs[4].default_value = .72; L.new(n.outputs[0], a.inputs[0]); m2 = N.new('ShaderNodeMix'); m2.data_type = 'RGBA'; L.new(a.outputs[0], m2.inputs[0]); L.new(mx.outputs[2], m2.inputs[6]); m2.inputs[7].default_value = (*[c * .30 for c in lin(k2)], 1)
    ge = N.new('ShaderNodeNewGeometry'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(ge.outputs['Position'], sp.inputs[0]); ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = -.95; L.new(n.outputs[0], ad.inputs[0]); L.new(sp.outputs[2], ad.inputs[2]); z_ = N.new('ShaderNodeMapRange'); z_.inputs[1].default_value = -.35; z_.inputs[2].default_value = .55; z_.inputs[3].default_value = .88; z_.inputs[4].default_value = 0; L.new(ad.outputs[0], z_.inputs[0]); m3 = N.new('ShaderNodeMix'); m3.data_type = 'RGBA'; L.new(z_.outputs[0], m3.inputs[0]); L.new(m2.outputs[2], m3.inputs[6]); m3.inputs[7].default_value = (*lin('#2c1d11'), 1); L.new(m3.outputs[2], p.inputs['Base Color']); return m
TYN = [brud('tyn%d' % i, a, c, .82, 1.4, (7, .7, .035)) for i, (a, c) in enumerate((('#8c7a5c', '#5a4a34'), ('#7a6e5c', '#4c4236'), ('#93805a', '#58462c'), ('#6c5e4a', '#40362a')))]
BEL = brud('belka', '#3a281a', '#1b120b', .58, 2.4, (14, .8, .02)); DES = brud('deska', '#4a3522', '#251810', .6, 2.2, (12, .8, .02)); DES2 = brud('deska2', '#574330', '#2c2015', .65, 2.6, (12, .8, .02)); KAM = brud('kamien', '#5e5850', '#35312b', .55, 1.8, (6, .8, .06)); GON = [mat('gont%d' % i, a, .52, szum=(3., .9, c, (1, 1, 4)), bump=(12, .7, .015)) for i, (a, c) in enumerate((('#37302a', '#1d1915'), ('#443629', '#251c14'), ('#2c2a26', '#171614'), ('#38402a', '#1f2616')))]
ZEL = mat('zelazo', '#17150f', .45, met=.85, bump=(20, .3, .01)); CIE = mat('ciemne', '#060504', .9); SLO = lisc('sloma', '#43351f', '#5e4c2c', .2, .7, 3)
SZY = [None] * 3
def szyba(i, sila, kol):
    if SZY[i]: return SZY[i]
    m = bpy.data.materials.new('szyb%d' % i); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); L = t.links; N = t.nodes; e = N.new('ShaderNodeEmission'); o = N.new('ShaderNodeOutputMaterial'); tc = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3.2; n.inputs['Detail'].default_value = 5; L.new(tc.outputs['Object'], n.inputs['Vector']); r_ = N.new('ShaderNodeValToRGB'); k = r_.color_ramp.elements; k[0].position = .30; k[0].color = (*[c * .10 for c in kol], 1); k[1].position = .72; k[1].color = (kol[0], kol[1], kol[2], 1); L.new(n.outputs[0], r_.inputs[0]); L.new(r_.outputs[0], e.inputs[0]); e.inputs[1].default_value = sila; L.new(e.outputs[0], o.inputs[0]); SZY[i] = m; return m
OKO = lambda: szyba(0, .62, (1, .42, .10)); OKO2 = lambda: szyba(1, .28, (1, .37, .09)); OKN = lambda: szyba(2, .035, (.35, .45, .6))
KAMY = [kamien(k, KAM, (1, .85, .75), 16, .36) for k in range(7)]
# ---------- krzywy dom
def wyk(seed, sila=1.):
    """odksztalcenie calego domu: przechyl, wybrzuszenie i lekkie falowanie; ta sama funkcja dla scian, belek i szyb"""
    q = random.Random(seed * 13 + 5); lx, ly, tw = q.uniform(-.055, .055) * sila, q.uniform(-.045, .012) * sila, q.uniform(-.03, .03) * sila; o = q.random() * 50
    def f(V):
        V = np.asarray(V, float).reshape(-1, 3).copy(); x, y, z_ = V.T.copy(); h = np.clip(z_, 0, None)
        dx = lx * h + .10 * sila * (fbm(z_ * .55 + o, y * .3 + o, 2, seed) - .5) * np.minimum(1, h); dy = ly * h + tw * x * h * .4 + .16 * sila * (fbm(x * .45 + o, z_ * .5 + o, 3, seed + 3) - .5); dz = -.10 * sila * h / 3 * np.cos(x * .55 + o) + .09 * sila * (fbm(x * .5 + o, y * .5, 2, seed + 5) - .5) * np.minimum(1, h)
        V[:, 0] += dx; V[:, 1] += dy; V[:, 2] += dz; return V
    return f
def bel(b, a, c, g, m, n=7, g2=None, sd=0, luk=0.):
    """belka ciosana recznie: przekroj prostokatny, nierowne krawedzie; g wzdluz sciany, g2 w glab"""
    a = Vector(a); c = Vector(c); d = (c - a).normalized(); v = Vector((0, 1, 0)); u = d.cross(v).normalized() if abs(d.y) < .9 else Vector((1, 0, 0)); v = u.cross(d).normalized(); g2 = g2 or g; P = []; q = random.Random(sd + int(a.x * 91) + int(a.z * 57) + int(c.x * 31))
    for i in range(n + 1):
        t = i / n; p = a.lerp(c, t) + u * luk * 4 * t * (1 - t); k = [q.uniform(.86, 1.10) for _ in range(4)]; P.append([tuple(p + u * su * g / 2 * k[j] + v * sv * g2 / 2 * k[j]) for j, (su, sv) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)))])
    b.grid(P, m, zv=True, sm=False); b.add(P[0], [(3, 2, 1, 0)], m, False); b.add(P[-1], [(0, 1, 2, 3)], m, False)
def plyta(b, x0, x1, z0, z1, y, m, nx_=10, nz=7, sd=0, gr=.02):
    X = np.linspace(x0, x1, nx_); Z = np.linspace(z0, z1, nz); b.grid([[(x, y + gr * 2 * (float(fbm(x * 1.6 + sd, zz * 1.6, 3, sd)) - .5), zz) for zz in Z] for x in X], m)
def bok(b, s, y0, y1, z0, z1, x, m, sd=0): b.grid([[(x + .03 * (float(fbm(y * 1.4 + sd, zz * 1.4, 3, sd + 8)) - .5), y, zz) for zz in np.linspace(z0, z1, 7)] for y in (np.linspace(y0, y1, 9) if s < 0 else np.linspace(y1, y0, 9))], m)
def deski(b, x0, x1, z0, z1, y, m, sz=.19, sd=0, gr=.035, pion=True):
    q = random.Random(sd); L = x1 - x0 if pion else z1 - z0; n = max(2, int(L / sz)); s = L / n
    for i in range(n):
        dz = q.uniform(-.03, .03); e = q.uniform(-.006, .02)
        if pion: bel(b, (x0 + s * (i + .5), y - e, z0 + dz * .4), (x0 + s * (i + .5), y - e, z1 + dz), s * .95, m, 4, gr, sd + i)
        else: bel(b, (x0, y - e, z0 + s * (i + .5)), (x1, y - e, z0 + s * (i + .5) + dz * .5), s * .95, m, 5, gr, sd + i)
def okno(b, szy, x, z0, w, h, y, swi, sd, okien=0):
    """male okno z olowianymi szybkami, gruba rama, okiennice na krzywych zawiasach"""
    q = random.Random(sd); g = .09
    for s in (-1, 1): bel(b, (x + s * (w / 2 + g / 2), y - .05, z0 - g), (x + s * (w / 2 + g / 2), y - .05, z0 + h + g), g, BEL, 4, .12, sd + s); bel(b, (x - w / 2 - g, y - .05, z0 + (h + g / 2 if s > 0 else -g / 2)), (x + w / 2 + g, y - .05, z0 + (h + g / 2 if s > 0 else -g / 2)), g, BEL, 4, .12 if s > 0 else .20, sd + s + 3)
    bel(b, (x, y - .045, z0), (x, y - .045, z0 + h), .045, BEL, 3, .06, sd); nx_ = max(2, int(w / .15)); nz = max(3, int(h / .17))
    for i in range(1, nx_): b.box((x - w / 2 + w * i / nx_, y - .025, z0 + h / 2), (.010, .012, h), ZEL)
    for i in range(1, nz): b.box((x, y - .025, z0 + h * i / nz), (w, .012, .010), ZEL)
    szy.append((swi, [(x - w / 2 + w * i / 6, y - .012, z0 + h * j / 6) for i in range(7) for j in range(7)], q.random()))
    for s in (-1, 1):
        if not okien & (1 if s < 0 else 2): continue
        sk = q.uniform(-.05, .05); xx = x + s * (w / 2 + g + w * .27)
        for k in range(3): u = xx + (k - 1) * w * .17; bel(b, (u, y - .075, z0 - .05 + sk * (k - 1)), (u, y - .075, z0 + h + .05 + sk * (k - 1)), w * .165, DES2, 3, .03, sd + k + 11 * s)
        for zz in (.2, .8): bel(b, (xx - w * .25, y - .105, z0 + h * zz - sk), (xx + w * .25, y - .105, z0 + h * zz + sk), .05, DES2, 2, .025, sd + 5)
def drzwi(b, x, y, w, h, sd, m=None):
    m = m or DES; deski(b, x - w / 2, x + w / 2, .02, h, y - .02, m, .15, sd, .05); g = .15
    for s in (-1, 1): bel(b, (x + s * (w / 2 + g / 2), y - .06, -.1), (x + s * (w / 2 + g / 2), y - .06, h + .06), g, BEL, 5, .2, sd + s)
    bel(b, (x - w / 2 - g * 1.4, y - .07, h + .13), (x + w / 2 + g * 1.4, y - .07, h + .10), .20, BEL, 5, .24, sd + 4, .03)
    for zz in (.38, h - .42): bel(b, (x - w / 2 + .03, y - .055, zz), (x + w * .30, y - .055, zz + .01), .05, ZEL, 3, .015, sd)
    b.tube([(x + w * .33, y - .10 - .01 * math.cos(a), .98 + .055 * math.sin(a)) if False else (x + w * .33 + .05 * math.cos(a), y - .085, .95 + .05 * math.sin(a)) for a in np.linspace(0, 2 * PI, 14)], .009, ZEL, 6, False)
def dach(b, L, D, z0, kal, m, sd, wyst=.42, nad=.30, boki=(-1, 1), y0=0., gest=1.):
    """dwuspadowy, kalenica wzdluz X; pokryty krzywymi gontami, siodlasty"""
    q = random.Random(sd); Wd = L / 2 + nad; sp = kal / (D / 2); dl = math.hypot(D / 2 + wyst, (D / 2 + wyst) * sp); sag = lambda x: .16 * (1 - (x / Wd) ** 2)
    for s in boki:
        P = [[(x, y0 + s * t * (D / 2 + wyst), z0 + kal - t * (D / 2 + wyst) * sp - sag(x)) for t in np.linspace(0, 1, 9)] for x in (np.linspace(-Wd, Wd, 13) if s < 0 else np.linspace(Wd, -Wd, 13))]; b.grid(P, DES); rz = int(dl / .17 * gest); kt = math.atan(sp)
        for i in range(rz):
            t = 1.012 - (i + .2) / rz; x = -Wd + q.uniform(-.1, 0)
            while x < Wd:
                w = q.uniform(.10, .24) / gest; xc = x + w / 2; x += w * 1.01
                if q.random() < .035: continue
                y = y0 + s * t * (D / 2 + wyst); zz = z0 + kal - t * (D / 2 + wyst) * sp - sag(xc) + .045; ln = .30 / gest * q.uniform(.85, 1.12); pp = m if q.random() < .72 else GON[q.randrange(4)]
                b.box((xc, y - s * ln * .32 * math.cos(kt), zz + ln * .32 * math.sin(kt) + q.uniform(0, .015)), (w * .95, ln, .022), pp, (-s * (kt - .10) + q.uniform(-.035, .035), q.uniform(-.03, .03), q.uniform(-.05, .05)))
    b.tube([(x, y0, z0 + kal - sag(x) + .05) for x in np.linspace(-Wd, Wd, 11)], .075, m, 7)
KOM = []
def dom(x, y, rz, w, d, h1, h2, jet, kal, sd, dol, gora, mt, gont=0, szczyt=False, komin=(.2, .1), scd='tynk', blisko=True, sila=1., sc=1.):
    """dol/gora: lista otworow (rodzaj, x, z0, szer, wys, swiatlo|None, okiennice); front w strone -y"""
    T = Matrix.Translation((x, y, z(x, y) - .06)) @ Matrix.Rotation(math.radians(rz), 4, 'Z') @ Matrix.Scale(sc, 4); b = B(); f = wyk(sd, sila); q = random.Random(sd); yf = -d / 2; yg = yf - jet; szy = []; tz = h1 + h2; TY = TYN[mt]
    # parter
    if scd == 'deski': plyta(b, -w / 2, w / 2, -.4, h1, yf + .05, CIE); deski(b, -w / 2, w / 2, -.3, h1, yf, DES, .22, sd, .05)
    else: plyta(b, -w / 2, w / 2, -.4, h1, yf, TY, 16, 9, sd, .03)
    for s in (-1, 1): bok(b, s, yf, d / 2, -.4, h1, s * w / 2, TY, sd + s)
    no = max(2, int(w / 1.35)); ot = [o[1] for o in dol]
    for i in range(no + 1):
        xx = -w / 2 + w * i / no
        if all(abs(xx - o[1]) > o[3] / 2 + .16 for o in dol): bel(b, (xx, yf - .04, -.3), (xx + q.uniform(-.05, .05), yf - .04, h1), .19, BEL, 7, .16, sd + i)
    # pietro wysuniete, konce belek stropowych
    for i in range(int(w / .42) + 1): xx = -w / 2 + .1 + (w - .2) * i / int(w / .42); bel(b, (xx, yf + .3, h1 + .02), (xx, yg - .10, h1 + .02 + q.uniform(-.02, .02)), .15, BEL, 3, .17, sd + i)
    plyta(b, -w / 2 - .04, w / 2 + .04, h1 + .10, tz, yg, TY, 16, 8, sd + 9, .03); b.grid([[(xx, yy, h1 + .10) for yy in (yg, yf + .1)] for xx in np.linspace(-w / 2 - .04, w / 2 + .04, 6)], CIE)
    for s in (-1, 1): bok(b, s, yg, d / 2, h1 + .1, tz, s * (w / 2 + .04), TY, sd + s + 4); bel(b, (s * (w / 2 + .05), yg, h1 + .14), (s * (w / 2 + .05), d / 2, h1 + .14), .2, BEL, 6, .16, sd); bel(b, (s * (w / 2 + .05), d * .1, h1), (s * (w / 2 + .05), d * .1, tz), .17, BEL, 5, .14, sd); bel(b, (s * (w / 2 + .05), yf + .1, h1 * .1), (s * (w / 2 + .05), d * .1, h1), .15, BEL, 5, .12, sd)
    bel(b, (-w / 2 - .12, yg - .05, h1 + .17), (w / 2 + .12, yg - .05, h1 + .17 + q.uniform(-.06, .06)), .23, BEL, 10, .20, sd); bel(b, (-w / 2 - .10, yg - .05, tz - .08), (w / 2 + .10, yg - .05, tz - .08), .19, BEL, 10, .17, sd + 1); n2 = max(3, int(w / .95))
    for i in range(n2 + 1):
        xx = -w / 2 + w * i / n2; bel(b, (xx, yg - .035, h1 + .2), (xx + q.uniform(-.05, .05), yg - .035, tz), .17, BEL, 6, .14, sd + i + 30) if all(abs(xx - o[1]) > o[3] / 2 + .1 for o in gora) else None
        if i < n2 and q.random() < .62 and all(not (xx - .1 < o[1] < xx + w / n2 + .1) for o in gora): s = q.choice((-1, 1)); a_ = (xx + .06, yg - .03, h1 + .28); c_ = (xx + w / n2 - .06, yg - .03, tz - .16); bel(b, a_ if s > 0 else (a_[0], a_[1], c_[2]), c_ if s > 0 else (c_[0], c_[1], a_[2]), .14, BEL, 6, .11, sd + i, .06 * s)
    for O, y_ in ((dol, yf), (gora, yg)):
        for k, (ro, ox, z0, ow, oh, sw, ok) in enumerate(O):
            zz = z0 if O is dol else h1 + z0
            if ro == 'd': drzwi(b, ox, y_ - .02, ow, oh, sd + k)
            else: okno(b, szy, ox, zz, ow, oh, y_ - .035, sw, sd * 3 + k + (50 if O is gora else 0), ok)
    # dach
    if szczyt:
        D_ = w; b2 = B(); dach(b2, d + jet, w, 0, kal, GON[gont], sd, .38, .34, gest=1. if blisko else .62); V = np.array(b2.v); V = np.stack([V[:, 1], -V[:, 0] - jet / 2, V[:, 2] + tz], -1); o = len(b.v); b.v += [tuple(p) for p in V]; b.f += [tuple(o + i for i in q_) for q_ in b2.f]; b.m += [b.mi(b2.mats[k]) for k in b2.m]; b.sm += b2.sm
        nn = 9; b.grid([[(-w / 2 + w * i / (nn - 1), yg - .005, tz + kal * (1 - abs(2 * i / (nn - 1) - 1)) * j / 4) for j in range(5)] for i in range(nn)], TY)
        for s in (-1, 1): bel(b, (s * (w / 2 + .1), yg - .05, tz - .03), (0, yg - .05, tz + kal - .04), .20, BEL, 8, .17, sd + s); bel(b, (s * w * .24, yg - .04, tz), (s * w * .13, yg - .04, tz + kal * .70), .13, BEL, 5, .11, sd)
        bel(b, (0, yg - .045, tz), (0, yg - .045, tz + kal * .95), .16, BEL, 5, .13, sd); bel(b, (-w * .26, yg - .045, tz + kal * .47), (w * .26, yg - .045, tz + kal * .47), .15, BEL, 5, .13, sd)
    else:
        dach(b, w + .08, d + jet, tz, kal, GON[gont], sd, .46, .32, (-1, 1) if blisko else (-1,), -jet / 2, 1. if blisko else .62)
        for s in (-1, 1): b.add([(s * (w / 2 + .04), yg, tz), (s * (w / 2 + .04), d / 2, tz), (s * (w / 2 + .04), -jet / 2, tz + kal - .1)], [(0, 1, 2) if s > 0 else (2, 1, 0)], TY, False); bel(b, (s * (w / 2 + .07), yg, tz), (s * (w / 2 + .07), -jet / 2, tz + kal - .1), .16, BEL, 6, .12, sd); bel(b, (s * (w / 2 + .07), -jet / 2, tz), (s * (w / 2 + .07), -jet / 2, tz + kal - .1), .15, BEL, 5, .12, sd)
    kx, ky = komin[0] * w, komin[1] * d; hk = tz + kal * .95 + .55; b.grid([[(kx + a_ * k_, ky + c_ * k_, zz) for a_, c_ in ((-.27, -.27), (.27, -.27), (.27, .27), (-.27, .27))] for zz, k_ in ((tz, 1.1), (hk - .5, 1.04), (hk - .12, 1.), (hk - .10, 1.2), (hk, 1.2), (hk + .02, .7))], KAM, zv=True, sm=False)
    b.v = [tuple(p) for p in f(b.v)]; me = b.mesh('dom', 32); o = stawiaj(me); o.matrix_world = T; kp = T @ Vector(f([(kx, ky, hk + .1)])[0]); KOM.append(ekran(kp) + (kp.y,))
    for sw, P, fa in szy:
        g = B(); g.grid(f(P).reshape(7, 7, 3), {'j': OKO, 's': OKO2, None: OKN}[sw]()); o = stawiaj(g.mesh('szyba'), zyc=(.62 if sw == 'j' else .45, fa, TYP(2)) if sw else None); o.matrix_world = T
        if sw and blisko: c = f(P).mean(0); p = T @ Vector((c[0], c[1] - .35, c[2])); plama(p, T @ Vector((c[0], c[1] - 3., c[2] - 1.6)), (1, .48, .15), 7 * sc * (1 if sw == 'j' else .4), .6, .6)
    if blisko:   # podmurowka z polnych kamieni
        for k in range(int(w * 15)):
            u = q.uniform(-w / 2, w / 2); zz = .52 * q.random() ** 1.5
            if any(o_[0] == 'd' and abs(u - o_[1]) < o_[3] / 2 + .2 for o_ in dol): continue
            p = T @ Vector((u, yf - .02 - .05 * (1 - zz), zz - .05)); stawiaj(KAMY[q.randrange(7)], p, (q.random() * .6, q.random() * .6, q.random() * 6), q.uniform(.10, .19) * sc)
    return T, f, yf, yg
O = lambda x_, z0, w, h, s=None, k=0: ('o', x_, z0, w, h, s, k)
D = lambda x_, w=.95, h=1.88: ('d', x_, 0, w, h, None, 0)
# lewa strona uliczki
L1 = dom(-4.75, 6.9, 63, 6.2, 3.4, 2.25, 1.95, .42, 1.9, 3, [O(.45, .92, .78, .72, 's', 3), D(1.75), O(-1.2, .95, .7, .7, None, 3)], [O(-.3, .55, .62, .72, None, 2), O(1.35, .55, .66, .74, 'j', 1)], 0, 1, komin=(-.1, .1))
L2 = dom(-4.05, 12.4, 84, 4.6, 3.4, 2.2, 1.95, .55, 2.3, 8, [D(-1.0), O(.9, .95, .7, .7, None, 3)], [O(-.9, .5, .62, .75, 's', 3), O(.9, .5, .62, .75, None, 0)], 3, 2, szczyt=True, komin=(.2, .3))
L3 = dom(-4.6, 17.8, 78, 5.2, 3.6, 2.3, 2.0, .5, 2.0, 14, [O(-1.2, .95, .8, .75, 'j', 0), D(.6)], [O(-1.3, .5, .62, .75, None, 3), O(.9, .5, .62, .75, 's', 0)], 1, 0, blisko=False, komin=(.1, 0))
# prawa strona: gospoda ustawiona bokiem do uliczki, dalej nastepne
R1 = dom(4.15, 10.35, -48, 7.4, 4.2, 2.35, 2.05, .46, 2.3, 5, [D(-.62, 1.08, 1.96), O(-2.55, .95, .92, .82, 'j', 0), O(1.05, .95, .98, .84, 'j', 2), O(2.85, .95, .9, .82, 's', 3)], [O(-2.4, .52, .7, .78, None, 3), O(-.55, .52, .7, .78, 's', 0), O(1.35, .52, .72, .78, 'j', 1), O(2.95, .52, .7, .78, None, 3)], 2, 0, komin=(-.30, .1))
R2 = dom(2.55, 16.6, -83, 4.8, 3.4, 2.25, 2.0, .55, 2.4, 11, [D(.7), O(-1., .95, .74, .74, 's', 1)], [O(-1., .5, .62, .75, None, 0), O(.9, .5, .62, .75, 's', 3)], 1, 1, szczyt=True, blisko=False, scd='deski', komin=(.2, .3))
R3 = dom(1.0, 22.4, -70, 5.4, 3.6, 2.3, 2.0, .5, 2.2, 17, [O(-1.2, .95, .8, .75, None, 0), D(.9)], [O(-1.2, .5, .62, .75, 'j', 0), O(1.1, .5, .62, .75, None, 0)], 3, 2, blisko=False)
E1 = dom(-5.2, 27.0, 14, 6.4, 4.0, 2.35, 2.05, .5, 2.7, 23, [O(-1.6, .95, .85, .8, 'j', 0), D(.2), O(1.8, .95, .85, .8, 's', 0)], [O(-1.4, .5, .7, .75, 's', 0), O(1.4, .5, .7, .75, 'j', 0)], 2, 0, szczyt=True, blisko=False)
dom(-10.4, 24.5, 50, 6., 4., 2.3, 2., .5, 2.4, 29, [D(0.)], [O(-1.2, .5, .7, .75, 's', 0)], 0, 1, blisko=False); dom(3.4, 31, -20, 7., 4., 2.8, 2.4, .5, 3.0, 31, [D(0.)], [O(-1.2, .5, .7, .75, 's', 0), O(1.4, .5, .7, .75, None, 0)], 1, 2, blisko=False)
# nadwieszony ganek laczacy domy nad uliczka
b = B(); f = wyk(41, .9); q = random.Random(41); xa, xb, ya, yb, za, zb = -2.7, 1.55, 14.6, 16.3, 2.75, 4.35
plyta(b, xa, xb, za, zb, ya, TYN[1], 12, 6, 41); b.grid([[(xx, yy, za) for yy in (ya, yb)] for xx in np.linspace(xa, xb, 6)], DES)
for xx in np.linspace(xa, xb, 6): bel(b, (xx, ya - .04, za), (xx, ya - .04, zb), .15, BEL, 5, .13, int(xx * 9)); bel(b, (xx, ya - .14, za - .06), (xx, yb, za - .06), .15, BEL, 3, .15, int(xx * 7))
for zz in (za + .02, zb - .05, za + .68): bel(b, (xa, ya - .05, zz), (xb, ya - .05, zz), .17 if zz != za + .68 else .11, BEL, 10, .15, int(zz * 9))
for s, xx in ((1, xa), (-1, xb)): bel(b, (xx, ya, za - 1.05), (xx + s * 1.05, ya, za - .04), .17, BEL, 7, .15, 4, s * .14)
dach(b, xb - xa, yb - ya, zb, .75, GON[1], 44, .32, .0, (-1,), (ya + yb) / 2, .8); szy = []; okno(b, szy, -.4, za + .74, .66, .52, ya - .03, 's', 77, 0); b.v = [tuple(p) for p in f(np.array(b.v) - (0, ya, 0))]; b.v = [(p[0], p[1] + ya, p[2]) for p in b.v]; b.ob('ganek')
for sw, P, fa in szy: g = B(); g.grid((f(np.array(P) - (0, ya, 0)) + (0, ya, 0)).reshape(7, 7, 3), OKO2()); g.ob('szyba', zyc=(.45, fa, TYP(2)))
# ---------- latarnie na kutych wysiegnikach, szyld z kuflem
def latwis(p, sc, sila, kol=(1, .50, .17)):
    """wiszaca latarnia; p - punkt zaczepu"""
    p = Vector(p); b = B(); s = .085; b.tube([(0, 0, 0), (0, 0, -.10)], .008, ZEL, 6); b.add([(-.13, -.13, -.18), (.13, -.13, -.18), (.13, .13, -.18), (-.13, .13, -.18), (0, 0, -.08)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)], ZEL, False)
    for i in (-1, 1):
        for j in (-1, 1): b.tube([(i * .10, j * .10, -.18), (i * .075, j * .075, -.46)], .010, ZEL, 5)
    b.box((0, 0, -.47), (.18, .18, .025), ZEL); b.cyl((0, 0, -.46), (0, 0, -.38), .024, .022, mat('swieca', '#d8c49a', .6, em=(1, .5, .16), ems=.6), 10); [b.box((0, i * .088, -.32), (.012, .010, .27), ZEL) for i in (-1, 1)]; [b.box((i * .088, 0, -.32), (.010, .012, .27), ZEL) for i in (-1, 1)]; b.ob('latwis', p, r.random(), sc, wiatr=.10)
    g = B(); g.ball((0, 0, 0), .020, swiec('plomyk', (1, .52, .16), 42), 10, (1, 1, 2.4)); c = p + Vector((0, 0, -.335 * sc)); g.ob('plomyk', c, 0, sc); punkt(c, kol, sila, .05 * sc); SC.swiatla.append((tuple(c), 'lat', .30 * sc)); return c
def wysiegnik(T, u, zz, yy, dl, sc=1.):
    b = B(); b.tube([(u, yy, zz), (u, yy - dl, zz + .03)], .018 * sc, ZEL, 8); b.tube([(u, yy, zz - .42 * sc), (u, yy - dl * .42, zz - .30 * sc), (u, yy - dl * .80, zz)], .013 * sc, ZEL, 7); b.tube([(u, yy - dl, zz + .03), (u, yy - dl - .05, zz + .07), (u, yy - dl - .02, zz + .11), (u, yy - dl + .03, zz + .08)], .011, ZEL, 6); o = b.ob('wysieg'); o.matrix_world = T; return T @ Vector((u, yy - dl * .93, zz + .02))
T_, f_, yf, yg = L1; latwis(wysiegnik(T_, -.87, 2.42, yg - .02, .55), 1.15, 40)
T_, f_, yf, yg = R1; PR = wysiegnik(T_, .88, 2.52, yg - .02, .52); latwis(PR, 1.2, 52)
T_, f_, yf, yg = L2; latwis(wysiegnik(T_, -.1, 2.4, yg - .02, .5), 1.1, 26); T_, f_, yf, yg = L3; latwis(wysiegnik(T_, -.3, 2.4, yg - .02, .5), 1.1, 34); T_, f_, yf, yg = R3; latwis(wysiegnik(T_, -.2, 2.4, yg - .02, .5), 1.1, 34); T_, f_, yf, yg = E1; latwis(wysiegnik(T_, 1.0, 2.4, yg - .02, .5), 1.2, 46)
T_, f_, yf, yg = R1; ps = wysiegnik(T_, .78, 3.72, yg - .02, .95, 1.4); b = B()
P_ = [(-.36, 0), (-.34, -.62), (-.18, -.74), (0, -.79), (.18, -.74), (.34, -.62), (.36, 0)]; b.add([(x_, y_, zz) for y_ in (-.025, .025) for x_, zz in P_], [tuple(range(7))[::-1], tuple(range(7, 14))] + [(i, (i + 1) % 7, 7 + (i + 1) % 7, 7 + i) for i in range(7)], DES2, False)
for a_, c_ in zip(P_, P_[1:] + P_[:1]): b.tube([(a_[0], -.03, a_[1]), (c_[0], -.03, c_[1])], .022, ZEL, 6)
ZL = mat('zlotawe', '#a8823c', .45, met=.7, szum=(6, .8, '#4a3818')); b.box((-.03, -.045, -.42), (.24, .03, .30), ZL); b.ball((-.03, -.05, -.25), .075, ZL, 10, (1.7, .35, .8)); b.tube([(.09 + .10 * math.sin(a), -.045, -.42 + .10 * math.cos(a)) for a in np.linspace(0, PI, 10)], .020, ZL, 6)
for s in (-1, 1): b.tube([(s * .28, 0, 0), (s * .28, 0, .13)], .009, ZEL, 5)
b.ob('szyld', ps + Vector((0, 0, -.13)), (0, .05, math.radians(-10)), 1., wiatr=.12)
# ---------- graty: beczki, skrzynie, kolo, drewno, wiadro, kaluze ze sloma
b = B(); BE = brud('beczka', '#4a3420', '#24180e', .5, 2.4, (10, .7, .02)); b.lathe([(0, 0), (.24, 0), (.30, .22), (.31, .40), (.29, .60), (.24, .80), (.22, .80), (.22, .74), (0, .74)], BE, 22)
for zz in (.10, .30, .52, .71): b.lathe([(.265 + .05 * math.sin(zz * 4), zz - .02), (.292 + .035 * math.sin(zz * 4), zz), (.265 + .05 * math.sin(zz * 4), zz + .02)], ZEL, 22)
BEC = b.mesh('beczka')
def skrzynia(sd):
    b = B(); q = random.Random(sd); w, d, h = q.uniform(.5, .7), q.uniform(.45, .6), q.uniform(.4, .55); b.box((0, 0, h / 2), (w - .05, d - .05, h - .04), CIE)
    for s in (-1, 1):
        for k in range(4): zz = h * (k + .5) / 4; bel(b, (-w / 2, s * d / 2, zz), (w / 2, s * d / 2, zz), h / 4.3, DES2, 3, .03, sd + k); bel(b, (s * w / 2, -d / 2, zz), (s * w / 2, d / 2, zz), h / 4.3, DES2, 3, .03, sd + k)
        for e in (-1, 1): bel(b, (s * w * .46, e * (d / 2 + .025), 0), (s * w * .46, e * (d / 2 + .025), h), .06, DES, 3, .03, sd)
    for k in range(4): bel(b, (-w / 2, -d / 2 + d * (k + .5) / 4, h), (w / 2, -d / 2 + d * (k + .5) / 4, h), d / 4.3, DES2, 3, .03, sd + 9 + k)
    return b.mesh('skrz')
SKR = [skrzynia(k) for k in range(3)]; b = B(); b.grid([[(.46 * k_ * math.cos(a), dy, .46 * k_ * math.sin(a)) for k_, dy in ((1, -.035), (1, .035), (.87, .035), (.87, -.035))] for a in np.linspace(0, 2 * PI, 30, False)], DES2, zu=True, zv=True, sm=False); b.cyl((0, -.09, 0), (0, .09, 0), .085, .085, DES, 14)
for k in range(8):
    if k != 3: a = k * PI / 4 + .1; bel(b, (.06 * math.cos(a), 0, .06 * math.sin(a)), (.42 * math.cos(a), 0, .42 * math.sin(a)), .045, DES2, 3, .04, k)
KOLO = b.mesh('kolo')
def przy(T, u, v, me, sc=1., rot=None, dz=0.): p = T @ Vector((u, v, 0)); return stawiaj(me, (p.x, p.y, z(p.x, p.y) - .04 + dz), (0, 0, r.random() * 6) if rot is None else rot, sc)
T_, f_, yf, yg = R1; przy(T_, -1.62, yf - .42, BEC, 1.0); przy(T_, .32, yf - .42, BEC, 1.05); przy(T_, -3.3, yf - .45, SKR[0], 1.1); przy(T_, 2.0, yf - .5, SKR[1], 1.15); przy(T_, 2.05, yf - .45, SKR[2], .9, None, .55); przy(T_, 3.0, yf - .5, BEC, 1.0); o = przy(T_, 1.0, yf - .27, KOLO, 1.05, (-.24, .25, math.radians(-48)), .40)
T_, f_, yf, yg = L1; przy(T_, -.35, yf - .42, BEC, 1.0); przy(T_, .30, yf - .40, SKR[2], 1.0); przy(T_, 2.75, yf - .42, BEC, .95); przy(T_, -1.3, yf - .5, SKR[0], 1.1); T_, f_, yf, yg = L2; przy(T_, .4, yf - .42, SKR[1], 1.1); przy(T_, 1.6, yf - .4, BEC); T_, f_, yf, yg = R2; przy(T_, -.2, yf - .42, BEC); przy(T_, -1.7, yf - .45, SKR[0], 1.2)
b = B(); q = random.Random(9)   # szczapy pod sciana gospody
for k in range(46): u = q.uniform(-.55, .55); j = q.randrange(6); b.cyl((u * (1 - j * .07), -.22 + q.uniform(-.04, .04), .06 + j * .105), (u * (1 - j * .07) + q.uniform(-.03, .03), .24, .06 + j * .105), .055, .052, DES if q.random() < .5 else DES2, 7)
SZC = b.mesh('szczapy'); T_, f_, yf, yg = R1; przy(T_, -2.55, yf - .34, SZC, 1.0, (0, 0, math.radians(-48))); T_, f_, yf, yg = L1; przy(T_, -2.2, yf - .34, SZC, 1.0, (0, 0, math.radians(63)))
SL = B(); q = random.Random(4); V = []; F = []
for i in range(60): a = q.random() * 6.3; d_ = .28 * q.random() ** .5; k = q.random() * 6.3; l_ = q.uniform(.05, .14); x_, y_ = d_ * math.cos(a), d_ * math.sin(a); e = (math.cos(k) * l_, math.sin(k) * l_); n_ = (-math.sin(k) * .003, math.cos(k) * .003); o_ = len(V); h_ = q.uniform(.0, .02); V += [(x_ - e[0] - n_[0], y_ - e[1] - n_[1], h_), (x_ - e[0] + n_[0], y_ - e[1] + n_[1], h_), (x_ + e[0] + n_[0], y_ + e[1] + n_[1], h_ + q.uniform(0, .02)), (x_ + e[0] - n_[0], y_ + e[1] - n_[1], h_ + .005)]; F.append((o_, o_ + 1, o_ + 2, o_ + 3))
SL.add(V, F, SLO, False); SLM = SL.mesh('sloma')
for i in range(95):
    y_ = 4.6 * (26 / 4.6) ** r.random(); x_ = float(LX(y_)) + r.choice((-1, 1)) * abs(r.gauss(.9, .55)); stawiaj(SLM, (x_, y_, z(x_, y_) + .004), r.random() * 6, r.uniform(.6, 1.5))
for i in range(420):
    y_ = 4.4 * (26 / 4.4) ** r.random(); x_ = float(LX(y_)) + r.gauss(0, 1.5); stawiaj(KAMY[r.randrange(7)], (x_, y_, z(x_, y_) - .01), r.random() * 6, r.choice((.012, .02, .03, .03, .05, .08)))
KEP = [kepa(k, 46, .24, .14, ('#26301a', '#46502a'), .007) for k in range(3)]
for T_, w_ in ((L1, 6.2), (R1, 7.4), (L2, 4.6)):
    for i in range(26): u = r.uniform(-w_ / 2, w_ / 2); p = T_[0] @ Vector((u, T_[2] - r.uniform(.10, .24), 0)); stawiaj(KEP[r.randrange(3)], (p.x, p.y, z(p.x, p.y) - .02), r.random() * 6, r.uniform(.5, 1.2), wiatr=.3)
print('OBIEKTY', len(bpy.data.objects), 'budowa', round(time.time() - T0), 's', flush=True)
import bree_niebo
rgb, a, mi = renderuj('bree', (5, 34), 'LINEAR')
A, n = bree_niebo.obrob(rgb, a, mi); np.save(os.path.join(lib.TMP, 'bree.npy'), A.astype(np.float32)); zapisz(A, os.path.join(WYJ, 'tlo-bree0.webp' if mk else 'p-bree.webp'), 92)
print('KOMINY', json.dumps([[round(x), round(y), round(d, 1)] for x, y, d in KOM])); print('SZYLD', [round(v) for v in ekran(ps)])
if mk: maski('bree', n, WYJ, None, 1.)
