"""Muzyka motywów, część 2: kosmos, neony, gry, noc, Śródziemie (bez motywów zrobionych w ElevenLabs – patrz el.json)."""
from silnik import *
M = {}
def motyw(f): M[f.__name__] = f; return f
def mix(u, **k): return u, k
def echo(ev, t, n=3, k=.5): return [(a + i * t, p, d, v * k ** i) for a, p, d, v in ev for i in range(n + 1)]

@motyw
def kosmos():
    """spokojna orbita: szerokie akordy lidyjskie, szklo, czelesta z echem"""
    u = U(60, 16, seed=31); A = u.ak('Dmaj7:8 E/D:8 Dmaj7:8 F#m7:8 Bm9:8 E9:8 Dmaj9:8 A/C#:8')
    u.sy(superpila, u.pad(A, 50, .5), -5, 0, .5, cut=700, a=2.5, r=4, det=8); u.sy(sinus, u.bas(A, ((0, 0, 7.5),), 33, .6), -8, 0, .2, a=2, r=3)
    u.sy(szklo, u.mel('F#5:4 A5:4 | G#5:6 E5:2 | C#5:4 D5:2 F#5:2 | E5:8 | D5:3 F#5:1 A5:4 | B5:5 G#5:3 | A5:4 F#5:2 C#5:2 | E5:8 |'.replace('|', '') , v=.5), 0, .1, .6)
    u.tr(8, echo(u.mel('-:2 A5:.5 C#6:.5 -:5 | -:8 | -:3 F#5:.5 A5:.5 -:4 | -:2 C#6:.5 A5:.5 -:5 | -:8 | -:4 B5:.5 E6:.5 -:3 | -:8 | -:3 C#6:.5 E6:.5 -:4 |'.replace('|', ''), v=.45), .75, 4, .6), -8, -.3, .7)
    return mix(u, sala='kosmos', wet=.6)

@motyw
def kosmos2():
    """podroz przez galaktyke: sekwencer, pady, wolna melodia"""
    u = U(104, 24, seed=32); A = u.ak('Em:8 C:8 G:8 D:8 Em:8 C:8 Am:8 Bm:8 Cmaj7:8 D:8 Em:8 D:8')
    s = u.arp(A, [0, 2, 3, 5, 4, 3, 2, 1, 0, 3, 2, 4, 5, 3, 1, 2], .25, 52, .5, .22); u.sy(pluk, [(t, p, d, v * (.75 + .25 * np.sin(t / 48 * np.pi))) for t, p, d, v in s], -4, -.15, .35, cut=1500, dec=.16)
    u.sy(superpila, u.pad(A, 55, .5), -8, 0, .5, cut=900, a=1.5, r=2.5); u.sy(bas_an, u.bas(A, tuple((i * .5, 0, .4) for i in range(16)), 28, .7), -8, 0, .05, cut=260, env_=2)
    u.sy(sinus, u.mel('B4:3 E5:1 G5:4 | E5:3 D5:1 C5:4 | B4:3 D5:1 G5:4 | F#5:6 A5:2 | G5:3 F#5:1 E5:4 | G5:2 E5:2 C5:4 | E5:3 C5:1 A4:4 | B4:4 D5:4 | E5:3 G5:1 B5:4 | A5:3 F#5:1 D5:4 | E5:6 G5:2 | F#5:8 |'.replace('|', ''), v=.5), 0, .1, .5, a=.15, r=1.2, vib=.012, harm=((1, 1), (2, .3), (3, .12), (4, .05)))
    u.sy(beben, u.per('x...x...', 36, .5, .6), -15, 0, .1, typ='k'); u.sy(beben, u.per('..x...x.', 80, .25, .35), -23, .2, .2, typ='h')
    return mix(u, sala='plyta', wet=.7)

@motyw
def czarnadziura():
    """horyzont zdarzen: bardzo wolno, chor, rozstrojone szklo, gleboki ton"""
    u = U(48, 12, seed=33); A = u.ak('Cm:8 Abmaj7:8 Fm:8 Db:8 Cm:8 G:8')
    u.sy(sinus, [(t, p + 0, d, v) for t, p, d, v in u.bas(A, ((0, 0, 7.6),), 24, .7)], -4, 0, .3, a=2.5, r=4, harm=((1, 1), (2, .5), (3, .2), (4, .08))); u.sy(superpila, u.pad(A, 43, .5), -4, 0, .5, cut=420, a=3, r=4, det=14); u.tr(52, u.pad(A, 55, .4), -7, 0, .7, eq=dict(lp=2500))
    u.sy(szklo, u.mel('G5:5 Eb5:3 | C5:4 Eb5:4 | Ab5:5 F5:3 | Db5:4 F5:4 | Eb5:5 D5:1 C5:2 | B4:4 D5:4 |'.replace('|', ''), v=.45), 0, .2, .7, a=1, r=3.5)
    u.tr(43, u.bas(A, ((0, 0, 7.8),), 28, .4), -9, 0, .4)
    return mix(u, sala='kosmos', wet=.8)

