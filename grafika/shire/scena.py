# Shire (3.48.2): dolina z norkami wkopanymi w zbocza. blender -b --factory-startup -P robocze/sceny/shire.py -- <skala> <probki> [maski]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *; import lib
W, H, pr, mk = argumenty(); random.seed(5); r = random.Random(12); MALO = W < 1000; T0 = time.time()
scena(W, H, hor=300, camz=2.4, lens=29, probki=pr)
swiat((.16, .30, .62), (.62, .66, .66), (.20, .22, .12), .95)
slonce((-.70, -.56, .47), (1, .79, .53), 5.4, 1.2)
# ---------- teren: zbocza po obu stronach alei, w nich wciecia norek
LX = lambda y: -1.3 + 1.7 * np.sin(np.asarray(y, float) * .11 + .3)          # srodek alei
NOR = []                                                                     # (x, y, poziom podworka, obrot, polowa szerokosci, wysokosc)
def hf0(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float); q = (fbm(x * .09 + 5, y * .09, 4, 1) - .5) * 1.1 + (fbm(x * .42, y * .42, 3, 2) - .5) * .20
    kl = -(3.6 + .11 * y) + 1.6 * (fbm(y * .13, y * 0 + 3, 3, 7) - .5); kr = 1.5 + .12 * y + 1.4 * (fbm(y * .15, y * 0 + 8, 3, 5) - .5)
    q = q + (3.6 + 3.6 * fbm(x * .10 + 2, y * .07, 4, 11)) * ss(0, 7.5, kl - x) * ss(4, 11, y) + (3.4 + 3.4 * fbm(x * .10 + 7, y * .07, 4, 13)) * ss(0, 7.2, x - kr) * ss(3.5, 9, y)
    q = q + 10.2 * np.exp(-(((x + 9) / 27) ** 2 + ((y - 96) / 25) ** 2) ** 1.25) + 5.5 * np.exp(-(((x - 38) / 24) ** 2 + ((y - 110) / 26) ** 2)) + ss(28, 120, y) * 1.6 + (fbm(x * .05, y * .05, 4, 21) - .5) * 3.2 * ss(30, 70, y)
    return q
def aleja(x, y): return ss(1.35, .62, np.abs(x - LX(y) + .35 * (fbm(np.asarray(y) * .8, np.asarray(y) * 0, 3, 41) - .5))) * ss(74, 52, y)
def hf(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float); q = hf0(x, y); q = q - .12 * aleja(x, y)
    for hx, hy, yd, rz, w, hh, bk, wz, fr in NOR:
        c, s = math.cos(rz), math.sin(rz); dx, dy = x - hx, y - hy; u = c * dx + s * dy; v = -(-s * dx + c * dy)
        m = ss(w + bk, w + .25, np.abs(u)) * ss(fr, fr * .45, v) * ss(-7.5, -3.4, v)
        gora = yd + hh + .10 + wz * ss(.3, -5.2, v) - .42 * (u / w) ** 2 + (fbm(x * .5, y * .5, 3, 17) - .5) * .35
        q = q * (1 - m) + m * np.where(v > 0, yd, yd + (gora - yd) * ss(0, -.10, v))
    return q
def dodaj_norke(px, y, rz, w, hh, py=None, dol=.0, bk=2.1, wz=1.0, fr=4.6):
    x = nx(px, y); yd = SC.camz - (py - SC.hor) * y / SC.f if py else float(hf0(np.array([x]), np.array([y]))[0]) - dol; NOR.append((x, y, yd, rz, w, hh, bk, wz, fr)); return len(NOR) - 1
L1 = dodaj_norke(60, 15.5, .30, 2.6, 2.45, 425, bk=1.9, wz=2.3, fr=8.5); L2 = dodaj_norke(300, 25.0, .34, 2.4, 2.35, 326, wz=1.8); R1 = dodaj_norke(1366, 14.6, -.16, 3.35, 2.5, 418, bk=2.2, wz=2.1, fr=8.0)
WEJ = [(L1, 0.), (L2, -.2), (R1, -1.72), (R1, 1.62)]                                # drzwi, od ktorych biegnie sciezka
DAL = [dodaj_norke(px, y, rz, 2.5, 2.4, None, d) for px, y, rz, d in ((520, 66, .15, 1.1), (668, 72, .05, 1.2), (842, 70, -.12, 1.1), (1000, 78, -.2, 1.0), (590, 84, .1, 1.2), (770, 88, 0, 1.2), (1075, 60, -.3, .9))]
def ziemia():
    """trawa, na alei i podworkach ubita ziemia z kamykami (maska w kolorze wierzcholkow)"""
    m = mat('laka', '#3f5a1c', .95, szum=(.7, .85, '#6b7a2c'), bump=(16, .7, .05, 6)); t = m.node_tree; N = t.nodes; L = t.links; p = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); mx = next(n for n in N if n.type == 'MIX')
    at = N.new('ShaderNodeVertexColor'); at.layer_name = 'sc'; ns = N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 7; ns.inputs['Detail'].default_value = 8; tc = next(n for n in N if n.type == 'TEX_COORD'); L.new(tc.outputs['Object'], ns.inputs['Vector']); rm = N.new('ShaderNodeValToRGB'); e = rm.color_ramp.elements; e[0].position = .34; e[0].color = (*lin('#86683f'), 1); e[1].position = .66; e[1].color = (*lin('#b4935f'), 1); L.new(ns.outputs[0], rm.inputs[0])
    m2 = N.new('ShaderNodeMix'); m2.data_type = 'RGBA'; L.new(at.outputs['Color'], m2.inputs[0]); L.new(mx.outputs[2], m2.inputs[6]); L.new(rm.outputs[0], m2.inputs[7]); L.new(m2.outputs[2], p.inputs['Base Color']); return m
