"""3.38.0: Korytarz pociągu"""
from silnik import *
from utwory1 import M, motyw, mix

@motyw
def korytarz():
    """przedwojenne tango na wagon restauracyjny za ścianą: bandoneon i skrzypce na zmianę, fortepian w równych krokach, kontrabas (kompozycja własna)"""
    a = 'Am Am Dm6 E7b9 Am F7 Bm7b5:2 E7b9:2 Am:2 E7:2 '; a2 = 'Am A7b9 Dm Dm6 Am E7b9 Am Am '; b = 'C G7 G7 C A7 Dm F:2 F#dim7:2 E7 '; c = 'Dm Am E7b9 Am Dm Am B7 E7b9 '
    u = U(114, 40, 4, seed=83, hum=.012); A = u.ak(a + a2 + b + c + a2)
    ma = 'E5:1.5 D#5:.5 E5:1 C5:1 | A4:3 -:1 | -:.5 F5:.5 E5:.5 D5:.5 F5:1 A5:1 | F5:1.5 E5:.5 D5:1 G#4:1 | A4:.5 B4:.5 C5:.5 E5:.5 A5:2 | A5:1 F5:.5 Eb5:.5 C5:2 | D5:1 F5:1 E5:1 G#4:1 | A4:2 B4:1 D5:1 | '
    ma2 = 'E5:1.5 D#5:.5 E5:1 A5:1 | G5:1.5 E5:.5 C#5:1 Bb4:1 | A4:.5 D5:.5 F5:1 E5:.5 D5:.5 F5:1 | B5:1.5 A5:.5 F5:2 | E5:.5 A5:.5 C6:1 B5:.5 A5:.5 E5:1 | F5:1 D5:1 B4:1 G#4:1 | A4:1 C5:.5 E5:.5 A5:2 | A4:1 -:3 | '
    mb = 'G4:1 C5:.5 D5:.5 E5:2 | F5:1.5 E5:.5 D5:2 | B4:.5 D5:.5 F5:.5 A5:.5 G5:2 | E5:3 -:1 | C#5:.5 E5:.5 G5:1 Bb5:1 A5:1 | F5:2.5 E5:.5 D5:1 | C5:1 F5:1 Eb5:1 A4:1 | G#4:1 B4:1 E5:1 -:1 | '
    mc = 'A5:1.5 F5:.5 D5:1 F5:1 | E5:1.5 C5:.5 A4:2 | G#4:.5 B4:.5 D5:.5 F5:.5 E5:1 D5:1 | C5:3 -:1 | D5:.5 F5:.5 A5:1 D6:1 A5:1 | C6:1.5 B5:.5 A5:1 E5:1 | D#5:1 F#5:1 A5:1 F#5:1 | E5:1 F5:.5 E5:.5 D5:.5 B4:.5 G#4:1 | '
    # drugi głos: tercje i seksty w ostatniej części, dopowiedzenia skrzypiec w pierwszej
    k1 = '-:4 | -:1 C5:.5 D5:.5 E5:1 C5:1 | -:4 | -:4 | -:4 | -:2 A5:1 G5:1 | -:4 | -:2 G#5:1 B5:1 | '
    h2 = 'C5:1.5 B4:.5 C5:1 E5:1 | E5:1.5 C#5:.5 A4:1 G4:1 | F4:.5 A4:.5 D5:1 C5:.5 A4:.5 D5:1 | F5:1.5 F5:.5 D5:2 | C5:.5 E5:.5 A5:1 G5:.5 E5:.5 C5:1 | D5:1 B4:1 G#4:1 E4:1 | E4:1 A4:.5 C5:.5 E5:2 | E4:1 -:3 | '
    eb = dict(lp=5200, hp=150); es = dict(lp=6200, hp=180)
    u.tr(23, u.mel(ma + ma2, 0, .54, .90), 0, -.14, .34, eq=eb); u.tr(23, u.mel(mc, 0, .52, .92, 96), 0, -.14, .34, eq=eb); u.tr(23, u.mel(ma2, 0, .50, .90, 128), -2, -.14, .34, eq=eb)
    u.tr(40, u.mel(mb, 0, .52, 1.0, 64), 0, .16, .44, eq=es); u.tr(40, u.mel(k1, 0, .34, 1.0), -7, .2, .46, eq=es); u.tr(40, u.mel(h2, 0, .44, 1.0, 128), -4, .2, .46, eq=es)
    krok = [(t + x, p, .30, (.46 if x == 0 else .30 if x % 2 else .40)) for t, d, q in A if not 64 <= t < 96 for x in range(int(d)) for p in voic(q, 52, 4)]
    syn = [(t + x, p, l, v) for t, d, q in A if 64 <= t < 96 for x, l, v in (((0, .9, .44), (1.5, .4, .34), (3, .7, .40)) if d == 4 else ((0, .8, .42), (1.5, .3, .30))) for p in voic(q, 53, 4)]
    u.tr(0, krok + syn, -6, -.28, .24, eq=dict(hp=120, lp=6000))
    u.tr(32, u.bas(A, ((0, 0, .85), (2, 1, .8)), 28, .62), -4, .04, .14, eq=dict(lp=3000, hp=42)); u.tr(32, [(i * 4 + 3.5, 28 + (9 - 28) % 12 - (1 if i % 2 else 0), .4, .32) for i in range(39) if i % 4 in (1, 3)], -9, .04, .14, eq=dict(lp=2600, hp=42))
    u.tr(48, u.pad([x for x in A if 64 <= x[0] < 128], 55, .32), -13, .05, .5); u.tr(48, u.pad([x for x in A if x[0] >= 128], 57, .30), -14, .05, .5)
    # pizzicato skrzypiec w części środkowej, w rytmie kół na złączach
    u.tr(45, [(t + x, p, .3, .34) for t, d, q in A if 96 <= t < 128 for x in ((.5, 1, 2.5, 3) if d == 4 else (.5, 1)) for p in voic(q, 60, 3)[-2:]], -9, .3, .34)
    return mix(u, sala='pokoj', wet=1.0)
