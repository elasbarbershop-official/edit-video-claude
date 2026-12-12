"""Synthesised festival music beds (instrumental, 100 BPM, 13 s) for the festival videos.
No samples or third-party audio: every instrument is built here (Karplus-Strong strings, synth drums, additive winds).
Beat grid matches the videos (B = 0.6 s): build-up beats 0-4, big hit on beat 5 (the flash), outro from beat 13.
Usage: python3 brand/tools/festive_music.py [kind ...]  ->  brand/music/fest-<kind>.mp3
"""
import os, subprocess, sys
import numpy as np
from scipy.signal import lfilter, butter, sosfilt, fftconvolve

SR = 44100; B = 0.6; LEN = 13.0
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
rng = np.random.default_rng(7)
NOTE = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'Gb': 6, 'G': 7, 'G#': 8, 'Ab': 8,
        'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}

def hz(n):
    if isinstance(n, (int, float)): return float(n)
    name, octv = n[:-1], int(n[-1]); return 440.0 * 2 ** ((NOTE[name] + 12 * (octv + 1) - 69) / 12)

def octv(seq, k):
    out = []
    for tok in seq.split():
        n, d = tok.split(':'); out.append((n if n == 'r' else f'{n[:-1]}{int(n[-1]) + k}') + ':' + d)
    return ' '.join(out)
def t(n): return np.arange(int(n * SR)) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def adsr(n, a=.01, d=.1, s=.7, r=.1):
    N = len(n) if hasattr(n, '__len__') else int(n * SR); e = np.full(N, float(s))
    A, D, R = int(a * SR), int(d * SR), int(r * SR)
    e[:A] = np.linspace(0, 1, max(A, 1))[:len(e[:A])]
    e[A:A + D] = np.linspace(1, s, max(D, 1))[:len(e[A:A + D])]
    if R: e[-R:] *= np.linspace(1, 0, R)
    return e
def saw(f, tt, det=0.0): return 2 * ((f * (1 + det) * tt) % 1) - 1

# ---------------- instruments ----------------
def pluck(n, dur, bright=.7, decay=.996, dark=False):
    """Karplus-Strong string (guzheng, gambus, oud, sape, sitar)."""
    f = hz(n); L = max(2, int(SR / f)); N = int(dur * SR)
    exc = rng.uniform(-1, 1, L)
    if dark: exc = lp(exc, 1800)
    exc = bright * exc + (1 - bright) * np.convolve(exc, np.ones(4) / 4, 'same')
    x = np.zeros(N); x[:L] = exc
    a = np.zeros(L + 2); a[0] = 1; a[L] = -decay / 2; a[L + 1] = -decay / 2
    y = lfilter([1], a, x)
    return y * adsr(y, .001, .05, 1, .05)

def sitar(n, dur):
    y = pluck(n, dur, .95, .998)
    y = np.tanh(2.5 * y) * .6 + .4 * hp(y, 1500)                     # jawari buzz
    s = pluck(hz(n) * 2, dur, .5, .997) * .25 + pluck(hz(n) * 1.5, dur, .5, .997) * .15   # sympathetic strings
    return y + s

def bowed(n, dur, vib=6, depth=.012, bright=2600, att=.08):
    """erhu / strings lead."""
    tt = t(dur); f = hz(n) * (1 + depth * np.sin(2 * np.pi * vib * tt) * np.clip(tt / .25, 0, 1))
    ph = np.cumsum(f) / SR; y = 2 * (ph % 1) - 1
    return bp(y, 300, bright) * adsr(tt, att, .1, .85, .12)

def pad(notes, dur, cut=1600, att=.35):
    tt = t(dur); y = np.zeros(len(tt))
    for n in notes:
        for d in (-.006, 0, .007): y += saw(hz(n), tt, d)
    return lp(y / (3 * len(notes)), cut) * adsr(tt, att, .2, .9, .5)

def brass(n, dur):
    tt = t(dur); f = hz(n); y = saw(f, tt) + .5 * saw(f, tt, .004) + .3 * saw(2 * f, tt)
    e = adsr(tt, .04, .12, .8, .1)
    return (lp(y, 900) * (1 - e) + lp(y, 3200) * e) * e * .5   # filter opens with the envelope

