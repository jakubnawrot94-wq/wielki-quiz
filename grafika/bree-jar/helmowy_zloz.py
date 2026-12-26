# sklada Helmowy Jar: dotychczasowa twierdza (tlo-helmowy 3.48.2) + skaly wawozu z helmowy.py
# blender -b --factory-startup -P robocze/sceny/helmowy_zloz.py -- <tlo-helmowy.webp> <wynik.png> [maska.npy]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from lib import *; import lib; from malarsko import wczytaj, pisz, kuwahara as maluj
a_ = sys.argv[sys.argv.index('--') + 1:]; A = wczytaj(a_[0])[..., :3].astype(np.float64); H, W = A.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]; X = xx + .5; Y = yy + .5; LUM = np.array([.2126, .7152, .0722])
def wiel(P, m=.6):
    """wygladzona maska wieloboku (nadprobkowanie w pionie 4x)"""
    P = np.asarray(P, float); N = 4; M = np.zeros((H * N, W + 1)); ys = (np.arange(H * N) + .5) / N
    for (x0, y0), (x1, y1) in zip(P, np.roll(P, -1, 0)):
        if y0 == y1: continue
        s = 1 if y1 > y0 else -1; o = (ys >= min(y0, y1)) & (ys < max(y0, y1)); xc = np.clip(x0 + (ys[o] - y0) * (x1 - x0) / (y1 - y0), 0, W - 1e-6); i = np.floor(xc).astype(int); f = xc - i; w = np.where(o)[0]; np.add.at(M, (w, i), s * (1 - f)); np.add.at(M, (w, i + 1), s * f)
    M = np.abs(np.cumsum(M, 1)[:, :W]).reshape(H, N, W).mean(1); return rozmyj(np.clip(M, 0, 1), m) if m else np.clip(M, 0, 1)
a3 = lambda P: [(1030 + x / 3, 30 + y / 3) for x, y in P]; b2 = lambda P: [(360 + x / 2, 350 + y / 2) for x, y in P]; c3 = lambda P: [(x / 3, 300 + y / 3) for x, y in P]
# ---------- co zostaje z obrazu
WZG = [(828, 600), (824, 452), (828, 436), (842, 413), (862, 403), (888, 398), (903, 380), (921, 354), (938, 339), (975, 333), (1010, 322), (1030, 319), (1046, 308), (1060, 308), (1062, 330), (1320, 420), (1445, 500), (1445, 600)]
BASZ = a3([(85, 900), (100, 745), (62, 705), (55, 600), (75, 572), (105, 565), (105, 547), (140, 531), (165, 531), (166, 546), (180, 545), (180, 517), (205, 514), (211, 387), (175, 350), (167, 246), (208, 217), (211, 234), (225, 231), (226, 206), (290, 188), (297, 190), (298, 216), (328, 215), (328, 179), (394, 177), (397, 211), (430, 211), (431, 181), (489, 193), (493, 220), (510, 222), (511, 208), (547, 241), (545, 350), (518, 385), (520, 460), (562, 459), (565, 492), (597, 490), (598, 451), (667, 443), (672, 478), (720, 477), (722, 438), (790, 436), (793, 474), (847, 474), (844, 441), (909, 438), (912, 484), (950, 485), (953, 449), (1007, 451), (1010, 493), (1048, 495), (1051, 464), (1097, 471), (1102, 515), (1124, 517), (1131, 489), (1169, 501), (1175, 539), (1189, 516), (1224, 546), (1227, 690), (1200, 745), (1210, 945), (1245, 967), (1260, 1030), (1277, 1112), (1245, 1200)]) + [(1445, 600)]
BAST = a3([(825, 1172), (850, 1146), (890, 1136), (940, 1120), (993, 1120), (1030, 1122), (1115, 1112), (1160, 1112), (1246, 1112), (1248, 1170), (1289, 1171), (1287, 1122), (1306, 1104), (1379, 1109), (1382, 1168), (1410, 1170), (1411, 1116), (1494, 1119), (1498, 1160), (1522, 1172), (1522, 1123), (1588, 1141), (1605, 1162)]) + [(1565, 455), (1562, 470), (1563, 560), (1566, 600), (1300, 600)]
MUR = [(505, 600), (508, 470)] + b2([(300, 236), (380, 238), (470, 240), (560, 246), (640, 252), (690, 254), (780, 258), (900, 259), (980, 261)]) + [(850, 600)]
twierdza = np.clip(np.maximum.reduce([wiel(WZG), wiel(BASZ), wiel(MUR)]), 0, 1); bast = wiel(BAST)
PRZOD = np.maximum.reduce([wiel(c3([(-5, 1100), (-5, 880), (70, 874), (174, 918), (160, 940), (165, 1100)])), wiel(c3([(170, 1200), (180, 775), (165, 745), (190, 700), (190, 640), (175, 625), (180, 600), (165, 530), (135, 450), (125, 430), (125, 402), (325, 415), (300, 450), (265, 530), (245, 605), (245, 630), (225, 640), (225, 700), (245, 745), (230, 775), (230, 1200)])),
    wiel(c3([(385, 624), (378, 700), (393, 728), (406, 735), (411, 760), (445, 890), (470, 890), (429, 757), (421, 735), (431, 706), (420, 672)]), .5), wiel(c3([(335, 1100), (340, 1020), (370, 950), (430, 895), (520, 872), (600, 875), (700, 915), (800, 1000), (800, 1100)])), wiel(c3([(316, 1100), (316, 935), (340, 906), (430, 900), (690, 892), (830, 893), (842, 868), (900, 868), (906, 889), (1040, 893), (1060, 886), (1200, 886), (1302, 920), (1285, 950), (1268, 960), (1268, 1100)])), ss(604, 612, Y) * (X < 1545) * (1 - ss(75, 78, X) * ss(108, 104, X) * ss(656, 650, Y)), ss(655, 662, Y), wiel([(1540, 660), (1546, 597), (1561, 590), (1601, 591), (1601, 660)]), wiel([(1484, 600), (1488, 592), (1530, 590), (1534, 600)])])