@motyw
def mars():
    """pustka i pyl: pulsujacy bas, samotny ton"""
    u = U(66, 16, seed=34); A = u.ak('C#m:8 D/C#:8 C#m:8 Bm:8 C#m:8 A:8 Bm:8 C#m:8')
    u.sy(bas_an, u.bas(A, tuple((i * 1., 0, .7) for i in range(8)), 25, .7), -5, 0, .15, cut=200, env_=1.5); u.sy(superpila, u.pad(A, 49, .5), -5, 0, .5, cut=520, a=2, r=3, det=13)
    u.sy(sinus, u.mel('G#4:3 C#5:1 E5:4 | D5:3 A4:1 F#4:4 | G#4:3 C#5:1 G#5:4 | F#5:3 D5:1 B4:4 | E5:3 G#5:1 C#5:4 | E5:3 C#5:1 A4:4 | B4:3 D5:1 F#5:4 | E5:2 D5:2 C#5:4 |'.replace('|', ''), v=.5), 0, .15, .6, a=.3, r=1.8, vib=.02, harm=((1, 1), (2, .15)))
    u.tr(24, echo(u.arp(A, [None, None, 0, None, 2, None, 1, None], 1, 61, .4, .6), .75, 3, .5), -9, -.35, .6); u.tr(116, u.bas(A, ((0, 0, 1), (4.5, 0, 1)), 37, .35), -13, .1, .5)
    return mix(u, sala='kosmos', wet=.45)

@motyw
def stacja():
    """cisza na orbicie: miekki sekwencer i elektryczne pianino"""
    u = U(92, 24, seed=35); A = u.ak('F#m9:8 Dmaj7:8 Amaj7:8 E:8 F#m9:8 Dmaj7:8 Bm9:8 C#m7:8 Dmaj9:8 E:8 F#m7:8 E:8')
    u.sy(pluk, u.arp(A, [0, 2, 1, 3, 2, 4, 1, 2], .5, 61, .45, .3), -6, -.3, .4, cut=1100, dec=.22); u.sy(superpila, u.pad(A, 54, .5), -8, 0, .5, cut=800, a=1.6, r=2.5); u.sy(sinus, u.bas(A, ((0, 0, 3.6), (4, 0, 1.6), (6, 1, 1.6)), 30, .6), -7, 0, .05, a=.02, r=.4, harm=((1, 1), (2, .25), (3, .08)))
    u.sy(fm, u.mel('C#5:1.5 E5:.5 G#5:2 -:4 | F#5:1.5 E5:.5 C#5:2 -:4 | E5:1.5 G#5:.5 B5:2 A5:2 G#5:2 | B5:3 G#5:1 E5:4 | C#5:1.5 E5:.5 A5:2 -:4 | F#5:1.5 A5:.5 C#6:2 -:4 | D5:1.5 F#5:.5 A5:2 C#5:2 F#5:2 | E5:3 G#5:1 B4:4 | A5:1.5 F#5:.5 E5:2 C#5:4 | B4:2 E5:2 G#5:4 | A5:3 G#5:1 F#5:4 | E5:2 B4:2 G#4:4 |'.replace('|', ''), v=.5), 0, .1, .45, ratio=1, idx=1.4, dec=.9)
    u.sy(beben, u.per('x.......x.x.....', 36, .25, .6), -13, 0, .05, typ='k'); u.sy(beben, u.per('....x.......x...', 60, .25, .4), -20, 0, .35, typ='c'); u.sy(beben, u.per('..x...x...x..xx.', 80, .25, .3), -23, .2, .1, typ='h')
    return mix(u, sala='plyta', wet=.6)

