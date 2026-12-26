# wywolanie wioski (niebo, ksiezyc, mgla, poswiata) i wstawienie jej w szyby: python wioska_zloz.py <render bez rozszerzenia> [tylko]
import sys, os, numpy as np, OpenImageIO as o
sys.stdout.reconfigure(encoding='utf-8'); W = sys.argv[1]; K_ = {}; q_ = 0
while True:
    b_ = o.ImageBuf(W + '.exr', q_, 0)
    if b_.has_error or q_ >= max(1, b_.nsubimages): break
    A_ = b_.get_pixels(o.FLOAT); n_ = b_.spec().get_string_attribute('oiio:subimagename') or b_.spec().get_string_attribute('name'); K_.update({n_ + '.' + c: A_[..., i] for i, c in enumerate(b_.spec().channelnames)}); q_ += 1
print('warstwy', sorted(K_)); kan = lambda *k: next(v for n, v in K_.items() if n.endswith(k))
a = np.stack([kan('Combined.' + c, 'Combined.Combined.' + c) for c in 'RGBA'], -1).astype(np.float64); z = np.minimum(kan('Depth.Z', 'Depth.V', '.Z', '.V'), 1e5).astype(np.float64); h, w = z.shape; k = w / 290.
H = lambda c: np.array([(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))])
def gauss(I, s):
    r = int(3 * s) + 1; g = np.exp(-.5 * (np.arange(-r, r + 1) / s) ** 2); g /= g.sum(); J = I if I.ndim == 3 else I[..., None]
    for ax in (0, 1):
        P = np.pad(J, [(r, r) if q == ax else (0, 0) for q in range(3)], 'edge'); n = P.shape[ax]; m = 1 << int(np.ceil(np.log2(n + 2 * r + 1))); sh = [1, 1, 1]; sh[ax] = -1; J = np.fft.irfft(np.fft.rfft(P, m, ax) * np.fft.rfft(g, m).reshape(sh), m, ax).take(np.arange(2 * r, n), ax)
    return J if I.ndim == 3 else J[..., 0]
ss = lambda p, q, x: np.clip((x - p) / (q - p), 0, 1) ** 2 * (3 - 2 * np.clip((x - p) / (q - p), 0, 1))
sys.path.insert(0, 'robocze/zrodla_repo')
AM = np.array([[0.842479062253094, 0.0784335999999992, 0.0792237451477643], [0.0423282422610123, 0.878468636469772, 0.0791661274605434], [0.0423756549057051, 0.0784336, 0.879142973793104]]); AI = np.array([[1.19687900512017, -0.0980208811401368, -0.0990297440797205], [-0.0528968517574562, 1.15190312990417, -0.0989611768448433], [-0.0529716355144438, -0.0980434501171241, 1.15107367264116]])
def agx(x, con=1., sat=1.):
    v = np.clip((np.log2(np.maximum(x @ AM.T, 1e-10)) + 12.47393) / 16.5, 0, 1); v = 15.5 * v ** 6 - 40.14 * v ** 5 + 31.96 * v ** 4 - 6.868 * v ** 3 + .4298 * v ** 2 + .1191 * v - .00232; v = np.maximum(v, 0) ** (1.18 * con); l = (v @ np.array([.2126, .7152, .0722]))[..., None]; return np.clip((l + (v - l) * 1.22 * sat) @ AI.T, 0, 1)
Y, X = np.mgrid[0:h, 0:w]; px, py = 496 + (X + .5) / k, -6 + (Y + .5) / k; hor = 80.
# niebo: granat -> fiolet -> rozowa luna nad wzgorzami
t = np.clip((hor - py) / 88, 0, 1.2); st = (0, .12, .30, .60, 1.2); K = np.array([H(c) for c in ('#d89aa0', '#a98cb8', '#6277b8', '#33589f', '#173270')]) * np.array([1.0, .95, .85, .8, .75])[:, None]; N = np.stack([np.interp(t, st, K[:, i]) for i in range(3)], -1); N += (np.exp(-((px - 700) / 95) ** 2 - ((py - 76) / 20) ** 2) * .30)[..., None] * H('#ffb089')
r = np.random.RandomState(7)
for _ in range(70):
    x, y, j = r.uniform(498, 784), r.uniform(-6, 48), r.uniform(.15, 1) ** 2; N += (np.exp(-((px - x) ** 2 + (py - y) ** 2) / (2 * r.uniform(.28, .50) ** 2)) * j * 1.3)[..., None] * H('#eaf0ff') * (1 - np.clip(y / 60, 0, 1))
