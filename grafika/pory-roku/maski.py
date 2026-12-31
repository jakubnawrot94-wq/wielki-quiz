# maski ruchu (ruch-*.webp 480x270: R kolysanie, G woda, B niebo) i zycia (zyc-*.webp 640x720) dla por roku i lasu; sam numpy + OpenImageIO
import sys, os; sys.path.insert(0, 'robocze'); import numpy as np, OpenImageIO as o
from malarsko import wczytaj, rozmyj
NT = 'robocze/nowe_tla/'; H, W = 450, 800; Y, X = np.mgrid[0:H, 0:W].astype(np.float64); X = X * 2 + 1; Y = Y * 2 + 1   # liczone w polowie wielkosci, wspolrzedne jak na obrazie 1600x900
OGIEN, ZAR, BLYSK, MIGOT, NEON = 1, 5, 7, 8, 9
B1 = lambda A, s: rozmyj(np.pad(A, 24, 'edge')[..., None], s / 2)[24:-24, 24:-24, 0]
kl = lambda a: np.clip(a, 0, 1)
def wiel(P):
    w = np.zeros((H, W), bool); n = len(P)
    for i in range(n):
        (x0, y0), (x1, y1) = P[i], P[(i + 1) % n]
        if y0 != y1: w ^= ((Y > min(y0, y1)) & (Y <= max(y0, y1)) & (X < x0 + (Y - y0) * (x1 - x0) / (y1 - y0)))
    return w.astype(float)
def eli(x, y, rx, ry, m=.35): return kl((1 - np.hypot((X - x) / rx, (Y - y) / ry)) / m)
def zapisz(A, p, w, h):
    s = o.ImageSpec(w, h, 3, 'uint8'); s.attribute('Compression', 'lossless'); b = o.ImageBuf(s); b.set_pixels(o.ROI(0, w, 0, h, 0, 1, 0, 3), np.ascontiguousarray(kl(A), np.float32)); assert b.write(p), b.geterror(); assert np.abs(wczytaj(p) - np.round(kl(A) * 255) / 255).max() * 255 < 1.01, 'nie bez strat'
def zmniejsz(A, w, h):
    A = np.ascontiguousarray(np.atleast_3d(A), np.float32); c = A.shape[2]; s = o.ImageBuf(o.ImageSpec(A.shape[1], A.shape[0], c, 'float')); s.set_pixels(o.ROI(0, A.shape[1], 0, A.shape[0], 0, 1, 0, c), A); return np.asarray(o.ImageBufAlgo.resize(s, 'triangle', 0, o.ROI(0, w, 0, h, 0, 1, 0, c)).get_pixels(o.FLOAT)).reshape(h, w, c)
class Zyc:
    def __init__(s): s.A = np.zeros((H, W)); s.P = s.A.copy(); s.T = s.A.copy(); s.fx = s.A.copy(); s.fy = s.A.copy()
    def sw(s, m, f, typ): w = m > s.A; s.A = np.where(w, m, s.A); s.P = np.where(w, f, s.P); s.T = np.where(w, typ, s.T)
    def rzeka(s, m, L, v):
        P = np.concatenate([np.linspace(a, b, 24, endpoint=False) for a, b in zip(np.array(L[:-1], float), np.array(L[1:], float))]); T = np.gradient(P, axis=0); k = np.ones(31) / 31; T = np.stack([np.convolve(np.pad(T[:, i], 15, 'edge'), k, 'valid') for i in (0, 1)], 1); T /= np.linalg.norm(T, axis=1, keepdims=True); i = ((X[..., None] - P[:, 0]) ** 2 + (Y[..., None] - P[:, 1]) ** 2).argmin(-1); g = kl(.35 + .65 * (Y - L[0][1]) / max(1, abs(L[-1][1] - L[0][1]))); g = np.maximum(g, .3); s.fx = T[i][..., 0] * v * g * m; s.fy = T[i][..., 1] * v * g * m
    def zapisz(s, n):
        a = zmniejsz(s.A, 640, 360)[..., 0]; iy = np.linspace(0, H - 1, 360).round().astype(int)[:, None]; ix = np.linspace(0, W - 1, 640).round().astype(int)[None]; p, t = s.P[iy, ix], s.T[iy, ix]; nz = a > .01
        for _ in range(3):                               # faza i rodzaj wchodza troche poza brzeg plamki
            for d, ax in ((1, 0), (-1, 0), (1, 1), (-1, 1)):
                q = np.roll(nz, d, ax) & ~nz; p = np.where(q, np.roll(p, d, ax), p); t = np.where(q, np.roll(t, d, ax), t); nz = nz | q
        G = np.zeros((720, 640, 3)); G[:360, :, 0] = np.round(kl(a) * 31) / 31 * 255; G[:360, :, 1] = np.where(nz, np.round(p * 60) / 60 * 255, 0); G[:360, :, 2] = np.where(nz, t * 16 + 8, 0); G[360:, :, 0] = 128 + np.round(zmniejsz(s.fx, 640, 360)[..., 0] * 31) * 4; G[360:, :, 1] = 128 + np.round(zmniejsz(s.fy, 640, 360)[..., 0] * 31) * 4; zapisz(np.floor(G) / 255, NT + 'zyc-%s.webp' % n, 640, 720)