@motyw
def night():
    """neony noca: leniwy, cieply bit, elektryczne pianino, miekki bas"""
    u = U(86, 20, seed=36, swing=.12); A = u.ak('Am9 Fmaj9 Dm9 E7 Am9 Fmaj9 Dm7 Em7 Fmaj7 G Am7 C/G Fmaj7 Em7 Dm9 E7 Am9 Fmaj9 Dm9 E7')
    u.sy(fm, [(t + a, p, 1, .42 - .1 * (a > 0)) for t, d, c in A for a in (0, 2.5) for p in voic(c, 55)], -5, -.2, .35, ratio=1, idx=1.6, dec=.8); u.sy(bas_an, u.bas(A, ((0, 0, 1.2), (1.75, 0, .2), (2.5, 2, .8), (3.5, 1, .4)), 28, .7), -5, 0, .03, cut=240, env_=1.8); u.sy(superpila, u.pad(A, 52, .4), -10, 0, .5, cut=700, a=1, r=1.5)
    u.sy(pluk, echo(u.mel('E5:1.5 D5:.5 C5:1 A4:1 | C5:2 -:2 | F5:1.5 E5:.5 D5:1 A4:1 | B4:2 G#4:1 -:1 | E5:1.5 G5:.5 A5:1 E5:1 | G5:1 E5:1 C5:2 | D5:1 F5:1 A5:1 F5:1 | E5:1 D5:1 B4:2 | A5:1.5 G5:.5 E5:1 C5:1 | D5:1 B4:1 G4:2 | C5:1.5 D5:.5 E5:1 G5:1 | E5:2 C5:2 | A4:1 C5:1 E5:1.5 D5:.5 | B4:1 D5:1 G5:2 | F5:1.5 E5:.5 D5:1 C5:1 | B4:1 D5:1 E5:2 | E5:1.5 D5:.5 C5:1 A4:1 | C5:2 -:2 | F5:1.5 E5:.5 D5:1 A4:1 | B4:2 G#4:1 -:1 |', v=.5), .75, 2, .35), 0, .15, .4, cut=1800, dec=.3)
    u.sy(beben, u.per('x.....x...x.....', 36, .25, .8), -8, 0, .03, typ='k'); u.sy(beben, u.per('....x.......x...', 60, .25, .6), -12, 0, .25, typ='s'); u.sy(beben, u.per('x.x.x.xxx.x.x.x.', 80, .25, .35), -21, .25, .08, typ='h')
    return mix(u, sala='plyta', wet=.5)

@motyw
def synthwave():
    u = U(100, 24, seed=37); A = u.ak('Am:8 F:8 C:8 G:8 Am:8 F:8 Dm:8 E:8 F:8 G:8 Am:8 G:8')
    u.sy(bas_an, u.bas(A, tuple((i * .5, 0 if i % 4 != 3 else 2, .36) for i in range(16)), 33, .8), -5, 0, .03, cut=420, env_=2.2); u.sy(superpila, u.pad(A, 57, .5), -7, 0, .45, cut=1500, a=.5, r=1.2, det=14)
    u.sy(pluk, u.arp(A, [0, 1, 2, 3, 4, 3, 2, 1], .25, 69, .4, .18), -11, -.35, .4, cut=2600, dec=.13)
    u.sy(superpila, u.mel('E5:3 D5:1 C5:2 E5:2 | A4:4 C5:2 D5:2 | E5:3 G5:1 E5:2 C5:2 | D5:6 B4:2 | E5:3 D5:1 C5:2 A5:2 | G5:2 F5:2 C5:4 | F5:3 E5:1 D5:2 A4:2 | B4:4 G#4:4 | A5:3 G5:1 F5:2 C5:2 | B4:2 D5:2 G5:4 | E5:3 G5:1 A5:4 | G5:2 D5:2 B4:4 |'.replace('|', ''), v=.5), 0, .05, .4, cut=2400, a=.04, r=.5, gl=3, det=8, szer=.4)
    u.sy(beben, u.per('x...x...', 36, .5, .9), -7, 0, .03, typ='k'); u.sy(beben, u.per('..x...x.', 60, .5, .8), -9, 0, .6, typ='s'); u.sy(beben, u.per('x.x.x.x.x.x.x.x.', 80, .25, .4), -19, .2, .05, typ='h')
    return mix(u, sala='plyta', wet=.6)

@motyw
def cyberpunk():
    """deszczowe miasto przyszlosci: ciezki polrytm, koto, japonski flet"""
    u = U(88, 20, seed=38); A = u.ak('Dm:8 Bb:8 Gm:8 A:8 Dm:8 C:8 Bb:8 A7:8 Dm:8 A:8')
    u.sy(bas_an, u.bas(A, ((0, 0, 1.4), (1.5, 0, .4), (2.5, 2, .4), (3, 0, .9), (4, 0, 1.4), (5.5, 0, .4), (6.75, 1, .2), (7, 2, .9)), 26, .85), -4, 0, .04, cut=330, env_=2.6, res=2.2); u.sy(superpila, u.pad(A, 50, .5), -7, 0, .5, cut=650, a=1.2, r=2, det=18)
    u.tr(107, echo(u.arp(A, [0, None, 2, None, None, 3, 2, None, 1, None, None, 2, None, None, 3, None], .25, 62, .5, .4), .75, 2, .4), -5, -.35, .45)
    u.tr(77, u.mel('A4:3 D5:1 F5:4 | D5:3 C5:1 Bb4:4 | D5:2 G5:2 F5:1 D5:3 | C#5:4 E5:4 | F5:3 E5:1 D5:4 | E5:2 G5:2 C5:4 | D5:3 F5:1 Bb4:4 | A4:4 C#5:4 | D5:6 A4:2 | E5:4 C#5:4 |'.replace('|', ''), v=.5), 0, .15, .5)
    u.sy(beben, u.per('x.....x.........', 36, .25, 1), -5, 0, .05, typ='k'); u.sy(beben, u.per('........x.......', 60, .25, .8), -9, 0, .5, typ='s'); u.sy(beben, u.per('x.xxx.x.x.x.xxxx', 80, .25, .35), -20, .25, .1, typ='h'); u.sy(beben, u.per('..............x.', 50, .25, .5), -17, -.3, .4, typ='t')
    return mix(u, sala='plyta', wet=.6)

