"""3.40.0: Stacyjka w lesie"""
from silnik import *
from utwory1 import M, motyw, mix

@motyw
def peron():
    """zimowa noc na małej stacji: nostalgiczny walc – fortepian, skrzypce i wiolonczela, w środku harmonijka jak wspomnienie, czelesta mruga jak gwiazdy (kompozycja własna)"""
    a = 'Fmaj7 Am7 Bbmaj7 C7sus4 Fmaj7 Dm7 Gm9 C7 '; b = 'Dm7 Am7 Bbmaj7 Fadd9 Gm7 Bbm6 Fadd9 C7sus4 '; c = 'Bbmaj7 C7 Am7 Dm7 Gm7 Bbm6 Fadd9 Fadd9 '
    u = U(80, 40, 3, seed=101, hum=.018); A = u.ak(a + a + b + b + c)
    ma = 'C5:2 A4:1 | G4:2 E4:1 | F4:1 A4:1 D5:1 | C5:3 | A4:1 C5:1 F5:1 | E5:2 D5:1 | Bb4:1 A4:1 G4:1 | G4:2 -:1 | '
    ma2 = 'C5:2 A4:1 | G4:1 C5:1 E5:1 | D5:2 F5:1 | C5:3 | A4:1 C5:1 F5:1 | A5:2 F5:1 | D5:1 C5:1 Bb4:1 | G4:3 | '
    mb = 'A5:1.5 G5:.5 F5:1 | E5:2 C5:1 | D5:1 F5:1 Bb5:1 | A5:3 | G5:1.5 F5:.5 D5:1 | Db5:1 F5:1 G5:1 | F5:1 C5:1 A4:1 | G4:2 C5:1 | '
    mb2 = 'A5:1.5 G5:.5 F5:1 | E5:1 G5:1 C6:1 | Bb5:1 A5:1 F5:1 | A5:2 G5:1 | F5:1 D5:1 Bb4:1 | Db5:1 G5:2 | F5:1 A4:1 C5:1 | C5:3 | '
    mc = 'D5:1 F5:1 A5:1 | G5:2 E5:1 | C5:1 E5:1 G5:1 | F5:2 D5:1 | Bb4:1 D5:1 F5:1 | Db5:1 Bb4:1 G4:1 | A4:1 G4:1 F4:1 | F4:3 | '
    kn = '-:3 | -:1 C4:1 E4:1 | -:3 | -:1 Bb3:1 G3:1 | -:3 | -:1 F4:1 A4:1 | -:3 | -:1 E4:1 Bb3:1 | '
    r = u.R
    lh = [(t + x, p, l, v) for t, d, q in A for x, ks, l, v in ((0, (0,), 2.7, .42), (1, (2, 3), .9, .27), (2, (2, 4), .9, .24)) for k in ks for p in [voic(q, 41, 6)[k]]]      # lewa ręka: bas i dwa ciche akordy
    u.tr(0, lh, -7, -.12, .36, eq=dict(lp=4200, hp=45)); u.tr(0, u.mel(ma, 0, .50, 1.0) + u.mel(mc, 0, .48, 1.0, 96), -2, .06, .42, eq=dict(lp=6500, hp=90))
    u.tr(40, u.mel(ma2, 0, .46, 1.03, 24) + u.mel(mb2, 0, .52, 1.03, 72), -2, .16, .52, eq=dict(lp=6800, hp=150)); u.tr(42, u.mel(kn, 0, .42, 1.0, 24) + u.mel(kn, 0, .46, 1.0, 72) + u.mel(mc, -12, .40, 1.02, 96), -4, -.20, .46, eq=dict(lp=5000, hp=65))
    u.tr(22, u.mel(mb, -12, .42, .98, 48), -6, -.04, .60, eq=dict(lp=4300, hp=220))      # harmonijka
    u.tr(8, [(t + r.choice((.5, 1, 1.5, 2, 2.5)), r.choice(voic(q, 79, 6)), 1.6, r.uniform(.20, .38)) for i, (t, d, q) in enumerate(A) for _ in range(1 + (i % 4 == 3)) if i % 2 == 1 or i >= 16], -9, .32, .66)
    u.tr(49, u.pad(A, 53, .30, 5), -12, 0, .55); u.tr(43, u.bas(A, ((0, 0, 2.6),), 29, .36), -12, .04, .3, eq=dict(lp=1500, hp=36)); u.tr(14, [(t, voic(q, 77, 1)[0], 3.5, .24) for i, (t, d, q) in enumerate(A) if i % 8 == 0], -15, -.3, .7)
    u.tr(48, u.pad([x for x in A if x[0] >= 72], 57, .34, 4), -11, .1, .5)
    return mix(u, sala='hala', wet=1.05)
