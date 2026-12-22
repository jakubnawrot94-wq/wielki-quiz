"""3.37.0: Nocny pociąg"""
from silnik import *
from utwory1 import M, motyw, mix

@motyw
def pociag():
    """nocny ekspres: klarnet, trąbka z tłumikiem i wibrafon nad kroczącym basem, gitara i miotełki idą w rytmie kół (kompozycja własna)"""
    a = 'Dm6 Dm6 Gm6 A7b9 Dm6 Bb9 Em7b5:2 A7b9:2 Dm6:2 A7b9:2 '; a2 = 'Dm6 D7 Gm7 C9 Fmaj7 Bbmaj7 Em7b5:2 A7b9:2 Dm6 '; b = 'Fmaj7 Dm7 Gm7 C9 Am7 D7b9 Gm7 A7b9 '; c = 'Gm7 C9 Fmaj7 Bbmaj7 Em7b5 A7b9 Dm6 A7b9 '
    u = U(94, 40, 4, seed=71, swing=.26, hum=.011); A = u.ak(a + a2 + b + a + c)
    ma = ('-:.5 A4:.5 D5:.5 F5:.5 A5:1 G#5:.5 A5:.5 | F5:3 -:1 | -:.5 G4:.5 Bb4:.5 D5:.5 G5:1 F5:.5 E5:.5 | C#5:3 -:1 | '
          '-:.5 D5:.5 E5:.5 F5:.5 A5:1 F5:.5 D5:.5 | C5:1.5 D5:.5 F5:2 | G5:1 Bb5:.5 G5:.5 E5:1 C#5:1 | D5:3 -:1 | ')
    ma2 = ('-:.5 A4:.5 D5:.5 F5:.5 A5:1 G#5:.5 A5:.5 | C6:2 A5:1 F#5:1 | -:.5 G5:.5 A5:.5 Bb5:.5 D6:1.5 Bb5:.5 | G5:2 E5:1 D5:1 | '
           'C5:.5 F5:.5 A5:.5 C6:.5 E5:2 | D5:.5 F5:.5 A5:1 F5:2 | G5:.5 E5:.5 Bb4:1 A4:.5 C#5:.5 E5:1 | D5:3 -:1 | ')
    mb = 'A4:2 C5:1 E5:1 | D5:2 A4:2 | Bb4:1.5 C5:.5 D5:1 F5:1 | E5:3 -:1 | E5:1.5 D5:.5 C5:1 A4:1 | F#4:1 A4:1 C5:1 Eb5:1 | D5:2 Bb4:1 G4:1 | A4:1 C#5:1 E5:1 G5:1 | '
    kb = '-:4 | -:1 F5:.5 E5:.5 D5:1 C5:1 | -:4 | -:1 G5:.5 A5:.5 Bb5:1 G5:1 | -:4 | -:4 | -:2 F5:1 D5:1 | -:4 | '
    ma3 = ('-:.5 A4:.5 D5:.5 F5:.5 A5:1 G#5:.5 A5:.5 | F5:1.5 E5:.5 F5:.5 G5:.5 F5:1 | -:.5 G4:.5 Bb4:.5 D5:.5 G5:1 F5:.5 E5:.5 | C#5:2 E5:1 G5:1 | '
           'A5:1.5 F5:.5 D5:.5 E5:.5 F5:1 | D5:.5 C5:.5 Bb4:.5 C5:.5 F5:2 | G5:1 Bb5:.5 G5:.5 E5:.5 G5:.5 C#5:1 | D5:3 -:1 | ')
    mc = ('-:.5 D5:.5 F5:.5 G5:.5 Bb5:1 A5:.5 G5:.5 | E5:1 G5:.5 Bb5:.5 D6:1 C6:1 | A5:1.5 G5:.5 E5:1 C5:1 | D5:.5 F5:.5 A5:.5 Bb5:.5 A5:2 | '
          'G5:.5 E5:.5 D5:.5 Bb4:.5 E5:2 | C#5:.5 E5:.5 G5:.5 Bb5:.5 A5:1 G5:1 | F5:1 D5:.5 F5:.5 B4:1 A4:1 | G4:.5 Bb4:.5 C#5:.5 E5:.5 G5:1 -:1 | ')
    u.tr(71, u.mel(ma + ma2, 0, .50, .96), 0, -.10, .36); u.tr(71, u.mel(ma3, 0, .52, .96, 96), 0, -.10, .36); u.tr(71, u.mel(kb, 0, .38, .95, 64), -7, -.22, .4)
    u.tr(59, u.mel(mb, 0, .48, .97, 64), -1, .16, .40); u.tr(11, u.mel(mc, 0, .50, 1.5, 128), 0, .12, .42)
    G = [x for x in A]; u.tr(26, [(t + k, p, .34, .40 + .10 * (k % 2)) for t, d, q in G for k in range(int(d)) for p in voic(q, 52, 4)], -10, -.34, .18, eq=dict(hp=140, lp=5200))
    u.tr(0, [(t + x, p, l, v) for i, (t, d, q) in enumerate(A) for x, l, v in (((1.5, .3, .36), (3, .55, .30)) if d == 4 and i % 2 == 0 else ((.5, .3, .30), (2.5, .5, .36)) if d == 4 else ((.5, .4, .30),)) for p in voic(q, 57, 4)], -9, .30, .26)
    u.tr(32, u.walk(A, 28, .62), -7, 0, .12, eq=dict(lp=3800, hp=48))
    u.tr(49, u.pad([x for x in A if 64 <= x[0] < 128], 55, .32), -15, 0, .5)
    # miotełki: ciągły ruch jak turkot kół, lekki akcent na 2 i 4
    m = [(b_ * 4 + i * .5, 38, .2, .52 if i in (2, 6) else .24 if i % 2 else .32) for b_ in range(40) for i in range(8)]; u.tr(40, m, -13, .10, .22, dr=True, eq=dict(hp=260))
    u.tr(40, [(b_ * 4 + i, 42, .15, .34) for b_ in range(40) for i in (1, 3)] + [(b_ * 4 + i, 51, .4, .26) for b_ in range(16, 40) for i in (0, 1, 1.5, 2, 3, 3.5)], -17, -.2, .25, dr=True); u.tr(40, [(b_ * 4 + i, 36, .3, .3) for b_ in range(40) for i in (0, 2)], -22, 0, .1, dr=True)
    return mix(u, sala='pokoj', wet=.9)