@motyw
def retro():
    """8-bit: dwie fale prostokatne, trojkat i szum"""
    u = U(132, 32, seed=39, hum=0); A = u.ak('C G Am F C G F:2 G:2 C C G Am Em F C Dm G Am F C G Am F G G C G Am F C G F:2 G:2 C')
    a = 'E5:.5 G5:.5 C6:1 B5:.5 G5:.5 E5:1 | D5:.5 G5:.5 B5:1 A5:.5 G5:.5 D5:1 | C5:.5 E5:.5 A5:1 G5:.5 E5:.5 C5:1 | F5:1 A5:1 C6:1 A5:1 | E5:.5 G5:.5 C6:1 B5:.5 G5:.5 E5:1 | D5:.5 G5:.5 B5:1 D6:1 B5:1 | A5:.5 G5:.5 F5:1 G5:.5 A5:.5 B5:1 | C6:2 -:2 | '
    m = a + 'G5:1.5 E5:.5 C5:1 E5:1 | D5:1 G5:1 B5:2 | A5:1.5 E5:.5 C5:1 E5:1 | G5:1 B5:1 E5:2 | F5:.5 A5:.5 C6:1 A5:1 F5:1 | E5:.5 G5:.5 C6:1 G5:1 E5:1 | D5:.5 F5:.5 A5:1 F5:1 D5:1 | G5:1 F5:1 D5:1 B4:1 | C5:1 E5:1 A5:2 | A5:.5 G5:.5 F5:1 C5:2 | E5:1 G5:1 C6:2 | B5:.5 A5:.5 G5:1 D5:2 | E5:1 A5:1 C6:1 A5:1 | F5:1 A5:1 C6:2 | B5:1 G5:1 D5:1 G5:1 | B5:1 D6:1 G5:2 | ' + a
    u.sy(chip, u.mel(m, 0, .5, .85), 0, .12, .06, duty=.25, vib=.004); u.sy(chip, [(t + i * .25, p, .2, .4) for t, d, c in A for i in range(int(d * 4)) for p in (voic(c, 60)[(0, 1, 2, 1)[i % 4]],)], -9, -.2, .05, duty=.5, dec=.12); u.sy(trojk, u.bas(A, ((0, 0, .45), (.5, 0, .4), (1.5, 2, .45), (2, 0, .45), (2.5, 0, .4), (3, 1, .45), (3.5, 2, .4)), 36, .8), -6, 0, .02)
    u.sy(beben, u.per('x...x...', 36, .5, .6), -13, 0, 0, typ='k'); u.sy(beben, u.per('..x...x.', 60, .5, .4), -17, 0, .05, typ='c'); u.sy(beben, u.per('.x.x.x.x', 80, .5, .3), -22, 0, 0, typ='h')
    return mix(u, sala='pokoj', wet=.4, lufs=-20)

@motyw
def arcade():
    """salon gier 1985: szybki, rowny puls, FM i arpeggia"""
    u = U(124, 32, seed=40, hum=0); A = u.ak('Em Em C D Em Em C B7 G D Em C G D C D Em Em C D Em Em C B7 C D Em G C D B7 B7')
    u.sy(bas_an, u.bas(A, tuple((i * .5, (0, 2)[i % 2], .3) for i in range(8)), 28, .8), -5, 0, .02, cut=500, env_=2); u.sy(chip, [(t + i * .25, p, .18, .4) for t, d, c in A for i in range(int(d * 4)) for p in (voic(c, 64, 5)[(0, 2, 4, 2, 1, 3, 4, 3)[i % 8]],)], -9, -.3, .15, duty=.125, dec=.1)
    u.sy(fm, u.mel('B4:1 E5:1 G5:1.5 F#5:.5 | E5:2 B4:2 | C5:1 E5:1 G5:1.5 A5:.5 | F#5:2 D5:2 | B4:1 E5:1 G5:1.5 B5:.5 | A5:1 G5:1 E5:2 | G5:1 E5:1 C5:1 E5:1 | D#5:2 F#5:2 | D5:1 G5:1 B5:2 | A5:1.5 F#5:.5 D5:2 | G5:1 B5:1 E5:2 | E5:1 G5:1 C5:2 | D5:1 G5:1 B5:2 | A5:1 D6:1 A5:2 | G5:1 E5:1 C5:1 E5:1 | F#5:2 A5:2 | B4:1 E5:1 G5:1.5 F#5:.5 | E5:2 B4:2 | C5:1 E5:1 G5:1.5 A5:.5 | F#5:2 D5:2 | B4:1 E5:1 G5:1.5 B5:.5 | A5:1 G5:1 E5:2 | G5:1 E5:1 C5:1 E5:1 | D#5:2 F#5:2 | E5:1 G5:1 C6:2 | D6:1 A5:1 F#5:2 | G5:1 B5:1 E6:2 | D6:1 B5:1 G5:2 | C6:1 G5:1 E5:2 | A5:1 F#5:1 D5:2 | B5:1 F#5:1 D#5:2 | F#5:2 A5:2 |', v=.5), 0, .1, .25, ratio=2, idx=1.8, dec=.5)
    u.sy(beben, u.per('x...x...x...x...', 36, .25, .8), -9, 0, 0, typ='k'); u.sy(beben, u.per('....x.......x..x', 60, .25, .5), -13, 0, .1, typ='s'); u.sy(beben, u.per('..x...x...x...x.', 80, .25, .4), -19, .2, 0, typ='h')
    return mix(u, sala='pokoj', wet=.5, lufs=-20)