def sciezki(x, y):
    q = aleja(x, y)
    for i_, du_ in WEJ:       # od drzwi do alei
        hx, hy, yd, rz = NOR[i_][:4]; c, s = math.cos(rz), math.sin(rz); ax, ay = hx + c * du_ + s * .4, hy + s * du_ - c * .4; by = hy - 3.4; bx = float(LX(by)); t = np.clip(((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2), 0, 1); d = np.hypot(x - ax - t * (bx - ax), (y - ay - t * (by - ay)) + .5 * np.sin(t * 5)); q = np.maximum(q, ss(.62, .30, d + .3 * (fbm(x * 1.7, y * 1.7, 3, 43) - .5)))
    return q
tr = teren(hf, ziemia(), 1.3, 150, 560 if MALO else 900, 560 if MALO else 760, zap=.72); me = tr.data; co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); a = me.color_attributes.new('sc', 'FLOAT_COLOR', 'POINT'); q = sciezki(co[:, 0], co[:, 1]); a.data.foreach_set('color', np.stack([q, q, q, np.ones_like(q)], -1).astype(np.float32).ravel())
for q, (yy, hh, kol, k2, sd) in enumerate(((185, 14, '#5c7430', '#93994a', 3), (300, 30, '#647a48', '#97a060', 5), (560, 66, '#6f8470', '#8c9c7c', 8))):
    n = 420; X = np.linspace(-.85 * yy, .85 * yy, n); K = np.linspace(0, 1, 26); Zt = hh * (.30 + .95 * fbm(X / yy * 3.4 + sd * 3, X * 0 + sd, 4, 90 + q)); P = np.stack([np.stack([X, np.full(n, yy * (1 + .32 * k)), -3 + (Zt + 3) * math.sin(k * PI / 2) ** .9 + hh * .05 * (fbm(X / yy * 9, X * 0 + k * 3, 3, 70 + q) - .5)], -1) for k in K], 0); b = B(); b.grid(P, mat('wzg%d' % q, kol, .95, szum=(9. / yy, 1, k2, (1, .5, 2.2)))); b.ob('wzg%d' % q)
# ---------- materialy domow
TYNK = mat('tynk', '#d9c49a', .92, szum=(1.6, .8, '#b99d6e'), bump=(9, .5, .03)); BEL = mat('belka', '#6a4526', .7, szum=(2.2, .9, '#3f2614', (1, 1, 6)), bump=(12, .6, .02)); RAMA = mat('rama', '#8a5a30', .5, szum=(3, .8, '#5c3819'), bump=(16, .4, .01), coat=.15); MOS = mat('mosiadz', '#d8a848', .25, met=1.); KAM = mat('kamien', '#8d8474', .92, szum=(1.6, .9, '#5f574b'), bump=(5, .7, .08)); CEG = mat('cegla', '#9a5a3c', .9, szum=(4, .8, '#6e3a28'), bump=(8, .6, .03)); DAR = mat('darn', '#4a6420', .95, szum=(3, .9, '#6f7c30'), bump=(16, .8, .05))
SZY = mat('szyba', '#3a2a18', .12, em='#ffb450', ems=.9, coat=.6); LK = [lisc('lk%d' % i, a_, b_, .35, .55, 2.) for i, (a_, b_) in enumerate((('#2f5a1c', '#6f9634'), ('#28501f', '#557f34'), ('#45641e', '#94a83e')))]
KAMY = [kamien(k, KAM, (1, .82, .72), 14, .34) for k in range(6)]
def swiat_z(p, hx, hy, yd, rz): c, s = math.cos(rz), math.sin(rz); return (hx + c * p[0] - s * p[1], hy + s * p[0] + c * p[1], yd + p[2])
def kwiatek(kol, sr, n, R, h, seed, pl=.42, odch=.9):
    q = random.Random(seed); b = B(); m = mat('kw' + kol, kol, .6, sss=.2); s = mat('ks' + sr, sr, .8); l = lisc('lodyga', '#2c5a22', '#4a7a34', .3); g = (q.gauss(0, .03), q.gauss(0, .03)); b.tube([(0, 0, 0), (g[0] * .4, g[1] * .4, h * .5), (g[0], g[1], h)], .0036 + R * .03, l, 5, False); T = Matrix.Translation((g[0], g[1], h)) @ Euler((q.uniform(.95, 1.45), q.uniform(-.35, .35), 0)).to_matrix().to_4x4()
    for i in range(n):
        a = 2 * PI * i / n; P = []
        for u in np.linspace(.12, 1, 4): w = R * pl * math.sin(PI * min(1, u * .82 + .12)) ** .8 * .55; P.append([(R * u * math.cos(a) - v * w * math.sin(a), R * u * math.sin(a) + v * w * math.cos(a), .10 * R * math.sin(u * 3) - .02 * abs(v)) for v in (-1, 0, 1)])
        b.grid(P, m, T=T)
    b.ball((0, 0, .004), R * .27, s, 8, (1, 1, .6), T=T)
    for i in range(3): a = q.random() * 6.3; zz = h * q.uniform(.15, .6); d = h * .22; b.add([(0, 0, zz), (d * .5 * math.cos(a + .3), d * .5 * math.sin(a + .3), zz + d * .5), (d * math.cos(a), d * math.sin(a), zz + d * .55), (d * .5 * math.cos(a - .3), d * .5 * math.sin(a - .3), zz + d * .4)], [(0, 1, 2, 3)], l, False)
    return b.mesh('kw')