def kolory(n): A = zmniejsz(wczytaj(NT + 'tlo-%s.png' % n), W, H).astype(float); r, g, b = A[..., 0], A[..., 1], A[..., 2]; return A, r, g, b, A @ np.array([.3, .6, .1])
def niebo(m): return kl((B1(m.astype(float), 5) - .5) * 2.1)       # z zapasem od galezi
def ruch(n, R, G, B): M = zmniejsz(np.stack([kl(R), kl(G), kl(B)], -1), 480, 270); zapisz(M, NT + 'ruch-%s.webp' % n, 480, 270); print(n, 'kolysanie %.2f woda %.2f niebo %.2f' % tuple(M.mean((0, 1))))
def wiosna():
    A, r, g, b, L = kolory('wiosna'); kw = kl(B1(kl((r - g - .045) * 14) * (Y < 540), 9) * 1.7); hor = np.interp(X, [0, 160, 300, 560, 800, 1000, 1600], [380, 400, 400, 455, 395, 400, 360])
    N = niebo((b > r - .05) & (r - g < .035) & (L > .60) & (Y < hor) & (B1(kl((r - g - .045) * 14), 6) < .28))
    woda = wiel([(700, 612), (800, 622), (900, 655), (1010, 688), (1160, 712), (1300, 738), (1420, 762), (1600, 798), (1600, 892), (1470, 860), (1330, 812), (1210, 800), (1110, 772), (1010, 728), (900, 716), (872, 690), (800, 660), (700, 630)]); woda = woda * kl((.10 - (g - np.maximum(r, b))) * 12) * kl((.09 - (r - b)) * 14); woda = kl(B1(woda, 4) * 1.5 - .25)
    pien = kl(B1(np.maximum(wiel([(40, 380), (180, 380), (170, 700), (0, 700)]), wiel([(1200, 420), (1335, 420), (1330, 645), (1200, 645)])), 8)); traw = kl((g - np.maximum(r, b)) * 9 + .25) * kl((Y - 560) / 340) * .55; kwiat = np.maximum(wiel([(0, 690), (440, 690), (480, 900), (0, 900)]), wiel([(440, 820), (920, 780), (920, 900), (440, 900)])) * .5
    R = np.maximum.reduce([kw * .62, B1(traw, 8), B1(kwiat, 14) * .9]) * (1 - pien * .95) * (1 - woda); ruch('wiosna', R, woda, N * (1 - kw))
    z = Zyc(); z.rzeka(woda, [(700, 620), (820, 645), (940, 690), (1100, 735), (1260, 765), (1420, 805), (1600, 850)], .62); z.sw((woda > .4) * .55, .5, BLYSK); z.zapisz('wiosna')
def lato():
    A, r, g, b, L = kolory('lato'); drz = kl(B1(((L < .50) & (r > b - .10) & (X > 890) & (X < 1500) & (Y > 140) & (Y < 505)).astype(float), 9) * 1.9); pien = kl(B1(wiel([(1150, 400), (1290, 400), (1256, 560), (1176, 560)]), 8)); hor = np.interp(X, [0, 440, 560, 730, 1000, 1390, 1420, 1600], [436, 440, 462, 484, 488, 488, 470, 456])
    N = niebo((Y < hor) & (drz < .06) & ~((L < .42) & (r > b)))
    droga = B1(wiel([(538, 498), (572, 498), (760, 640), (1010, 770), (1250, 900), (560, 900), (545, 700)]), 12); plot = B1(wiel([(200, 640), (262, 640), (345, 610), (360, 700), (268, 760), (268, 900), (110, 900), (0, 905), (0, 830), (200, 730)]), 6); slon = B1(wiel([(0, 470), (330, 500), (470, 555), (400, 610), (210, 670), (190, 740), (0, 830)]), 12) * .42; maki = B1(wiel([(275, 720), (420, 650), (540, 640), (560, 900), (262, 900)]), 12) * .5; zboz = wiel([(560, 505), (1600, 505), (1600, 900), (1260, 900), (1000, 760), (770, 640), (600, 520)]) * (.12 + .5 * kl((Y - 520) / 300))
    R = np.maximum.reduce([drz * .5, slon, maki, B1(zboz, 8)]) * (1 - kl(droga * 1.1) * .92) * (1 - plot) * (1 - pien * .95); ruch('lato', R, 0 * R, N); z = Zyc(); z.sw(eli(560, 420, 420, 90, 1) * .16, .3, ZAR); z.zapisz('lato')