@motyw
def las():
    """las noca: kalimba, okaryna, niskie smyczki"""
    u = U(76, 20, seed=41); A = u.ak('Dm Dm G/D Dm Bb C Dm Dm Dm Am Bb F Gm Dm/F C Dm Bb C Am Dm')
    u.tr(108, u.arp(A, [0, None, 2, 1, None, 3, 2, None], .5, 62, .5, .6), -4, -.3, .4); u.tr(48, u.pad(A, 48, .4), -10, 0, .5, eq=dict(lp=1800)); u.tr(43, u.bas(A, ((0, 0, 3.6),), 33, .4), -9, 0, .25)
    u.tr(79, u.mel('-:4 | A4:1.5 C5:.5 D5:2 | B4:1 D5:1 G5:2 | F5:1 E5:1 D5:2 | -:1 D5:1 F5:1 D5:1 | E5:1.5 D5:.5 C5:2 | A4:4 | -:4 | F5:1.5 E5:.5 D5:1 A4:1 | C5:1 E5:1 A5:2 | G5:1 F5:1 D5:2 | C5:1 F5:1 A5:2 | Bb5:1 G5:1 D5:2 | A5:1 F5:1 D5:2 | E5:1 G5:1 C5:2 | D5:4 | -:1 F5:1 D5:1 Bb4:1 | C5:1 E5:1 G5:2 | E5:1 C5:1 A4:2 | D5:4 |', v=.48), 0, .15, .55); u.tr(46, u.arp(A, [None] * 6 + [4, 5], .5, 62, .3), -15, .35, .5)
    return mix(u, sala='plener', wet=1)

@motyw
def nocne():
    """nokturn pod gwiazdami: fortepian w triolach, smyczki"""
    u = U(60, 16, seed=42, hum=.016); A = u.ak('E C#m A B E G#m A B7 C#m G#m A E/G# F#m B7 E B7')
    u.tr(0, [(t + i / 3, voic(c, 52, 5)[(0, 2, 3, 2, 3, 4, 3, 2, 3, 2, 1, 2)[i]], .9, .32 + .06 * (i % 3 == 0)) for t, d, c in A for i in range(12)], -6, -.15, .4); u.tr(0, u.bas(A, ((0, 0, 3.9),), 33, .38), -8, -.1, .3)
    u.tr(0, u.mel('B4:2 E5:1 G#5:1 | G#5:1.5 F#5:.5 E5:2 | C#5:1 E5:1 A5:2 | F#5:3 D#5:1 | B4:1 E5:1 G#5:1 B5:1 | B5:1.5 A#5:.5 G#5:2 | C#6:1 B5:1 A5:1 E5:1 | F#5:4 | G#5:2 E5:1 C#5:1 | D#5:2 B4:2 | C#5:1 E5:1 A5:1.5 G#5:.5 | G#5:2 B4:2 | A4:1 C#5:1 F#5:1 A5:1 | A5:1 F#5:1 D#5:2 | E5:4 | -:2 F#5:1 D#5:1 |', v=.5), 0, .12, .5); u.tr(49, u.pad(A, 52, .3), -14, 0, .6)
    return mix(u, sala='hala', wet=.8)

