"""Muzyka motywów, część 1: stoły, pory roku, święta. Melodie własne; klasyka z domeny publicznej: Bach (Biblioteka), Satie (Szaruga), kolędy."""
from silnik import *
M = {}
def motyw(f): M[f.__name__] = f; return f
def mix(u, **k): return u, k

@motyw
def wood():
    u = U(88, 24, seed=3); A = u.ak('G D/F# Em C G D C D G D/F# Em C G D Am:2 D:2 G Em C G D Em C Am D')
    u.tr(24, u.arp(A, [0, 2, 1, 3, 2, 1, 3, 2], .5, 50, .45), -5, -.25, .25)
    u.tr(0, u.mel('B4:1.5 A4:.5 G4:1 D4:1 | F#4:1.5 G4:.5 A4:2 | G4:1 B4:1 E5:1 D5:1 | C5:1 B4:.5 A4:.5 G4:2 | B4:1.5 A4:.5 G4:1 D5:1 | D5:1 C5:.5 B4:.5 A4:2 | E4:1 G4:1 C5:1 B4:.5 A4:.5 | A4:1 B4:1 A4:2 | '
        'B4:1.5 A4:.5 G4:1 D4:1 | F#4:1.5 G4:.5 A4:2 | G4:1 B4:1 E5:1 F#5:1 | G5:1.5 E5:.5 D5:2 | B4:1 D5:1 G5:1 F#5:.5 E5:.5 | D5:1.5 B4:.5 A4:2 | C5:1 B4:.5 A4:.5 A4:1 F#4:1 | G4:3 -:1 | '
        'E4:.5 G4:.5 B4:1 B4:1 A4:1 | G4:1.5 E4:.5 C5:2 | B4:.5 A4:.5 G4:1 D5:1 B4:1 | A4:3 -:1 | E4:.5 G4:.5 B4:1 E5:1 D5:1 | C5:1.5 B4:.5 G4:2 | A4:1 C5:1 E5:1 D5:.5 C5:.5 | B4:1 A4:1 F#4:1 A4:1 |', v=.5), 0, .1, .3)
    u.tr(32, u.bas(A, ((0, 0, 1.9), (2, 1, 1.5)), 31, .6), -6, 0, .08); u.tr(49, u.pad(A[17:], 55, .35), -14, .2, .5)
    return mix(u, sala='salon', wet=.8)

@motyw
def felt():
    u = U(104, 24, swing=.32, seed=5); A = u.ak('Fmaj7 Dm7 Gm7 C9 Fmaj7 Dm7 Gm7:2 C9:2 Fmaj7 Fmaj7 Dm7 Gm7 C9 Am7 D7b9 Gm7:2 C9:2 F6 Bbmaj7 Bbm6 Am7 D7 Gm7 C9 Fmaj7:2 D7b9:2 Gm7:2 C9:2')
    u.tr(32, u.walk(A, 29, .62), -5, 0, .08)
    cmp = [(t + a, p, .5 if a else 1.4, .42) for t, d, c in A for a in ((0, 2.5) if d == 4 else (0,)) for p in voic(c, 56)]; u.tr(4, cmp, -8, -.3, .25)
    u.tr(11, u.mel('-:1 A4:.5 C5:.5 E5:1 C5:.5 D5:.5 | F5:1.5 E5:.5 C5:1 A4:1 | Bb4:.5 D5:.5 F5:1 A5:1 F5:1 | E5:1.5 D5:.5 Bb4:2 | -:1 A4:.5 C5:.5 E5:1 G5:1 | F5:1 D5:.5 C5:.5 A4:2 | Bb4:.5 A4:.5 G4:1 E5:1 D5:1 | C5:3 -:1 | '
        '-:1 C5:.5 E5:.5 G5:1 E5:1 | F5:1.5 D5:.5 A4:2 | Bb4:1 D5:.5 F5:.5 A5:1 G5:1 | E5:1 C5:1 Bb4:2 | G5:1.5 E5:.5 C5:1 E5:1 | Eb5:1 C5:.5 A4:.5 F#4:2 | G4:.5 Bb4:.5 D5:1 C5:.5 Bb4:.5 E4:1 | F4:3 -:1 | '
        'D5:1.5 C5:.5 A4:1 F4:1 | G4:1 Bb4:1 Db5:2 | C5:1.5 E5:.5 G5:1 E5:1 | F#5:1 D5:1 C5:2 | Bb4:1 D5:1 F5:1 G5:.5 F5:.5 | E5:1 D5:.5 Bb4:.5 G4:2 | A4:1 C5:1 Eb5:1 C5:1 | Bb4:1 G4:1 E4:2 |', v=.5), 0, .25, .35)
    u.tr(40, u.per('x.xxx.xx', 51, .5, .34) + u.per('..x...x.', 44, .5, .4) + u.per('x...x...', 35, .5, .22), -13, .1, .12, dr=True)
    return mix(u, sala='salon', wet=.8)

