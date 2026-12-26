# Stary Las za dnia, troche ciemniejszy (3.48.3): python starylas_mrok.py <tlo-starylas.webp 3.48.2> <wynik.png> [sila 0..1]
import sys, os, numpy as np; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from malarsko import wczytaj, pisz, rozmyj
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def mrok(A, k=1.):
    H, W = A.shape[:2]; Y, X = np.mgrid[0:H, 0:W]; X = X * 1600 / W; Y = Y * 900 / H; L = (A @ np.array([.2126, .7152, .0722]))[..., None]
    dal = rozmyj(L, W / 1600 * 26)                                             # jasne polacie nieba i liter miedzy drzewami gasna mocniej niz pnie
    m = .80 - .26 * ss(.22, .62, dal); B = A * m; B = B ** 1.07                 # swiatlo slabnie, cienie zostaja czytelne
    g = (B @ np.array([.2126, .7152, .0722]))[..., None]; zol = np.clip(A[..., 0:1] - A[..., 2:3] - .22, 0, 1) * np.clip(A[..., 1:2] - .35, 0, 1) * 4; zol = np.clip(rozmyj(zol, 1.2), 0, 1)
    B = B + (g * np.array([.92, 1.02, .90]) - B) * (.10 + .34 * zol)           # zolte liscie mniej sloneczne, calosc chlodniejsza i zielensza
    B = B + ss(.30, .02, g) * np.array([.000, .006, .007])
    w = 1 - .20 * ss(.55, 1.15, np.hypot((X - 860) / 900, (Y - 430) / 560)[..., None]) - .12 * ss(200, 0, Y[..., None]); B = B * w
    sm = np.exp(-(((X - 520) * .86 + (Y - 330) * .5) / 70) ** 2) * ss(620, 260, Y) * ss(60, 240, Y); B = B + sm[..., None] * np.array([.034, .040, .022])   # jedna smuga swiatla nad sciezka
    return np.clip(A + (B - A) * k, 0, 1)
if __name__ == '__main__':
    A = wczytaj(sys.argv[1]); k = float(sys.argv[3]) if len(sys.argv) > 3 else 1.; B = mrok(A, k); pisz(B, sys.argv[2]); print('srednia jasnosc', round(float(A.mean() * 255), 1), '->', round(float(B.mean() * 255), 1))
