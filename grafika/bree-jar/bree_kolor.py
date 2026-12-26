# ostatnie poprawki koloru Bree po malowaniu: python bree_kolor.py <bree.npy> <wynik.png>   (zapisuje tez nowe_tla/bree_uklad.json: latarnie i dym dla gry)
import sys, os, json, numpy as np; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from malarsko import wczytaj, pisz, maluj, rozmyj
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); LUM = np.array([.2126, .7152, .0722])
I = wczytaj(sys.argv[1]); H, W = I.shape[:2]; k = W / 1600; Y, X = np.mgrid[0:H, 0:W] / k; I[(X > 1583) & (Y > 346) & (Y < 370)] = I[(X > 1583) & (Y > 372) & (Y < 396)][:int(((X > 1583) & (Y > 346) & (Y < 370)).sum())]   # przeswit przy prawej krawedzi
A = maluj(I, 3., .75); g = (A @ LUM)[..., None]
blo = (ss(690, 800, Y) * (1 - .5 * ss(1000, 760, Y)))[..., None] * ss(600, 700, Y)[..., None]                                       # bloto: ciemniejsze, mniej piaskowe
A = A * (1 - .34 * blo) + (g * np.array([1.02, .93, .82]) * .66 - A * .66) * blo * .45
wo = ((X > 600) & (X < 900) & (Y > 660))[..., None] * ss(.30, .75, g); A = A * (1 - .30 * wo) * (1 - wo * np.array([.0, .24, .58]))   # odbicia latarn w kaluzach mniej jaskrawe
c = np.clip((A[..., 0:1] - A[..., 2:3] - .12) * 3.2, 0, 1) * ss(.38, .72, g); A = A * (1 - c * np.array([.03, .15, .38])); A = A * (1 - .10 * c)   # okna: gleboki bursztyn zamiast rozowawej bieli
A = np.clip(A, 0, 1) ** .92; g = (A @ LUM)[..., None]; A = A + ss(.22, .0, g) * np.array([-.002, .003, .012]); A = A + .10 * (A - rozmyj(A, 1.4 * k)); pisz(np.clip(A, 0, 1), sys.argv[2])
U = {'swiatla': [[71, 382, 14], [1215, 418, 11], [656, 448, 5], [652, 472, 4], [700, 478, 3]], 'dym': [[797, 86, .85, '#9aa6b8', .20], [735, 206, .5, '#9aa6b8', .18]]}
json.dump(U, open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[2])), 'bree_uklad.json'), 'w')); print('bree gotowe', A.shape, round(float(A.mean() * 255), 1))
