#!/usr/bin/env python3
"""
New cries (hack): turns recorded cries into Game Boy cries (two square channels + noise), one
new base cry per species, played at pitch 0 and length 256 (one note step = one frame).

  new_cries.py FIRST LAST [--preview DIR]

reads D:/AI/ref/cries/legacy/<dex number>.ogg (PokeAPI's cries collection; not part of the
ROM) for species FIRST..LAST and writes:
  audio/cries_hack.asm             the cries (Cry_<Name>, Cry_<Name>_Ch5/6/8), in sections of
                                   up to one bank ("Cries Hack 1", 2, ...)
  constants/cry_constants.asm      CRY_<NAME> (between the "hack: new_cries.py" markers)
  audio/cry_pointers.asm           their pointers (same markers)
  data/pokemon/cries.asm           mon_cry CRY_<NAME>, 0, 256 for those species
--preview DIR also writes DIR/<name>.wav (the original) and DIR/<name>_gb.wav (an
approximation of how the Game Boy plays the conversion), to compare by ear.

How: the recording is cut into 1/60 s frames; each frame gets a loudness, a pitch (YIN) with
its confidence, and a noisiness. Square channel 1 follows the pitch (louder when the sound is
tonal), square channel 2 doubles it slightly detuned (as Crystal's own cries do), the noise
channel follows the noisy part. Neighbouring frames that sound alike are joined into notes
(fades approximate a falling/rising volume) until each channel has at most MAX_NOTES notes.
"""
import math
import os
import re
import sys

import numpy as np
import soundfile as sf

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = r'D:\AI\ref\cries\legacy'
# species added out of order (new_pokemon.py add): game number -> national dex number of the
# recording (PokeAPI's "latest" cries for those, saved in the same folder), from
# tools/hack/data/added_species.txt; regional forms (ids above 10000) keep the original's cry
DEX = {int(a): int(b) for a, b, _ in (ln.split() for ln in open(os.path.join(
    os.path.dirname(__file__), 'data', 'added_species.txt'), encoding='utf-8') if ln[:1].isdigit())}
FPS = 60                    # one note step
MAX_FRAMES = 96             # cries are cut at 1.6 s
MAX_NOTES = 24              # per channel
TONE_CONF = 0.9             # above: square 1 plays the pitch (YIN), else the strongest peak
NOISE_FLAT, NOISE_GAIN = 0.15, 3.0
SQ2_GAIN = 1.0
BEGIN, END = '; hack: new_cries.py begin', '; hack: new_cries.py end'


def path(*p):
    return os.path.join(ROOT, *p)


def species_names():
    """dex number -> constant name (constants/pokemon_constants.asm)"""
    names, n = {}, 0
    for ln in open(path('constants', 'pokemon_constants.asm'), encoding='utf-8'):
        m = re.match(r'\s*const (\w+)', ln)
        if m and not m.group(1).startswith('NUM_'):
            n += 1
            names[n] = m.group(1)
        if re.match(r'\s*DEF NUM_POKEMON\b', ln):
            break
    return names


def label(name):
    return ''.join(w.capitalize() for w in name.split('_'))


# --- analysis ---------------------------------------------------------------------------

def load(n):
    x, sr = sf.read(os.path.join(SRC, '%d.ogg' % DEX.get(n, n)), always_2d=True)
    x = x.mean(axis=1)
    peak = np.abs(x).max() or 1.0
    x = x / peak
    loud = np.nonzero(np.abs(x) > 0.03)[0]
    x = x[loud[0]:loud[-1] + 1] if len(loud) else x
    return x, sr


def yin(seg, sr, fmin=70.0, fmax=1600.0):
    """(Hz, confidence 0..1)"""
    lo, hi = int(sr / fmax), int(sr / fmin)
    if len(seg) < 2 * hi + 2:
        seg = np.pad(seg, (0, 2 * hi + 2 - len(seg)))
    w = len(seg) - hi
    d = np.array([np.sum((seg[:w] - seg[t:t + w]) ** 2) for t in range(hi + 1)])
    cmnd = np.ones_like(d)
    run = np.cumsum(d[1:])
    cmnd[1:] = d[1:] * np.arange(1, hi + 1) / np.maximum(run, 1e-12)
    band = cmnd[lo:hi + 1]
    below = np.nonzero(band < 0.25)[0]
    if len(below):
        k = below[0]
        while k + 1 < len(band) and band[k + 1] < band[k]:
            k += 1
    else:
        k = int(np.argmin(band))
    t = k + lo
    if 1 <= t < hi:                         # parabolic refinement
        a, b, c = cmnd[t - 1], cmnd[t], cmnd[t + 1]
        den = a - 2 * b + c
        t = t + (0.5 * (a - c) / den if den else 0)
    return sr / t, float(max(0.0, 1.0 - band[k]))


