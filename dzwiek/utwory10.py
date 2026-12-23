"""3.44.0: Stary Las nocą"""
from silnik import *
from utwory1 import M, motyw, mix

@motyw
def starylasnoc():
    """Stary Las nocą: nokturn w rytmie powolnych kroków – harfa i czelesta jak migotanie gwiazd, nisko grający flet i klarnet, a w środku fagot z kontrabasem, które „idą” jak drzewa (kompozycja własna)"""
    a = 'Dm9 Bbmaj7 Gm7 A7sus4 Dm9 Fmaj7 Gm6 A7 '; b = 'Dm Gm Dm A7 Bb Gm A7sus4 A7 '; c = 'Bbmaj7 C Am7 Dm9 Gm7 C Fmaj7 A7 '; d = 'Dm9 Bbmaj7 Gm7 Am7 Bbmaj7 Gm6 A7sus4 Dm '
    u = U(66, 32, 3, seed=103, hum=.016); A = u.ak(a + b + c + d)
    ma = 'A4:2 F4:1 | D4:2 E4:1 | F4:1 Bb4:1 D5:1 | E4:3 | A4:2 C5:1 | E5:2 C5:1 | D5:1 Bb4:1 G4:1 | A4:2 -:1 | '
    mb = 'D3:1 -:.5 D3:.5 F3:1 | G3:1 -:.5 Bb3:.5 G3:1 | A3:1 -:.5 F3:.5 D3:1 | E3:1.5 C#3:.5 A2:1 | D3:1 -:.5 F3:.5 Bb3:1 | G3:1 -:.5 D3:.5 Bb2:1 | A2:1 D3:1 E3:1 | C#3:2 -:1 | '
    mc = 'D5:2 F5:1 | E5:1 G5:1 C5:1 | E5:2 C5:1 | A4:2 D5:1 | Bb4:1 D5:1 F5:1 | E5:1.5 D5:.5 C5:1 | A4:1 C5:1 F5:1 | E5:2 C#5:1 | '
    md = 'A4:2 F4:1 | D4:2 E4:1 | F4:1 Bb4:1 D5:1 | C5:2 A4:1 | D5:1 F5:1 D5:1 | Bb4:1 G4:1 E4:1 | D4:1 E4:1 A4:1 | D4:3 | '
    k = '-:3 | -:1 F5:.5 A5:.5 D6:1 | -:3 | -:1 E5:.5 A5:.5 D6:1 | -:3 | -:1 A5:.5 C6:.5 E6:1 | -:3 | -:1.5 C#6:.5 A5:1 | '
    u.tr(73, u.mel(ma, 0, .46, 1.0) + u.mel(md, 0, .48, 1.0, 72), 0, -.10, .54); u.tr(71, u.mel(mc, 0, .46, 1.0, 48), 0, .12, .52); u.tr(42, u.mel(mc, -12, .36, 1.02, 48) + u.mel(md, -12, .34, 1.02, 72), -7, -.18, .5, eq=dict(lp=4200, hp=70))
    u.tr(70, u.mel(mb, 0, .50, .92, 24), -2, .10, .42); u.tr(43, u.mel(mb, -12, .46, .7, 24), -7, -.06, .30, eq=dict(lp=1500, hp=34))
    u.tr(8, u.mel(k, 0, .32, 1.0, 0) + u.mel(k, 0, .32, 1.0, 72) + u.mel(k, -12, .22, 1.0, 24), -8, .30, .68)
    u.tr(46, u.arp([x for x in A if not 24 <= x[0] < 48], (0, 2, 4, 6, 5, 3), .5, 48, .40, 1.8, .09, 8) + [(t, p, 2.4, .38) for t, d_, q in A if 24 <= t < 48 for p in voic(q, 50, 3)], -5, -.28, .52)
    u.tr(43, u.bas([x for x in A if not 24 <= x[0] < 48], ((0, 0, 2.8),), 28, .42), -9, .04, .3, eq=dict(lp=1500, hp=34)); u.tr(49, u.pad(A, 50, .32, 4), -10, .03, .58); u.tr(53, u.pad([x for x in A if x[0] >= 48 or x[0] < 12], 57, .28, 3), -14, 0, .75)
    u.tr(48, [(24 + b_ * 3 + i, 41, 1.0, v) for b_ in range(8) for i, v in ((0, .46), (1.5, .24))], -13, 0, .5, dr=True, eq=dict(lp=700))
    return mix(u, sala='hala', wet=1.15)