def krzew(seed, R=.6, wys=.8, m=None, n=5200, lis=.034, kw=None, nk=60):
    """krzak z listkow na nieregularnej bryle; kw = kolor kwiatow"""
    q = random.Random(seed); b = B(); V = []; F = []; m = m or LK[seed % 3]; w = [(q.gauss(0, R * .42), q.gauss(0, R * .42), wys * q.uniform(.35, .72), q.uniform(.42, .66)) for _ in range(6)]
    for i in range(n):
        cx, cy, cz, k = q.choice(w); d = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized(); e = q.random() ** .35; p = Vector((cx, cy, cz)) + Vector((d.x * R * k, d.y * R * k, d.z * wys * k * .72)) * e; p.z = max(.02, p.z); a = (d + Vector((q.gauss(0, .6), q.gauss(0, .6), q.gauss(0, .6)))).normalized(); t = a.orthogonal().normalized(); bb = a.cross(t); s = lis * q.uniform(.6, 1.3); o = len(V); V += [p - t * s, p + bb * s * .5, p + t * s, p - bb * s * .5]; F.append((o, o + 1, o + 2, o + 3))
    b.add(V, F, m, False); b.ball((0, 0, wys * .42), 1, mat('ciem', '#16240c', .95), 10, (R * .52, R * .52, wys * .34), zak=.2, seed=seed)
    if kw:
        mm = mat('kw' + kw, kw, .6, sss=.2)
        for i in range(nk): cx, cy, cz, k = q.choice(w); d = Vector((q.gauss(0, 1), q.gauss(0, 1) - .5, abs(q.gauss(0, 1)))).normalized(); p = Vector((cx, cy, cz)) + Vector((d.x * R * k, d.y * R * k, d.z * wys * k * .72)) * 1.03; b.ball(p, .05 * q.uniform(.45, .8), mm, 6, (1, 1, .7))
    return b.mesh('krzew')
KRZ = [krzew(0, .55, .75), krzew(1, .7, .95), krzew(2, .5, .6), krzew(3, .6, .8, None, 4600, .033, '#d86a7c'), krzew(4, .55, .7, None, 4600, .033, '#e8e0d0'), krzew(5, .5, .62, None, 4200, .031, '#8a78c8', 90), krzew(6, .6, .8, None, 4600, .033, '#d8a02c')]
KEP = [kepa(k, 60, .30, .20, ('#3f661c', '#8aa63a'), .0065) for k in range(4)]; KED = [kepa(20 + k, 40, .52, .20, ('#54702a', '#a9a857'), .005) for k in range(3)]; KEN = [kepa(40 + k, 46, .34, .13, ('#48701e', '#8fae3c'), .008) for k in range(3)]
DAIS = [kwiatek('#f6f2e6', '#e2a41c', 11, .033, .33, k, .32) for k in range(3)]; MAK = [kwiatek('#cf3a20', '#1c1410', 5, .043, .40, 5 + k, 1.3) for k in range(2)]; NIEB = [kwiatek('#5f74d6', '#f0e6c0', 6, .027, .32, 8, .9), kwiatek('#e0b428', '#c07a18', 9, .029, .30, 9, .5), kwiatek('#d77a9c', '#f0d890', 6, .032, .36, 10, .9)]; MALW = [kwiatek(k_, '#f0e2a0', 6, .085, .95, 20 + i, 1.1, 1.3) for i, k_ in enumerate(('#c8476a', '#e8c0c8', '#b03a4c'))]; SLON = kwiatek('#eab021', '#4a2c14', 17, .15, 1.45, 31, .30, 1.45)
def lawenda(seed):
    q = random.Random(seed); b = B(); l = lisc('law_l', '#6a7f52', '#8ea070', .3); m = mat('law_k', '#7a62b8', .7, szum=(30, .8, '#a48ad8'))
    for i in range(34): a = q.random() * 6.3; d = q.random() ** .6; e = Vector((math.cos(a) * d * .30, math.sin(a) * d * .30, q.uniform(.34, .50))); b.tube([(math.cos(a) * .05, math.sin(a) * .05, 0), e * .6, e], [.005, .004, .003], l, 4, False); b.tube([e, e * 1.08, e * 1.20, e * 1.28], [.010, .015, .012, .003], m, 5)
    return b.mesh('law')
