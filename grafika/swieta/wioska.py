# zimowa wioska za oknem swiatecznego pokoju (3.48.1): blender -b --factory-startup -P robocze/sceny/wioska.py -- <wynik bez rozszerzenia> <szerokosc> <probki>
# kadr odpowiada wycinkowi x 496-786, y -6-166 obrazu 1600x900 (290x172); zapisuje <wynik>.npz: a = kolor liniowy z krycia, z = odleglosc
import sys, os, math, time
sys.path.insert(0, os.path.abspath('robocze/zrodla_repo')); sys.stdout.reconfigure(encoding='utf-8')
import numpy as np, bpy, kit
from kit import *
kit.reset(12)
from drzewa import swierk
OUT, SZ, SPP = sys.argv[sys.argv.index('--') + 1:][:3]; SZ = int(SZ); SPP = int(SPP); t0 = time.time(); r = np.random.RandomState(12)
S = kit.S
# ---------- teren
CH = [(-8.6, 18), (10.2, 24), (-6.6, 45), (23.5, 48), (7.4, 66)]
def teren(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    z = .55 * fbm(x / 9 + 3, y / 9, 4, 3) + .10 * fbm(x / 1.7, y / 1.7, 3, 8) + 2.4 * smooth(34, 74, y) + (17 + 9 * fbm(x / 70 + 1.3, y * 0 + 2.2, 3, 21)) * smooth(78, 230, y)
    for cx, cy in CH: w = np.exp(-(((x - cx) / 6.) ** 2 + ((y - cy) / 6.) ** 2) ** 2); z = z * (1 - w) + w * (2.4 * smooth(34, 74, cy) + .05)
    sx = -3.2 - 3.4 * np.sin((y - 1) / 11.); return z - .20 * np.exp(-((x - sx) / .75) ** 2) * smooth(26, 14, y) + .10 * np.exp(-((np.abs(x - sx) - 1.15) / .4) ** 2) * smooth(26, 14, y)
G = lambda x, y: float(teren(x, y))
SN = nm([(.3, '#dfe8f6'), (.7, '#fbfdff')], 2.2, 5, .75, .30, .05); SN2 = nm([(.3, '#e6eefa'), (.7, '#ffffff')], 3, 4, .7, .25, .04)
terrain(-70, 70, -13, 50, .32, teren, SN); terrain(-190, 190, 50, 260, 1.6, teren, SN)
# ---------- chaty
DR = nm([(.3, '#2c1c12'), (.7, '#5a3b25')], 2.4, 7, .85, .5, .05, 0, (.4, 5, 5)); BAL = nm([(.3, '#4a2f1c'), (.7, '#80563a')], 3, 7, .85, .5, .05, 0, (.35, 5, 5)); TY = nm([(.3, '#a98f72'), (.7, '#cdb596')], 1.6, 6, .95, .25, .04); KA = nm([(.3, '#4c4a50'), (.7, '#8b8583')], 1.9, 6, .95, .8, .10, 0, (1, 1, 1.5), 0, None, 'Object', None, '#eef4ff', None, 'voronoi'); CG = nm([(.3, '#5e2f24'), (.7, '#8a4a38')], 4, 5, .9, .5, .05)
SZ_ = em('#ffb457', 7.5); SZ2 = em('#ffa143', 5.0); RAM = mat('#e2d6c2', .6); OKC = [mat('#3e5a48', .7), mat('#7c2f28', .7), mat('#3b4d6b', .7)]
def dach(L, W, hs, hr, ov, og, th, m, seed, dz=0., nieg=.0):
    """dach (deski albo czapa sniegu): zaokraglona kalenica, okapy i szczyty, lekko ugiety"""
    n, k = 34, 30; u = np.linspace(-1, 1, n + 1)[:, None]; s = np.linspace(-1, 1, k + 1)[None]; X = u * (L / 2 + og); Yd = s * (W / 2 + ov); a = np.sqrt(s ** 2 + .006); z0 = hs + hr * (1 - a * (W / 2 + ov) / (W / 2)) + .16 * hr * (a - .55) ** 2 - .10 * (1 - u ** 2) + dz
    kr = np.clip(1 - np.abs(u) ** 9, 0, 1) ** .5 * np.clip(1 - np.abs(s) ** 9, 0, 1) ** .5; gr = th * kr * (1 + nieg * (fbm(X * .55 + seed * 5.1, Yd * .55 + seed, 4, seed) * 1.5 + .35 * fbm(X * 1.9 + seed, Yd * 1.9, 2, seed + 3)))
    X = X * np.ones_like(s); Yd = Yd * np.ones_like(u) + 0; wys = nieg * .22 * kr * fbm(X * .8 + seed, s * 0 + seed * 2.3, 3, seed + 6); Yd = Yd + np.sign(s) * wys * np.abs(s) ** 6
    g = np.stack([X, Yd, z0 + gr], -1).reshape(-1, 3); d = np.stack([X, Yd, z0 * np.ones_like(X) - .02], -1).reshape(-1, 3); q = k + 1; F = [(i * q + j, (i + 1) * q + j, (i + 1) * q + j + 1, i * q + j + 1) for i in range(n) for j in range(k)]; N = len(g)
    F2 = F + [tuple(N + v for v in f[::-1]) for f in F]
    for i in range(n): F2 += [(i * q, N + i * q, N + (i + 1) * q, (i + 1) * q), (i * q + k, (i + 1) * q + k, N + (i + 1) * q + k, N + i * q + k)]
    for j in range(k): F2 += [(j, j + 1, N + j + 1, N + j), (n * q + j, N + n * q + j, N + n * q + j + 1, n * q + j + 1)]
    return np.concatenate([g, d]), F2
def okno(b, p, os_, w=.85, h=1.0, okien=0, m=SZ_):
    """okno na scianie: p - srodek, os_ 0 = sciana dluga (normalna -y), 1 = szczyt (normalna +x), -1 = szczyt (normalna -x)"""
    def e(x, y, z, sx, sy, sz, mm):  # x wzdluz sciany, y na zewnatrz
        if os_ == 0: b.add(box(sx, sy, sz), mm, False, (p[0] + x, p[1] - y, p[2] + z))
        else: b.add(box(sy, sx, sz), mm, False, (p[0] + os_ * y, p[1] + x, p[2] + z))
    e(0, .03, 0, w, .05, h, m); t = .10
    for sg in (-1, 1): e(sg * (w / 2 + t / 2), .07, 0, t, .10, h + 2 * t, RAM); e(0, .07, sg * (h / 2 + t / 2), w, .10, t, RAM); e(sg * (w / 2 + t + .20), .06, 0, .36, .06, h + .12, OKC[okien])
    e(0, .08, 0, .05, .05, h, RAM); e(0, .08, .1, w, .05, .05, RAM); e(0, .16, -h / 2 - t - .02, w + .3, .26, .10, SN2)
def chata(x, y, rz, L, W, hs, hr, sciana, seed, okien=0, bale=False, komin=.25, sk=1.):
    b = MB(); pr = np.array([(-W / 2, -.6), (W / 2, -.6), (W / 2, hs), (0, hs + hr - .1), (-W / 2, hs)]); V = np.array([(sx * L / 2, p[0], p[1]) for sx in (-1, 1) for p in pr]); b.add((V, [(4, 3, 2, 1, 0), (5, 6, 7, 8, 9)] + [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)]), sciana, False)
    if bale:
        z = .1
        while z < hs - .05:
            for sg in (-1, 1): b.add(tube([(-L / 2 - .25, sg * W / 2, z), (L / 2 + .25, sg * W / 2, z)], .15, 10), BAL); b.add(tube([(sg * L / 2, -W / 2 - .25, z + .13), (sg * L / 2, W / 2 + .25, z + .13)], .15, 10), BAL)
            z += .27
        for sg in (-1, 1):
            for j in range(11): yy = (j - 5) / 5.5 * W / 2; hh = hr * (1 - abs(yy) / (W / 2)); b.add(box(.10, W / 11.6, max(.1, hh - .12), hs), DR, False, (sg * (L / 2 + .05), yy, 0))
    else:
        for sg in (-1, 1):
            for yy in (-W / 2, -W / 6, W / 6, W / 2): b.add(box(.12, .17, hs, 0), DR, False, (sg * L / 2, yy, 0))
            for zz in (hs - .05, hs * .52): b.add(box(.12, W, .15), DR, False, (sg * L / 2, 0, zz))
            for s2 in (-1, 1): b.add(tube([(sg * (L / 2 + .02), s2 * W * .33, hs), (sg * (L / 2 + .02), 0, hs + hr * .66)], .08, 6), DR)
        for xx in np.linspace(-L / 2, L / 2, 5): b.add(box(.17, .12, hs, 0), DR, False, (xx, -W / 2, 0))
        b.add(box(L, .12, .15), DR, False, (0, -W / 2, hs - .08))
    b.add(dach(L, W, hs, hr, .62, .55, .10, DR, seed), DR, False)
    e = .16 if bale else .05; q = hs * .52
    for fx in ((-.30, .30) if L > 5.5 else (-.27,)): okno(b, (fx * L, -W / 2 - e, q), 0, .9, 1.05, okien)
    b.add(box(1.0, .14, 1.95, 0), OKC[(okien + 1) % 3] if L > 5.5 else DR, False, (.02 * L if L > 5.5 else .2 * L, -W / 2 - e, .0)); b.add(lathe([(.17 + .06 * math.cos(a), .06 * math.sin(a)) for a in np.linspace(0, 2 * pi, 9)], 18), leaf('#1e4a2a', '#3a7a44', .1), True, (.02 * L, -W / 2 - e - .12, 1.45), (pi / 2, 0, 0))
    for sg in (-1, 1):
        for yy in (-W * .22, W * .22): okno(b, (sg * (L / 2 + e), yy, q), sg, .8, 1.0, okien)
        okno(b, (sg * (L / 2 + e), 0, hs + hr * .33), sg, .6, .7, okien, SZ2)
    kx = komin * L; zz = hs + hr * .55; b.add(box(.62, .62, hr * .62 + .5, zz), CG, False, (kx, W * .13, 0)); b.add(box(.76, .76, .14, zz + hr * .62 + .42), CG, False, (kx, W * .13, 0)); b.add(sph(.45, 16, 9, .50), SN2, True, (kx, W * .13, zz + hr * .62 + .58)); o = b.obj((x, y, G(x, y)), (0, 0, rz), sk)
    sn = MB(); sn.add(dach(L, W, hs, hr, .74, .66, .52, SN2, seed + 1, .08, .55), SN2)
    for q_ in range(int(L * 1.6)): fx = r.uniform(-.5, .5) * (L + .8); l = r.uniform(.12, .42); sn.add(cyl(.035, .004, l, 6), mat('#dcecff', .1, 0, Transmission_Weight=.5), True, (fx, -W / 2 - .70, hs - hr * .24 + .06), (pi, 0, 0))
    sn.obj((x, y, G(x, y)), (0, 0, rz), sk); c, s = math.cos(rz), math.sin(rz); P = lambda u, v, w: (x + (c * u - s * v) * sk, y + (s * u + c * v) * sk, G(x, y) + w * sk)
    pt(P(0, -W / 2 - 1.5, 1.3), 95 * sk ** 2, '#ff9d45', .5); pt(P(L / 2 + 1.3 if rz < 0 else -L / 2 - 1.3, 0, 1.3), 80 * sk ** 2, '#ff9d45', .5); return P(kx, W * .13, zz + hr * .62 + .85)