def flute(n, dur):
    tt = t(dur); f = hz(n) * (1 + .008 * np.sin(2 * np.pi * 5.5 * tt) * np.clip(tt / .3, 0, 1))
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(ph) + .25 * np.sin(2 * ph) + .08 * np.sin(3 * ph)
    y += .12 * bp(rng.normal(0, 1, len(tt)), hz(n) * .8, min(hz(n) * 3, 15000))
    return y * adsr(tt, .06, .1, .8, .12) * .5

def accordion(n, dur):
    tt = t(dur); f = hz(n)
    y = np.sign(np.sin(2 * np.pi * f * tt)) * .5 + np.sign(np.sin(2 * np.pi * f * 1.004 * tt)) * .5
    y = lp(y, 2400) * (1 + .15 * np.sin(2 * np.pi * 5 * tt))
    return y * adsr(tt, .03, .1, .8, .08) * .35

def bass(n, dur, drive=1.5):
    tt = t(dur); y = np.sin(2 * np.pi * hz(n) * tt) + .3 * np.sin(4 * np.pi * hz(n) * tt)
    return np.tanh(drive * y) * adsr(tt, .005, .15, .6, .08) * .6

def bell(n, dur=2.5):
    tt = t(dur); f = hz(n); y = sum(a * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * k) for m, a, k in
                                    ((1, 1, 1.5), (2.76, .4, 3), (5.4, .2, 5), (8.9, .1, 8)))
    return y * .4

# ---------------- percussion ----------------
def kick(dur=.45, f0=130, f1=45):
    tt = t(dur); f = f1 + (f0 - f1) * np.exp(-tt * 28); y = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return y * np.exp(-tt * 7) + .2 * lp(rng.normal(0, 1, len(tt)), 3000) * np.exp(-tt * 80)

def snare(dur=.22):
    tt = t(dur); return (bp(rng.normal(0, 1, len(tt)), 1500, 8000) * .7 + np.sin(2 * np.pi * 190 * tt) * .5) * np.exp(-tt * 20)

def clap():
    tt = t(.2); n = bp(rng.normal(0, 1, len(tt)), 900, 5000); e = np.exp(-tt * 25)
    for k in (0, .011, .022): e += .6 * np.exp(-np.clip(tt - k, 0, None) * 120) * (tt >= k)
    return n * e * .5

def hat(dur=.06): tt = t(dur); return hp(rng.normal(0, 1, len(tt)), 7000) * np.exp(-tt * 70) * .35
def crash(dur=2.0): tt = t(dur); return hp(rng.normal(0, 1, len(tt)), 4500) * np.exp(-tt * 2.2) * .45
def cymbal_cha(): tt = t(.35); return bp(rng.normal(0, 1, len(tt)), 3000, 11000) * np.exp(-tt * 9) * .55   # Chinese cymbal

def membrane(f0, dur, decay, slap=.3, bend=0.0, partials=((1, 1), (1.59, .4), (2.14, .2))):
    """kompang / rebana / lion drum / frame drum / tabla / timpani."""
    tt = t(dur); y = np.zeros(len(tt))
    for m, a in partials:
        f = f0 * m * (1 + bend * np.exp(-tt * 12)); y += a * np.sin(2 * np.pi * np.cumsum(f) / SR)
    y *= np.exp(-tt * decay)
    y += slap * bp(rng.normal(0, 1, len(tt)), 800, 6000) * np.exp(-tt * 60)
    return y

def gong(f0=110, dur=4.0):
    tt = t(dur); y = np.zeros(len(tt))
    for m, a, k in ((1, 1, .7), (1.47, .6, .9), (2.0, .4, 1.2), (2.76, .3, 1.6), (3.4, .2, 2), (4.2, .15, 2.5)):
        y += a * np.sin(2 * np.pi * f0 * m * tt * (1 + .004 * np.sin(2 * np.pi * .7 * tt))) * np.exp(-tt * k)
    return y * np.clip(tt / .02, 0, 1) * .5

def tabla_dayan(f=262): return membrane(f, .6, 5, .15, 0, ((1, 1), (2, .5), (3, .35), (4, .2)))
def tabla_bayan(): return membrane(85, .7, 4, .05, .35, ((1, 1), (2, .2)))
def tabla_tin(f=262): return membrane(f * 2, .25, 14, .25, 0, ((1, 1), (2, .3)))

