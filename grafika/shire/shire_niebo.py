# niebo i kolory Shire; osobno: blender -b --factory-startup -P robocze/sceny/shire_niebo.py -- <wyjscie.png>   (bierze gotowy render shire.exr)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *; import lib
CHM = ((300, 78, 175, 46), (610, 44, 205, 58), (905, 96, 150, 36), (1105, 40, 150, 44), (95, 34, 150, 42), (1420, 30, 150, 40))      # x, y, polowa szerokosci, wysokosc
def kleby(n):
    """obloki: kazdy z wlasna, miekka podstawa; ksztalt z kul i szumu, swiatlo z lewej od gory"""
    q = np.random.default_rng(7); X, Y = n.X, n.Y; f = np.full(X.shape, -3.); sz_ = fbm(X / 58, Y / 46, 6, 71, .56) - .5; du = fbm(X / 150 + 4, Y / 90, 4, 73) - .5
    for cx, cy, sz, wy in CHM:
        g = np.full(X.shape, -3.); xx = X + 40 * du; yy = Y + 16 * du
        for k in range(22):
            u = q.uniform(-1, 1); R = wy * (1.05 - .75 * abs(u) ** 1.3) * q.uniform(.5, 1.); x0 = cx + u * sz; y0 = cy + wy * .42 - R * q.uniform(.25, 1.0); d = 1 - np.hypot((xx - x0) * .82, yy - y0) / R; g = np.logaddexp(g * 7, d * 7) / 7
        f = np.maximum(f, g - np.clip((Y - cy - wy * .34) / (wy * .42), 0, 4) ** 1.4)
    g = f + .95 * sz_; a = ss(-.02, .85, g) ** 1.15 * .92 * ss(-.35, .10, f) * ss(8, 22, np.hypot(X - 1283, Y - 42)); d = max(1, int(round(11 * n.k))); jas = rozmyj(np.clip(.62 + .55 * (g - np.roll(np.roll(g, d, 0), int(d * .8), 1)) + .30 * (fbm(X / 34, Y / 26, 4, 72) - .5) - .22 * np.clip(g - .7, 0, 1), 0, 1), 1.2 * n.k)
    ci = np.array(lin('#a9bad0')); c = ci + (np.array(lin('#fff1d8')) * 1.10 - ci) * jas[..., None]; w = ss(.44, .78, fbm(X / 460 + 3, Y / 52, 5, 75)) * .30; n.I = n.I * (1 - w[..., None]) + np.array(lin('#f3ede2')) * w[..., None]; n.I = n.I * (1 - a[..., None]) + c * a[..., None]
def obrob(rgb, a, mi):
    H, W = a.shape; n = Niebo(W, H); mk_ = ss(8, 13, np.hypot(n.X - 1046, n.Y - 100)); a = a * mk_; rgb = rgb * mk_[..., None]; n.grad([(0, '#4a86c4'), (120, '#86b4d8'), (230, '#c4d9e2'), (320, '#f0e4c8')]); n.blask(150, 60, 420, '#ffe2b0', .10); kleby(n)
    return nasyc(agx(sklad(rgb, a, mi, n.I, '#c9d6d2', .62, .75, (1.1, .10)), 1.18), 1.10, 1.03), n
if __name__ == '__main__' and '--' in sys.argv and 'shire_niebo' in ' '.join(sys.argv):
    a, n = exr(os.path.join(lib.TMP, 'shire.exr')); ch = lambda e: a[..., next(i for i, c in enumerate(n) if c.endswith(e))]; A, _ = obrob(np.stack([ch('Combined.R'), ch('Combined.G'), ch('Combined.B')], -1), np.clip(ch('Combined.A'), 0, 1), np.clip(next(a[..., i] for i, c in enumerate(n) if 'Mist' in c), 0, 1)); np.save(os.path.join(lib.TMP, 'shire.npy'), A.astype(np.float32)); print('NIEBO ok', A.shape)