@motyw
def zorza():
    """lodowe swiatlo: szklo, chor, harfa w gorze"""
    u = U(58, 14, seed=43); A = u.ak('Am:8 Fmaj7:8 C:8 G:8 Dm9:8 Fmaj7:8 G:8')
    u.tr(53, u.pad(A, 57, .4), -6, 0, .7); u.sy(superpila, u.pad(A, 52, .5), -8, 0, .5, cut=1100, a=2.5, r=3.5, det=9); u.sy(sinus, u.bas(A, ((0, 0, 7.6),), 33, .5), -9, 0, .2, a=2, r=3)
    u.sy(szklo, u.mel('E5:4 A5:4 | C6:5 A5:3 | G5:4 E5:2 C5:2 | D5:6 B4:2 | F5:4 A5:4 | E5:5 C5:3 | D5:4 B4:4 |'.replace('|', ''), v=.5), 0, .15, .7, a=.8, r=3); u.tr(46, u.arp(A, [None, 0, 2, 3, 4, 5, None, None, None, None, None, None, 5, 4, 3, None], .5, 69, .35, 2), -8, -.3, .7)
    return mix(u, sala='katedra', wet=.8)

@motyw
def bree():
    """wieczor w gospodzie: lutnia, flet prosty, skrzypce, bebenek"""
    u = U(112, 28, seed=44); A = u.ak('Em D Em Bm Em D Em:2 D:2 Em G D Em Bm C D Em Em G D Am Em C G D D Em D C Em')
    u.tr(24, u.arp(A, [0, 2, 1, 3, 0, 2, 3, 1], .5, 52, .5, .6), -5, -.3, .2); u.tr(32, u.bas(A, ((0, 0, 1.5), (2, 1, 1.2)), 28, .5), -8, 0, .1); u.tr(0, u.per('x..x..x.', 64, .5, .35) + u.per('..x...x.', 54, .5, .22), -15, .2, .2, dr=True)
    a = 'E5:1 G5:.5 F#5:.5 E5:1 B4:1 | D5:1 F#5:.5 E5:.5 D5:1 A4:1 | B4:.5 D5:.5 E5:1 G5:1 E5:1 | F#5:1.5 E5:.5 D5:1 B4:1 | E5:1 G5:.5 F#5:.5 E5:1 B5:1 | A5:1 F#5:1 D5:1 F#5:1 | G5:.5 F#5:.5 E5:1 D5:1 F#5:1 | E5:3 -:1 | '
    u.tr(74, u.mel(a + 'G5:1 B5:1 D5:1 G5:1 | F#5:1 A5:1 D5:2 | G5:1.5 F#5:.5 E5:1 G5:1 | F#5:1 D5:1 B4:2 | C5:1 E5:1 G5:1 E5:1 | D5:1 F#5:1 A5:1 F#5:1 | E5:3 -:1 | -:4 |', v=.5), 0, .1, .3)
    u.tr(40, u.mel('B4:1.5 D5:.5 G5:2 | F#5:1.5 E5:.5 D5:2 | C5:1 E5:1 A5:1 E5:1 | G5:1.5 F#5:.5 E5:2 | E5:1 G5:1 C5:2 | D5:1 G5:1 B5:2 | A5:1.5 G5:.5 F#5:2 | F#5:1 A5:1 D5:2 | E5:1 G5:1 B4:2 | D5:1 F#5:1 A4:2 | E5:1 C5:1 G4:2 | B4:1 E5:1 E5:2 |', v=.45, start=64), -1, -.05, .35)
    return mix(u, sala='salon', wet=.9)

@motyw
def ithilien():
    """kwitnacy ogrod: harfa, oboj, flet"""
    u = U(80, 20, seed=45); A = u.ak('G Bm C D G Em Am7 D Em Bm C G/B Am C D D G Bm C D')
    u.tr(46, u.arp(A, [0, 1, 2, 3, 4, 3, 2, 1], .5, 55, .42, 1.3), -5, -.3, .45); u.tr(49, u.pad(A, 55, .35), -10, .1, .5); u.tr(43, u.bas(A, ((0, 0, 3.7),), 31, .35), -11, 0, .25)
    u.tr(68, u.mel('D5:2 G5:1 F#5:.5 E5:.5 | D5:1.5 C#5:.5 B4:2 | E5:1 G5:1 C5:1 E5:1 | D5:3 A4:1 | B4:1 D5:1 G5:1.5 A5:.5 | G5:1.5 F#5:.5 E5:2 | C5:1 E5:1 A5:1 G5:1 | F#5:3 -:1 |', v=.45), -1, -.1, .4)
    u.tr(73, u.mel('G5:1.5 A5:.5 B5:1 G5:1 | F#5:2 D5:2 | E5:1 G5:1 C6:1 B5:.5 A5:.5 | B5:2 G5:2 | A5:1 E5:1 C5:1 E5:1 | G5:1.5 F#5:.5 E5:2 | D5:1 F#5:1 A5:2 | F#5:2 D5:2 | D5:2 G5:1 B5:1 | A5:.5 G5:.5 F#5:1 D5:2 | E5:1 G5:1 E5:1 C5:1 | D5:3 -:1 |', v=.48, start=32), 0, .15, .45)
    return mix(u, sala='plener', wet=1)