@motyw
def biblioteka():
    """J. S. Bach – Preludium C-dur BWV 846 (takty 1–19)"""
    T = '''C4 E4 G4 C5 E5;C4 D4 A4 D5 F5;B3 D4 G4 D5 F5;C4 E4 G4 C5 E5;C4 E4 A4 E5 A5;C4 D4 F#4 A4 D5;B3 D4 G4 D5 G5;B3 C4 E4 G4 C5;A3 C4 E4 G4 C5;D3 A3 D4 F#4 C5;G3 B3 D4 G4 B4;G3 Bb3 E4 G4 C#5;F3 A3 D4 A4 D5;F3 Ab3 D4 F4 B4;E3 G3 C4 G4 C5;E3 F3 A3 C4 F4;D3 F3 A3 C4 F4;G2 D3 G3 B3 F4;C3 E3 G3 C4 E4'''.split(';')
    u = U(64, 19, hum=.008); e = []
    for b, r in enumerate(T):
        n = [N(x) for x in r.split()]; dyn = .42 + .1 * np.sin(b / 18 * np.pi) + .03 * np.sin(b * 1.3)
        for h in (0, 2):
            t = b * 4 + h; e += [(t, n[0], 1.9, dyn + .06), (t + .25, n[1], 1.7, dyn)]; e += [(t + .5 + i * .25, n[k], .45, dyn - .02 + .03 * (k == 4)) for i, k in enumerate((2, 3, 4, 2, 3, 4))]
    u.tr(0, e, 0, 0, .35); u.tr(49, [(b * 4, N(r.split()[0]), 4.1, .3) for b, r in enumerate(T)] + [(b * 4, N(r.split()[2]), 4.1, .25) for b, r in enumerate(T)], -15, 0, .5)
    return mix(u, sala='hala', wet=.6)

@motyw
def szachy():
    """namysl: pizzicato jak zegar, wiolonczela i fortepian"""
    u = U(84, 20, seed=9); A = u.ak('Dm Dm/C Bbmaj7 A7 Dm Gm6 A7sus4 A7 Dm F/C Bbmaj7 Gm Em7b5 A7 Dm:2 Gm:2 A7 Bbmaj7 F/A Gm A7')
    u.tr(45, u.arp(A, [0, 2, 1, 2, 3, 2, 1, 2], .5, 50, .5, .3), -5, -.3, .25); u.tr(43, u.bas(A, ((0, 0, 1), (2, 1, 1)), 33, .55), -8, .1, .15)
    u.tr(42, u.mel('D4:3 E4:1 | F4:2 E4:1 D4:1 | D4:1.5 C4:.5 Bb3:2 | A3:3 C#4:1 | D4:2 F4:1 A4:1 | G4:1.5 F4:.5 E4:2 | D4:2 E4:2 | C#4:4 | D4:1 F4:1 A4:2 | C5:1.5 Bb4:.5 A4:2 | Bb4:1 A4:1 F4:1 D4:1 | G4:3 F4:1 | E4:1.5 F4:.5 G4:1 Bb4:1 | A4:2 G4:1 E4:1 | F4:1 E4:1 D4:1 Bb3:1 | A3:4 | -:4 | -:4 | -:4 | -:4 |', v=.5), -1, .2, .4)
    u.tr(0, u.mel('-:4 | -:2 A5:1 D5:1 | -:4 | -:2 G5:1 E5:1 | -:4 | -:2 Bb5:1 D5:1 | -:4 | -:1 A5:.5 G5:.5 E5:1 C#5:1 | -:4 | -:2 A5:1 C6:1 | -:4 | -:2 D5:1 Bb4:1 | -:4 | -:2 C#5:1 E5:1 | -:4 | -:2 C#5:1 E5:1 | D5:1 F5:1 A5:1 F5:1 | E5:1 C5:1 A4:2 | Bb4:1 D5:1 G5:1 F5:1 | E5:1.5 D5:.5 C#5:2 |', v=.45), -4, -.1, .45)
    return mix(u, sala='hala', wet=.6)

@motyw
def steampunk():
    """zegarowy walczyk: pizzicato, fagot, klarnet, tuba, trybiki"""
    u = U(138, 48, 3, seed=4); A = u.ak('Gm Gm D7 Gm Cm Gm A7 D7 Gm Gm D7 Gm Cm Gm D7 Gm Bb F Cm Gm Bb F D7 D7 Gm Cm F Bb Eb Cm D7 Gm Gm Gm D7 Gm Cm Gm A7 D7 Eb Bb Cm Gm Cm D7 Gm D7')
    u.tr(45, [(t + k, p, .3, .5) for t, d, c in A for k in (1, 2) for p in voic(c, 55)], -7, -.35, .2); u.tr(58, u.bas(A, ((0, 0, .8),), 29, .55), -7, 0, .15)
    m = 'D4:1 G4:1 Bb4:1 | A4:1 G4:1 F#4:1 | A4:1.5 C5:.5 A4:1 | G4:2 D4:1 | Eb4:1 G4:1 C5:1 | Bb4:1 A4:1 G4:1 | C#5:1 A4:1 E4:1 | D4:3 | D4:1 G4:1 Bb4:1 | D5:1 C5:1 Bb4:1 | A4:1.5 C5:.5 Eb5:1 | D5:2 Bb4:1 | C5:1 Eb5:1 D5:.5 C5:.5 | Bb4:1 G4:1 D4:1 | F#4:1 A4:1 C5:1 | G4:3 | '
    b = 'F5:1.5 D5:.5 Bb4:1 | C5:2 A4:1 | Eb5:1.5 C5:.5 G4:1 | Bb4:3 | F5:1 D5:1 Bb4:1 | A4:1 C5:1 F5:1 | F#5:1 D5:1 A4:1 | C5:3 | Bb4:1 D5:1 G5:1 | Eb5:2 C5:1 | F5:1 C5:1 A4:1 | D5:3 | G5:1 Eb5:1 Bb4:1 | C5:1 Eb5:1 G5:1 | F#5:1 D5:1 C5:1 | Bb4:3 | '
    c = 'D4:1 G4:1 Bb4:1 | A4:1 G4:1 F#4:1 | A4:1.5 C5:.5 A4:1 | G4:2 D4:1 | Eb4:1 G4:1 C5:1 | Bb4:1 A4:1 G4:1 | C#5:1 A4:1 E4:1 | D4:3 | G4:1 Bb4:1 Eb5:1 | D5:2 F4:1 | G4:1 C5:1 Eb5:1 | D5:1 Bb4:1 G4:1 | Eb5:1 C5:1 G4:1 | F#4:1 A4:1 D5:1 | G4:3 | F#4:1 A4:1 C5:1 |'
    u.tr(70, u.mel(m, -12, .6, .7), -1, .15, .25); u.tr(71, u.mel(b, 0, .55, .85, start=48), 0, -.15, .3); u.tr(71, u.mel(c, 0, .55, .7, start=96), 0, -.15, .3); u.tr(70, u.mel(c, -12, .5, .7, start=96), -4, .2, .25)
    u.tr(0, u.per('x.o.o.', 76, .5, .4) + u.per('..o.o.', 77, .5, .4), -14, .3, .2, dr=True); u.tr(9, u.arp(A[16:32], [None, None, 0, None, 2, None], .5, 79, .3), -14, .3, .4)
    return mix(u, sala='salon', wet=.8)