bast = np.maximum(bast, PRZOD)
# ---------- skaly: kolory, mgla, pociagniecia pedzla
def warstwa(n):
    R, k = exr(os.path.join(lib.TMP, 'helmowy_%s.exr' % n)); ch = lambda e: R[..., next(i for i, c in enumerate(k) if c.endswith(e))]; al = np.clip(ch('Combined.A'), 0, 1); mi = np.clip(next(R[..., i] for i, c in enumerate(k) if 'Mist' in c), 0, 1); I = np.stack([ch('Combined.R'), ch('Combined.G'), ch('Combined.B')], -1) / np.maximum(al, 1e-3)[..., None]
    if I.shape[0] != H: q = lambda M: M[np.clip(((np.arange(H) + .5) * M.shape[0] / H).astype(int), 0, M.shape[0] - 1)][:, np.clip(((np.arange(W) + .5) * M.shape[1] / W).astype(int), 0, M.shape[1] - 1)]; I = rozmyj(q(I), .8); al = rozmyj(q(al), .8); mi = q(mi)
    return I * (al > .02)[..., None], al, mi
HAZ = np.array((.150, .215, .300)); MG = fbm(X / 230 + 2, Y / 80, 6, 31); MG2 = fbm(X / 330 + 9, Y / 60 + 4, 6, 44)
def kolor(I, mi, si, baza):
    C = agx(I, 1.0, 'AgX - Medium High Contrast'); C = nasyc(C, 1.05); C = maluj(C.astype(np.float32), 3).astype(np.float64) * .75 + C * .25
    f = np.clip(baza + si * mi * (.55 + .8 * MG), 0, .93); st = ss(.46, .80, MG2) * ss(-40, 220, Y) * ss(560, 330, Y) * .26; f = 1 - (1 - f) * (1 - st); K = HAZ * (.62 + .50 * np.exp(-((X - 700) / 420) ** 2 - ((Y - 260) / 330) ** 2))[..., None]; return C * (1 - f[..., None]) + K * f[..., None]