mx, my, mr = 541., 25., 6.4; d = np.hypot(px - mx, py - my); N += ((np.exp(-d / 13) * .34 + np.exp(-(d / 46) ** 1.3) * .13))[..., None] * H('#cfdcff'); pl = sum(np.exp(-((px - mx - u) ** 2 + (py - my - v) ** 2) / (2 * s * s)) * q for u, v, s, q in ((-2, -1.5, 1.6, .16), (1.4, .8, 1.9, .13), (-.6, 3, 1.3, .12), (2.8, -2.6, 1., .10))); mk = ss(.6, -.6, d - mr); N = N * (1 - mk[..., None]) + mk[..., None] * (H('#fff3da') * 1.55 * (1 - pl)[..., None] * (1 - .20 * (d / mr) ** 2)[..., None])
# mgla w oddali
f = (1 - np.exp(-np.maximum(z - 40, 0) * .0058))[..., None] * .86; mg = H('#8a8fc6') * .80 + (np.exp(-((px - 700) / 100) ** 2) * .22)[..., None] * H('#ffb0a0'); al = np.clip(a[..., 3:], 0, 1); C = a[..., :3] * 1.12; C = C * (1 - f) + mg * f * al; I = C + N * (1 - al)
# dym z kominow (tylko na nieruchomym obrazie)
def dym(I, L):
    for x, y, q in L:
        for i in range(26): u = i / 25; I = I * (1 - (e := (np.exp(-((px - x - 9 * q * u ** 1.4 - 1.6 * q * np.sin(u * 6)) ** 2 + (py - y + 26 * q * u) ** 2) / (2 * ((.7 + 3.4 * u) * q) ** 2)) * .11 * (1 - u) ** .8)[..., None])) + H('#c3c8e4') * .8 * e
    return I
def wywolaj(I):
    j = np.minimum(np.maximum(I - 1.0, 0), 12); B = sum(gauss(j, s * k) * q for s, q in ((.8, .30), (2.4, .22), (7., .16))); return agx((I + B * .8) * 2 ** .35, 1.0, 1.06)
KOM = [tuple(float(v) for v in q.split(',')) for q in open('robocze/sceny/kominy.txt').read().split()] if os.path.exists('robocze/sceny/kominy.txt') else []
E = [wywolaj(I), wywolaj(dym(I, KOM))]
def zapisz(p, A, komp=None):
    s = o.ImageSpec(A.shape[1], A.shape[0], 3, 'uint8'); komp and s.attribute('Compression', komp); b = o.ImageBuf(s); b.set_pixels(o.ROI(0, A.shape[1], 0, A.shape[0], 0, 1, 0, 3), np.clip(A, 0, 1).astype(np.float32)); assert b.write(p), b.geterror(); return os.path.getsize(p)
zapisz('robocze/arkusze/wioska.png', E[1])
if len(sys.argv) > 2: sys.exit()
# ---------- szyby: krawedzie zmierzone na obrazie (rama jest bezowa, widok niebieski)
A = o.ImageBuf('gra/plansze/noc-swieta.533dddd3.webp').get_pixels(o.FLOAT)[..., :3].astype(np.float64); q = A[..., 2] - A[..., 0]
def przejscie(v, x0): # miejsce, w ktorym niebieskosc przechodzi przez polowe
    p = (v.max() + v.min()) / 2; i = [j for j in range(len(v) - 1) if (v[j] - p) * (v[j + 1] - p) < 0]; return None if len(i) != 1 else x0 + .5 + i[0] + (p - v[i[0]]) / (v[i[0] + 1] - v[i[0]])