# ---------------- mixing ----------------
class Mix:
    def __init__(self): self.L = np.zeros(int(LEN * SR) + SR * 5); self.R = self.L.copy(); self.wet = self.L.copy()
    def add(self, sig, beat, gain=1.0, pan=0.0, rev=.15):
        i = int(beat * B * SR); s = sig * gain; n = min(len(s), len(self.L) - i)
        if n <= 0: return
        self.L[i:i + n] += s[:n] * np.cos((pan + 1) * np.pi / 4); self.R[i:i + n] += s[:n] * np.sin((pan + 1) * np.pi / 4)
        self.wet[i:i + n] += s[:n] * rev
    def seq(self, inst, notes, start, gain=1.0, pan=0.0, rev=.2, **kw):
        """notes: 'E5:.5 G5:.5 A5:1 r:1 ...' (beats) played from `start`."""
        b = start
        for tok in notes.split():
            n, d = tok.split(':'); d = float(d)
            if n != 'r': self.add(inst(n, d * B + .25, **kw), b, gain, pan, rev)
            b += d
        return b
    def render(self, path, revsize=1.6):
        tt = t(revsize); ir = rng.normal(0, 1, len(tt)) * np.exp(-tt * 5.5 / revsize); ir = lp(ir, 6000)
        w = fftconvolve(self.wet, ir)[:len(self.L)] * .012
        L, R = self.L + w, self.R + np.roll(w, int(.013 * SR))
        n = int(LEN * SR); L, R = L[:n], R[:n]
        fade = int(1.2 * SR); L[-fade:] *= np.linspace(1, 0, fade); R[-fade:] *= np.linspace(1, 0, fade)
        st = np.stack([L, R], 1); st *= .7 / np.max(np.abs(st))
        raw = (st * 32767).astype('<i2').tobytes()
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-',
                        '-c:a', 'libmp3lame', '-b:a', '192k', path], input=raw, check=True)

