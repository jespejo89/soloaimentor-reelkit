"""Synthesized, royalty-free sound effects for Reels."""
import numpy as np
SR = 24000
rng = np.random.default_rng(3)
def env(n, a=0.002, d=0.1):
    t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def lp(x, k=6): return np.convolve(x, np.ones(k) / k, mode="same")
def hp(x): return x - lp(x, 24)
def snd(kind):
    if kind == "whoosh" or kind == "swoosh":
        n = int((0.38 if kind == "whoosh" else 0.6) * SR); t = np.linspace(0, 1, n)
        x = lp(rng.standard_normal(n), 5) * np.sin(np.pi * t) ** 2.2
        return 0.16 * x * (1 if kind == "whoosh" else 1.3)
    if kind == "pop":
        n = int(0.12 * SR); t = np.arange(n) / SR
        f = 520 * np.exp(-t * 18) + 180
        return 0.30 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .035)
    if kind == "tick":
        n = int(0.03 * SR); return 0.18 * hp(rng.standard_normal(n)) * env(n, .0005, .006)
    if kind == "type":
        n = int(0.025 * SR); return 0.14 * hp(rng.standard_normal(n)) * env(n, .0005, .004) + 0.05 * np.sin(2 * np.pi * 180 * np.arange(n) / SR) * env(n, .0005, .01)
    if kind == "blip":
        n = int(0.09 * SR); t = np.arange(n) / SR
        return 0.13 * (np.sin(2 * np.pi * 1046 * t) + 0.4 * np.sin(2 * np.pi * 2093 * t)) * env(n, .002, .03)
    if kind == "click":
        n = int(0.06 * SR); t = np.arange(n) / SR
        return 0.22 * hp(rng.standard_normal(n)) * env(n, .0005, .005) + 0.25 * np.sin(2 * np.pi * 110 * t) * env(n, .001, .02)
    if kind == "ding":
        n = int(0.5 * SR); t = np.arange(n) / SR
        return 0.10 * (np.sin(2 * np.pi * 1318.5 * t) + 0.5 * np.sin(2 * np.pi * 1975.5 * t) + 0.25 * np.sin(2 * np.pi * 2637 * t)) * env(n, .002, .14)
    if kind == "chime":
        out = np.zeros(int(0.9 * SR))
        for k, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
            n = int(0.6 * SR); t = np.arange(n) / SR; s = int(k * 0.07 * SR)
            out[s:s + n] += 0.08 * (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * env(n, .002, .18)
        return out
    if kind == "swipe":
        n = int(0.22 * SR); t = np.linspace(0, 1, n)
        return 0.13 * hp(rng.standard_normal(n)) * np.sin(np.pi * t) ** 1.5
    if kind == "thud":
        n = int(0.3 * SR); t = np.arange(n) / SR
        return 0.45 * np.sin(2 * np.pi * (90 * np.exp(-t * 8) + 40) * t) * env(n, .001, .08)
    if kind in ("riser", "riserS"):
        dur = 0.9 if kind == "riser" else 0.5; n = int(dur * SR); t = np.linspace(0, 1, n)
        f = 200 + 900 * t ** 2
        x = 0.05 * np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.08 * lp(rng.standard_normal(n), 3) * t
        return x * t ** 2
    if kind == "bass":
        n = int(0.7 * SR); t = np.arange(n) / SR
        x = np.sin(2 * np.pi * (55 + 40 * np.exp(-t * 20)) * t) * env(n, .002, .25)
        return 0.55 * np.tanh(1.8 * x)
    return np.zeros(1)

def mix_cues(voice, cues, gain=0.85):
    L = len(voice); sfx = np.zeros(L)
    for c in cues:
        s = snd(c["type"]) * c.get("gain", 1); i = int(max(0, c["t"]) * SR)
        if i >= L: continue
        e = min(L, i + len(s)); sfx[i:e] += s[:e - i]
    mix = voice + gain * sfx
    return mix / max(1.0, np.abs(mix).max() / 0.95)