kom = [chata(-8.6, 18, math.radians(-30), 7.2, 5.4, 2.7, 3.0, BAL, 1, 0, True, .24), chata(10.2, 24, math.radians(27), 7.6, 5.6, 3.0, 3.3, TY, 4, 1, False, -.22), chata(-6.6, 45, math.radians(22), 6.4, 5.0, 2.6, 3.4, KA, 7, 2, False, .2), chata(23.5, 48, math.radians(-24), 7.0, 5.2, 2.7, 3.1, BAL, 9, 0, True, -.2)]
# ---------- kosciolek
def kosciol(x, y, rz):
    b = MB(); m = nm([(.3, '#8d8478'), (.7, '#b9ae9e')], 1.5, 6, .95, .3, .05); b.add(box(3.2, 3.2, 9.2, -.8), m, False, (-4.4, 0, 0)); b.add(box(3.6, 3.6, .3), DR, False, (-4.4, 0, 8.3)); V, F = T(lathe(pro([(2.5, 8.35), (1.75, 9.0), (1.15, 10.4), (.62, 12.6), (.06, 15.6)], 5), 8), (-4.4, 0, 0), (0, 0, 0)); b.add((V, F), nm([(.3, '#33434e'), (.7, '#4c5f6a')], 2, 4, .6, .2, .03, snow=.62), True); b.add(box(.10, .10, 1.3, 15.4), mat('#caa75a', .3, 1), False, (-4.4, 0, 0)); b.add(box(.62, .10, .10), mat('#caa75a', .3, 1), False, (-4.4, 0, 16.2))
    pr = np.array([(-2.7, -.6), (2.7, -.6), (2.7, 3.7), (0, 7.1), (-2.7, 3.7)]); V = np.array([(sx, p[0], p[1]) for sx in (-3., 5.4) for p in pr]); b.add((V, [(4, 3, 2, 1, 0), (5, 6, 7, 8, 9)] + [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)]), m, False)
    luk = lambda w, h: [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(a), h + w / 2 * math.sin(a)) for a in np.linspace(0, pi, 9)]
    for fx, y0, z, w, h in ((-1.4, -2.74, 1.0, .75, 1.5), (.9, -2.74, 1.0, .75, 1.5), (3.2, -2.74, 1.0, .75, 1.5), (-4.4, -1.64, 6.2, .9, 1.0), (-4.4, -1.64, 2.6, .7, 1.1)): V, F = prism(luk(w, h), .08); b.add((np.stack([V[:, 0], -V[:, 2], V[:, 1]], -1), [f[::-1] for f in F]), SZ_, False, (fx, y0, z))
    b.obj((x, y, G(x, y)), (0, 0, rz)); V, F = dach(8.4, 5.4, 3.7, 3.4, .5, .3, .5, SN2, 15, .08, .4); one((V + np.array([1.2, 0, 0]), F), SN2, (x, y, G(x, y)), (0, 0, rz)); pt((x - 1, y - 5, G(x, y) + 1.6), 160, '#ffa04a', .6)
