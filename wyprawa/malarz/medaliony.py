# Miniatury etapow do paska na mapie (15 x 1): 14 etapow w kolejnosci szlaku i Przystanie. blender -b --factory-startup -P medaliony15.py -- <katalog grafika>
import bpy, numpy as np, os, sys
G = sys.argv[sys.argv.index("--") + 1]; S = 224
KD = dict(shire=(640, 170, 470), starylas=(560, 70, 560), bree=(1000, 150, 560), wichrowy=(900, 60, 600), rivendell=(960, 30, 640), moria=(330, 150, 620), lorien=(740, 60, 640), parthgalen=(620, 60, 640), emynmuil=(300, 80, 620), bagna=(980, 60, 640), ithilien=(960, 190, 520), szeloba=(150, 20, 560), cirith=(140, 20, 600), mordor=(330, 40, 640), przystanie=(900, 110, 560))
o = []
for k, (x, y, s) in KD.items():
    im = bpy.data.images.load(os.path.join(G, "tlo-%s.webp" % k)); w, h = im.size; b = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(b); b = b.reshape(h, w, 4)[::-1, :, :3].astype(np.float64); c = np.pad(np.cumsum(np.cumsum(b, 0), 1), ((1, 0), (1, 0), (0, 0))); sk = w / 1600
    X = np.linspace(x, x + s, S + 1) * sk; Y = np.linspace(y, y + s, S + 1) * sk
    def ca(yy, xx): i = np.minimum(yy.astype(int), h - 1); j = np.minimum(xx.astype(int), w - 1); fi, fj = (yy - i)[:, None, None], (xx - j)[None, :, None]; A = c[i][:, j]; B = c[i + 1][:, j]; C_ = c[i][:, j + 1]; D = c[i + 1][:, j + 1]; return (A * (1 - fi) + B * fi) * (1 - fj) + (C_ * (1 - fi) + D * fi) * fj
    q = ca(Y, X); q = (q[1:, 1:] - q[:-1, 1:] - q[1:, :-1] + q[:-1, :-1]) / (s * sk / S) ** 2; o.append(np.clip((q - .502) * 1.08 + .5255, 0, 1))
q = np.hstack(o); h, w = q.shape[:2]; a = np.ones((h, w, 4), np.float32); a[..., :3] = q; i = bpy.data.images.new("m", w, h, alpha=False); i.pixels.foreach_set(a[::-1].ravel()); i.file_format = "WEBP"; f = os.path.join(G, "medaliony.webp"); i.save(filepath=f, quality=84); print(">> medaliony", w, h, os.path.getsize(f) // 1024, "KB")