LAW = [lawenda(k) for k in range(3)]
KOM = []
def norka(i, kol, kol2, du=0., okna=(-1.62, 1.62), komin=(1.1, 2.0), blisko=True, dod=()):
    hx, hy, yd, rz, w, hh, bk, wz, fr = NOR[i]; T = Matrix.Translation((hx, hy, yd)) @ Matrix.Rotation(rz, 4, 'Z'); b = B(); q = random.Random(70 + i); top = lambda u: hh - .42 * (u / w) ** 2
    U = np.linspace(-w, w, 33); b.grid([[(u, -.05, -.3 + (top(u) + .3) * k) for k in np.linspace(0, 1, 9)] for u in U], TYNK, T=T)
    # belka nad fasada i slupy
    b.tube([(u, -.16, top(u) - .02) for u in np.linspace(-w - .05, w + .05, 25)], .095, BEL, 8, T=T)
    DR = [(du, kol, kol2)] + list(dod)
    for u in [-w + .06, w - .06] + [d_[0] + e_ for d_ in DR for e_ in (-1.12, 1.12)]: b.box((u, -.12, top(u) / 2 - .05), (.15, .15, top(u) + .1), BEL, (0, q.uniform(-.015, .015), 0), T)
    # darniowy okap: gruby platek ziemi wystajacy nad fasade
    G_ = []
    for u in np.linspace(-w - .35, w + .35, 41): e = .10 * (float(fbm(u * 1.4 + i * 3, 0., 3, 51)) - .5); t0 = top(min(max(u, -w), w)) - .25 * max(0, abs(u) - w); G_.append([(u, .5, t0 + .30), (u, .1, t0 + .28 + e), (u, -.28 + e, t0 + .20 + e), (u, -.44 + e, t0 + .10 + e), (u, -.42 + e, t0 + .02), (u, -.1, t0 - .02)])
    b.grid(G_, DAR, T=T)
    # drzwi: deski w kole, oscieznica, galka na srodku, zawiasy
    def ring(T_, R_, g, wys, m_, y=-.08):
        P = []
        for a in np.linspace(0, 2 * PI, 48, False): c, s = math.cos(a), math.sin(a); P.append([(c * (R_ + d), y - h_, s * (R_ + d)) for d, h_ in ((0, 0), (0, wys * .8), (g * .2, wys), (g * .8, wys), (g, wys * .8), (g, 0))])
        b.grid(P, m_, zu=True, T=T_)
    for du, kol, kol2 in DR[::-1]:
        R = .80; zc = R + .10; m = mat('dr' + kol, kol, .42, szum=(2, .5, kol2, (1, 1, 5)), bump=(14, .35, .01), coat=.3); Td = T @ Matrix.Translation((du, 0, zc)); n = 7
        for k in range(n):
            x0 = -R + 2 * R * k / n + .008; x1 = -R + 2 * R * (k + 1) / n - .008; P = []
            for x in np.linspace(x0, x1, 5): h_ = math.sqrt(max(0, R * R - x * x)); P.append([(x, -.14, -h_), (x, -.14, 0), (x, -.14, h_)])
            b.grid(P, m, T=Td)
        b.tube([(-.62 * R, -.155, .36 * R), (0, -.16, .37 * R), (.62 * R, -.155, .36 * R)], .028, m, 6, T=Td); b.tube([(-.62 * R, -.155, -.44 * R), (0, -.16, -.45 * R), (.62 * R, -.155, -.44 * R)], .028, m, 6, T=Td); b.add([(R * math.cos(a), -.10, R * math.sin(a)) for a in np.linspace(0, 2 * PI, 40, False)], [tuple(range(40))], mat('szp', '#1c120a', .9), False, Td)
        ring(Td, R, .15, .20, RAMA); b.ball((0, -.18, 0), .055, MOS, 14, T=Td); b.cyl((0, -.13, 0), (0, -.17, 0), .075, .07, MOS, 16, T=Td)
        if blisko:
            for a in np.linspace(-.18, PI + .18, 17): rr = R + .29; o = stawiaj(KAMY[q.randrange(6)], T @ Vector((du + rr * math.cos(a), -.10, zc + rr * math.sin(a))), (q.random() * 6, q.random() * 6, q.random() * 6), q.uniform(.125, .16))
    # okna
    for j, u in enumerate(okna):
        Rw = .40; To = T @ Matrix.Translation((u, 0, zc + .16)); ring(To, Rw, .10, .15, RAMA); b.box((0, -.14, 0), (.035, .03, 2 * Rw), RAMA, T=To); b.box((0, -.14, 0), (2 * Rw, .03, .035), RAMA, T=To)
        g = B(); g.add([(Rw * math.cos(a), -.115, Rw * math.sin(a)) for a in np.linspace(0, 2 * PI, 32, False)], [tuple(range(32))], SZY, False, To); g.ob('szyba', zyc=(.34, q.random() * .9 + .05, TYP(2)))
        if blisko:
            b.box((0, -.26, -Rw - .16), (.92, .22, .16), RAMA, T=To)
            for _ in range(11): p = To @ Vector((q.uniform(-.40, .40), -.27 + q.uniform(-.05, .05), -Rw - .10)); stawiaj(q.choice((MAK[0], NIEB[2], DAIS[0], NIEB[1], MAK[1])), p, q.random() * 6, q.uniform(.55, .85), wiatr=.2)
            for _ in range(5): p = To @ Vector((q.uniform(-.40, .40), -.28, -Rw - .12)); stawiaj(KEN[q.randrange(3)], p, q.random() * 6, .5, wiatr=.2)
    b.ob('norka', bevel=.012 if blisko else 0)
    # komin z kamieni i cegly
    kx, kv = komin; p = T @ Vector((kx, kv, 0)); zz = z(p.x, p.y); hk = .62 if blisko else .5; c = B(); c.lathe([(.25, -.6), (.24, hk), (.29, hk + .02), (.30, hk + .10), (.24, hk + .12), (0, hk + .12)], KAM if blisko else CEG, 12); c.lathe([(.12, hk + .10), (.10, hk + .30), (.13, hk + .32), (.125, hk + .36), (.08, hk + .36), (.07, hk + .2)], mat('doniczka', '#96583a', .85, szum=(6, .7, '#6d3d28')), 14); c.ob('komin', (p.x, p.y, zz), q.random(), 1.0); KOM.append(ekran((p.x, p.y, zz + hk + .38)) + (p.y,))
    if blisko:
        for k in range(84): a = k * 2.4 + q.uniform(-.2, .2); hz = -.15 + (hk + .12) * k / 84; stawiaj(KAMY[q.randrange(6)], (p.x + .235 * math.cos(a), p.y + .235 * math.sin(a), zz + hz), (q.random() * .5, q.random() * .5, q.random() * 6), q.uniform(.075, .115))
    # trawa zwisajaca z okapu i na nim
    for k in range(480 if blisko else 40):
        u = q.uniform(-w - .3, w + .3); p = T @ Vector((u, -.44 + .74 * q.random() ** 1.7, top(min(max(u, -w), w)) + .16 - .25 * max(0, abs(u) - w))); stawiaj(KEN[q.randrange(3)], p, (q.uniform(.2, .95) if q.random() < .5 else q.uniform(-.2, .3), q.uniform(-.2, .2), rz + q.uniform(-.5, .5)), q.uniform(.55, 1.05) * (1 if blisko else 1.4), wiatr=.25)
    if not blisko: return T
    # murki oporowe po bokach, prog, kwiaty przy scianie, bluszcz
    for sg in (-1, 1):
        for k in range(64): d = q.random(); u = sg * (w + .05 + d * 1.5); v = -.05 - d * .9; p = T @ Vector((u, v, 0)); h_ = (1.15 - .75 * d) * q.random(); stawiaj(KAMY[q.randrange(6)], (p.x, p.y, max(yd, z(p.x, p.y) - .3) + h_), (q.random() * .6, q.random() * .6, q.random() * 6), q.uniform(.13, .22))
    for du_ in [d_[0] for d_ in DR]:
      for k, (v, s) in enumerate(((-.55, .50), (-1.15, .42), (-1.75, .46), (-2.35, .38))): p = T @ Vector((du_ + q.uniform(-.12, .12), v, 0)); stawiaj(KAMY[k], (p.x, p.y, z(p.x, p.y) - .02), q.random() * 6, (s, s * .7, .10))
    for k in range(34):
        u = q.uniform(-w, w)
        if any(abs(u - d_[0]) < 1.0 for d_ in DR): continue
        p = T @ Vector((u, q.uniform(-.75, -.32), 0)); M_ = q.choices((MALW, LAW, KEN, NIEB, DAIS), (3, 3, 3, 3, 2))[0]; stawiaj(M_[q.randrange(len(M_))], (p.x, p.y, z(p.x, p.y) - .01), q.random() * 6, q.uniform(.8, 1.15), wiatr=.35)
    for u, v, k in ((-w - .5, -.7, 3), (w + .5, -.75, 5), (-w - 1.3, -1.6, 0), (w + 1.35, -1.7, 4)): p = T @ Vector((u, v, 0)); stawiaj(KRZ[(k + i) % 7], (p.x, p.y, z(p.x, p.y) - .05), q.random() * 6, q.uniform(.75, 1.0), wiatr=.18)
    bl = B(); V = []; F = []; su = -1 if du >= 0 else 1
    for k in range(1100):
        t = q.random() ** .7; u = su * (w - .1 - 1.05 * (1 - t) * q.random() ** .6); zz = top(u) * t ** .8 * q.uniform(.9, 1.02) + .05; c = Vector((u, -.13 - .09 * q.random(), zz)); a = Vector((q.gauss(0, .4), -1, q.gauss(0, .4))).normalized(); e = a.orthogonal().normalized(); f = a.cross(e); s = q.uniform(.035, .065); o = len(V); V += [c - e * s, c + f * s * .8, c + e * s, c - f * s * .8]; F.append((o, o + 1, o + 2, o + 3))
    bl.add(V, F, LK[1], False, T); bl.ob('bluszcz', wiatr=.05); return T