kosciol(7.4, 66, math.radians(14))
# ---------- swierki: 8 roznych, kazdy z czapami sniegu
IG = leaf('#16302a', '#2f5244', .10); WZ = [swierk(h, sd, g, dl, IG, sz, False, dr, SN2) for h, sd, g, dl, sz, dr in ((7.6, 3, 1.05, .07, .23, 1.5), (9.2, 8, 1.1, .09, .20, 1.5), (6.2, 14, 1.0, .05, .26, 1.3), (8.0, 21, .9, .12, .18, 1.2), (5.0, 33, 1., .04, .28, 1.2), (3.2, 41, 1., .04, .30, 1.))]
def drz(k, x, y, sc=1., kat=None): return inst(WZ[k], (x, y, G(x, y) - .12), kat if kat is not None else r.uniform(0, 6.28), (sc * r.uniform(.94, 1.06), sc * r.uniform(.94, 1.06), sc))
for k, x, y, sc in ((0, -10.4, 7.6, 1.), (4, -7.9, 10.6, .72), (1, 13.4, 12.6, 1.02), (2, 11.4, 9.4, .60), (5, 9.6, 14.5, .9), (3, -14.5, 19, 1.05), (1, -16.5, 27, 1.1), (2, -2.2, 24, .92), (5, -.4, 20.5, .8), (0, 3.6, 30, 1.0), (4, 5.5, 27.5, .9), (3, 17.5, 26, 1.1), (1, 19.8, 31, 1.15), (2, 22, 28, .9), (3, -13.5, 41, 1.2), (0, -1., 50, 1.15), (1, 1., 47, 1.), (4, 14.5, 44, 1.2), (0, 16.6, 51, 1.2), (3, 31., 45, 1.2)): drz(k, x, y, sc)
n = 0
while n < 330:
    y = r.uniform(62, 215); d = y + 14; x = r.uniform(-.62, .62) * d
    if abs(x - 7.4 * d / 80) < 7.5 * d / 80 and y < 90 or fbm(np.array(x / 26.), np.array(y / 26.), 3, 31) < -.10 + .16 * (y < 85): continue
    drz(int(r.randint(0, 4)), x, y, r.uniform(.8, 1.45)); n += 1
