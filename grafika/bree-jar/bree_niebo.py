# niebo, mgla i kolory Bree; da sie puscic samo na gotowym bree.exr: POWTORZ... blender -b --factory-startup -P bree_niebo.py -- <wynik.webp>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *; import lib
def obrob(rgb, a, mi):
    H, W = a.shape; n = Niebo(W, H); n.grad([(0, (.010, .015, .028)), (200, (.018, .025, .042)), (420, (.034, .040, .052)), (900, (.030, .032, .036))]); n.gw = []
    q = fbm(n.X / 260, n.Y / 120, 6, 5); q2 = fbm(n.X / 260 + .10, n.Y / 120 + .12, 6, 5); ch = ss(.38, .66, q); j = np.clip(.5 + (q - q2) * 5, 0, 1); n.I = n.I * (1 - .55 * ch[..., None]) + (ch * (.25 + .75 * j))[..., None] * np.array((.020, .027, .042))
    mg = fbm(n.X / 210 + 3, n.Y / 90, 5, 12)                                    # strzepy mgly, gestsze przy ziemi i w glebi uliczki
    f = mi ** 1.15 * (.50 + .55 * mg) * (.75 + .45 * ss(250, 560, n.Y)); K = np.array((.030, .036, .046)) + ss(520, 0, np.hypot((n.X - 640) * .8, n.Y - 470))[..., None] * np.array((.050, .028, .010)); A_ = a[..., None]
    I = rgb * (1 - np.clip(f, 0, .92))[..., None] + K * np.clip(f, 0, .92)[..., None] * A_ + n.I * (1 - A_); k = W / 1600; J = np.clip(I - .55, 0, 12); I = I + .16 * rozmyj(J, 5 * k) + .12 * rozmyj(J, 20 * k) + .11 * rozmyj(J, 70 * k)
    A = agx(I, 2.6, 'AgX - Medium High Contrast'); A = nasyc(A, .92, 1.04); g = (A @ np.array([.2126, .7152, .0722]))[..., None]; A = A + ss(.34, 0., g) * np.array([.000, .004, .012]); n.ks = None; return np.clip(A, 0, 1), n
if __name__ == '__main__':
    a_ = sys.argv[sys.argv.index('--') + 1:]; R, n = exr(os.path.join(lib.TMP, 'bree.exr')); ch = lambda e: R[..., next(i for i, c in enumerate(n) if c.endswith(e))]
    A, _ = obrob(np.stack([ch('Combined.R'), ch('Combined.G'), ch('Combined.B')], -1), np.clip(ch('Combined.A'), 0, 1), np.clip(next(R[..., i] for i, c in enumerate(n) if 'Mist' in c), 0, 1)); np.save(os.path.join(lib.TMP, 'bree.npy'), A.astype(np.float32)); zapisz(A, a_[0], 92)