T1 = norka(L1, '#2f6238', '#1f4426', 0., (-1.75, 1.72), (1.3, 2.4)); T2 = norka(L2, '#3c5f8a', '#27405f', -.2, (1.55,), (-.9, 2.0)); T3 = norka(R1, '#9a3324', '#6c2016', -1.72, (-.05,), (-.95, 2.7), dod=[(1.62, '#c8952e', '#94651a')])
for i, (k_, k2_) in zip(DAL, (('#a83c28', '#702418'), ('#d0a038', '#94651a'), ('#35683c', '#1f4426'), ('#3f689a', '#27405f'), ('#8a5a30', '#5c3819'), ('#3a7a78', '#245250'), ('#a83c28', '#702418'))): norka(i, k_, k2_, 0, (-1.65, 1.65), (1.2, 2.2), False)
# ---------- ploty wzdluz alei, furtki, drobiazgi
def plot(P, h=.82):
    b = B(); q = random.Random(len(P) + 7); D = mat('zerdz', '#8c6c48', .85, szum=(3, .9, '#5c4229', (1, 1, 5)), bump=(10, .6, .02))
    for x, y in P: b.box((x, y, z(x, y) + h / 2 - .12), (.085, .085, h + .24), D, (q.uniform(-.07, .07), q.uniform(-.07, .07), q.random()))
    for (x, y), (x2, y2) in zip(P, P[1:]):
        for hh in (.30, .62): a = Vector((x, y - .05, z(x, y) + hh + q.uniform(-.04, .04))); c = Vector((x2, y2 - .05, z(x2, y2) + hh + q.uniform(-.04, .04))); b.tube([a, (a + c) / 2 + Vector((0, 0, q.uniform(-.05, .02))), c], .032, D, 6)
    b.ob('plot')