@motyw
def teleturniej():
    u = U(116, 28, seed=6); A = u.ak('Cm Cm Ab Bb Cm Cm Fm G7 Cm Cm Ab Bb Eb Bb Ab:2 G7:2 Cm Eb Bb Ab Eb Fm Cm Ab G7 Cm Ab Fm G7')
    u.sy(bas_an, u.bas(A, ((0, 0, .4), (.75, 0, .2), (1.5, 2, .3), (2, 0, .4), (2.75, 1, .3), (3.5, 2, .3)), 34, .8), -5, 0, .05, cut=420)
    u.tr(45, u.arp(A, [0, 2, 1, 2, 0, 2, 1, 3], .5, 60, .5, .25), -7, -.35, .2); u.tr(13, u.mel('-:4 | G5:.5 Eb5:.5 C5:1 -:2 | -:4 | F5:.5 D5:.5 Bb4:1 -:2 | -:4 | G5:.5 Eb5:.5 C5:1 -:2 | Ab5:.5 G5:.5 F5:1 Eb5:1 C5:1 | B4:1 D5:1 G5:2 | -:4 | G5:.5 Eb5:.5 C5:1 -:2 | Eb5:1 C5:1 Ab4:2 | F5:.5 D5:.5 Bb4:1 D5:1 F5:1 | G5:1.5 F5:.5 Eb5:2 | F5:1 D5:1 Bb4:2 | C5:1 Eb5:1 D5:1 B4:1 | C5:2 -:2 | '
        'Bb4:1 Eb5:1 G5:2 | F5:1.5 Eb5:.5 D5:2 | C5:1 Eb5:1 Ab5:2 | G5:3 -:1 | Ab5:1 F5:1 C5:2 | G5:1 Eb5:1 C5:2 | C5:1 Eb5:1 F5:1 Ab5:1 | G5:1 F5:1 D5:1 B4:1 | C5:.5 Eb5:.5 G5:1 -:2 | C5:.5 Eb5:.5 Ab5:1 -:2 | F5:1 Eb5:1 D5:1 C5:1 | B4:1 D5:1 G5:2 |', v=.55), 0, .2, .25)
    u.tr(61, [(t + a, p, .3, .5) for t, d, c in A[15:] for a in (0, 1.5) for p in voic(c, 58)], -9, .3, .25); u.tr(48, u.pad(A[16:24], 60, .4), -12, 0, .4)
    u.sy(beben, u.per('x...x...x...x...', 36, .25, .8), -9, 0, .05, typ='k'); u.sy(beben, u.per('....x.......x...', 60, .25, .6), -13, 0, .15, typ='c'); u.sy(beben, u.per('..x...x...x...x.', 80, .25, .5), -19, .2, .05, typ='h')
    return mix(u, sala='salon', wet=.7)

@motyw
def sylwester():
    """'Auld Lang Syne' (melodia tradycyjna) na lekkim parkietowym rytmie"""
    u = U(112, 32, seed=8); A = u.ak('F C7 F7 Bb F C7 Bb:2 C7:2 F F/A C7 F Bb F C7 Bb:2 C7:2 F')
    m = 'F4:1.5 F4:.5 F4:1 A4:1 | G4:1.5 F4:.5 G4:1 A4:1 | F4:1.5 F4:.5 A4:1 C5:1 | D5:3 D5:1 | C5:1.5 A4:.5 A4:1 F4:1 | G4:1.5 F4:.5 G4:1 A4:1 | F4:1.5 D4:.5 D4:1 C4:1 | F4:3 D5:1 | C5:1.5 A4:.5 A4:1 F4:1 | G4:1.5 F4:.5 G4:1 D5:1 | C5:1.5 A4:.5 A4:1 C5:1 | D5:3 D5:1 | C5:1.5 A4:.5 A4:1 F4:1 | G4:1.5 F4:.5 G4:1 A4:1 | F4:1.5 D4:.5 D4:1 C4:1 | F4:3 C4:1 | '
    u.tr(0, u.mel(m, 12, .55) + u.mel(m, 0, .5), 0, -.1, .3); u.tr(56, u.mel(m, 12, .45, start=64), -3, .2, .4); u.tr(9, u.mel(m, 24, .35, start=64), -12, .3, .5)
    u.tr(48, u.pad(A, 57, .4), -9, 0, .45); u.tr(33, u.bas(A, ((0, 0, .45), (1, 2, .4), (2, 0, .45), (3, 2, .4)), 29, .65), -5, 0, .05); u.tr(27, [(t + a, p, .2, .4) for t, d, c in A for a in ((1, 3) if d == 4 else (1,)) for p in voic(c, 60)], -12, .35, .2)
    u.sy(beben, u.per('x.x.x.x.', 36, .5, .8), -9, 0, .05, typ='k'); u.sy(beben, u.per('..x...x.', 60, .5, .6), -14, 0, .2, typ='c'); u.sy(beben, u.per('.x.x.x.x', 80, .5, .5), -17, .2, .1, typ='o')
    return mix(u, sala='hala', wet=.6)