def jesien():
    A, r, g, b, L = kolory('jesien'); lis = ((r - b > .24) & (r > .34) & (Y < 470) & ~((L > .62) & (r - g < .30))).astype(float); lis = kl(B1(lis, 9) * 1.6); pien = kl(B1(np.maximum.reduce([wiel([(0, 230), (130, 230), (125, 720), (0, 720)]), wiel([(190, 330), (258, 330), (262, 612), (170, 612)]), wiel([(1400, 200), (1510, 200), (1530, 640), (1428, 640)])]), 8)); lamp = kl(B1(wiel([(1174, 288), (1240, 288), (1232, 384), (1222, 640), (1190, 640), (1182, 384)]), 5) * 1.3)
    N = niebo((L > .62) & (r - g < .24) & (b > .38) & (Y < 300) & (X > 640) & (X < 1130)); da = np.where(Y < 150, 1., .55)
    traw = kl((g - r) * 7 + .75) * wiel([(520, 590), (900, 570), (1430, 580), (1430, 640), (1110, 640), (1000, 720), (760, 680)]) * .22; R = np.maximum(lis * .56 * da, B1(traw, 8)) * (1 - pien * .9) * (1 - lamp); ruch('jesien', R, 0 * R, N)
    z = Zyc(); z.sw(eli(1206, 343, 30, 38, .7) * .55, .6, MIGOT); z.sw(eli(1206, 352, 120, 130, 1) * .30, .6, MIGOT); z.sw(eli(503, 510, 12, 14, .8) * .5, .2, MIGOT); z.zapisz('jesien')
GRZ = [(84, 766, 34), (186, 794, 32), (94, 822, 16), (141, 851, 14), (592, 700, 15), (672, 728, 15), (745, 741, 19), (791, 738, 11), (458, 782, 13), (675, 839, 24), (465, 884, 22), (947, 708, 11), (1400, 764, 17), (1510, 752, 24), (1536, 728, 22)]
def las():
    A, r, g, b, L = kolory('las'); zie = kl(B1(((g > r + .04) & (g > .20) & (g > b - .06) & (Y < 480)).astype(float), 10) * 1.5); pap = np.maximum.reduce([wiel([(1190, 560), (1420, 560), (1420, 690), (1190, 690)]), wiel([(1450, 580), (1600, 580), (1600, 650), (1450, 650)]), wiel([(340, 660), (520, 660), (520, 720), (340, 720)]), wiel([(1380, 700), (1520, 700), (1520, 850), (1380, 850)])]) * .36
    pien = np.maximum.reduce([wiel(P) for P in ([(90, 0), (268, 0), (235, 620), (330, 820), (40, 790), (0, 640), (40, 400)], [(480, 0), (580, 0), (548, 600), (585, 715), (380, 690), (440, 420)], [(700, 0), (748, 0), (715, 650), (610, 640), (670, 380)], [(842, 0), (878, 0), (828, 650), (765, 640), (815, 350)], [(1370, 0), (1404, 0), (1520, 640), (1440, 640)], [(1510, 0), (1535, 0), (1585, 590), (1550, 590)], [(1305, 0), (1325, 0), (1385, 640), (1360, 640)])]); pien = kl(B1(pien, 8) * 1.2)
    woda = wiel([(1088, 712), (1132, 700), (1140, 742), (1200, 750), (1190, 775), (1130, 800), (1220, 826), (1330, 838), (1450, 866), (1450, 900), (1130, 900), (1118, 868), (1010, 800), (1000, 786), (1090, 768), (1052, 738)]); woda = woda * kl((b - r) * 9) * kl((b - g + .10) * 10); woda = kl(B1(woda, 4) * 1.5 - .25)
    R = np.maximum(zie * .5, B1(pap, 14)) * (1 - pien * .93) * (1 - woda) * (1 - eli(1132, 114, 66, 66, .1) * .6); ruch('las', R, woda, 0 * R)
    z = Zyc(); z.rzeka(woda, [(1110, 706), (1075, 735), (1130, 758), (1060, 795), (1130, 835), (1210, 870), (1330, 895)], .75); z.sw((woda > .4) * .5, .5, BLYSK)
    for i, (x, y, q) in enumerate(GRZ): z.sw(eli(x, y, q * 1.9, q * 1.5, .85) * .62, i * .37 % .9 + .05, NEON if q > 30 else ZAR)
    z.sw(eli(1132, 114, 150, 150, 1) * .10, .5, ZAR); z.zapisz('las')
if __name__ == '__main__':
    for n in sys.argv[1:] or ('wiosna', 'lato', 'jesien', 'las'):
        globals()[n](); T = zmniejsz(wczytaj(NT + 'tlo-%s.png' % n), 480, 270); M = wczytaj(NT + 'ruch-%s.webp' % n); g = (T @ np.array([.3, .6, .1]))[..., None] * .55; from malarsko import pisz; pisz(g + M * np.array([.6, .6, .6]), 'robocze/podglad_ruch_%s.png' % n)
