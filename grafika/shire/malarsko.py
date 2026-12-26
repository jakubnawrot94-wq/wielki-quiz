# malarskie wykonczenie (uogolniony filtr Kuwahary, sam numpy): python malarsko.py <wejscie> <wyjscie.png> [promien] [sila 0..1]
import sys, numpy as np, OpenImageIO as o
def wczytaj(p):
    if p.endswith('.npy'): return np.load(p).astype(np.float64)
    b = o.ImageBuf(p); return np.asarray(b.get_pixels(o.FLOAT), np.float64)[..., :3]
def pisz(A, p, op=None):
    h, w = A.shape[:2]; s = o.ImageSpec(w, h, 3, 'uint8'); op and s.attribute('Compression', op); b = o.ImageBuf(s); b.set_pixels(o.ROI(0, w, 0, h, 0, 1, 0, 3), np.ascontiguousarray(np.clip(A, 0, 1), np.float32)); assert b.write(p), b.geterror()
def kuwahara(I, R=4., q=9.):
    """8 wycinkow kola, kazdy z wlasna srednia i wariancja; wygrywaja wycinki najspokojniejsze -> plamy jak od pedzla, ostre krawedzie zostaja"""
    H, W = I.shape[:2]; p = int(R * 2) + 2; P = np.pad(I, ((p, p), (p, p), (0, 0)), 'reflect'); h, w = P.shape[:2]; L = P @ np.array([.299, .587, .114]); y, x = np.mgrid[-p:p + 1, -p:p + 1].astype(float); r = np.hypot(x, y); a = np.arctan2(y, x); g = np.exp(-(r / R) ** 2 * 1.6) * (r <= R * 1.6)
    F = [np.fft.rfft2(P[..., c]) for c in range(3)] + [np.fft.rfft2(L * L)]; O = np.zeros((h, w, 3)); S = np.zeros((h, w))
    for k in range(8):
        d = np.abs((a - k * np.pi / 4 + np.pi) % (2 * np.pi) - np.pi); m = g * np.clip(1.35 - d / (np.pi / 8), 0, 1); m[p, p] = g[p, p] * .5; m /= m.sum(); K = np.zeros((h, w)); K[:2 * p + 1, :2 * p + 1] = m; K = np.conj(np.fft.rfft2(np.roll(K, (-p, -p), (0, 1)))); M = [np.fft.irfft2(f * K, s=(h, w)) for f in F]; c = np.stack(M[:3], -1); l = c @ np.array([.299, .587, .114]); s = np.sqrt(np.clip(M[3] - l * l, 0, None)); v = 1 / (1 + (s * 255 / q) ** 6); O += v[..., None] * c; S += v
    return (O / S[..., None])[p:p + H, p:p + W]
def rozmyj(A, s):
    f = lambda n: np.exp(-2 * (np.pi * s * np.fft.fftfreq(n)) ** 2); h, w = A.shape[:2]; return np.real(np.fft.ifft2(np.fft.fft2(A, axes=(0, 1)) * (f(h)[:, None] * f(w)[None])[..., None], axes=(0, 1)))
def maluj(I, R=4., sila=.8):
    B = kuwahara(I, R); C = kuwahara(B, R * .55, 6.); A = I * (1 - sila) + C * sila                     # szerokie pociagniecia + drobniejsze poprawki
    D = B - rozmyj(B, 1.6); A = A + .35 * D                                                              # krawedzie plam
    g = (A @ np.array([.2126, .7152, .0722]))[..., None]; c = np.clip((.55 - g) / .55, 0, 1); z = np.clip((g - .45) / .55, 0, 1)
    A = A + c * np.array([-.012, .000, .020]) + z * np.array([.022, .010, -.020])                        # chlodniejsze cienie, cieplejsze swiatla
    n = np.random.default_rng(3).normal(0, 1, I.shape[:2]); n = rozmyj(n[..., None], 1.1)[..., 0]; n /= n.std(); return np.clip(A + (n * .006)[..., None], 0, 1)   # lekkie ziarno plotna
if __name__ == '__main__':
    I = wczytaj(sys.argv[1]); R = float(sys.argv[3]) if len(sys.argv) > 3 else 4.; s = float(sys.argv[4]) if len(sys.argv) > 4 else .8; pisz(maluj(I, R, s), sys.argv[2]); print('namalowane', I.shape)