@motyw
def wiosna():
    """walczyk: flet, harfa, pizzicato"""
    u = U(116, 40, 3, seed=2); A = u.ak('G D/F# Em Bm C G Am D G D/F# Em Bm C D G G Em Bm C G Am Em C D Em Bm C G Am D G D G D/F# Em Bm C D G D')
    u.tr(46, u.arp(A, [0, 1, 2, 3, 4, 2], .5, 52, .45, 1.2), -6, -.3, .4); u.tr(45, [(t + k, p, .3, .4) for t, d, c in A for k in (1, 2) for p in voic(c, 59)[:2]], -13, .3, .3); u.tr(43, u.bas(A, ((0, 0, 2.6),), 31, .45), -10, 0, .2)
    u.tr(73, u.mel('D5:2 B4:1 | A4:1 D5:1 F#5:1 | G5:2 E5:1 | D5:3 | E5:1.5 D5:.5 C5:1 | B4:1 D5:1 G5:1 | F#5:1 E5:1 C5:1 | A4:2 D5:1 | D5:2 B4:1 | A4:1 D5:1 F#5:1 | G5:1.5 A5:.5 B5:1 | F#5:3 | E5:1 G5:1 C6:1 | B5:1 A5:1 F#5:1 | G5:3 | -:3 | '
        'B4:1.5 C5:.5 B4:1 | F#5:2 D5:1 | E5:1 G5:1 E5:1 | D5:3 | C5:1 E5:1 A5:1 | G5:2 E5:1 | E5:1 D5:1 C5:1 | D5:3 | B5:1.5 A5:.5 G5:1 | F#5:2 D5:1 | E5:1 C5:1 G4:1 | B4:3 | C5:1 E5:1 A5:1 | F#5:1 D5:1 A4:1 | B4:1 D5:1 G5:1 | F#5:1 E5:1 D5:1 | '
        'D5:2 B4:1 | A4:1 D5:1 F#5:1 | G5:1.5 A5:.5 B5:1 | D6:3 | C6:1 B5:1 A5:1 | F#5:1 A5:1 D5:1 | G5:3 | -:2 D5:1 |', v=.55), 0, .1, .4)
    u.tr(48, u.pad(A[16:32], 55, .35), -11, 0, .5); u.tr(9, u.arp(A[16:32], [None, None, None, None, 3, 2], .5, 79, .25), -16, .35, .5)
    return mix(u, sala='hala', wet=.7)

@motyw
def lato():
    """slonce nad polem: gitary, fujarka, harmonijka"""
    u = U(100, 24, seed=7); A = u.ak('D A/C# Bm G D A G A D A/C# Bm G D/F# G A D G D Em Bm G D Em A')
    u.tr(25, u.str_(A, 'D--UD-DU', 50, .5, 5), -6, -.35, .2); u.tr(24, u.arp(A, [0, 2, 3, 2, 1, 2, 3, 2], .5, 54, .4), -9, .35, .25); u.tr(33, u.bas(A, ((0, 0, 1.4), (2, 0, .9), (3, 1, .8)), 33, .55), -7, 0, .05)
    u.tr(74, u.mel('F#5:1 A5:.5 F#5:.5 E5:1 D5:1 | E5:1.5 C#5:.5 A4:2 | D5:1 F#5:1 B5:1 A5:1 | G5:1 F#5:.5 E5:.5 D5:2 | F#5:1 A5:.5 F#5:.5 E5:1 D5:1 | E5:1 A5:1 C#5:2 | B4:1 D5:1 G5:1 F#5:1 | E5:3 -:1 | F#5:1 A5:.5 F#5:.5 E5:1 D5:1 | E5:1.5 C#5:.5 A4:2 | D5:1 F#5:1 B5:1 C#6:1 | B5:1 A5:1 G5:2 | A5:1.5 F#5:.5 D5:1 F#5:1 | G5:1 E5:1 B4:1 D5:1 | C#5:1 E5:1 D5:1 C#5:1 | D5:3 -:1 |', v=.5), 0, .1, .3)
    u.tr(22, u.mel('B4:1 D5:1 G5:2 | F#5:1.5 E5:.5 D5:2 | E5:1 G5:1 F#5:1 E5:1 | D5:3 -:1 | B4:1 D5:1 G5:1 A5:1 | F#5:1 D5:1 A4:2 | B4:1 E5:1 G5:1 F#5:.5 E5:.5 | C#5:3 -:1 |', v=.5, start=64), -2, -.05, .35)
    u.tr(0, u.per('x.o.x.o.', 82, .5, .35), -19, .3, .1, dr=True); u.tr(0, u.per('x...x...', 36, .5, .3), -14, 0, .05, dr=True)
    return mix(u, sala='plener', wet=.7)

