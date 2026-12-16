"""Silnik muzyki do gry: zapis nutowy -> fluidsynth (próbki instrumentów) + własne syntezatory -> pętla bez szwu.
Każdy utwór jest renderowany dwa razy pod rząd; bierzemy drugie powtórzenie, więc wybrzmienia z końca wchodzą w początek."""
import numpy as np, subprocess, tempfile, os, re, mido, random
from scipy.signal import fftconvolve, butter, sosfilt, lfilter
import soundfile as sf
SR = 48000
SF = os.environ.get('WQ_SF', '/home/claude/audio/sf/ms.sf3')
# ---------------------------------------------------------------- nuty
PC = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def N(s):
    """'F#4' -> 66"""
    if isinstance(s, (int, np.integer)): return int(s)
    m = re.match(r'([A-G])([#b]*)(-?\d)$', s); assert m, s
    return PC[m[1]] + m[2].count('#') - m[2].count('b') + 12 * (int(m[3]) + 1)
QU = {'': (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 7, 10), 'maj7': (0, 4, 7, 11), 'm7': (0, 3, 7, 10), 'm9': (0, 3, 7, 10, 14), 'maj9': (0, 4, 7, 11, 14), '9': (0, 4, 7, 10, 14), '6': (0, 4, 7, 9), 'm6': (0, 3, 7, 9),
      'sus2': (0, 2, 7), 'sus4': (0, 5, 7), 'add9': (0, 4, 7, 14), 'madd9': (0, 3, 7, 14), 'dim': (0, 3, 6), 'dim7': (0, 3, 6, 9), 'm7b5': (0, 3, 6, 10), 'aug': (0, 4, 8), '5': (0, 7), '7b9': (0, 4, 7, 10, 13), '13': (0, 4, 10, 14, 21), 'maj7#11': (0, 4, 7, 11, 18), '7sus4': (0, 5, 7, 10)}
def CH(s):
    """'F#m7/C#' -> (bas, pryma, skladniki)"""
    b = None
    if '/' in s: s, b = s.split('/')
    m = re.match(r'([A-G][#b]?)(.*)$', s); r = N(m[1] + '4') % 12; q = QU[m[2]]
    return (N(b + '4') % 12 if b else r), r, q
def voic(s, lo=55, n=None):
    """uklad skupiony: skladniki akordu tuz powyzej dzwieku lo"""
    _, r, q = CH(s); v = sorted({lo + ((r + x - lo) % 12) for x in q}); return v if n is None else (v + [x + 12 for x in v] + [x + 24 for x in v])[:n]
