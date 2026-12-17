"""3.26.0: Fantasy"""
from silnik import *
from utwory1 import M, motyw, mix

@motyw
def fantasy():
    """krolestwo z bajki: lutnia i harfa, flet, szlachetne rogi, oboj, smyczki (kompozycja wlasna)"""
    a = 'D A/C# Bm G D/F# G A A D A/C# Bm F#m G A D D '; b = 'G D/F# Em A Bm G C A G A F#m Bm C G A A '; c = 'Bm F#m G D Em Bm C A '
    u = U(104, 56, 3, seed=64, hum=.013); A = u.ak(a + b + c + a)
    ma = ('F#5:1.5 G5:.5 A5:1 | E5:2 C#5:1 | D5:1 F#5:1 B5:1 | B5:1 A5:.5 G5:.5 D5:1 | A5:1.5 F#5:.5 D5:1 | G5:1 F#5:.5 E5:.5 B4:1 | C#5:1 E5:1 A5:1 | A5:3 | '
          'F#5:1.5 G5:.5 A5:1 | E5:2 A5:1 | B5:1.5 A5:.5 F#5:1 | C#5:2 F#5:1 | G5:1 B5:1 D6:1 | C#6:1 A5:1 E5:1 | D5:3 | -:3 | ')
    mb = ('B3:1 D4:1 G4:1 | F#4:2 D4:1 | E4:1 G4:1 B4:1 | A4:3 | D4:1 F#4:1 B4:1 | B4:1.5 A4:.5 G4:1 | E4:1 G4:1 C5:1 | C#5:2 A4:1 | '
          'D5:2 B4:1 | C#5:1 A4:1 E4:1 | F#4:1 A4:1 C#5:1 | B4:3 | C5:1.5 B4:.5 G4:1 | D4:1 G4:1 B4:1 | A4:3 | A4:3 | ')
    mc = 'F#5:1 D5:1 B4:1 | A4:1 C#5:1 F#5:1 | G5:1.5 F#5:.5 D5:1 | A4:3 | B4:1 E5:1 G5:1 | F#5:1 D5:1 B4:1 | E5:1 G5:1 C6:1 | A5:1 C#6:1 E5:1 | '
    k = 'A3:3 | C#4:3 | D4:3 | B3:2 D4:1 | F#4:3 | D4:2 B3:1 | E4:3 | C#4:2 E4:1 | F#4:3 | E4:3 | D4:2 F#4:1 | C#4:3 | D4:2 G4:1 | E4:2 C#4:1 | D4:3 | D4:3 | '   # glos rogow pod ostatnia zwrotka
    u.tr(73, u.mel(ma, 0, .48, .97), 0, .1, .42)
    u.tr(60, u.mel(mb, 0, .5, 1.0, 48, .08), 0, -.18, .5); u.tr(48, [x for x in u.mel(mb, 12, .34, 1.02, 48, .05) if x[0] >= 72], -7, .2, .5)
    u.tr(68, u.mel(mc, 0, .46, .97, 96), -1, .15, .42)
    u.tr(48, u.mel(ma, 0, .46, 1.02, 120, .06), -2, -.12, .48, eq=dict(lp=7500)); u.tr(73, u.mel(ma, 0, .42, .97, 120), -2, .18, .42); u.tr(60, u.mel(k, 0, .4, 1.02, 120, .05), -8, -.3, .5)
    u.tr(24, u.arp([x for x in A if x[0] < 48 or 96 <= x[0] < 120], [0, 2, 3, 2, 4, 2], .5, 50, .46, 1.1), -6, -.32, .28)
    u.tr(46, u.arp([x for x in A if x[0] >= 24], [0, 1, 2, 3, 4, 3], .5, 57, .4, 1.3), -8, .34, .45)
    u.tr(49, u.pad([x for x in A if x[0] >= 24], 54, .36), -11, .05, .5); u.tr(52, u.pad([x for x in A if 72 <= x[0] < 96 or x[0] >= 144], 57, .28), -17, 0, .6)
    u.tr(43, u.bas(A, ((0, 0, 2.7),), 31, .4), -9, 0, .22); u.tr(45, u.bas(A, ((0, 0, .6), (2, 1, .5)), 38, .42), -10, .12, .3)
    u.tr(0, [(t + x, 64, .3, v) for t, d, q in A if t >= 48 and not 96 <= t < 120 for x, v in ((0, .34), (2, .2), (2.5, .16))], -17, -.1, .3, dr=True)
    u.tr(47, [(t, N('A2') if CH(q)[1] in (9, 4, 6) else N('D3') if CH(q)[1] in (2, 11, 7) else N('C3'), 1.2, .3) for i, (t, d, q) in enumerate(A) if 48 <= t < 96 and i % 4 == 0], -15, 0, .5)
    u.tr(9, [(t, p, 1.4, .24) for i, (t, d, q) in enumerate(A) if i % 8 == 0 for p in voic(q, 79)[:1]], -20, .35, .6)
    return mix(u, sala='plener', wet=.95)