@motyw
def przystanie():
    """pozegnanie nad morzem: fortepian, smyczki, cichy glos"""
    u = U(66, 16, seed=46, hum=.016); A = u.ak('C Fmaj7 Am G Fmaj7 C/E Dm7 G Am Em Fmaj7 C Dm7 Am Fmaj7 G7sus4')
    u.tr(0, u.arp(A, [0, 2, 3, 4, 3, 2, 3, 2], .5, 48, .38, 1.4), -5, -.15, .4); u.tr(49, u.pad(A, 52, .4), -7, .1, .55); u.tr(43, u.bas(A, ((0, 0, 3.8),), 33, .35), -10, 0, .3)
    u.tr(53, u.mel('E5:3 D5:1 | C5:2 A4:2 | C5:1.5 D5:.5 E5:2 | D5:3 B4:1 | A4:1 C5:1 F5:1 E5:1 | G5:2 E5:2 | D5:1.5 E5:.5 F5:1 A4:1 | B4:2 D5:2 | E5:2 A5:2 | G5:1.5 F#5:.5 E5:2 | A5:1 G5:1 E5:1 C5:1 | E5:3 C5:1 | F5:1.5 E5:.5 D5:2 | E5:1 C5:1 A4:2 | A4:1 C5:1 E5:1 F5:1 | D5:4 |', v=.5), -2, 0, .6)
    u.tr(0, u.mel('E5:3 D5:1 | C5:2 A4:2 | C5:1.5 D5:.5 E5:2 | D5:3 B4:1 | A4:1 C5:1 F5:1 E5:1 | G5:2 E5:2 | D5:1.5 E5:.5 F5:1 A4:1 | B4:2 D5:2 | E5:2 A5:2 | G5:1.5 F#5:.5 E5:2 | A5:1 G5:1 E5:1 C5:1 | E5:3 C5:1 | F5:1.5 E5:.5 D5:2 | E5:1 C5:1 A4:2 | A4:1 C5:1 E5:1 F5:1 | D5:4 |', v=.45), 0, .1, .4)
    return mix(u, sala='hala', wet=.9)

@motyw
def isengard():
    """kuznie: ciezki marsz, kowadla, niska blacha"""
    u = U(92, 20, seed=47); A = u.ak('Em Em C Em Em Em F Em Am Em C B5 Em Em C Em G F Em Em')
    u.tr(48, u.bas(A, tuple((i * .5, (0, 0, 2, 0, 0, 1, 0, 0)[i], .35) for i in range(8)), 28, .6), -4, 0, .25); u.tr(116, u.per('X..x..x.X..x.xx.', 40, .25, .6), -5, 0, .35); u.tr(58, u.bas(A, ((0, 0, 1.6), (2.5, 0, .8)), 28, .5), -7, .1, .3)
    u.tr(57, u.mel('E3:3 F3:1 | E3:2 B3:2 | C4:3 B3:1 | G3:4 | E3:1.5 G3:.5 B3:2 | E4:2 D4:1 B3:1 | C4:2 A3:2 | B3:4 | C4:3 A3:1 | B3:2 G3:2 | G3:1.5 A3:.5 G3:2 | F#3:4 | E3:3 F3:1 | E3:2 B3:2 | C4:1.5 D4:.5 E4:2 | B3:4 | D4:3 B3:1 | C4:2 A3:2 | B3:1 G3:1 F#3:1 G3:1 | E3:4 |', v=.5), 0, -.1, .4)
    u.tr(14, [(b * 4 + x, N('B5'), .5, .3) for b in range(20) for x in ((1, 3) if b % 2 else (1, 2.5, 3))], -14, .35, .5, eq=dict(hp=900)); u.tr(44, u.pad(A, 52, .35), -13, 0, .5)
    return mix(u, sala='hala', wet=.8)

