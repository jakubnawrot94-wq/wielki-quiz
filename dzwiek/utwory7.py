"""3.39.0: Jezioro o północy, Spadające gwiazdy, Stary Las"""
from silnik import *
from utwory1 import M, motyw, mix

@motyw
def jezioro():
    """nokturn nad wodą: wiolonczela, klarnet, rozłożone akordy fortepianu jak drobna fala, krople wibrafonu (kompozycja własna)"""
    A_ = 'Dadd9 Bm7 Gmaj7 A7sus4 F#m7 Bm7 Em9 A7 '; B_ = 'Gmaj7 F#m7 Em7 Bm7 Gmaj7 Gm6 Dadd9 A7sus4 '; C_ = 'Gmaj7 A7 F#m7 Bm7 Em7 Gm6 Dadd9 Dadd9 '
    u = U(64, 32, 3, seed=91, hum=.016); A = u.ak(A_ + B_ + A_ + C_)
    ma = 'A3:2 D4:1 | F#4:2 D4:1 | B3:1.5 D4:.5 F#4:1 | E4:3 | C#4:1 E4:1 A4:1 | F#4:2 D4:1 | G4:1 F#4:1 E4:1 | C#4:2 -:1 | '
    mb = 'D5:2 B4:1 | A4:2 C#5:1 | B4:1 G4:1 E4:1 | F#4:2 A4:1 | B4:1 D5:1 F#5:1 | E5:2 D5:1 | A4:2 F#4:1 | E4:3 | '
    mc = 'D4:1 F#4:1 B4:1 | A4:1.5 G4:.5 E4:1 | C#4:1 E4:1 A4:1 | F#4:2 D4:1 | E4:1 G4:1 B4:1 | Bb4:2 G4:1 | F#4:1 E4:1 D4:1 | A3:3 | '
    k = '-:3 | -:1 D5:1 F#5:1 | -:3 | -:1 D5:1 E5:1 | -:3 | -:1 A5:1 F#5:1 | -:3 | -:1 G5:1 E5:1 | '
    u.tr(42, u.mel(ma, 0, .54, 1.0) + u.mel(ma, 0, .50, 1.0, 48) + u.mel(mc, 0, .56, 1.0, 72), 0, -.12, .46, eq=dict(lp=5200, hp=70)); u.tr(71, u.mel(mb, 0, .46, 1.0, 24), -1, .14, .48); u.tr(73, u.mel(k, 0, .34, 1.0, 48), -8, .26, .55)
    u.tr(0, u.arp(A, (0, 2, 4, 6, 4, 2), .5, 45, .34, 1.4, .08, 8), -6, -.05, .40, eq=dict(lp=4600, hp=60)); u.tr(43, u.bas(A, ((0, 0, 99),), 28, .42), -10, 0, .3, eq=dict(lp=1800, hp=36))
    r = u.R; kr = [(t + r.choice((.5, 1, 1.5, 2, 2.5)), r.choice(voic(q, 74, 6)), 2.2, r.uniform(.26, .42)) for i, (t, d, q) in enumerate(A) if i % 2 == 1 or i >= 16]
    u.tr(11, kr, -9, .34, .6); u.tr(49, u.pad(A, 50, .30, 4), -13, .02, .55); u.tr(46, [(t + j * .09, p, 2.4, .40) for i, (t, d, q) in enumerate(A) if i % 8 == 0 for j, p in enumerate(voic(q, 50, 8))], -8, -.3, .5)
    return mix(u, sala='hala', wet=1.0)

@motyw
def meteory():
    """noc na łące: flet i smyczki, czelesta jak migotanie gwiazd, a co cztery takty harfa spada z góry na dół jak meteor (kompozycja własna)"""
    a = 'Aadd9 F#m7 Dmaj7 E7sus4 Aadd9 C#m7 Dmaj7 E7 '; b = 'F#m7 C#m7 Dmaj7 Aadd9 Bm7 C#m7 Dmaj7 E7sus4 '; c = 'Aadd9 F#m7 Dmaj7 E7 C#m7 F#m7 Bm7:2 E7:2 Aadd9 '
    u = U(72, 24, 4, seed=95, hum=.014); A = u.ak(a + b + c)
    ma = 'E5:3 C#5:1 | A4:2 C#5:2 | F#5:3 D5:1 | B4:3 -:1 | C#5:1 E5:1 A5:2 | G#5:3 E5:1 | F#5:1 A5:1 D5:2 | E5:2 B4:1 -:1 | '
    mb = 'A4:3 C#5:1 | G#4:3 B4:1 | F#4:1 A4:1 D5:2 | C#5:3 -:1 | B4:1 D5:1 F#5:2 | E5:3 C#5:1 | D5:2 F#5:1 A5:1 | B5:2 A5:1 E5:1 | '
    mc = 'E5:3 C#5:1 | A4:2 C#5:2 | F#5:2 A5:2 | G#5:3 -:1 | E5:1 G#5:1 B5:2 | A5:3 F#5:1 | D5:1 F#5:1 E5:1 G#4:1 | A4:3 -:1 | '
    u.tr(73, u.mel(ma, 0, .50, .99) + u.mel(mc, 0, .52, .99, 64), 0, .08, .50); u.tr(48, u.mel(mb, 0, .52, 1.02, 32), 0, -.08, .46); u.tr(48, u.mel(mc, -12, .34, 1.02, 64), -7, -.16, .5)
    u.tr(8, u.arp(A, (0, 3, 5, 2, 4, 6, 3, 5), .5, 69, .30, 1.1, .06, 8), -9, .24, .55); r = u.R
    sp = []
    for i in (3, 7, 11, 15, 19, 22):      # „spadające gwiazdy”: szybki pochód harfy z góry na dół, coraz ciszej
        t0 = i * 4 + 2; q = next(c_ for t, d, c_ in A if t <= t0 < t + d); w = sorted(voic(q, 52, 16), reverse=True); sp += [(t0 + j * .085, p, 1.6, .52 * (1 - j / 26)) for j, p in enumerate(w)]
    u.tr(46, sp, -5, -.30, .6); u.tr(46, [(t + j * .5, p, 1.6, .34) for t, d, q in A for j, p in enumerate(voic(q, 45, 5)) if j * .5 < d], -9, -.34, .45)
    u.tr(49, u.pad(A, 52, .36, 5), -9, 0, .5); u.tr(42, u.bas(A, ((0, 0, 99),), 33, .44), -9, .12, .35); u.tr(14, [(t, voic(q, 81, 1)[0], 3.5, .30) for i, (t, d, q) in enumerate(A) if i % 4 == 0], -14, .3, .7)
    return mix(u, sala='hala', wet=1.05)

