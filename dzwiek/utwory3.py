"""3.19.0: Grabow nad Prosna, 11 listopada (Halloween: ElevenLabs)"""
from silnik import *
from utwory1 import M, motyw, mix

@motyw
def niepodleglosc():
    """'Pozegnanie Ojczyzny' – polonez a-moll przypisywany M. K. Oginskiemu (domena publiczna): fortepian, skrzypce, flet, smyczki"""
    h = 'Am Am Am Dm E7 Am E7 Am E7 E7:2 Am:1 '; u = U(76, 38, 3, seed=61, hum=.01); A = u.ak(h + h + 'E7 Am E7 Am E7 E7 E E7 ' + h)
    a = ('E5:1.5 D#5:.25 E5:.25 F5:.5 E5:.5 | C5:.5 C5:.25 B4:.25 A4:1.5 C5:.5 | E5:.5 E5:.5 A5:1.5 E5:.5 | G5:.5 F#5:.5 F5:1.5 D5:.5 | B5:.75 A5:.25 G#5:.75 F5:.25 E5:.75 D5:.25 | E5:.75 D5:.25 C5:1.5 A4:.5 | '
         'B4:.25 C5:.25 B4:.25 A4:.25 B4:.25 D5:.25 F5:.25 E5:.25 D5:.25 C5:.25 B4:.25 C5:.25 | A4:.25 C5:.25 E5:.25 A5:.25 C6:1.5 A5:.5 | B5:.25 C6:.25 B5:.25 A5:.25 B5:.25 D6:.25 F6:.25 E6:.25 D6:.25 C6:.25 B5:.25 A5:.25 | G#5:.25 A5:.25 B5:.25 G#5:.25 B5:1 A5:.5 -:.5 | ')
    b = ('G#5:.5 B5:.5 E6:1.5 D6:.5 | C6:1.5 F6:.25 E6:.25 D6:.25 C6:.25 B5:.25 A5:.25 | G#5:.25 E5:.25 G#5:.25 B5:.25 E6:1.5 D6:.5 | C6:1 C6:.25 A5:.25 F6:.25 E6:.25 D6:.25 C6:.25 B5:.25 A5:.25 | G#5:.25 E4:.25 B4:.25 A4:.25 G#4:.25 B4:.25 D5:.25 C5:.25 B4:.25 D5:.25 F5:.25 E5:.25 | '
         'D5:.25 G#5:.25 B5:.25 A5:.25 G#5:.25 B5:.25 D6:.25 C6:.25 B5:.25 D6:.25 F6:.25 E6:.25 | E6:1.5 E6:.5 E6:.5 E6:.5 | E6:1.5 E6:.5 E6:.5 E6:.5 | ')
    u.tr(0, u.mel(a, 0, .5, .98, acc=.1), 0, 0, .35); u.tr(40, u.mel(a, 0, .5, 1.0, 30, .08), 0, -.18, .45, eq=dict(lp=7200)); u.tr(0, u.mel(a, 0, .32, .98, 30), -11, .2, .35)
    u.tr(73, u.mel(b, 0, .45, .98, 60, .08), 0, .15, .45); u.tr(0, u.mel(b, 0, .35, .98, 60), -8, -.05, .35); u.tr(48, u.mel(a, 0, .5, 1.02, 84, .08), 0, -.12, .5); u.tr(0, u.mel(a, 0, .42, .98, 84), -4, .12, .35); u.tr(42, u.mel(a, -12, .4, 1.0, 84, .05), -9, .28, .4)
    R = ((0, .4, .5), (.5, .2, .34), (.75, .2, .36), (1, .4, .42), (1.5, .4, .34), (2, .4, .42), (2.5, .4, .34))   # rytm poloneza
    u.tr(0, [(t + x - (0 if d == 3 else 0), p, l, v * (.8 if t < 30 else .9)) for t, d, c in A for x, l, v in R if x < d and x > 0 for p in voic(c, 52)], -10, .12, .3)
    u.tr(45, [(t + x, p, l, v) for t, d, c in A if t >= 30 for x, l, v in R if x < d for p in voic(c, 55)[:3]], -12, .35, .35)
    u.tr(43, u.bas(A, ((0, 0, .9), (1, 1, .45), (2, 1, .45)), 33, .45), -8, 0, .25); u.tr(49, u.pad(A, 57, .32), -12, 0, .55); u.tr(60, [(t, p, d, .3) for t, d, c in A if t >= 84 for p in voic(c, 53)[:2]], -15, .2, .6)
    return mix(u, sala='salon', wet=.95)