def linia(x0, x1):
    P = [(y + .5, e) for y in range(1, 74) if (e := przejscie(q[y, x0:x1], x0))]; Y_, E_ = np.array(P).T; c = np.polyfit(Y_, E_, 1)
    for _ in range(3): d = np.abs(np.polyval(c, Y_) - E_); g = d < max(.3, 2 * np.median(d)); c = np.polyfit(Y_[g], E_[g], 1)
    print('krawedz', x0, 'przy y=0', round(np.polyval(c, 0), 2), 'przy y=145', round(np.polyval(c, 145), 2), 'blad', round(float(np.median(np.abs(np.polyval(c, Y_) - E_))), 2), 'wierszy', len(P)); return c
KR = [linia(490, 512), linia(626, 642), linia(638, 654), linia(772, 788)]
DOL = np.full(1600, np.nan)
for x in range(505, 785):
    if (e := przejscie(q[130:157, x], 130)): DOL[x] = e
g = np.where(np.isfinite(DOL))[0]; print('dol zmierzony w kolumnach', len(g), 'zakres', round(np.nanmin(DOL), 1), round(np.nanmax(DOL), 1)); DOL = np.interp(np.arange(1600), g, DOL[g]); DOL = np.array([np.median(DOL[max(0, x - 3):x + 4]) for x in range(1600)])
n = 6; yy, xx = np.mgrid[0:180 * n, 480 * n:800 * n]; x = (xx + .5) / n; y = (yy + .5) / n; e = [np.polyval(c, y) for c in KR]; m = (((x > e[0]) & (x < e[1])) | ((x > e[2]) & (x < e[3]))) & (y < DOL[np.clip(x.astype(int), 0, 1599)]); m = gauss(m.reshape(180, n, 320, n).mean((1, 3)), .45)
def szyba(V, platki):
    kr = V.shape[1] // 290; v = V.reshape(172, kr, 290, kr, 3).mean((1, 3)); v = v + .35 * (v - gauss(v, .9)); T = np.zeros((180, 320, 3)); T[:166, 16:306] = v[6:]; T[166:] = T[165]; T[:, :16] = T[:, 16:17]; T[:, 306:] = T[:, 305:306]; T = T * .965 + .018 * np.array((1., .93, .85)) # szklo i cieplo pokoju
    if platki:
        rr = np.random.RandomState(5); YY, XX = np.mgrid[0:180, 480:800] + .5
        for _ in range(85): a_ = np.clip((rr.choice([.6, .8, 1.1, 1.5], p=[.35, .35, .2, .1]) + .5 - np.hypot(XX - rr.uniform(500, 780), YY - rr.uniform(0, 148))), 0, 1)[..., None] * rr.uniform(.55, .95); T = T * (1 - a_) + a_ * np.array((.95, .97, 1.))
    return T
for nazwa, V, pl_ in (('noc', E[0], 0), ('tlo', E[1], 1)):
    B = o.ImageBuf('gra/plansze/noc-swieta.533dddd3.webp').get_pixels(o.FLOAT)[..., :3].astype(np.float64); B[:180, 480:800] = B[:180, 480:800] * (1 - m[..., None]) + szyba(V, pl_) * m[..., None]; print(nazwa, zapisz('robocze/nowe_tla/%s-swieta.webp' % nazwa, B, 'webp:91'), 'B')
    zapisz('robocze/nowe_tla/%s-swieta.png' % nazwa, B); c = o.ImageBufAlgo.resize(o.ImageBufAlgo.cut(o.ImageBuf('robocze/nowe_tla/%s-swieta.webp' % nazwa), o.ROI(480, 820, 0, 180)), filtername='cubic', roi=o.ROI(0, 1360, 0, 720)); c.write('robocze/arkusze/okno-%s-po.png' % nazwa)