@motyw
def jesien():
    """fortepian, wiolonczela, klarnet"""
    u = U(72, 18, seed=11, hum=.016); A = u.ak('Am9 Fmaj7 C G/B Am9 Dm7 Fmaj7 E7 Am9 Fmaj7 C G/B Dm7 E7 Am Fmaj7 Dm7 E7')
    u.tr(0, u.arp(A, [0, 1, 2, 3, 4, 3, 2, 1], .5, 52, .4, 1.4), -5, -.15, .35); u.tr(0, u.bas(A, ((0, 0, 3.8),), 33, .42), -8, -.1, .3)
    u.tr(42, u.mel('E4:3 D4:1 | C4:2 A3:2 | E4:1.5 F4:.5 G4:2 | D4:3 B3:1 | C4:2 E4:1 A4:1 | F4:1.5 E4:.5 D4:2 | A3:1 C4:1 E4:2 | E4:2 G#3:2 |', v=.5), 0, .2, .45)
    u.tr(71, u.mel('E5:1.5 D5:.5 C5:1 B4:1 | A4:2 C5:1 E5:1 | G5:1.5 F5:.5 E5:2 | D5:2 B4:1 D5:1 | F5:1 E5:1 D5:1 A4:1 | B4:1.5 C5:.5 D5:1 G#4:1 | A4:3 E4:1 | A4:1 C5:1 E5:2 | F5:1 E5:.5 D5:.5 C5:1 A4:1 | B4:2 G#4:2 |', v=.45, start=32), -1, -.2, .45)
    u.tr(49, u.pad(A, 52, .35), -12, 0, .5); u.tr(42, u.mel('A3:4 | F3:4 | E3:4 | G3:4 | F3:4 | G#3:4 | A3:4 | C4:4 | D4:4 | E4:2 D4:2 |', v=.35, start=32), -6, .25, .45)
    return mix(u, sala='hala', wet=.7)

@motyw
def zima():
    """celesta, harfa, wysokie smyczki"""
    u = U(72, 18, seed=12); A = u.ak('Bm Gmaj7 D A Bm Gmaj7 Em7 F#7sus4:2 F#7:2 Bm Gmaj7 D A/C# Em7 F#m7 Gmaj7 A Bm:2 A:2 Gmaj7')
    u.tr(46, u.arp(A, [0, 2, 1, 3, 2, 4, 3, 2], .5, 54, .4, 1.4), -5, -.3, .45); u.tr(49, u.pad(A, 62, .35), -9, .1, .55); u.tr(43, u.bas(A, ((0, 0, 3.8),), 33, .35), -12, 0, .3)
    u.tr(8, u.mel('F#5:2 D5:1 B4:1 | D5:3 F#5:1 | A5:2 F#5:1 D5:1 | E5:4 | F#5:1 B5:1 A5:1 F#5:1 | D5:2 B4:2 | G5:1 F#5:1 E5:1 B4:1 | B4:2 A#4:2 | F#5:2 D5:1 B4:1 | D5:2 F#5:1 B5:1 | A5:1.5 G5:.5 F#5:2 | E5:3 C#5:1 | E5:1 G5:1 B5:2 | A5:1 F#5:1 C#5:2 | D5:1 B4:1 G5:1 F#5:1 | E5:2 C#5:1 E5:1 | D5:2 C#5:2 | B4:4 |', v=.5), 0, .1, .5)
    u.tr(9, u.arp(A, [None] * 5 + [4, None, 5], .5, 78, .22), -17, .4, .6)
    return mix(u, sala='katedra', wet=.55)

@motyw
def gory():
    """zima w gorach: skala lidyjska, skrzypce w tercjach, basy – po goralsku, spokojnie"""
    u = U(92, 22, seed=13); A = u.ak('C D/C C G C D G C C D/C C G Am D G C F C G C D/C C')
    a = 'G4:1 C5:1 E5:1 F#5:1 | G5:1.5 F#5:.5 E5:1 D5:1 | E5:1 C5:1 G4:2 | D5:3 -:1 | E5:1 F#5:1 G5:1 E5:1 | F#5:1 D5:1 A4:1 D5:1 | B4:1.5 C5:.5 D5:1 B4:1 | C5:3 -:1 | G4:1 C5:1 E5:1 F#5:1 | A5:1.5 G5:.5 F#5:1 E5:1 | G5:1 E5:1 C5:2 | D5:3 -:1 | E5:1 C5:1 A4:1 C5:1 | F#5:1 E5:1 D5:1 A4:1 | B4:1 D5:1 G5:1 F5:1 | E5:3 -:1 | A5:1 F5:1 C5:2 | G5:1 E5:1 C5:2 | D5:1 B4:1 G4:1 B4:1 | C5:2 E5:2 | F#5:2 D5:2 | E5:2 C5:2 |'
    e = u.mel(a, 0, .5); u.tr(40, e, 0, -.15, .45); u.tr(40, [(t, p - (4 if (p % 12) in (4, 11, 7, 2) and p % 12 != 2 else 3), d, v * .8) for t, p, d, v in e if d >= 1], -6, .2, .45)
    u.tr(48, [(t + k, p, .7, .45 if k in (1, 3) else .3) for t, d, c in A for k in range(4) for p in voic(c, 55)[:3]], -10, .1, .3); u.tr(43, u.bas(A, ((0, 0, .9), (2, 1, .9)), 31, .55), -7, 0, .2); u.tr(15, u.arp(A, [0, 2, 1, 2], .5, 67, .3), -13, -.35, .35)
    return mix(u, sala='plener', wet=.9)