@motyw
def grabow():
    """niedzielne popoludnie na rynku: walczyk z akordeonem, klarnetem i skrzypcami (kompozycja wlasna)"""
    a = 'G G C G Em Am D7 D7 G G C G Em Am D7 G '; b = 'C C G G D7 D7 G G C C G Em Am D7 G G '; c = 'Em B7 Em Em Am D7 G B7 Em B7 Em C Am B7 Em D7 '; u = U(134, 64, 3, seed=62, hum=.013); A = u.ak(a + b + c + a)
    ma = 'D5:2 B4:1 | G4:1 B4:1 D5:1 | E5:1.5 D5:.5 C5:1 | B4:3 | B4:1 E5:1 G5:1 | E5:1.5 D5:.5 C5:1 | A4:1 C5:1 F#5:1 | C5:1 B4:1 A4:1 | D5:2 B4:1 | G4:1 B4:1 D5:1 | G5:1.5 F#5:.5 E5:1 | D5:3 | E5:1 G5:1 B5:1 | A5:1.5 G5:.5 E5:1 | F#5:1 D5:1 A4:1 | G4:3 | '
    mb = 'G5:1.5 E5:.5 C5:1 | E5:2 G5:1 | B4:.5 D5:.5 G5:1 D5:1 | B4:3 | A4:.5 C5:.5 F#5:1 E5:1 | D5:1 C5:1 A4:1 | B4:.5 D5:.5 G5:1 F#5:1 | G5:3 | E5:.5 G5:.5 C6:1 B5:1 | A5:1 G5:1 E5:1 | D5:.5 G5:.5 B5:1 A5:1 | G5:2 E5:1 | C5:1 E5:1 A5:1 | F#5:1.5 E5:.5 D5:1 | G5:3 | -:3 | '
    mc = 'B4:1 E5:1 F#5:1 | F#5:1.5 A5:.5 D#5:1 | E5:2 B4:1 | G4:3 | C5:1 E5:1 A5:1 | F#5:1.5 E5:.5 D5:1 | B4:1 D5:1 G5:1 | F#5:3 | G5:1 B5:1 G5:1 | F#5:1 D#5:1 B4:1 | E5:1 G5:1 B5:1 | G5:1 E5:1 C5:1 | C5:1 E5:1 A5:1 | A5:1 F#5:1 D#5:1 | E5:3 | F#5:1 E5:1 D5:1 | '
    k = 'B4:3 | D5:3 | C5:3 | D5:2 B4:1 | G4:3 | A4:3 | F#4:3 | A4:2 C5:1 | B4:3 | D5:3 | C5:2 E5:1 | B4:3 | G4:3 | C5:3 | A4:2 F#4:1 | G4:3 | '
    u.tr(21, u.mel(ma, 0, .5), 0, -.12, .28); u.tr(71, u.mel(mb, 0, .5, .97, 48), 0, .12, .35); u.tr(40, u.mel(mc, 0, .48, 1.0, 96), 0, -.1, .4, eq=dict(lp=7000)); u.tr(21, u.mel(ma, 0, .5, start=144), -1, -.12, .28); u.tr(71, u.mel(ma, 0, .42, .97, 144), -5, .15, .35); u.tr(40, u.mel(k, 0, .4, 1.02, 144), -8, .3, .4)
    u.tr(40, u.mel(k, 0, .35, 1.02), -13, .3, .4); u.tr(24, [(t + x, p, .55, .42) for t, d, q in A for x in (1, 2) for p in voic(q, 55)], -8, .3, .2); u.tr(21, [(t + x, p, .4, .32) for t, d, q in A for x in (1, 2) for p in voic(q, 57)[:3]], -15, -.35, .25)
    u.tr(32, u.bas(A, ((0, 0, 1.3), (2, 1, .5)), 31, .55), -6, 0, .12); u.tr(9, [(t, N('D6') if CH(q)[1] in (2, 7, 11) else N('E6'), 1.5, .22) for i, (t, d, q) in enumerate(A) if i % 8 == 0], -20, .4, .6)
    return mix(u, sala='plener', wet=.75)