def linia(x0, y0, x1, y1, n, fal=.25): return [(x0 + (x1 - x0) * i / n + fal * math.sin(i * 1.3), y0 + (y1 - y0) * i / n) for i in range(n + 1)]
plot([(nx(px, y), y) for px, y in ((186, 11.4), (246, 11.2), (306, 11.1), (368, 11.3))], .66); plot(linia(-5.0, 15.6, -6.0, 24, 6, .15)); plot([(nx(px, y), y) for px, y in ((1296, 11.3), (1356, 11.0), (1416, 10.8))], .66); plot([(nx(px, y), y) for px, y in ((1040, 12.2), (1096, 11.9), (1150, 11.7))], .66); plot([(float(LX(y)) - 1.9, y) for y in np.arange(27, 50, 1.6)]); plot([(float(LX(y)) + 1.9, y) for y in np.arange(30, 52, 1.6)])
b = B(); b.lathe([(0, 0), (.24, 0), (.30, .22), (.31, .40), (.29, .60), (.24, .78), (.22, .78), (.22, .72), (0, .72)], mat('beczka', '#7a5230', .7, szum=(3, .8, '#4e3018', (4, 4, .6)), bump=(10, .5, .02)), 22)
for zz in (.10, .30, .52, .70): b.lathe([(.265 + .05 * math.sin(zz * 4), zz - .02), (.29 + .035 * math.sin(zz * 4), zz), (.265 + .05 * math.sin(zz * 4), zz + .02)], mat('obrecz', '#3a3630', .5, met=.8), 22)
BEC = b.mesh('beczka')
for T_, u, v in ((T1, 2.25, -.55), (T3, .50, -.55)): p = T_ @ Vector((u, v, 0)); stawiaj(BEC, (p.x, p.y, z(p.x, p.y) - .02), 1, .95)
b = B(); D_ = mat('lawka', '#9a7248', .7, szum=(3, .8, '#6a4a2a', (5, 1, 1)), bump=(12, .4, .01)); [b.box((0, dy, .46), (1.25, .13, .045), D_) for dy in (-.15, 0, .15)]; [b.box((sx, 0, .22), (.09, .36, .44), D_) for sx in (-.5, .5)]; p = T3 @ Vector((-.30, -.80, 0)); b.ob('lawka', (p.x, p.y, z(p.x, p.y)), NOR[R1][3])
# ---------- drzewa i krzewy
D = [drzewo(k, 6., ('#3d6420', '#8aa03a'), 9000 if MALO else 17000, 1.6) for k in (1, 2, 4)]; DAB = drzewo(7, 6., ('#476a22', '#9aa640'), 12000 if MALO else 22000, 2.1); DM = [drzewo(10 + k, 6., ('#476a26', '#8f9e44'), 2200, 1.7) for k in range(3)]
def drz(M, px, y, h, ob=None): x = nx(px, y); stawiaj(M, (x, y, z(x, y) - .1), r.random() * 6 if ob is None else ob, h / 6., wiatr=.40)
drz(D[0], 118, 31, 3.9); drz(D[1], -30, 27, 4.4); drz(D[2], 1236, 34, 3.8); drz(D[0], 1405, 30, 3.7); drz(D[1], 1560, 27, 3.9); drz(DM[0], 1130, 52, 3.6); drz(DAB, 735, 98, 10.5, 1.1); drz(D[2], 430, 41, 6.5); drz(D[1], 1080, 44, 6.6)
for i in range(130):
    y = 46 * (175 / 46) ** r.random(); x = r.uniform(-1, 1) * y * .66
    if fbm(np.array(x * .035 + 4), np.array(y * .035), 3, 5) < .50 or abs(x - float(LX(y))) < 3 or any(math.hypot(x - n_[0], y - n_[1]) < 5.5 for n_ in NOR) or (abs(x + 5) < 10 and 86 < y < 106): continue
    stawiaj(DM[i % 3], (x, y, z(x, y) - .1), r.random() * 6, r.uniform(.6, 1.15), wiatr=.25)
