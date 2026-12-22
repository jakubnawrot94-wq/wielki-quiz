"""3.41.0: dwie pustki pod gwiazdami – pustynia (wydmy) i tundra"""
from silnik import *
from utwory1 import M, motyw, mix

@motyw
def wydmy():
    """noc na pustyni: rożek (jak duduk), lutnia z gitary, cymbały jak gwiazdy, miękki bęben obręczowy w kroku karawany (skala hidżaz, kompozycja własna)"""
    a = 'D D Ebmaj7 D Gm Cm Ebmaj7 D '; b = 'Gm Gm Cm Gm Bb Cm Ebmaj7 D '; c = 'D Cm Gm D Cm Ebmaj7 D D '
    u = U(68, 32, 4, seed=111, hum=.018); A = u.ak(a + a + b + c)
    ma = 'D4:3 -:1 | A4:1.5 Bb4:.5 A4:1 G4:1 | G4:2.5 F#4:.5 Eb4:1 | D4:3 -:1 | G4:1 A4:1 Bb4:2 | C5:1.5 Bb4:.5 G4:2 | Bb4:1 A4:.5 G4:.5 Eb4:2 | F#4:1 D4:2 -:1 | '
    ma2 = 'A4:3 -:1 | D5:1.5 C5:.5 Bb4:1 A4:1 | Bb4:2.5 A4:.5 G4:1 | A4:3 -:1 | D5:1 C5:1 Bb4:2 | C5:1.5 D5:.5 Eb5:2 | D5:1 C5:.5 Bb4:.5 G4:2 | A4:1 F#4:2 -:1 | '
    mb = 'D5:3 C5:.5 Bb4:.5 | Bb4:2 A4:1 G4:1 | C5:1.5 D5:.5 Eb5:2 | D5:3 -:1 | F5:1.5 Eb5:.5 D5:2 | Eb5:1 D5:1 C5:2 | Bb4:1 C5:.5 Bb4:.5 G4:2 | A4:3 -:1 | '
    mc = 'A4:1.5 Bb4:.5 A4:2 | G4:1 Eb4:1 C4:2 | D4:1 G4:1 Bb4:2 | A4:3 -:1 | G4:1 C5:1 Eb5:2 | D5:1 Bb4:1 G4:2 | F#4:1.5 Eb4:.5 D4:2 | D4:3 -:1 | '
    u.tr(69, u.mel(ma, 0, .52, .98) + u.mel(mc, 0, .52, .98, 96), 0, -.08, .56, eq=dict(lp=4600, hp=120)); u.tr(77, u.mel(mb, 0, .42, .98, 64), -3, .14, .66, eq=dict(lp=5200, hp=200)); u.tr(24, u.mel(ma2, 0, .54, 1.0, 32) + u.mel(mc, 0, .34, 1.0, 96), 0, -.20, .42)
    u.tr(24, [(t + x, p, l, v) for t, d, q in A for x, k, l, v in ((0, 0, 1.6, .50), (1, 2, .8, .30), (1.5, 3, .8, .26), (2.5, 2, .8, .32), (3, 4, .9, .28)) for p in [voic(q, 41, 6)[k]]], -5, .22, .38, eq=dict(lp=4200, hp=60))
    r = u.R; u.tr(15, [(t + r.choice((.5, 1.5, 2.5, 3)), r.choice(voic(q, 74, 5)), 1.6, r.uniform(.22, .40)) for i, (t, d, q) in enumerate(A) if i % 2 == 1 or 16 <= i < 24], -9, .34, .66); u.tr(14, [(t, voic(q, 74, 1)[0], 3.5, .24) for i, (t, d, q) in enumerate(A) if i % 8 == 0], -15, -.3, .7)
    u.tr(48, u.pad(A, 50, .34, 4), -10, 0, .56); u.tr(43, u.bas(A, ((0, 0, 3.6),), 26, .42), -9, .04, .3, eq=dict(lp=1400, hp=34))
    B = lambda bb, g: [(bb * 4 + x, n, .5, v * g) for x, n, v in ((0, 64, .52), (1, 62, .26), (1.5, 62, .20), (2, 64, .40), (3, 62, .28), (3.5, 63, .16))]
    u.tr(48, sum((B(k, .75 if k < 8 else 1.) for k in range(4, 30)), []), -13, -.05, .5, dr=True, eq=dict(lp=2600, hp=50))
    return mix(u, sala='hala', wet=1.1)

