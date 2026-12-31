# Pory roku i las (3.49.0): obrazy z generatora Z-Image Turbo (zrodla/, seed 2031, jesien 77) -> robocze/nowe_tla/tlo-<motyw>.png 1600x900
import sys, os; sys.path.insert(0, 'robocze'); import numpy as np, OpenImageIO as o
from malarsko import pisz, rozmyj
Z = 'wydanie349/grafika/pory-roku/zrodla/'; NT = 'robocze/nowe_tla/'; H, W = 1152, 2048; Y, X = np.mgrid[0:H, 0:W].astype(np.float64)
wez = lambda n: np.asarray(o.ImageBuf(Z + n + '.webp').get_pixels(o.FLOAT), np.float64)[..., :3]
def skaluj(A, w=1600, h=900):
    s = o.ImageBuf(o.ImageSpec(A.shape[1], A.shape[0], 3, 'float')); s.set_pixels(o.ROI(0, A.shape[1], 0, A.shape[0], 0, 1, 0, 3), np.ascontiguousarray(A, np.float32)); return np.clip(np.asarray(o.ImageBufAlgo.resize(s, 'lanczos3', 0, o.ROI(0, w, 0, h, 0, 1, 0, 3)).get_pixels(o.FLOAT)), 0, 1)
def eli(x, y, rx, ry, m=.4): return np.clip((1 - np.hypot((X - x) / rx, (Y - y) / ry)) / m, 0, 1)[..., None]
def lata(A, x, y, rx, ry, dx, dy=0, m=.45):          # zalatanie miejsca kawalkiem sprzed (dx, dy), miekki brzeg, dopasowana jasnosc
    a = eli(x, y, rx, ry, m); B = np.roll(A, (-dy, -dx), (0, 1)); r = np.clip(eli(x, y, rx * 1.5, ry * 1.5, .3) - eli(x, y, rx * 1.05, ry * 1.05, .1), 0, 1); s = r.sum() + 1e-6; k = (A * r).sum((0, 1)) / s - (B * r).sum((0, 1)) / s; return A * (1 - a) + np.clip(B + k, 0, 1) * a
def wiosna():
    A = wez('wiosna')
    for x, y, r in ((993, 34, 13), (1106, 53, 14), (942, 408, 12), (629, 540, 10), (16, 116, 11), (1213, 283, 9)): A = lata(A, x, y, r, r, 34, 6)
    for x, y, rx, ry, dx in ((134, 692, 21, 15, 46), (118, 586, 14, 12, 40), (62, 742, 12, 10, 60), (474, 607, 10, 9, 30), (500, 620, 9, 8, 30)): A = lata(A, x, y, rx, ry, dx, 10)
    return A
def lato():
    A = wez('lato'); A = lata(A, 1667, 268, 13, 13, 36, 14)
    g = A @ np.array([.3, .6, .1]); d = np.clip((.42 - g) / .42, 0, 1) * eli(1530, 430, 430, 330, .5)[..., 0]; d = rozmyj(d[..., None], 2.)          # korona debu: rozjasnione, cieplejsze liscie zamiast czarnej plamy
    return np.clip(A * (1 + d * np.array([.75, .95, .35])) + d * np.array([.035, .05, .005]), 0, 1)
def jesien():
    A = wez('jesien'); C = A.copy()
    # latarnia: wycinek (sama latarnia jest ciemna albo swieci, tlo za nia jasniejsze i bardziej kolorowe)
    lam = np.zeros((H, W)); 
    def wiel(P):
        w = np.zeros((H, W), bool); n = len(P)
        for i in range(n):
            (x0, y0), (x1, y1) = P[i], P[(i + 1) % n]
            if y0 != y1: w ^= ((Y + .5 > min(y0, y1)) & (Y + .5 <= max(y0, y1)) & (X + .5 < x0 + (Y + .5 - y0) * (x1 - x0) / (y1 - y0)))
        return w.astype(float)
    lam = np.maximum.reduce([wiel([(1134, 431), (1141, 446), (1150, 456), (1169, 472), (1160, 482), (1150, 541), (1120, 541), (1110, 482), (1101, 472), (1120, 456), (1129, 446)]), wiel([(1123, 540), (1148, 540), (1142, 556), (1141, 745), (1129, 745), (1130, 556)]), wiel([(1127, 742), (1144, 742), (1148, 775), (1151, 850), (1158, 885), (1153, 893), (1117, 893), (1112, 885), (1119, 850), (1122, 775)])])
    lam = np.clip(rozmyj(lam[..., None], .8), 0, 1)
    # stare miejsce: slupek z sasiedztwa
    for y in range(424, 545, 20): A = lata(A, 1135, y, 46, 26, 78, 4, .5)
    for y in range(540, 706, 12): A = lata(A, 1135, y, 17, 16, 32, 2, .6)
    for y in range(700, 905, 12): A = lata(A, 1135, y, 30, 18, 92, 1, .6)
    # drobiazgi w oddali i ozdoba w rogu
    for x, y, rx, ry, dx, dy in ((612, 716, 9, 13, 24, 0), (880, 711, 14, 10, 34, 2), (1021, 700, 20, 17, 48, 4), (1366, 691, 32, 13, -70, 8), (1810, 690, 34, 14, -60, 10), (345, 662, 38, 14, 120, 6)): A = lata(A, x, y, rx, ry, dx, dy)
    A = lata(A, 134, 1106, 62, 74, 190, -40, .35)
    # dynie i grzyby przy pniu (Jakub: "wygladaja kretynsko") -> liscie i trawa z okolicy
    for x, y, rx, ry, dx, dy in ((372, 925, 52, 46, 78, 34), (300, 905, 66, 74, 60, 120), (212, 905, 72, 72, 96, 128), (262, 948, 80, 46, 40, 88), (330, 955, 60, 40, -30, 74)): A = lata(A, x, y, rx, ry, dx, dy, .3)
    # nowe miejsce: za oparciem lawki, w pasie obok planszy
    dx, dy = 408, -58; L = np.roll(C, (dy, dx), (0, 1)); m = np.roll(lam, (dy, dx), (0, 1)); law = np.clip(rozmyj(wiel([(1428, 800), (1702, 817), (1692, 893), (1420, 861)])[..., None], .7), 0, 1); m = m * (1 - law) * (Y[..., None] < 836)
    x, y = 1135 + dx, 507 + dy; A = np.clip(A + np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (2 * 72 ** 2))[..., None] * np.array([.30, .17, .04]) + np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (2 * 26 ** 2))[..., None] * np.array([.22, .13, .03]), 0, 1); print('latarnia (1600x900):', x / 1.28, y / 1.28)
    return A * (1 - m) + L * m
def las():
    global H, W, X, Y
    A = wez('las'); A = lata(A, 1668, 266, 15, 18, -46, 30); A = lata(A, 1700, 277, 18, 20, -60, 24); A = lata(A, 1728, 290, 20, 18, 60, 24); A = A[60:926, 0:1540]          # kadr: ksiezyc w pasie obok planszy
    g = (A @ np.array([.3, .6, .1]))[..., None]; k = 1 + .75 * np.clip((.45 - g) / .45, 0, 1); return np.clip(A * k * np.array([.94, 1.02, 1.03]) + .010, 0, 1)
if __name__ == '__main__':
    os.makedirs(NT, exist_ok=True); R = []
    for n in sys.argv[1:] or ('wiosna', 'lato', 'jesien', 'las'):
        A = skaluj(globals()[n]()); pisz(A, NT + 'tlo-%s.png' % n); R.append(A); print(n, A.shape)