@motyw
def swieta():
    """'Cicha noc' – pozytywka, chor, smyczki"""
    u = U(72, 24, 3, seed=14); A = u.ak('C C C C G7 G7 C C F F C C F F C C G7 G7 Am C C G7 C C')
    m = 'G4:1.5 A4:.5 G4:1 | E4:3 | G4:1.5 A4:.5 G4:1 | E4:3 | D5:2 D5:1 | B4:3 | C5:2 C5:1 | G4:3 | A4:2 A4:1 | C5:1.5 B4:.5 A4:1 | G4:1.5 A4:.5 G4:1 | E4:3 | A4:2 A4:1 | C5:1.5 B4:.5 A4:1 | G4:1.5 A4:.5 G4:1 | E4:3 | D5:2 D5:1 | F5:1.5 D5:.5 B4:1 | C5:3 | E5:3 | C5:1.5 G4:.5 E4:1 | G4:1.5 F4:.5 D4:1 | C4:3 | -:3 |'
    u.tr(10, u.mel(m, 12, .5), 0, .1, .45); u.tr(52, u.mel(m, 0, .4, 1.02), -6, 0, .6); u.tr(49, u.pad(A, 52, .35), -8, -.1, .5); u.tr(46, u.arp(A, [0, 1, 2, 3, 2, 1], .5, 48, .35, 1.3), -9, -.3, .4); u.tr(43, u.bas(A, ((0, 0, 2.9),), 33, .35), -12, 0, .3)
    return mix(u, sala='katedra', wet=.5)

@motyw
def jarmark():
    """'Deck the Halls' – akordeon, dzwonki, janczary"""
    u = U(116, 32, seed=15); A = u.ak('F F C7 F F F C7 F C F G7 C F F Bb:2 F:2 C7:2 F:2')
    a = 'C5:1.5 Bb4:.5 A4:1 G4:1 | F4:1 G4:1 A4:1 F4:1 | G4:.5 A4:.5 Bb4:.5 G4:.5 A4:1.5 G4:.5 | F4:1 E4:1 F4:2 | '; m = a + a + 'G4:1.5 A4:.5 Bb4:1 G4:1 | A4:1.5 Bb4:.5 C5:1 G4:1 | A4:.5 B4:.5 C5:1 D5:.5 E5:.5 F5:1 | E5:1 D5:1 C5:2 | C5:1.5 Bb4:.5 A4:1 G4:1 | F4:1 G4:1 A4:1 F4:1 | D5:.5 D5:.5 D5:.5 D5:.5 C5:1.5 Bb4:.5 | A4:1 G4:1 F4:2 | '
    u.tr(21, u.mel(m, 0, .5), 0, -.15, .3); u.tr(9, u.mel(m, 12, .4, start=64), -5, .25, .45); u.tr(74, u.mel(m, 12, .4, start=64), -5, .1, .35)
    u.tr(45, [(t + k, p, .3, .45) for t, d, c in A for k in ((1, 3) if d == 4 else (1,)) for p in voic(c, 57)], -9, .3, .25); u.tr(32, u.bas(A, ((0, 0, .8), (2, 1, .8)), 29, .55), -7, 0, .1); u.tr(0, u.per('x.x.x.x.', 83, .5, .4), -15, .2, .25, dr=True)
    return mix(u, sala='plener', wet=.8)

@motyw
def mikolajki():
    """'Jingle Bells' – celesta, pizzicato, janczary"""
    u = U(120, 32, seed=16); A = u.ak('F F F Bb Bb C7 C7 F F F F Bb Bb C7 C7 F F F F F Bb F G7 C7 F F F F Bb F C7 F')
    m = 'C4:1 A4:1 G4:1 F4:1 | C4:3 C4:.5 C4:.5 | C4:1 A4:1 G4:1 F4:1 | D4:4 | D4:1 Bb4:1 A4:1 G4:1 | E4:4 | C5:1 C5:1 Bb4:1 G4:1 | A4:4 | C4:1 A4:1 G4:1 F4:1 | C4:4 | C4:1 A4:1 G4:1 F4:1 | D4:3 D4:1 | D4:1 Bb4:1 A4:1 G4:1 | C5:1 C5:1 C5:1 C5:1 | D5:1 C5:1 Bb4:1 G4:1 | F4:2 C5:2 | A4:1 A4:1 A4:2 | A4:1 A4:1 A4:2 | A4:1 C5:1 F4:1.5 G4:.5 | A4:4 | Bb4:1 Bb4:1 Bb4:1.5 Bb4:.5 | Bb4:1 A4:1 A4:1 A4:.5 A4:.5 | A4:1 G4:1 G4:1 A4:1 | G4:2 C5:2 | A4:1 A4:1 A4:2 | A4:1 A4:1 A4:2 | A4:1 C5:1 F4:1.5 G4:.5 | A4:4 | Bb4:1 Bb4:1 Bb4:1.5 Bb4:.5 | Bb4:1 A4:1 A4:1 A4:.5 A4:.5 | C5:1 C5:1 Bb4:1 G4:1 | F4:4 |'
    e = u.mel(m, 12, .5); u.tr(8, e, 0, .05, .4); u.tr(9, [x for x in e if x[0] >= 64], -8, .3, .45); u.tr(71, u.mel(m, 0, .35), -8, -.2, .35)
    u.tr(45, [(t + k, p, .3, .45) for t, d, c in A for k in (1, 3) for p in voic(c, 57)], -8, -.3, .25); u.tr(45, u.bas(A, ((0, 0, .5), (2, 1, .5)), 36, .55), -6, 0, .2); u.tr(0, u.per('x.x.x.x.', 83, .5, .4), -14, .2, .3, dr=True); u.tr(49, u.pad(A[16:], 57, .3), -14, 0, .5)
    return mix(u, sala='hala', wet=.6)