# ---------- choinka z lampkami, latarnia, plot, balwan, krzaki pod sniegiem
cx, cy = 4.7, 21.; drz(0, cx, cy, .80, .6)
for i in range(64): f = (i + .5) / 64; a = i * 2.399; R_ = 7.6 * .8 * .215 * (1 - f) ** .9 * .98 + .05; z = 7.6 * .8 * (.10 + .86 * f); one(sph(.055, 8, 5), em(('#ffd98a', '#ff8a5a', '#ffd98a', '#8ad8ff', '#ffd98a')[i % 5], 16), (cx + R_ * math.cos(a), cy + R_ * math.sin(a), G(cx, cy) + z - R_ * .28))
one(lathe([(0, .30), (.09, .09), (.28, .08), (.12, -.04), (.17, -.26), (0, -.12)], 5), em('#ffe08a', 14), (cx, cy, G(cx, cy) + 7.6 * .8 + .1), (pi / 2, 0, 0)); pt((cx - .6, cy - 2.0, G(cx, cy) + 1.8), 40, '#ffc070', .6)
lx, ly = 1.9, 9.5; lz = G(lx, ly); ZE = mat('#15181d', .45, .8); b = MB(); b.add(lathe(pro([(.20, 0), (.16, .12), (.07, .30), (.05, 1.2), (.05, 2.5), (.09, 2.62)], 4), 14), ZE); b.add(lathe([(.27, 3.10), (.28, 3.14), (.05, 3.36), (0, 3.44)], 6), ZE, False); b.add(lathe([(0, 2.66), (.15, 2.68), (.23, 3.08), (0, 3.10)], 12), em('#ffc878', 26), True); b.add(sph(.26, 14, 8, .5), SN2, True, (0, 0, 3.32)); b.obj((lx, ly, lz)); pt((lx, ly, lz + 2.8), 130, '#ffb35e', .22)
b = MB(); s_ = MB(); P = [(-13 + i * 1.25, 3.4 + 1.1 * math.sin(i * .42) + .5 * math.sin(i * 1.3)) for i in range(26) if not 6 < i < 10]
for (x, y), (x2, y2) in zip(P, P[1:]):
    z = G(x, y); w = r.uniform(-.05, .05); b.add(box(.13, .11, 1.25, -.3), DR, False, (x, y, z), (r.uniform(-.06, .06), w, 0)); s_.add(sph(.13, 10, 6, .75), SN2, True, (x + w * .9, y, z + .97))
    if x2 - x < 2:
        for h in (.38, .72): A = (x, y - .07, z + h + r.uniform(-.03, .03)); B = (x2, y2 - .07, G(x2, y2) + h + r.uniform(-.03, .03)); M_ = tuple((np.array(A) + B) / 2 - [0, 0, .02]); b.add(tube([A, M_, B], .042, 7), DR); s_.add(tube([tuple(np.array(q) + [0, 0, .055]) for q in (A, M_, B)], [.03, .055, .03], 7), SN2)