I1, a1, m1 = warstwa('tyl'); I2, a2, m2 = warstwa('przod'); T = kolor(I1 * 1.35, m1, 1.05, .24); P = kolor(I2 * 2.1, m2, .8, .07)
# ciemna, pozioma nisza w lewym pasie (widocznym obok planszy) dostaje fakture skaly znad niej
wb = 30 * (fbm(X / 34, Y / 22, 4, 8) - .5); nis = ss(246, 284, Y + wb) * ss(362, 326, Y + wb) * ss(262, 190, X + wb); P = P * (1 - nis[..., None]) + np.roll(P, (152, -46), (0, 1)) * .92 * nis[..., None]
# cieple swiatlo pochodni na najblizszej skale
P = P * (1 + (2.2 * np.exp(-(np.hypot(X - 66, Y - 385) / 150) ** 2))[..., None] * np.array((1.25, .52, .12))); P = P * (1 + (1.1 * np.exp(-(np.hypot(X - 1497, Y - 385) / 75) ** 2))[..., None] * np.array((1.2, .5, .12)))
# ---------- skladanie
nieb = 1 - np.maximum(twierdza, bast); OUT = A.copy(); al1 = a1 * (1 - np.maximum(twierdza, bast)); al1 = al1 * ss(604, 560, Y)
OUT = OUT * (1 - al1[..., None]) + T * al1[..., None]
gr = ss(612, 556, Y + 26 * (fbm(X / 26, Y / 14, 4, 3) - .5) * ss(380, 440, X)); al2 = a2 * np.where(X < 425, 1., np.where(X > 1300, 1., gr)); cien = rozmyj(al2, 11); OUT = OUT * (1 - .38 * cien * (1 - al2) * (1 - bast))[..., None]   # cien u styku skaly z murem
al2 = al2 * (1 - bast); OUT = OUT * (1 - al2[..., None]) + P * al2[..., None]
# plomienie i poswiata pochodni wracaja na wierzch
for x, y, rx, ry, tl in ((67, 385, 74, 92, (.135, .185, .260)), (1497, 392, 26, 40, (.110, .160, .230)), (632, 462, 13, 12, None), (697, 463, 13, 14, None), (801, 466, 16, 14, None)):
    w = ss(1., .55, np.hypot((X - x) / rx, (Y - y) / ry)) * (1 - PRZOD); B0 = np.array(tl) if tl else np.median(A[int(y) - 16:int(y) - 9, int(x) - 14:int(x) + 14].reshape(-1, 3), 0); d = np.clip(A - B0, 0, 1); d = d * np.clip((A[..., :1] - A[..., 2:3] + .02) * 9, 0, 1); OUT = 1 - (1 - OUT) * (1 - np.clip(d * w[..., None], 0, 1) * (al1 + al2 + .0 > .02)[..., None])
# skala pada cien na gorne rogi, zeby przeswit byl najjasniejszy
OUT = OUT * (1 - .10 * ss(.62, 1.15, np.hypot((X - 790) / 900, (Y - 330) / 560) * (Y < 620)))[..., None]
pisz(np.clip(OUT, 0, 1), a_[1]); nb = np.clip(nieb * (1 - np.clip(al1 + al2, 0, 1)), 0, 1) * (Y < 470); np.save(os.path.join(lib.TMP, 'helmowy_niebo.npy'), nb.astype(np.float32)); 
# maska ruchu: chmury plyna tylko w przeswicie, lagodnie gasna przy skalach; woda i trawa jak dotad
M = wczytaj('robocze/obecne/ruch-helmowy.webp')[..., :3].astype(np.float64); s = rozmyj(nb, 11.); s = np.clip((s - .5) * 2.1, 0, 1) * ss(24, 40, np.hypot(X - 690, Y - 150)); s = s[np.clip(((np.arange(270) + .5) * H / 270).astype(int), 0, H - 1)][:, np.clip(((np.arange(480) + .5) * W / 480).astype(int), 0, W - 1)]; yy2 = np.arange(270)[:, None]; M[..., 0] *= (yy2 > 150); M[..., 2] = s; zapisz_bezstrat(np.clip(M, 0, 1), os.path.join(WYJ, 'ruch-helmowy.webp')); print('niebo widoczne', round(float(nb.mean()) * 100, 1), '%')