@motyw
def wielkanoc():
    """pastoralny menuet: flet prosty, klawesyn, pizzicato"""
    u = U(120, 40, 3, seed=17); A = u.ak('F C/E Dm Am Bb F Gm C F C/E Dm Am Bb C7 F F C G7 C C Dm A7 Dm G7 C F G7 C Bb F C7 C7 F C/E Dm Am Bb C7 F C7')
    u.tr(6, u.arp(A, [0, 2, 1, 2, 3, 2], .5, 53, .35, .6), -8, -.3, .25); u.tr(45, u.bas(A, ((0, 0, .6), (2, 1, .5)), 36, .5), -8, .1, .25); u.tr(48, u.pad(A[16:32], 57, .35), -13, .1, .45)
    u.tr(74, u.mel('A4:1 C5:1 F5:1 | E5:1.5 D5:.5 C5:1 | D5:1 F5:1 A5:1 | C5:3 | D5:1 Bb4:1 D5:1 | C5:1 A4:1 F4:1 | G4:1 Bb4:1 A4:1 | G4:3 | A4:1 C5:1 F5:1 | G5:1.5 F5:.5 E5:1 | F5:1 A5:1 G5:.5 F5:.5 | E5:3 | D5:1 F5:1 Bb5:1 | A5:1 G5:1 E5:1 | F5:3 | -:3 | '
        'E5:1.5 F5:.5 G5:1 | F5:1 D5:1 B4:1 | C5:1 E5:1 G5:1 | E5:3 | F5:1 A5:1 F5:1 | E5:1 C#5:1 A4:1 | D5:1 F5:1 A5:1 | G5:1 F5:1 D5:1 | E5:1 G5:1 C6:1 | A5:2 F5:1 | D5:1 G5:1 B4:1 | C5:3 | D5:1 F5:1 Bb5:1 | A5:1 F5:1 C5:1 | G5:1 E5:1 C5:1 | Bb4:1 G4:1 C5:1 | '
        'A4:1 C5:1 F5:1 | G5:1.5 F5:.5 E5:1 | F5:1 A5:1 G5:.5 F5:.5 | E5:3 | D5:1 F5:1 Bb5:1 | A5:1 G5:1 E5:1 | F5:3 | -:3 |', v=.5), 0, .1, .35)
    return mix(u, sala='salon', wet=.9)

@motyw
def marzanna():
    """pierwszy dzien wiosny: skoczna fujarka, gitara, tamburyn"""
    u = U(148, 48, 3, seed=18); A = u.ak('G G C G G Em Am D G G C G Em C D G C G Am Em C G D D C G Am Em C D G G G G C G G Em Am D G Bm C G Am D G G')
    u.tr(25, u.arp(A, [0, None, 2, 1, 3, 2], .5, 50, .45, .7), -5, -.35, .2); u.tr(24, [(t + k, p, .3, .35) for t, d, c in A for k in (1, 2) for p in voic(c, 59)], -13, .35, .2); u.tr(32, u.bas(A, ((0, 0, 1.6),), 31, .5), -8, 0, .05)
    a = 'D5:1 G5:1 B5:1 | A5:1.5 B5:.5 G5:1 | E5:1 G5:1 E5:1 | D5:3 | B4:1 D5:1 G5:1 | F#5:1.5 G5:.5 E5:1 | C5:1 E5:1 A5:1 | F#5:3 | D5:1 G5:1 B5:1 | A5:1.5 B5:.5 G5:1 | E5:1 G5:1 C6:1 | B5:3 | G5:1 E5:1 B4:1 | C5:1 E5:1 G5:1 | F#5:1 A5:1 F#5:1 | G5:3 | '
    b = 'E5:1.5 F#5:.5 G5:1 | D5:2 B4:1 | C5:1 E5:1 A5:1 | G5:2 E5:1 | E5:1 G5:1 C6:1 | B5:1 G5:1 D5:1 | A5:1.5 G5:.5 F#5:1 | A5:3 | E5:1.5 F#5:.5 G5:1 | D5:1 G5:1 B5:1 | A5:1 E5:1 C5:1 | B4:2 E5:1 | G5:1 E5:1 C5:1 | D5:1 F#5:1 A5:1 | G5:3 | -:3 | '
    c = 'D5:1 G5:1 B5:1 | A5:1.5 B5:.5 G5:1 | E5:1 G5:1 E5:1 | D5:3 | B4:1 D5:1 G5:1 | F#5:1.5 G5:.5 E5:1 | C5:1 E5:1 A5:1 | F#5:3 | B5:1.5 A5:.5 G5:1 | F#5:1 D5:1 F#5:1 | G5:1 E5:1 C5:1 | B4:1 D5:1 G5:1 | A5:1 C6:1 A5:1 | F#5:1 A5:1 D5:1 | G5:3 | -:3 |'
    u.tr(74, u.mel(a, 0, .5) + u.mel(c, 0, .5, start=96), 0, .1, .3); u.tr(73, u.mel(b, 0, .5, start=48), 0, .05, .35); u.tr(40, u.pad(A[16:32], 62, .3), -14, .3, .4); u.tr(0, u.per('..o.o.', 54, .5, .35), -18, .25, .15, dr=True)
    return mix(u, sala='plener', wet=.7)