def peaks(spec, freqs, lo=110.0, hi=2600.0):
    """spectral peaks in [lo, hi] Hz, strongest first: [(Hz, magnitude)]"""
    sm = np.convolve(spec, np.ones(3) / 3, mode='same')
    out = []
    for k in range(1, len(sm) - 1):
        if lo <= freqs[k] <= hi and sm[k] > sm[k - 1] and sm[k] >= sm[k + 1]:
            a, b, c = np.log(sm[k - 1]), np.log(sm[k]), np.log(sm[k + 1])
            den = a - 2 * b + c
            off = 0.5 * (a - c) / den if den else 0
            out.append((freqs[k] + off * (freqs[1] - freqs[0]), sm[k]))
    return sorted(out, key=lambda t: -t[1])


def smooth(values):
    """3-frame median of log pitches (0 = none)"""
    out = list(values)
    for i in range(1, len(values) - 1):
        trio = [v for v in values[i - 1:i + 2] if v]
        if len(trio) == 3:
            out[i] = math.exp(float(np.median(np.log(trio))))
    return out


def analyse(x, sr):
    hop = sr / FPS
    n = min(MAX_FRAMES, max(1, int(math.ceil(len(x) / hop))))
    win = int(sr * 0.045)
    frames = []
    for i in range(n):
        a, b = int(i * hop), int((i + 1) * hop)
        c = (a + b) // 2
        seg = x[max(0, c - win // 2):c + win // 2]
        if len(seg) < win:
            seg = np.pad(seg, (0, win - len(seg)))
        rms = float(np.sqrt(np.mean(x[a:b] ** 2))) if b > a else 0.0
        hz, conf = yin(seg, sr)
        spec = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) + 1e-9
        freqs = np.fft.rfftfreq(len(seg), 1 / sr)
        flat = float(np.exp(np.mean(np.log(spec))) / np.mean(spec))
        centroid = float(np.sum(freqs * spec) / np.sum(spec))
        pk = peaks(spec, freqs)
        p1 = hz if conf > TONE_CONF or not pk else pk[0][0]
        others = [(f, m) for f, m in pk if abs(math.log(f / p1)) > math.log(1.2)]
        top = pk[0][1] if pk else 1.0
        p2, a2 = (others[0][0], min(1.0, (others[0][1] / top) ** 0.5)) if others else (p1 * 1.012, 0.5)
        frames.append(dict(rms=rms, p1=p1, p2=p2, a2=a2, conf=conf, flat=flat, centroid=centroid))
    for key in ('p1', 'p2'):
        for f, v in zip(frames, smooth([f[key] for f in frames])):
            f[key] = v
    top = max(f['rms'] for f in frames) or 1.0
    for f in frames:
        f['level'] = (f['rms'] / top) ** 0.6           # perceived loudness, 0..1
        f['noise'] = min(1.0, max(0.0, (f['flat'] - NOISE_FLAT) * NOISE_GAIN + (1 - f['conf']) * 0.3))
    return frames


# --- notes -------------------------------------------------------------------------------

def square_freq(hz):
    hz = min(1800.0, max(70.0, hz))
    return int(round(2048 - 131072 / hz))


def noise_param(centroid):
    """NR43 value for a noise of roughly that brightness (higher = lower, rougher)"""
    table = [(0x10, 4000), (0x20, 2600), (0x30, 1800), (0x40, 1300), (0x50, 950),
             (0x60, 700), (0x70, 500), (0x80, 360)]
    best = min(table, key=lambda t: abs(math.log(t[1] / max(centroid, 50))))
    return best[0]


def to_notes(values):
    """values: per frame (vol 0..15, pitch key); join alike neighbours into notes:
    [frames, vol_start, vol_end, key]"""
    notes = []
    for vol, key in values:
        if notes and abs(notes[-1][2] - vol) <= 1 and same(notes[-1][3], key, 0.035):
            n = notes[-1]
            n[0] += 1
            n[2] = vol
            n[3] = (n[3] * (n[0] - 1) + key) / n[0] if key else n[3]
        else:
            notes.append([1, vol, vol, key])
    while len(notes) > MAX_NOTES:
        costs = [cost(notes[i], notes[i + 1]) for i in range(len(notes) - 1)]
        i = int(np.argmin(costs))
        a, b = notes[i], notes[i + 1]
        frames = a[0] + b[0]
        key = (a[3] * a[0] + b[3] * b[0]) / frames if a[3] and b[3] else (a[3] or b[3])
        notes[i:i + 2] = [[frames, a[1], b[2], key]]
    return notes


def same(k1, k2, tol):
    if not k1 or not k2:
        return k1 == k2
    return abs(math.log(k1 / k2)) <= tol


def cost(a, b):
    pitch = abs(math.log(a[3] / b[3])) * 20 if a[3] and b[3] else (0 if a[3] == b[3] else 3)
    return (pitch + abs(a[2] - b[1]) * 0.6) * min(a[0], b[0]) ** 0.5


def envelope(frames, v0, v1):
    """(start volume, fade) so the volume goes from v0 towards v1 over FRAMES frames"""
    if v0 == v1 or frames < 3:
        return v0, 0
    steps = abs(v1 - v0)
    n = max(1, min(7, int(round(frames / (steps * 0.9375)))))
    return v0, (n if v1 < v0 else -n)


def channel_notes(frames, kind):
    vals = []
    for f in frames:
        if kind == 'square1':
            v = round(15 * f['level'])
            vals.append((v, f['p1'] if v else 0))
        elif kind == 'square2':
            v = min(15, round(15 * f['level'] * f['a2'] * SQ2_GAIN))
            vals.append((v, f['p2'] if v else 0))
        else:
            v = round(13 * f['level'] * f['noise'])
            vals.append((v, 2000 + f['centroid'] if v else 0))
    notes = to_notes(vals)
    while notes and notes[-1][1] == 0 and notes[-1][2] == 0:      # trailing silence
        notes.pop()
    return notes


def convert(n):
    x, sr = load(n)
    frames = analyse(x, sr)
    sq1 = channel_notes(frames, 'square1')
    sq2 = channel_notes(frames, 'square2')
    nz = channel_notes(frames, 'noise')
    bright = np.mean([f['centroid'] for f in frames])
    duty = (2, 2, 1, 1) if bright > 1800 else (2, 1, 2, 1) if bright > 1000 else (1, 0, 1, 0)
    return sq1, sq2, nz, duty


# --- output ------------------------------------------------------------------------------

def asm_cry(name, sq1, sq2, nz, duty):
    lab = 'Cry_' + label(name)
    has_noise = any(n[1] or n[2] for n in nz)
    out = ['%s:' % lab, '\tchannel_count %d' % (3 if has_noise else 2),
           '\tchannel 5, %s_Ch5' % lab, '\tchannel 6, %s_Ch6' % lab]
    if has_noise:
        out.append('\tchannel 8, %s_Ch8' % lab)
    out.append('')
    for ch, sq, dty in (('Ch5', sq1, duty), ('Ch6', sq2, (duty[1], duty[0], duty[3], duty[2]))):
        out += ['%s_%s:' % (lab, ch), '\tduty_cycle_pattern %d, %d, %d, %d' % dty]
        for frames, v0, v1, hz in sq:
            vol, fade = envelope(frames, v0, v1)
            freq = square_freq(hz) if hz else 0
            out.append('\tsquare_note %d, %d, %d, %d' % (frames - 1, vol, fade, freq))
        out += ['\tsound_ret', '']
    if has_noise:
        out.append('%s_Ch8:' % lab)
        for frames, v0, v1, key in nz:
            vol, fade = envelope(frames, v0, v1)
            out.append('\tnoise_note %d, %d, %d, %d' % (frames - 1, vol, fade, noise_param(key - 2000) if key else 0))
        out += ['\tsound_ret', '']
    return out


def splice(p, block, before=None):
    """replace the text between the markers in file P by BLOCK (or insert it before BEFORE)"""
    s = open(p, encoding='utf-8', newline='').read()
    text = BEGIN + '\n' + ''.join(ln + '\n' for ln in block) + END + '\n'
    if BEGIN in s:
        a, b = s.index(BEGIN), s.index(END) + len(END) + 1
        s = s[:a] + text + s[b:]
    else:
        i = s.index(before)
        s = s[:i] + text + s[i:]
    open(p, 'w', encoding='utf-8', newline='').write(s)


# --- preview -----------------------------------------------------------------------------

def render(sq1, sq2, nz, sr=22050):
    """rough Game Boy rendition: two squares (12.5-50% duty) + LFSR noise"""
    spf = sr // FPS
    total = max(sum(n[0] for n in c) for c in (sq1, sq2, nz, [[1]])) * spf + spf
    out = np.zeros(total)
    for sq, duty in ((sq1, 0.5), (sq2, 0.25)):
        t0, phase = 0, 0.0
        for frames, v0, v1, hz in sq:
            vol, fade = envelope(frames, v0, v1)
            hz = 131072 / (2048 - square_freq(hz)) if hz else 0
            for k in range(frames * spf):
                v = vol - (k / spf / (abs(fade) * 0.9375) if fade else 0) * (1 if fade > 0 else -1)
                v = min(15, max(0, v))
                phase = (phase + hz / sr) % 1.0
                out[t0 + k] += (1 if phase < duty else -1) * v / 15 * 0.25
            t0 += frames * spf
    t0, lfsr = 0, 0x7fff
    for frames, v0, v1, key in nz:
        vol, fade = envelope(frames, v0, v1)
        param = noise_param(key - 2000) if key else 0x40
        s, r = param >> 4, param & 7
        nhz = 524288 / (r or 0.5) / 2 ** (s + 1)
        acc, bit = 0.0, 1
        for k in range(frames * spf):
            acc += nhz / sr
            while acc >= 1:
                acc -= 1
                b = (lfsr ^ (lfsr >> 1)) & 1
                lfsr = (lfsr >> 1) | (b << 14)
                bit = 1 - (lfsr & 1) * 2
            v = vol - (k / spf / (abs(fade) * 0.9375) if fade else 0) * (1 if fade > 0 else -1)
            out[t0 + k] += bit * min(15, max(0, v)) / 15 * 0.2
        t0 += frames * spf
    return out, sr


def main():
    first, last = int(sys.argv[1]), int(sys.argv[2])
    preview = sys.argv[sys.argv.index('--preview') + 1] if '--preview' in sys.argv else None
    names = species_names()
    asm = ['; Cries made from recordings by tools/hack/new_cries.py (hack); one per species', '']
    consts, ptrs, sizes, bank = [], [], [], 0
    mons = {}
    for n in range(first, last + 1):
        name = names[n]
        sq1, sq2, nz, duty = convert(n)
        lines = asm_cry(name, sq1, sq2, nz, duty)
        size = sum(4 if 'square_note' in ln else 3 if 'noise_note' in ln else 2 if 'duty' in ln
                   else 1 if 'sound_ret' in ln else 3 if 'channel ' in ln else 0 for ln in lines) + 1
        if not sizes or bank + size > 0x3c00:      # a new section when a bank is (nearly) full
            asm += ['', 'SECTION "Cries Hack %d", ROMX' % (len([a for a in asm if a.startswith('SECTION')]) + 1), '']
            bank = 0
        bank += size
        asm += lines
        consts.append('\tconst CRY_%s' % name)
        ptrs.append('\tdba Cry_%s' % label(name))
        mons[name] = 'CRY_%s' % name
        sizes.append(size)
        if preview:
            os.makedirs(preview, exist_ok=True)
            x, sr = load(n)
            sf.write(os.path.join(preview, '%03d_%s.wav' % (n, name.lower())), x * 0.8, sr)
            y, ysr = render(sq1, sq2, nz)
            sf.write(os.path.join(preview, '%03d_%s_gb.wav' % (n, name.lower())), y, ysr)
    open(path('audio', 'cries_hack.asm'), 'w', encoding='utf-8', newline='').write('\n'.join(asm))
    splice(path('constants', 'cry_constants.asm'), consts, before='DEF NUM_CRIES')
    splice(path('audio', 'cry_pointers.asm'), ptrs, before='\tassert_table_length NUM_CRIES')
    p = path('data', 'pokemon', 'cries.asm')
    s = open(p, encoding='utf-8', newline='').read()
    for name, cry in mons.items():
        s, k = re.subn(r'\tmon_cry [^;\n]*; %s\n' % name, '\tmon_cry %s, 0, 256 ; %s\n' % (cry, name), s)
        assert k == 1, name
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print('%d cries, %d bytes (%d to %d each)' % (len(sizes), sum(sizes), min(sizes), max(sizes)))


if __name__ == '__main__':
    main()