def wolne_v(X, Y, m=.0):
    X = np.asarray(X, float); Y = np.asarray(Y, float); o = sciezki(X, Y) <= .35
    for hx, hy, yd, rz, w, hh, bk, wz, fr in NOR: c, s = math.cos(rz), math.sin(rz); u = c * (X - hx) + s * (Y - hy); v = -s * (X - hx) + c * (Y - hy); o &= ~((np.abs(u) < w + .3 + m) & (v > -.55 - m) & (v < .35))
    return o
def wolne(x, y, m=.0): return bool(wolne_v(np.array([x]), np.array([y]), m)[0])
for i in range(300):
    y = 7 * (60 / 7) ** r.random(); x = r.uniform(-1, 1) * (y * .64)
    if fbm(np.array(x * .22 + 9), np.array(y * .22), 3, 15) < .53 or not wolne(x, y, .9) or abs(x - float(LX(y))) < 1.9 or (y < 10 and abs(x) < 4): continue
    stawiaj(KRZ[r.choices(range(7), (5, 5, 4, 1, 1, 1, 1))[0]], (x, y, z(x, y) - .06), r.random() * 6, r.uniform(.6, 1.35), wiatr=.18)
for px, y, k, s in ((1004, 14.4, 1, .95), (1040, 13.9, 0, .8), (985, 15.4, 2, 1.1), (338, 14.9, 1, .9)): x = nx(px, y); stawiaj(KRZ[k], (x, y, z(x, y) - .05), r.random() * 6, s, wiatr=.18)
# ogrodki: sloneczniki i lawenda przy prawej norce, malwy po lewej
for M_, px, y, n, roz in ((MALW[0], 236, 14.6, 11, .7), (MALW[1], 205, 14.0, 8, .6), (LAW[1], 236, 12.2, 30, 1.0), (MALW[2], 1100, 13.9, 8, .5), (LAW[2], 1368, 12.4, 18, .45), (LAW[0], 1085, 12.6, 14, .45), (SLON, 322, 13.4, 5, .35), (LAW[0], 1625, 10.6, 14, .5), (MALW[0], 1590, 13.0, 6, .4)):
    for i in range(n):
        x = nx(px, y) + r.gauss(0, roz * .6); y2 = y + r.gauss(0, roz * .35)
        if wolne(x, y2): stawiaj(M_, (x, y2, z(x, y2) - .01), r.uniform(-.5, .5), r.uniform(.8, 1.15), wiatr=.4)
