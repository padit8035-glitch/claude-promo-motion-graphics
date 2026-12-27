#!/usr/bin/env python3
"""Synthesized music/SFX bed: pad chords, pluck arpeggio, soft beat, whooshes, pops."""
import numpy as np, wave, os

SR, DUR = 44100, 34.0
N = int(SR * DUR)
t = np.arange(N) / SR
mix = np.zeros((N, 2))

def add(sig, start, pan=0.0, gain=1.0):
    i = int(start * SR); j = min(N, i + len(sig))
    if j <= i: return
    s = sig[:j - i] * gain
    mix[i:j, 0] += s * (1 - max(pan, 0) * 0.6)
    mix[i:j, 1] += s * (1 + min(pan, 0) * 0.6)

def env(n, a=0.01, d=0.2):
    e = np.ones(n)
    ai, di = int(a * SR), int(d * SR)
    e[:ai] *= np.linspace(0, 1, ai)
    if di < n: e[-di:] *= np.linspace(1, 0, di)
    return e

# chord progression (Hz): Cmaj7 Am7 Fmaj7 Gadd9, 2s each, x4
CHORDS = [[174.61, 220.00, 261.63, 329.63], [146.83, 174.61, 220.00, 261.63],
          [116.54, 146.83, 174.61, 220.00], [130.81, 196.00, 246.94, 293.66]]
for bar in range(20):
    chord = CHORDS[bar % 4]
    start = bar * 2.0
    n = int(2.3 * SR); tt = np.arange(n) / SR
    pad = np.zeros(n)
    for f in chord:
        pad += np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 2 * tt)
    pad *= env(n, 0.5, 0.7) * 0.045
    add(pad, start, pan=-0.15); add(pad * 0.9, start + 0.012, pan=0.15)
    # bass root
    bass = np.sin(2 * np.pi * chord[0] / 2 * tt[:int(1.9 * SR)]) * env(int(1.9 * SR), 0.02, 0.4) * 0.10
    add(bass, start)

# pluck arpeggio, eighth notes at 120bpm, pentatonic over chords
rng = np.random.default_rng(7)
for step in range(154):
    start = 0.5 + step * 0.25
    if start > 37.0: break
    chord = CHORDS[int(start // 2) % 4]
    f = chord[step % 4] * (2 if step % 8 >= 4 else 1)
    n = int(0.5 * SR); tt = np.arange(n) / SR
    pluck = (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * f * 3 * tt)) \
        * np.exp(-tt * 9) * 0.055
    add(pluck, start, pan=(-0.3 if step % 2 else 0.3))

# soft kick on beats, hat offbeats
for beat in range(77):
    start = beat * 0.5
    n = int(0.22 * SR); tt = np.arange(n) / SR
    freq = 110 * np.exp(-tt * 18) + 42
    kick = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-tt * 14) * 0.16
    add(kick, start)
    hn = int(0.05 * SR)
    hat = np.diff(rng.standard_normal(hn + 1)) * np.exp(-np.arange(hn) / SR * 90) * 0.018
    add(hat, start + 0.25, pan=0.2)

# whooshes at scene cuts
for cut in [3.5, 9.0, 14.0, 19.5, 25.0, 30.0, 34.5]:
    n = int(0.55 * SR)
    noise = rng.standard_normal(n)
    # one-pole lowpass with opening cutoff = sweeping whoosh
    out = np.zeros(n); state = 0.0
    for i in range(n):
        alpha = 0.02 + 0.5 * (i / n) ** 2
        state += alpha * (noise[i] - state)
        out[i] = state * 2.2
    out *= np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.20
    add(out, cut - 0.28, pan=-0.2); add(out * 0.85, cut - 0.24, pan=0.2)

# pops at element landings
for pt, f0 in [(0.5, 520), (1.8, 620), (7.05, 760), (8.15, 880),
               (10.0, 600), (10.25, 660), (10.5, 720),
               (15.4, 640), (16.0, 700), (16.7, 760), (18.0, 920),
               (21.6, 700), (26.5, 640), (33.0, 700), (36.4, 780)]:
    n = int(0.16 * SR); tt = np.arange(n) / SR
    pop = np.sin(2 * np.pi * (f0 + 500 * tt) * tt) * np.exp(-tt * 26) * 0.10
    add(pop, pt)

# finale chord swell
n = int(3.2 * SR); tt = np.arange(n) / SR
fin = sum(np.sin(2 * np.pi * f * tt) for f in [174.61, 261.63, 349.23, 523.25])
add(fin * env(n, 0.15, 1.6) * 0.05, 34.9)

mix *= np.linspace(0, 1, int(0.4 * SR))[:, None].tolist() + [1.0] * (N - int(0.4 * SR)) \
    if False else 1.0
fade = np.ones(N); fade[:int(0.3 * SR)] = np.linspace(0, 1, int(0.3 * SR))
fade[-int(1.2 * SR):] = np.linspace(1, 0, int(1.2 * SR))
mix *= fade[:, None]
peak = np.abs(mix).max()
mix = mix / peak * 0.82
pcm = (mix * 32767).astype(np.int16)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app2/assets/music.wav")
with wave.open(out, "wb") as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes(pcm.tobytes())
print("wrote", out, "peak", peak)