@motyw
def puszcza():
    """mroczna puszcza: pizzicato, klarnet basowy, czelesta chromatyczna"""
    u = U(80, 20, seed=48); A = u.ak('Bm Bm G F# Bm Em Cdim7 F#7 Bm Bm G Em C#m7b5 F#7 Bm Gm Bm C F#7 F#7')
    u.tr(45, u.arp(A, [0, None, 2, None, 1, None, 3, 2], .5, 47, .5, .3), -4, -.3, .35); u.tr(43, u.bas(A, ((0, 0, 2.8),), 28, .4), -7, 0, .25); u.tr(44, u.pad(A, 50, .3), -12, 0, .5, eq=dict(lp=2600))
    u.tr(71, u.mel('B3:2 D4:1 C#4:1 | B3:2 F#3:2 | G3:1 B3:1 D4:1 E4:1 | C#4:3 A#3:1 | B3:1 D4:1 F#4:2 | E4:1.5 D4:.5 B3:2 | C4:1 Eb4:1 F#4:1 Eb4:1 | E4:2 C#4:2 | F#4:2 D4:1 B3:1 | F#4:1.5 E4:.5 D4:2 | B3:1 D4:1 G4:2 | E4:1 G4:1 B3:2 | C#4:1 E4:1 G4:1 E4:1 | F#4:2 A#3:2 | B3:3 D4:1 | Bb3:2 D4:2 | D4:1 C#4:1 B3:2 | C4:2 G3:2 | A#3:2 C#4:2 | F#3:4 |', v=.5), 0, .1, .45)
    u.tr(8, u.mel('-:4 | -:2 F#5:.5 F5:.5 F#5:1 | -:4 | -:2 A#5:.5 A5:.5 F#5:1 | -:4 | -:2 G5:.5 F#5:.5 E5:1 | -:4 | -:2 E5:.5 D#5:.5 C#5:1 | -:4 | -:2 B5:.5 A#5:.5 B5:1 | -:4 | -:2 E5:.5 F5:.5 G5:1 | -:4 | -:2 C#6:.5 A#5:.5 F#5:1 | -:4 | -:2 D5:.5 C#5:.5 Bb4:1 | -:4 | -:2 G5:.5 E5:.5 C5:1 | -:4 | -:2 A#5:.5 F#5:.5 E5:1 |', v=.4), -6, .3, .6)
    return mix(u, sala='hala', wet=.9)

@motyw
def emynmuil():
    """labirynt skal: rozek angielski, harfa, niskie smyczki"""
    u = U(62, 16, seed=49); A = u.ak('Fm Db Bbm C Fm Eb Db C Bbm Fm Db Ab Bbm Gm7b5 C7 Fm')
    u.tr(46, u.arp(A, [0, 2, 3, 5, 4, 3, 2, 1], .5, 48, .42, 1.6), -5, -.3, .5); u.tr(49, u.pad(A, 48, .4), -7, 0, .5, eq=dict(lp=2400)); u.tr(43, u.bas(A, ((0, 0, 3.8),), 29, .4), -8, 0, .3)
    u.tr(69, u.mel('C4:2 F4:1 Ab4:1 | Ab4:1.5 G4:.5 F4:2 | Db4:1 F4:1 Bb4:2 | G4:3 E4:1 | F4:1.5 G4:.5 Ab4:1 C5:1 | Bb4:2 G4:2 | Ab4:1 F4:1 Db4:2 | E4:2 C4:2 | Db5:1.5 C5:.5 Bb4:2 | C5:2 Ab4:2 | F4:1 Ab4:1 Db5:1 C5:1 | C5:2 Eb4:2 | Bb4:1 Ab4:1 F4:2 | G4:1 Bb4:1 Db4:2 | E4:2 G4:2 | F4:4 |', v=.5), 0, .12, .55)
    u.tr(77, u.mel('-:4 | -:4 | -:4 | -:2 C5:2 | -:4 | -:2 Bb5:1 G5:1 | -:4 | -:2 G5:1 E5:1 | -:4 | -:2 C6:1 Ab5:1 | -:4 | -:2 Eb5:2 | -:4 | -:4 | -:2 E5:1 G5:1 | -:4 |', v=.35), -8, -.2, .8)
    return mix(u, sala='katedra', wet=.6)

@motyw
def bagna():
    """bledne ogniki: szklana harmonia, chor szeptem, puste kwinty"""
    u = U(52, 12, seed=50); A = u.ak('Am:8 Bb/A:8 Am:8 F:8 Dm:8 E7:8')
    u.sy(szklo, u.mel('E5:3 A5:1 C6:4 | Bb5:3 F5:1 D5:4 | E5:2 C5:2 A4:4 | F5:3 A5:1 C5:4 | A5:3 F5:1 D5:4 | G#5:4 E5:2 B4:2 |'.replace('|', ''), v=.5), 0, .15, .7, a=.5, r=3); u.tr(53, u.pad(A, 52, .35), -7, 0, .7, eq=dict(lp=2200)); u.sy(superpila, u.pad(A, 45, .5), -9, 0, .5, cut=380, a=2.5, r=3, det=16)
    u.sy(sinus, u.bas(A, ((0, 0, 7.6),), 33, .6), -6, 0, .25, a=2, r=3, harm=((1, 1), (1.5, .25), (2, .3))); u.tr(8, echo(u.mel('-:5 A5:.5 G#5:.5 -:2 | -:8 | -:4 C6:.5 B5:.5 -:3 | -:8 | -:5 F5:.5 E5:.5 -:2 | -:3 G#5:.5 B5:.5 -:4 |'.replace('|', ''), v=.35), .75, 3, .55), -10, -.35, .8); u.tr(43, u.bas(A, ((0, 0, 7.8),), 28, .3), -11, 0, .4)
    return mix(u, sala='katedra', wet=.8)