# ---------- trawa i kwiaty na lace
def rozsyp(n, M, y0, y1, s0, s1, w=.32, wykl=1., prog=0., sk=.7, sd=33, kw=0):
    k = r.random; Y = [y0 * (y1 / y0) ** (k() ** wykl) for _ in range(n)]; X = [r.uniform(-1, 1) * (y * .655 + .4) for y in Y]; X = np.array(X); Y = np.array(Y); Z = hf(X, Y); S_ = sciezki(X, Y); G_ = fbm(X * sk + 3, Y * sk, 3, sd); W_ = wolne_v(X, Y)
    for x, y, zz, s, g, wo in zip(X, Y, Z, S_, G_, W_):
        if s > .30 + .3 * r.random() or g < prog or not wo or (kw and zz > 2.4 and r.random() < .8): continue
        stawiaj(M[r.randrange(len(M))], (x, y, zz - .015), (r.uniform(-.12, .12), r.uniform(-.12, .12), r.gauss(-.25, .55) if kw else r.random() * 6.3), r.uniform(s0, s1) * (1 + .014 * y), wiatr=w)
G1 = .5 if MALO else 1.
rozsyp(int(9000 * G1), KEP, 2.6, 34, .55, 1.05, .30, .92); rozsyp(int(2600 * G1), KEP, 24, 95, .9, 1.7, .2); rozsyp(int(1300 * G1), KED, 3.0, 40, .55, 1.0, .42, 1., .50)
rozsyp(2100, DAIS, 2.7, 26, .75, 1.2, .5, 1., .56, .45, 61, 1); rozsyp(520, MAK, 3.2, 26, .8, 1.2, .5, 1., .58, .4, 62, 1); rozsyp(900, NIEB, 2.8, 24, .75, 1.2, .5, 1., .53, .55, 63, 1)
n_ = 90000; Y = 4.5 * (34 / 4.5) ** np.random.default_rng(3).random(n_); X = np.random.default_rng(4).uniform(-1, 1, n_) * (Y * .655 + .4); Z = hf(X, Y); gx = (hf(X + .08, Y) - Z) / .08; gy = (hf(X, Y + .08) - Z) / .08; g = np.hypot(gx, gy); o = (np.random.default_rng(5).random(n_) < np.clip((g - .35) * .16, 0, .13)) & (g < 6) & wolne_v(X, Y)
for x, y, zz, a_, b_ in list(zip(X[o], Y[o], Z[o], gx[o], gy[o]))[:int(5200 * G1)]:
    nn = Vector((-a_, -b_, 1.)).normalized().lerp(Vector((0, 0, 1)), .55).normalized(); e_ = nn.to_track_quat('Z', 'Y').to_euler(); stawiaj(KEP[r.randrange(4)], (x, y, zz - .02), (e_.x, e_.y, e_.z), r.uniform(.6, 1.05) * (1 + .014 * y), wiatr=.28)
for i in range(130):
    y = 2.8 * (40 / 2.8) ** r.random(); x = float(LX(y)) + r.choice((-1, 1)) * r.uniform(.75, 1.15); stawiaj(KAMY[r.randrange(6)], (x, y, z(x, y) - .02), r.random() * 6, r.uniform(.05, .15), )
for i in range(420):
    y = 2.7 * (46 / 2.7) ** r.random(); x = float(LX(y)) + r.uniform(-.75, .75); stawiaj(KAMY[r.randrange(6)], (x, y, z(x, y) - .006), r.random() * 6, r.uniform(.012, .045))
for i in range(230):
    y = 2.7 * (50 / 2.7) ** r.random(); x = float(LX(y)) + r.gauss(0, .13); stawiaj(KEN[r.randrange(3)], (x, y, z(x, y) - .02), r.random() * 6, r.uniform(.25, .55) * (1 + .014 * y), wiatr=.12)
print('OBIEKTY', len(bpy.data.objects), 'budowa', round(time.time() - T0), 's', flush=True)
import shire_niebo
rgb, a, mi = renderuj('shire', (24, 560), 'LINEAR')
A, n = shire_niebo.obrob(rgb, a, mi); np.save(os.path.join(lib.TMP, 'shire.npy'), A.astype(np.float32)); zapisz(A, os.path.join(WYJ, 'tlo-shire.webp' if mk else 'p-shire.webp'), 92)
print('KOMINY', json.dumps([[round(x), round(y), round(d, 1)] for x, y, d in KOM]))
if mk: maski('shire', n, WYJ, None, 1.)