# ---------------- the six beds ----------------
def cny(m):
    # gong + guzheng glissando, lion-dance drum & cymbals, guzheng/erhu pentatonic melody (C major pentatonic)
    m.add(gong(98), 0, 1.0, 0, .3)
    for i, n in enumerate(['C4', 'D4', 'E4', 'G4', 'A4', 'C5', 'D5', 'E5', 'G5', 'A5', 'C6']):
        m.add(pluck(n, 1.2, .8, .997), i * .08, .35, .3, .3)
    mel = 'E5:.5 G5:.5 A5:1 G5:.5 A5:.5 C6:1 A5:.5 G5:.5 E5:1 D5:.5 E5:.5 G5:2 ' \
          'A5:.5 C6:.5 D6:1 C6:.5 A5:.5 G5:1 E5:.5 G5:.5 A5:1 G5:.5 E5:.5 C5:2'
    m.seq(lambda n, d: pluck(n, d + .6, .85, .998), mel, 1, .5, .25, .25)
    m.seq(lambda n, d: bowed(n, d, 6.5, .015, 3200), octv(mel, -1), 5, .3, -.25, .3)
    for b in range(1, 21):
        big = b >= 5
        m.add(membrane(78, .5, 7, .35, .2), b, .9 if big else .45, 0, .1)
        if big: m.add(membrane(78, .4, 8, .3, .2), b + .5, .55, 0, .1)
        if big and b % 2 == 0: m.add(membrane(78, .3, 9, .3, .2), b + .75, .45, 0, .1)
        m.add(cymbal_cha(), b + .5, .45 if big else .2, .4, .2)
    for b in (5, 13): m.add(gong(98), b, .8, 0, .3)
    for b in range(5, 20, 2): m.add(bass('C2' if (b // 4) % 2 == 0 else 'G1', 1.2), b, .5)

def raya(m):
    # kompang & rebana, accordion + gambus, D minor with a Malay (raised 7th) colour
    for i in range(8): m.add(membrane(330, .15, 25, .6), i * .125, .25 + i * .05, (-1) ** i * .2, .1)   # kompang roll
    for b in range(1, 21):
        full = b >= 5
        m.add(membrane(110, .4, 7, .1), b, .8 if full else .4, 0, .1)                      # rebana bass
        if full: m.add(membrane(110, .4, 7, .1), b + .75, .5, 0, .1)
        for k, (f, g, p) in enumerate(((330, .5, -.3), (300, .35, .3), (330, .45, -.3), (360, .4, .3))):
            if full or k % 2 == 0: m.add(membrane(f, .15, 25, .7), b + k * .25 + (.5 if k == 2 else 0) * 0, g, p, .1)
    mel = 'A4:.5 D5:.5 F5:1 E5:.5 D5:.5 C#5:1 D5:.5 E5:.5 F5:.5 G5:.5 A5:2 ' \
          'Bb5:.5 A5:.5 G5:1 F5:.5 E5:.5 D5:1 E5:.5 F5:.5 E5:.5 C#5:.5 D5:2'
    m.seq(accordion, mel, 1, .9, .2, .25)
    chords = [('D3', 'F3', 'A3'), ('D3', 'F3', 'A3'), ('G3', 'Bb3', 'D4'), ('A3', 'C#4', 'E4'), ('D3', 'F3', 'A3')]
    for bar, ch in enumerate(chords):
        for k in range(8):
            n = ch[k % 3]; m.add(pluck(n, .8, .7, .995), 1 + bar * 4 + k * .5, .35, -.35, .2)
        m.add(bass(ch[0].replace('3', '2'), 2.2), 1 + bar * 4, .45)

def haji(m):
    # calm and reverent: oud + soft strings, gentle frame drum, D Hijaz colour
    m.add(bell('D5', 4), 0, .35, 0, .5)
    m.add(pad(['D3', 'F#3', 'A3'], 6 * B + .8, 1300, .8), 0, .5, 0, .5)
    m.add(pad(['G3', 'Bb3', 'D4'], 4 * B + .8), 6, .5, 0, .5)
    m.add(pad(['D3', 'F#3', 'A3', 'D4'], 11 * B + 1), 10, .5, 0, .5)
    mel = 'D4:1 Eb4:.5 F#4:.5 G4:1 A4:1 Bb4:.5 A4:.5 G4:1 F#4:2 ' \
          'G4:.5 A4:.5 Bb4:1 A4:.5 G4:.5 F#4:1 Eb4:.5 F#4:.5 D4:3'
    m.seq(lambda n, d: pluck(n, d + 1.0, .55, .997, dark=True), mel, 1, .7, .15, .35)
    m.seq(lambda n, d: flute(n, d), octv(mel, 1)[len('D5:1 '):], 9, .25, -.2, .45)
    for b in range(1, 20):
        if b % 2 == 1 or b >= 9: m.add(membrane(105, .6, 5, .05, .1), b, .45 if b % 2 else .25, 0, .3)
    m.add(bell('A5', 3.5), 5, .3, 0, .5); m.add(bell('D5', 4), 13, .35, 0, .5)

def merdeka(m):
    # patriotic march: snare roll, timpani, brass fanfare, strings, crash on the hit
    for i in range(16): m.add(snare(.1), i * .0625, .12 + i * .03, 0, .1)
    m.add(membrane(65, 1.2, 2.5, .05, 0, ((1, 1), (1.5, .3), (2, .2))), 1, .9, 0, .3)
    fan = 'G4:.5 C5:.5 E5:.75 C5:.25 G5:2 E5:.5 G5:.5 C6:1.5 B5:.5 A5:1 G5:1 ' \
          'F5:.75 E5:.25 D5:1 G5:1 E5:.75 D5:.25 C5:1 E5:1 G5:.75 A5:.25 B5:1 C6:3'
    m.seq(brass, fan, 1, .8, .1, .3)
    m.seq(brass, octv(fan, -1), 5, .45, -.2, .3)
    for bar, ch in enumerate([('C3', 'E3', 'G3'), ('F3', 'A3', 'C4'), ('G3', 'B3', 'D4'), ('C3', 'E3', 'G3', 'C4'), ('C3', 'E3', 'G3', 'C4')]):
        m.add(pad(ch, 4 * B + .6, 2200, .2), 1 + bar * 4, .45, 0, .4)
        m.add(membrane(hz(ch[0]) / 2, 1.2, 2.5, .05, 0, ((1, 1), (1.5, .3), (2, .2))), 1 + bar * 4, .7, 0, .3)
    for b in range(1, 21):
        m.add(kick(.4, 100, 50), b, .55 if b % 2 else .3)
        m.add(snare(), b + .5, .3); m.add(snare(.12), b + .75, .2)
        if b % 2 == 0: m.add(snare(), b, .45)
    for b in (5, 13): m.add(crash(), b, .45, .3, .3)

def msday(m):
    # Sarawak sape riff + kompang over a modern beat, G major pentatonic
    riff = 'G4:.5 B4:.5 D5:.5 E5:.5 D5:.5 B4:.5 A4:.5 B4:.5 '
    riff2 = 'E5:.5 G5:.5 E5:.5 D5:.5 B4:.5 D5:.5 E5:.5 G5:.5 '
    m.seq(lambda n, d: pluck(n, d + .5, .9, .997) + .5 * pluck(hz(n) * 2.003, d + .5, .7, .995),
          riff + riff + riff2 + riff + riff2 + 'G5:2', 0, .5, .2, .3)
    m.seq(flute, 'D6:1 B5:.5 D6:.5 E6:2 D6:1 B5:1 A5:1 G5:3', 9, .3, -.3, .4)
    for b in range(0, 21):
        m.add(membrane(320, .15, 25, .6), b + .5, .35, -.3, .1); m.add(membrane(300, .15, 25, .6), b + .75, .25, .3, .1)
        if b >= 5:
            m.add(kick(), b, .8); m.add(hat(), b + .5, .8, .2)
            if b % 2 == 0: m.add(clap(), b, .7, 0, .2)
    for b, n in zip(range(5, 21, 2), ['G1', 'E1', 'C2', 'D2'] * 2): m.add(bass(n, 1.3), b, .55)
    m.add(crash(), 5, .5, .3, .3)

def deepavali(m):
    # tanpura drone, tabla keherwa, dhol on the hit, sitar + bansuri, C major (Bilawal) colour
    for b in range(0, 21, 2):
        for k, n in enumerate(['G2', 'C3', 'C3', 'C2']): m.add(pluck(n, 2.5, .4, .999), b + k * .5, .25, -.2, .3)
    keherwa = [('dha', 0), ('ge', .5), ('na', 1), ('ti', 1.5), ('na', 2), ('ka', 2.5), ('dhi', 3), ('na', 3.5)]
    for bar in range(5):
        for s, o in keherwa:
            b = bar * 4 + o + 1
            if s in ('dha', 'dhi'): m.add(tabla_dayan(), b, .5, .15); m.add(tabla_bayan(), b, .55)
            elif s == 'ge': m.add(tabla_bayan(), b, .45)
            elif s in ('na', 'ti'): m.add(tabla_tin(), b, .35, .15)
            else: m.add(membrane(400, .1, 30, .4), b, .25)
    for b in range(5, 20):
        m.add(kick(.35, 110, 55), b, .6); m.add(membrane(220, .2, 15, .5), b + .5, .35, -.2)
    mel = 'C5:.5 D5:.5 E5:.5 G5:.5 A5:1 G5:.5 E5:.5 D5:.5 E5:.5 G5:1 E5:.5 D5:.5 C5:2 ' \
          'E5:.5 G5:.5 A5:.5 C6:.5 D6:1 C6:.5 A5:.5 G5:.5 A5:.5 G5:.5 E5:.5 D5:1 C5:2'
    m.seq(sitar, mel, 1, .4, .2, .25)
    m.seq(flute, 'G5:1 A5:1 C6:2 A5:1 G5:1 E5:1 C5:3', 9, .3, -.25, .4)
    m.add(crash(1.5), 5, .35, .3, .3)

KINDS = {'cny': cny, 'raya': raya, 'haji': haji, 'merdeka': merdeka, 'msday': msday, 'deepavali': deepavali}
if __name__ == '__main__':
    for k in (sys.argv[1:] or KINDS):
        m = Mix(); KINDS[k](m); out = os.path.join(REPO, 'brand/music', f'fest-{k}.mp3'); m.render(out, 2.4 if k == 'haji' else 1.6)
        print(out)