@motyw
def tundra():
    """zimna pustka: pojedyncze dźwięki fortepianu z dużą ciszą, wiolonczela, daleki chór i smyczki jak zorza, dzwonki jak iskry na śniegu (kompozycja własna)"""
    a = 'Em9 Cmaj7 Gadd9 Dadd9 Em9 Cmaj7 Am9 Bm7 '; b = 'Cmaj7 Gadd9 Am9 Em7 Cmaj7 Dadd9 Bm7 Em9 '; c = 'Cmaj7 Dadd9 Em9 Gadd9 Am9 Bm7 Em9 Em9 '
    u = U(60, 24, 4, seed=117, hum=.020); A = u.ak(a + b + c)
    ma = 'B4:2.5 -:1.5 | E5:1 D5:.5 B4:2.5 | A4:1 B4:3 | -:1 F#4:1 A4:2 | G4:1 B4:3 | E5:1.5 G5:.5 E5:2 | C5:1 B4:.5 A4:2.5 | F#4:1 D4:3 | '
    mb = 'G4:2 E4:2 | D4:2 B4:2 | C5:3 B4:1 | B4:2 G4:2 | E4:2 G4:2 | A4:3 F#4:1 | D4:2 F#4:2 | E4:4 | '
    mc = 'E5:1 G5:3 | F#5:1 A5:.5 F#5:2.5 | G5:1.5 F#5:.5 E5:2 | D5:1 B4:3 | C5:1 E5:3 | D5:1 F#5:.5 D5:2.5 | B4:1 G4:3 | E4:4 | '
    u.tr(0, u.mel(ma, 0, .46, 1.15) + u.mel(mc, 0, .46, 1.15, 64), 0, .04, .62, eq=dict(lp=5600, hp=70)); u.tr(0, [(t + x, voic(q, 45, 6)[k], 3.4 - x, v) for t, d, q in A for x, k, v in ((0, 0, .40), (1.5, 2, .24), (2, 3, .22), (3, 4, .20))], -6, -.10, .56, eq=dict(lp=3600, hp=50))
    u.tr(42, u.mel(mb, -12, .50, 1.04, 32), -1, -.16, .54, eq=dict(lp=4600, hp=60)); u.tr(40, u.mel(mc, 0, .26, 1.03, 64), -10, .24, .66, eq=dict(lp=5200, hp=200))
    u.tr(53, u.pad([x for x in A if x[0] >= 32], 60, .34, 4), -12, 0, .8); u.tr(49, u.pad(A, 52, .34, 5), -9, .02, .66); u.tr(89, u.pad(A, 57, .30, 3), -14, -.02, .7)
    r = u.R; u.tr(9, [(t + r.choice((.5, 1, 1.75, 2.5, 3.25)), r.choice(voic(q, 83, 6)), 1.4, r.uniform(.16, .32)) for i, (t, d, q) in enumerate(A) for _ in range(1 + (i % 3 == 0))], -11, .36, .8); u.tr(46, [(t + j * .22, p, 2.6, .30) for i, (t, d, q) in enumerate(A) if i % 4 == 0 for j, p in enumerate(voic(q, 52, 7))], -10, -.34, .6)
    u.tr(43, u.bas(A, ((0, 0, 3.8),), 28, .36), -11, .03, .3, eq=dict(lp=1200, hp=32))
    return mix(u, sala='hala', wet=1.25)