b.obj(); s_.obj()
bx, by = -4.9, 9.4; bz = G(bx, by); b = MB(); b.add(sph(.62, 24, 14, .92), SN2, True, (0, 0, .45)); b.add(sph(.45, 24, 14, .95), SN2, True, (0, 0, 1.22)); b.add(sph(.31, 20, 12), SN2, True, (0, 0, 1.80)); b.add(cyl(.05, .006, .34, 8), mat('#e07a24', .6), True, (.06, -.28, 1.80), (pi / 2, 0, .2)); K_ = mat('#101214', .5); [b.add(sph(.04, 8, 5), K_, True, (u, -.28 - .02 * (w < 1.7), w)) for u, w in ((-.11, 1.90), (.11, 1.90))]; [b.add(sph(.045, 8, 5), K_, True, (0, -.44, w)) for w in (1.05, 1.22, 1.39)]; b.add(torus(.27, .075, 24, 8), mat('#b02a2a', .9), True, (0, 0, 1.57)); b.add(tube([(.12, -.27, 1.55), (.19, -.40, 1.38), (.17, -.43, 1.15)], .07, 8), mat('#b02a2a', .9)); b.add(cyl(.36, .34, .05, 18), K_, True, (0, 0, 2.04)); b.add(cyl(.23, .21, .36, 18), K_, True, (0, 0, 2.06)); b.add(sph(.21, 14, 7, .35), SN2, True, (0, 0, 2.43)); [b.add(tube([(sg * .4, 0, 1.28), (sg * .72, -.05, 1.48), (sg * .98, -.05, 1.66)], [.03, .024, .012], 6), DR) for sg in (-1, 1)]; b.obj((bx, by, bz), (0, 0, .25))
for i in range(26):
    x, y = r.uniform(-11, 13), r.uniform(-3.5, 14); sx = -3.2 - 3.4 * math.sin((y - 1) / 11.)
    if abs(x - sx) < 2.2 or abs(x - lx) < 1.2 or abs(x - bx) < 1.6 and y < 10: continue
    q = r.uniform(.35, .95); one(rockvf(i, 3, .32, (1.35, 1.0, .55)), SN2, (x, y, G(x, y) + .02), (0, 0, r.uniform(0, 6)), q)