@motyw
def starylas():
    """Stary Las: senna, trochę niepokojąca ballada – rożek angielski, klarnet, niskie smyczki pizzicato, cichy chór i miarowy bęben jak kroki po ścieżce (kompozycja własna)"""
    a = 'Dm Dm C Dm Bb C Gm6 A7 '; a2 = 'Dm F C Dm Gm7 Dm Bb A7 '; b = 'Fmaj7 C Dm Am Bb Gm A7sus4 A7 '; c = 'Dm Dm C Dm Bb C A7 Dm '
    u = U(78, 32, 3, seed=97, hum=.015); A = u.ak(a + a2 + b + c)
    ma = 'D4:1.5 E4:.5 F4:1 | A4:2 F4:1 | G4:1.5 E4:.5 C4:1 | D4:3 | D4:1 F4:1 Bb4:1 | C5:1.5 Bb4:.5 G4:1 | Bb4:1 G4:1 E4:1 | A4:2 C#4:1 | '
    ma2 = 'D4:1.5 E4:.5 F4:1 | A4:1 C5:2 | G4:1.5 A4:.5 E4:1 | F4:1 D4:2 | G4:1 Bb4:1 D5:1 | A4:2 F4:1 | F4:1 D4:1 Bb3:1 | C#4:1 E4:1 A4:1 | '
    mb = 'C5:2 A4:1 | G4:1 C5:1 E5:1 | D5:2 A4:1 | C5:1 B4:1 A4:1 | D5:2 F5:1 | D5:1 Bb4:1 G4:1 | A4:1 D5:1 E5:1 | E5:1 C#5:1 A4:1 | '
    mc = 'D4:1.5 E4:.5 F4:1 | A4:2 F4:1 | G4:1.5 E4:.5 C4:1 | D4:3 | D4:1 F4:1 Bb4:1 | C5:1.5 Bb4:.5 G4:1 | G4:1 E4:1 C#4:1 | D4:3 | '
    od = '-:3 | -:1 D4:1 A3:1 | -:3 | -:1 A3:.5 C4:.5 D4:1 | -:3 | -:3 | -:3 | -:1 G3:1 E3:1 | '
    u.tr(69, u.mel(ma + ma2, 0, .52, .98) + u.mel(mc, 0, .54, .98, 72), 0, -.10, .46); u.tr(71, u.mel(mb, 0, .48, .98, 48), 0, .14, .46); u.tr(71, u.mel(od, 0, .36, .98, 0) + u.mel(od, 0, .36, .98, 72), -7, .24, .5)
    u.tr(45, [(t + x, p, .5, v) for t, d, q in A for x, k, v in ((0, 0, .60), (1, 1, .40), (1.5, 2, .34), (2, 1, .44), (2.5, 2, .30)) for p in [voic(q, 45, 3)[k]]], -5, -.24, .36); u.tr(43, u.bas(A, ((0, 0, 2.8),), 28, .46), -8, .05, .3, eq=dict(lp=1600, hp=34))
    u.tr(46, u.arp([x for x in A if 48 <= x[0] < 72], (0, 2, 4, 5, 4, 2), .5, 52, .40, 1.6, .08, 6), -7, -.3, .5); u.tr(48, u.pad(A, 50, .32, 4), -11, .04, .5); u.tr(53, u.pad([x for x in A if x[0] >= 48], 57, .30, 3), -14, 0, .7)
    u.tr(70, u.mel(ma2, -12, .30, .96, 24), -11, .3, .4); u.tr(48, [(b_ * 3 + i, 41, .8, v) for b_ in range(32) for i, v in ((0, .42), (2, .24))], -15, 0, .5, dr=True, eq=dict(lp=900))
    return mix(u, sala='hala', wet=1.1)