@motyw
def szaruga():
    """E. Satie – na motywach Gymnopédie nr 1"""
    u = U(74, 20, 3, hum=.014, seed=19); L = [('G2', 'B3 D4 F#4'), ('D2', 'A3 C#4 F#4')] * 8 + [('F#2', 'A3 C#4 F#4'), ('B2', 'A3 D4 F#4'), ('E2', 'G3 B3 D4'), ('A2', 'G3 B3 D4')]; e = []
    for b, (x, c) in enumerate(L): e += [(b * 3, N(x), 2.9, .4)] + [(b * 3 + 1, N(q), 1.95, .3) for q in c.split()]
    u.tr(0, e, -5, -.1, .4); m = u.mel('-:1 F#5:1 A5:1 | G5:1 F#5:1 C#5:1 | B4:1 C#5:1 D5:1 | A4:3 | F#4:12 | -:1 F#5:1 A5:1 | G5:1 F#5:1 C#5:1 | B4:1 C#5:1 D5:1 | A4:3 | C#5:3 | F#5:3 | E4:6 |', v=.5, start=12, acc=.05)
    u.tr(0, m, 0, .1, .45); u.tr(49, [(b * 3, N(c.split()[1]), 3.1, .25) for b, (x, c) in enumerate(L)], -17, .2, .6)
    return mix(u, sala='hala', wet=.8)

@motyw
def zaduszki():
    """cicho i uroczyscie: organy, chor, wiolonczela"""
    u = U(60, 16, hum=.02, seed=20); A = u.ak('Dm Bb F C Gm Dm Em7b5 A7 Dm Bb F C Gm A7 Bb:2 Gm:2 Dm')
    u.tr(19, u.pad(A, 50, .3), -6, 0, .5, eq=dict(lp=2600)); u.tr(52, u.pad(A, 57, .35), -7, .1, .6); u.tr(43, u.bas(A, ((0, 0, 3.9),), 33, .35), -10, 0, .3)
    u.tr(42, u.mel('A3:3 D4:1 | F4:2 D4:2 | C4:2 A3:1 C4:1 | E4:4 | D4:1.5 Bb3:.5 G3:2 | F4:1 E4:1 D4:2 | G4:2 E4:1 Bb3:1 | A3:4 | A3:2 D4:1 F4:1 | Bb4:2 F4:2 | A4:1.5 G4:.5 F4:2 | E4:3 C4:1 | D4:1 G4:1 F4:1 E4:1 | C#4:2 E4:2 | D4:2 Bb3:2 | D4:4 |', v=.5), 0, -.15, .5)
    u.tr(14, [(b * 4, N('D4' if b % 8 == 0 else 'A3'), 4, .3) for b in (0, 8)], -12, .3, .7)
    return mix(u, sala='katedra', wet=.6)

@motyw
def walentynki():
    """bossa: gitara, flet, smyczki"""
    u = U(112, 28, seed=21); A = u.ak('Ebmaj7 Cm7 Fm7 Bb9 Ebmaj7 Cm7 Fm7 Bb9 Gm7 C7b9 Fm7 Bb9 Ebmaj7 Abmaj7 Fm7:2 Bb9:2 Eb6 Abmaj7 Abm6 Gm7 C7 Fm7 Bb9 Ebmaj7:2 C7b9:2 Fm7:2 Bb9:2 Ebmaj7 Cm7 Fm7 Bb9')
    u.tr(24, [(t + a, p, .6, .45) for t, d, c in A for a in (x for x in (0, 1, 2.5, 3.5) if x < d) for p in voic(c, 55)], -6, -.3, .2); u.tr(32, u.bas(A, ((0, 0, 1.4), (1.5, 1, .4), (2, 1, 1.4), (3.5, 0, .4)), 31, .55), -7, 0, .08)
    u.tr(73, u.mel('G4:1 Bb4:1 D5:1.5 C5:.5 | Bb4:1 G4:1 Eb4:2 | Ab4:1 C5:1 Eb5:1.5 D5:.5 | C5:1 Bb4:1 F4:2 | G4:1 Bb4:1 D5:1 F5:1 | Eb5:1.5 D5:.5 Bb4:2 | Ab4:1 C5:1 G5:1 Eb5:1 | D5:3 -:1 | D5:1.5 C5:.5 Bb4:1 D5:1 | Db5:1 Bb4:1 G4:2 | C5:1 Eb5:1 Ab5:1.5 G5:.5 | F5:1 D5:1 C5:2 | Bb4:1.5 C5:.5 D5:1 G5:1 | Eb5:2 C5:2 | Ab4:1 C5:1 Bb4:1 D5:1 | Eb5:3 -:1 | '
        'C5:1.5 Bb4:.5 G4:1 Eb5:1 | Cb5:2 F5:1 Eb5:1 | D5:1.5 C5:.5 Bb4:2 | E5:1 G5:1 Bb4:2 | Ab4:1 C5:1 Eb5:1 G5:1 | F5:1 D5:1 Ab4:2 | G4:1 Bb4:1 Db5:1 E5:1 | Eb5:1 C5:1 D5:1 F5:1 | G5:3 -:1 | -:4 | -:4 | -:4 |'.replace('Cb5', 'B4'), v=.48), 0, .1, .4)
    u.tr(49, u.pad(A, 58, .3), -11, .15, .5); u.tr(11, u.mel('-:4 | G5:1 Eb5:1 Bb4:2 | Ab5:1 G5:1 Eb5:2 | D5:1 F5:1 C5:2 |', v=.4, start=96), -4, .3, .4); u.tr(0, u.per('x.xx.xx.xx.x.xx.', 82, .25, .3) + u.per('x..x..x...x..x..', 37, .25, .3), -17, .25, .1, dr=True)
    return mix(u, sala='salon', wet=1)