# ---------- swiatlo i kamera
sky([(0, '#c79ab8'), (.10, '#8f8cc6'), (.30, '#4a69ad'), (1, '#1d3672')], light=.62, vis=1, glow=(24, 3, '#ffb0a0', .8, 6)); sun(-32, 26, 1.15, '#c9d8ff', 2.5)
c = bpy.data.cameras.new('c'); c.lens = 34; c.sensor_width = 36; c.clip_end = 5000; o = bpy.data.objects.new('c', c); kit.C.objects.link(o); o.location = (0, -14, 3.35); o.rotation_euler = (math.radians(90), 0, 0); c.shift_y = .010; S.camera = o
S.render.engine = 'CYCLES'; cy_ = S.cycles; cy_.samples = SPP; cy_.use_adaptive_sampling = True; cy_.adaptive_threshold = .03; cy_.use_denoising = True; cy_.denoiser = 'OPENIMAGEDENOISE'; cy_.max_bounces = 4; cy_.diffuse_bounces = 2; cy_.glossy_bounces = 2; cy_.transmission_bounces = 3; cy_.sample_clamp_indirect = 4; cy_.caustics_reflective = cy_.caustics_refractive = False
ur = 'CPU'
try:
    p = bpy.context.preferences.addons['cycles'].preferences
    for typ in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI'):
        try: p.compute_device_type = typ
        except Exception: continue
        p.get_devices(); g = [d for d in p.devices if d.type == typ]
        if g:
            for d in p.devices: d.use = d.type == typ
            ur = typ; cy_.device = 'GPU'; break
except Exception as e: print('bez karty', e)
if ur == 'CPU': S.render.threads_mode = 'FIXED'; S.render.threads = max(2, (os.cpu_count() or 4) - 2)
S.render.film_transparent = True; S.render.resolution_x = SZ; S.render.resolution_y = round(SZ * 172 / 290); S.render.resolution_percentage = 100; S.view_layers[0].use_pass_z = True
try: S.render.image_settings.media_type = 'MULTI_LAYER_IMAGE'
except Exception: pass
S.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; S.render.image_settings.color_depth = '32'; S.render.filepath = os.path.abspath(OUT) + '.exr'; print('scena', round(time.time() - t0, 1), 's, liczy', ur, flush=True); t1 = time.time(); bpy.ops.render.render(write_still=True); print('render', round(time.time() - t1, 1), 's', flush=True)
# polozenie kominow na obrazie 1600x900
from bpy_extras.object_utils import world_to_camera_view as w2c
bpy.context.view_layer.update(); print('kominy', [(round(496 + 290 * v.x, 1), round(-6 + 172 * (1 - v.y), 1)) for v in (w2c(S, o, Vector(k)) for k in kom)])
