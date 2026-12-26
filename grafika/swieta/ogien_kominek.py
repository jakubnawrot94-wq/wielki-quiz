# maska zycia motywu swiatecznego z ogniem w ksztalcie plomieni (3.48.1): python ogien_kominek.py
import OpenImageIO as o, numpy as np, os
I = o.ImageBuf('gra/plansze/noc-swieta.533dddd3.webp').get_pixels(o.FLOAT)[..., :3].astype(np.float64); M = o.ImageBuf('gra/plansze/zyc-swieta.7f48676d.webp').get_pixels(o.UINT8)[..., :3].copy(); G = M[:360].copy(); Y, X = np.mgrid[0:900, 0:1600] + .0
def gauss(I, s):
    r = int(3 * s) + 1; k = np.exp(-.5 * (np.arange(-r, r + 1) / s) ** 2); k /= k.sum()
    for ax in (0, 1): I = np.apply_along_axis(lambda v: np.convolve(np.pad(v, r, 'edge'), k, 'valid'), ax, I)
    return I
okno = (X > 1294) & (X < 1412) & (Y > 172) & (Y < 284); m = np.clip((I[..., 2] - .30) / .18, 0, 1) * okno; cut = slice(120, 340), slice(1240, 1470); s = np.zeros_like(m); s[cut] = np.clip(gauss(m[cut], 6.) * 1.35, 0, 1)
d = np.sqrt(((X - 1357) / (52 * 3.2)) ** 2 + ((Y - 243 - 11.2) / (56 * 2.6)) ** 2); pos = np.clip((1 - d) / .95, 0, 1) * .24 # poswiata, ta sama co dotad
wys = np.clip(.42 + .58 * (276 - Y) / 95, .25, 1); og = s * wys * .85
z = lambda a: a.reshape(360, 1, 900 // 360 * 1, 1600) if 0 else o_zm(a)
def o_zm(a): # 1600x900 -> 640x360 (srednia po polu 2.5x2.5)
    b = np.repeat(np.repeat(a, 2, 0), 2, 1); return b.reshape(360, 5, 640, 5).mean((1, 3))
ob = np.zeros((360, 640), bool); ob[int(150 / 2.5):int(300 / 2.5), int(1270 / 2.5):int(1440 / 2.5)] = True; stary = ob & (G[..., 2] // 16 == 1); a_o, a_p = o_zm(og), o_zm(pos); q = lambda a: np.round(np.round(a * 31) / 31 * 255).astype(np.uint8); fa = 127
R, F, B = [G[..., i] for i in range(3)]; R[stary] = q(a_p)[stary]; B[stary] = 136; F[stary] = fa # najpierw znika okragla plama
n = ob & (a_o > a_p); R[n] = q(a_o)[n]; B[n] = 24; F[n] = fa; M[:360] = np.stack([R, F, B], -1); print('stara plama', stary.sum(), 'nowy ogien', n.sum(), 'sila', R[n].min(), R[n].max(), 'faza starej', np.unique(o.ImageBuf('gra/plansze/zyc-swieta.7f48676d.webp').get_pixels(o.UINT8)[:360][stary][:, 1]))
sp = o.ImageSpec(640, 720, 3, 'uint8'); sp.attribute('Compression', 'lossless:100'); b = o.ImageBuf(sp); b.set_pixels(o.ROI(0, 640, 0, 720, 0, 1, 0, 3), M); P = 'robocze/nowe_tla/zyc-swieta.webp'; assert b.write(P), b.geterror(); W = o.ImageBuf(P).get_pixels(o.UINT8)[..., :3]; print('zapis bez strat', bool((W == M).all()), os.path.getsize(P), 'B')
for r in W[62:120:3, 512:572:2]: print(''.join('.' if v[2] // 16 != 1 else '%x' % (v[0] // 16) for v in r))

