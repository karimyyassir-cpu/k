#!/usr/bin/env python3
"""Usage: carol.py <out.wav> [seconds]
Synthesizes the public-domain 'Carol of the Bells' ostinato (Leontovych, 1914) as bells over a descending bass."""
import sys, wave
import numpy as np

SR = 48000
out, secs = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 60
BAR = 1.05                                       # one 3/4 bar in seconds
MOTIF = [(466.16, 1/3), (440.0, 1/6), (466.16, 1/6), (392.0, 1/3)]  # Bb A Bb G  (fraction of a bar)
BASS = [98.0, 87.31, 77.78, 73.42]               # G2 F2 Eb2 D2, one per bar

def bell(f, dur):
    t = np.arange(int(SR * dur)) / SR
    tone = sum(a * np.sin(2 * np.pi * f * m * t) for m, a in [(1, 1), (2.76, .35), (5.4, .15)])  # inharmonic bell partials
    return tone * np.exp(-t * 3.5) * np.minimum(1, t * 400)

def pad(f, dur):
    t = np.arange(int(SR * dur)) / SR
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)) * np.minimum(1, t * 4) * np.minimum(1, (dur - t) * 4)

mix = np.zeros(int(SR * (secs + 2)))
bars = int(secs / BAR) + 1
for b in range(bars):
    s = int(b * BAR * SR)
    pos = s
    for f, frac in MOTIF:
        note = bell(f * (2 if b >= 24 and b % 2 else 1), 1.2)  # octave answer in the last part for a lift
        mix[pos:pos + len(note)] += note[:len(mix) - pos] * .25
        pos += int(frac * BAR * SR)
    if b >= 8:  # bass enters after 8 bars
        p = pad(BASS[b % 4], BAR)
        mix[s:s + len(p)] += p[:len(mix) - s] * .18
mix = mix[:int(SR * secs)]
fade = int(SR * 2.5); mix[-fade:] *= np.linspace(1, 0, fade)
mix = mix / np.abs(mix).max() * .8
assert len(mix) == int(SR * secs) and np.isfinite(mix).all()
with wave.open(out, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print(f"{out}: {secs}s")