# ---------------------------------------------------------------- utwor
class U:
    def __init__(s, bpm, bars, beats=4, seed=1, swing=0, hum=.012):
        s.bpm, s.bars, s.beats, s.sw, s.hum = bpm, bars, beats, swing, hum; s.P = []; s.R = random.Random(seed); s.sek = 60 / bpm; s.L = bars * beats * s.sek; s.syn = []
    def tr(s, prog, ev, vol=0, pan=0, rev=.3, bank=0, hum=None, dr=False, eq=None, det=0):
        """ev: [(poczatek w cwiercnutach, wysokosc, dlugosc, glosnosc 0..1)]; vol = glosnosc partii w dB wzgledem melodii (kazda partia jest najpierw wyrownana)"""
        s.P.append(dict(prog=prog, ev=ev, vol=vol, pan=pan, rev=rev, bank=bank, hum=s.hum if hum is None else hum, dr=dr, eq=eq, det=det)); return s
    def sy(s, fn, ev, vol=0, pan=0, rev=.3, eq=None, **k): s.syn.append(dict(fn=fn, ev=ev, vol=vol, pan=pan, rev=rev, eq=eq, k=k)); return s
    # ---- budowanie partii
    def mel(s, txt, tr=0, v=.7, leg=.95, start=0, acc=.12):
        """'E4:1 G4:.5 -:.5 | A4:2' – kreski taktowe sprawdzaja rachunek"""
        t = start; out = []; bar0 = t
        for tok in txt.split():
            if tok == '|':
                d = (t - bar0); assert abs(d / s.beats - round(d / s.beats)) < 1e-6, f'takt {t}: {txt[:60]} ... {tok} {d}'; continue
            p, d = tok.rsplit(':', 1); d = eval(d) if '/' in d else float(d)
            if p != '-':
                for q in p.split('+'):
                    a = acc * (1 if abs(t % s.beats) < 1e-6 else .4 if abs(t % 1) < 1e-6 else 0); out.append((t, N(q) + tr, d * leg, min(1, v + a)))
            t += d
        return out
    def rep(s, ev, per, n, start=0): return [(t + i * per + start, p, d, v) for i in range(n) for t, p, d, v in ev]
    def ak(s, pr):
        """progresja: 'Am F:2 C G' -> [(poczatek, dl, akord)], domyslnie 1 takt"""
        t = 0; o = []
        for x in pr.split():
            c, d = (x.split(':') + [None])[:2]; d = float(d) if d else s.beats; o.append((t, d, c)); t += d
        assert abs(t - s.bars * s.beats) < 1e-6 or (s.bars * s.beats) % t == 0, f'progresja {t} cwiercnut, utwor {s.bars * s.beats}'
        k = int(round(s.bars * s.beats / t)); return [(a + i * t, d, c) for i in range(k) for a, d, c in o]
    def pad(s, A, lo=55, v=.5, n=None, leg=1.02): return [(t, p, d * leg, v) for t, d, c in A for p in voic(c, lo, n)]
    def arp(s, A, pat, st=.5, lo=55, v=.5, dur=None, acc=.1, n=8):
        """pat: indeksy skladnikow (None = pauza), st = krok w cwiercnutach"""
        o = []
        for t, d, c in A:
            w = voic(c, lo, n)
            for i in range(int(round(d / st))):
                k = pat[i % len(pat)]
                if k is None: continue
                for kk in (k if isinstance(k, tuple) else (k,)): o.append((t + i * st, w[kk % len(w)] + 12 * (kk // len(w)), (dur or st * 1.6), v + (acc if i % len(pat) == 0 else 0)))
        return o
    def bas(s, A, pat=((0, 0, 1),), lo=33, v=.65):
        """pat: (przesuniecie w cw., skladnik: 0 pryma 1 kwinta 2 oktawa 3 tercja, dlugosc)"""
        o = []
        for t, d, c in A:
            b, r, q = CH(c); p = lo + (b - lo) % 12; f = [p, p + 7 if p + 7 < lo + 16 else p - 5, p + 12, p + q[1]]
            for a, k, l in pat:
                if a < d: o.append((t + a, f[k], min(l, d - a) if l < 90 else d, v))
        return o
    def walk(s, A, lo=31, v=.7):
        o = []
        for i, (t, d, c) in enumerate(A):
            b, r, q = CH(c); p = lo + (b - lo) % 12; nx = lo + (CH(A[(i + 1) % len(A)][2])[0] - lo) % 12; n = int(d)
            F = {4: [p, p + q[1], p + q[2], nx + (1 if nx < p + q[2] else -1)], 2: [p, nx + (1 if nx <= p else -1)], 3: [p, p + q[1], nx + 1], 1: [p]}[n]
            if n == 4 and s.R.random() < .35: F[1], F[2] = p + q[2], p + q[1]
            o += [(t + k, f, .92, v - .06 * (k % 2)) for k, f in enumerate(F)]
        return o
    def str_(s, A, pat, lo=52, v=.5, n=5, sp=.018, dur=.9):
        """bicie gitary: pat np. 'D-DU-UDU' po osemkach"""
        o = []
        for t, d, c in A:
            w = voic(c, lo, n); m = int(round(d / .5))
            for i in range(m):
                x = pat[i % len(pat)]
                if x == '-': continue
                W = w if x == 'D' else w[::-1][:3] if x == 'U' else w[:2]; vv = v * (1 if x == 'D' else .72)
                o += [(t + i * .5 + j * sp * s.bpm / 60, p, dur, vv * (1 - .05 * j)) for j, p in enumerate(W)]
        return o
    def per(s, pat, nr, st=.25, v=.6, bars=None, sparse=1):
        """'x..x' -> bebny na kanale perkusyjnym; X = akcent"""
        o = []; p = pat.replace(' ', ''); L = len(p) * st; n = int(round(s.bars * s.beats / L))
        for k in range(n):
            for i, c in enumerate(p):
                if c != '.' and s.R.random() < sparse: o.append((k * L + i * st, nr, .2, v * (1.25 if c == 'X' else .55 if c == 'o' else 1)))
        return o
    # ---- render
    def _swing(s, t):
        if not s.sw: return t
        b = np.floor(t); f = t - b; return b + (f * (1 + s.sw) if f < .5 else .5 * (1 + s.sw) + (f - .5) * (1 - s.sw))
    def _fl(s, p):
        B = s.bars * s.beats; R = random.Random(len(p['ev']) * 7 + p['prog']); E = []
        for t, n, d, v in p['ev']:
            h = R.uniform(-1, 1) * p['hum']; vv = max(1, min(127, int(127 * v * p['vol0'] * R.uniform(.93, 1.05)))); tt = s._swing(t % B)
            for k in (0, 1, 2):
                a = (tt + k * B) * s.sek + h
                if k == 2 and tt * s.sek > 4: continue
                E.append((max(0, a), 1, n, vv)); E.append((max(0, a) + max(.05, d * s.sek), 0, n, 0))
        E.sort(key=lambda e: (e[0], e[1])); mid = mido.MidiFile(ticks_per_beat=960); tk = mido.MidiTrack(); mid.tracks.append(tk); ch = 9 if p['dr'] else 0
        tk.append(mido.MetaMessage('set_tempo', tempo=500000)); tk.append(mido.Message('control_change', channel=ch, control=0, value=p['bank'])); tk.append(mido.Message('program_change', channel=ch, program=p['prog'])); tk.append(mido.Message('control_change', channel=ch, control=91, value=0)); tk.append(mido.Message('control_change', channel=ch, control=93, value=0))
        last = 0
        for t, on, n, v in E:
            k = int(round(t * 1920)); tk.append(mido.Message('note_on' if on else 'note_off', channel=ch, note=int(n), velocity=v, time=k - last)); last = k
        with tempfile.TemporaryDirectory() as d:
            mid.save(d + '/a.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-R', '0', '-C', '0', '-g', '.5', '-r', str(SR), '-o', 'synth.polyphony=512', '-F', d + '/a.wav', SF, d + '/a.mid'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            x, _ = sf.read(d + '/a.wav', dtype='float32', always_2d=True)
        return x
    def render(s, sala='hala', wet=1, lufs=-19, jasno=0, szum=None):
        n = int(round(s.L * SR)); xf = int(.06 * SR); dry = np.zeros((n, 2), np.float32); send = np.zeros((n, 2), np.float32)
        for p in s.P:
            p['vol0'] = 1; x = s._fl(p); x = np.pad(x, ((0, max(0, 2 * n + xf - len(x))), (0, 0))); y = x[n:2 * n].copy(); w = np.linspace(0, 1, xf)[:, None]; y[:xf] = y[:xf] * w + x[2 * n:2 * n + xf] * (1 - w)
            s._mix(y, p, dry, send)
        for p in s.syn:
            y = np.zeros((n, 2), np.float32); R = np.random.RandomState(len(p['ev']))
            for t, nn, d, v in p['ev']:
                a = int(round(s._swing(t % (s.bars * s.beats)) * s.sek * SR)); z = p['fn'](440 * 2 ** ((nn - 69) / 12), d * s.sek, v, R, **p['k']); z = z if z.ndim == 2 else np.stack([z, z], 1)
                while len(z): m = min(len(z), n - a); y[a:a + m] += z[:m]; z = z[m:]; a = 0
            s._mix(y, p, dry, send)
        out = dry + wet * kolo(send, sala); out = filt(out, 'highpass', 32)
        if jasno: out = polka(out, 4200, jasno)
        if szum is not None: out = out + szum(n)
        return mistrz(out, lufs)
    def _mix(s, y, p, dry, send):
        e = p.get('eq')
        if e:
            if e.get('hp'): y = filt(y, 'highpass', e['hp'])
            if e.get('lp'): y = filt(y, 'lowpass', e['lp'])
        y = y * 10 ** ((-20 + p['vol'] - glosn(y)) / 20); pan = p['pan']; l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414
        if abs(pan) > .01:
            m = y.mean(1, keepdims=True); y = y * .5 + m * .5
        y = y * np.array([l, r], np.float32); dry += y; send += y * p['rev']
# ---------------------------------------------------------------- obrobka (wszystko cykliczne, zeby petla nie mial szwu)
def filt(x, ty, f, o=2):
    sos = butter(o, f, ty, fs=SR, output='sos'); k = min(len(x), SR); y = sosfilt(sos, np.concatenate([x[-k:], x]), axis=0); return y[k:].astype(np.float32)
def polka(x, f, db):
    h = filt(x, 'highpass', f, 1); return x + h * (10 ** (db / 20) - 1)
_IR = {}
SALE = dict(pokoj=(.55, .006, 6500, .9), salon=(.9, .010, 6000, .9), hala=(2.0, .022, 5200, 1), katedra=(4.2, .035, 4200, 1), jaskinia=(5.2, .045, 2600, 1), plener=(1.5, .05, 3600, .8), plyta=(2.6, .004, 8000, 1), kosmos=(7.0, .05, 3400, 1))
def ir(sala):
    if sala in _IR: return _IR[sala]
    T, pre, lp, g = SALE[sala]; n = int(T * 1.25 * SR); R = np.random.RandomState(hash(sala) % 1000 if 0 else sum(map(ord, sala))); t = np.arange(n) / SR; out = np.zeros((n + int(pre * SR), 2), np.float32)
    for c in (0, 1):
        z = R.randn(n); acc = np.zeros(n)
        for lo, hi, k in ((60, 400, 1.15), (400, 1600, 1.0), (1600, 5000, .62), (5000, 12000, .34)):
            hi = min(hi, 20000); b = sosfilt(butter(2, [lo, hi], 'bandpass', fs=SR, output='sos'), z); acc += b * 10 ** (-3 * t / (T * k))
        acc = sosfilt(butter(1, lp, 'lowpass', fs=SR, output='sos'), acc); acc[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); q = int(pre * SR); out[q:, c] = acc
        for k in range(7): a = int((.004 + .011 * (k + R.rand())) * SR); out[a, c] += .9 * .72 ** k * R.choice([-1, 1]) * .05 * np.abs(acc).max() * 6
    out *= g * .55 / np.sqrt((out ** 2).sum(0).mean()); _IR[sala] = out; return out
def kolo(x, sala):
    """splot cykliczny"""
    h = ir(sala); n = len(x); H = np.zeros((n, 2), np.float64)
    for i in range(0, len(h), n): H[:len(h[i:i + n])] += h[i:i + n]
    return np.fft.irfft(np.fft.rfft(x, axis=0) * np.fft.rfft(H, axis=0), n, axis=0).astype(np.float32)
def glosn(y):
    import pyloudnorm as pl, warnings
    warnings.simplefilter('ignore'); l = pl.Meter(SR).integrated_loudness(np.asarray(y, np.float64)); return l if np.isfinite(l) else -60
def mistrz(x, lufs=-19, szczyt=-1.5):
    import pyloudnorm as pl, warnings
    warnings.simplefilter('ignore'); m = pl.Meter(SR); y = np.concatenate([x, x[:SR]])
    for _ in range(3):
        l = m.integrated_loudness(y.astype(np.float64)); g = 10 ** ((lufs - l) / 20); x = x * g; pk = 10 ** (szczyt / 20)
        if np.abs(x).max() > pk: x = limit(x, pk)
        y = np.concatenate([x, x[:SR]])
        if abs(l - lufs) < .2: break
    return x.astype(np.float32)
def limit(x, pk):
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    a = np.abs(x).max(1); g = np.minimum(1, pk / np.maximum(a, 1e-9)); w = int(.006 * SR); g = minimum_filter1d(g, w * 2 + 1, mode='wrap'); g = uniform_filter1d(g, w * 2 + 1, mode='wrap'); return np.clip(x * g[:, None], -pk, pk)
# ---------------------------------------------------------------- wlasne syntezatory
def env(n, a, d, s, r, tot):
    """tot = dlugosc nuty w probkach; n calosc"""
    e = np.zeros(n); a, d, r = [max(1, int(q * SR)) for q in (a, d, r)]; t = np.arange(n)
    e = np.where(t < a, t / a, s + (1 - s) * np.exp(-(t - a) / (d / 3))); k = t >= tot; lv = e[min(tot, n - 1)]; return np.where(k, lv * np.exp(-(t - tot) / (r / 4)), e)
def saw(f, n, ph=0):
    t = (np.arange(n) * f / SR + ph) % 1; dt = f / SR; y = 2 * t - 1
    a = t < dt; q = t[a] / dt; y[a] -= q + q - q * q - 1; b = t > 1 - dt; q = (t[b] - 1) / dt; y[b] -= q * q + q + q + 1; return y
def superpila(f, d, v, R, cut=1800, a=.4, r=1.2, gl=7, det=11, szer=1, env_=0, s=.85, q=.7):
    tot = int(d * SR); n = tot + int(r * 1.3 * SR); o = np.zeros((n, 2)); e = env(n, a, .6, s, r, tot)
    for i in range(gl):
        c = (i - (gl - 1) / 2) / max(1, (gl - 1) / 2); z = saw(f * 2 ** (c * det / 1200), n, R.rand()); p = .5 + .5 * c * szer * (1 if i % 2 else -1); o[:, 0] += z * np.sqrt(1 - p); o[:, 1] += z * np.sqrt(p)
    o /= np.sqrt(gl); fc = np.minimum(cut * (1 + env_ * e), 16000) if env_ else cut
    sos = butter(2, min(cut * (1 + env_ * .5), 16000), 'lowpass', fs=SR, output='sos'); o = sosfilt(sos, o, axis=0); return (o * e[:, None] * v * .35).astype(np.float32)
def bas_an(f, d, v, R, cut=600, r=.12, res=1.2, env_=3, dec=.18):
    """analogowy bas: pila + kwadrat, obwiednia filtra"""
    tot = int(d * SR); n = tot + int(r * 2 * SR); x = saw(f, n) * .6 + np.sign(np.sin(2 * np.pi * f * .5 * np.arange(n) / SR)) * .25 + np.sin(2 * np.pi * f * np.arange(n) / SR) * .5; t = np.arange(n) / SR
    y = svf(x, np.minimum(cut * (1 + env_ * np.exp(-t / dec)), 9000), res); return (y * env(n, .004, .3, .8, r, tot) * v * .5).astype(np.float32)
def pluk(f, d, v, R, cut=2500, dec=.25, r=.3, sq=0, det=6):
    tot = int(d * SR); n = int((dec * 5 + r) * SR); t = np.arange(n) / SR; x = saw(f * 2 ** (det / 1200), n, R.rand()) + saw(f * 2 ** (-det / 1200), n, R.rand())
    if sq: x = np.sign(np.sin(2 * np.pi * f * t))
    y = svf(x, np.minimum(300 + cut * np.exp(-t / (dec * .6)), 12000), 1.1); return (y * np.exp(-t / dec) * np.minimum(1, t / .002) * v * .3).astype(np.float32)
def sinus(f, d, v, R, a=.8, r=2., vib=.0, harm=((1, 1), (2, .12), (3, .05)), trem=0):
    tot = int(d * SR); n = tot + int(r * 1.5 * SR); t = np.arange(n) / SR; ph = 2 * np.pi * f * t + (vib * f / 5 * np.sin(2 * np.pi * 5 * t) if vib else 0); o = sum(g * np.sin(k * ph + R.rand() * 6) for k, g in harm)
    return (o * env(n, a, .5, .9, r, tot) * (1 + trem * np.sin(2 * np.pi * 4.3 * t)) * v * .3).astype(np.float32)
def szklo(f, d, v, R, a=.35, r=2.5):
    """harmonijka szklana: dwa rozstrojone sinusy + dudnienie"""
    return sinus(f, d, v, R, a, r, harm=((1, 1), (1.003, .7), (2.01, .22), (3.0, .07), (4.02, .03)))
def fm(f, d, v, R, ratio=3.5, idx=3, dec=.5, r=.8, car=1, a=.002):
    """dzwony, elektryczne piano FM"""
    n = int((dec * 5 + r) * SR); t = np.arange(n) / SR; m = idx * np.exp(-t / (dec * .45)) * np.sin(2 * np.pi * f * ratio * t); return (np.sin(2 * np.pi * f * car * t + m) * np.exp(-t / dec) * np.minimum(1, t / a) * v * .32).astype(np.float32)
def chip(f, d, v, R, duty=.5, dec=0, vib=0, arp=None):
    """fala prostokatna jak w konsoli 8-bit"""
    n = int(d * SR); t = np.arange(n) / SR; ff = f * (1 + vib * np.sin(2 * np.pi * 6 * t) * np.minimum(1, t * 4))
    if arp: ff = ff * 2 ** (np.array(arp)[(t * 50).astype(int) % len(arp)] / 12)
    ph = np.cumsum(ff) / SR % 1; y = np.where(ph < duty, 1., -1.) - (2 * duty - 1); e = np.floor(15 * (np.exp(-t / dec) if dec else 1) * np.ones(n) + .5) / 15; e[-int(.004 * SR):] *= np.linspace(1, 0, int(.004 * SR)); return (filt(np.stack([y, y], 1), 'lowpass', 9000)[:, 0] * e * v * .22).astype(np.float32)
def trojk(f, d, v, R):
    n = int(d * SR); ph = np.arange(n) * f / SR % 1; y = np.round((4 * np.abs(ph - .5) - 1) * 7.5) / 7.5; y[-200:] *= np.linspace(1, 0, 200); return (y * v * .4).astype(np.float32)
def beben(f, d, v, R, typ='k'):
    """808: k stopa, s werbel, c klask, h hi-hat, o otwarty, t tom"""
    if typ == 'k': t = np.arange(int(.5 * SR)) / SR; y = np.sin(2 * np.pi * (46 * t + 110 * .03 * (1 - np.exp(-t / .03)))) * np.exp(-t / .16) + .25 * R.randn(len(t)) * np.exp(-t / .003)
    elif typ == 's': t = np.arange(int(.35 * SR)) / SR; y = np.sin(2 * np.pi * 185 * t) * np.exp(-t / .07) * .6 + sosfilt(butter(2, [900, 9000], 'bandpass', fs=SR, output='sos'), R.randn(len(t))) * np.exp(-t / .1) * .8
    elif typ == 'c': t = np.arange(int(.3 * SR)) / SR; y = sosfilt(butter(2, [900, 4200], 'bandpass', fs=SR, output='sos'), R.randn(len(t))) * (np.exp(-t / .09) + sum(np.where((t > k * .011), np.exp(-(t - k * .011) / .006), 0) for k in range(3)))
    elif typ in 'ho': dd = .035 if typ == 'h' else .22; t = np.arange(int(dd * 6 * SR)) / SR; y = sosfilt(butter(3, 7200, 'highpass', fs=SR, output='sos'), sum(np.sign(np.sin(2 * np.pi * q * t)) for q in (2051, 3081, 4156, 5203, 6157, 8300)) * .3 + R.randn(len(t)) * .5) * np.exp(-t / dd) * .6
    else: t = np.arange(int(.5 * SR)) / SR; y = np.sin(2 * np.pi * (f * t + f * .5 * .05 * (1 - np.exp(-t / .05)))) * np.exp(-t / .16)
    return (y * v * .5).astype(np.float32)
# ---------------------------------------------------------------- filtr SVF w C
_C = None
def svf(x, fc, q=.7):
    global _C
    import ctypes
    if _C is None:
        d = tempfile.mkdtemp(); open(d + '/f.c', 'w').write('''#include <math.h>
void svf(const double*x,const double*fc,double q,int n,double sr,double*y){double a=0,b=0;for(int i=0;i<n;i++){double f=fc[i];if(f<20)f=20;if(f>sr*.45)f=sr*.45;double g=tan(3.141592653589793*f/sr),k=1/q,a1=1/(1+g*(g+k)),a2=g*a1,a3=g*a2,v3=x[i]-b,v1=a1*a+a2*v3,v2=b+a2*a+a3*v3;a=2*v1-a;b=2*v2-b;y[i]=v2;}}'''); subprocess.check_call(['gcc', '-O3', '-shared', '-fPIC', d + '/f.c', '-o', d + '/f.so', '-lm']); _C = ctypes.CDLL(d + '/f.so')
    P = ctypes.POINTER(ctypes.c_double); x = np.ascontiguousarray(x, np.float64); fc = np.ascontiguousarray(np.broadcast_to(fc, x.shape), np.float64); y = np.empty_like(x); _C.svf(x.ctypes.data_as(P), fc.ctypes.data_as(P), ctypes.c_double(q), len(x), ctypes.c_double(SR), y.ctypes.data_as(P)); return y
# ---------------------------------------------------------------- zapis petli: po 0,12 s zapasu z obu stron, odtwarzacz zapetla srodek
ZAPAS = .12
def zapisz(x, plik, kbps=56):
    z = int(ZAPAS * SR); y = np.concatenate([x[-z:], x, x[:z]]); w = plik + '.wav'; sf.write(w, y, SR, subtype='PCM_16'); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', w, '-c:a', 'libopus', '-b:a', f'{kbps}k', '-vbr', 'on', plik], check=True); os.remove(w)
