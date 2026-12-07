#!/usr/bin/env python3
"""Contrôle indépendant de N·m_h(k) (sorties de corr_ntt.c) par une autre implémentation :
FFT réelle en virgule flottante (numpy), autre convention (corrélation e(z)·e(a z + b) calculée par
la permutation z -> a^{-1} z du second facteur, puis max sur b de |valeur arrondie|).
Usage : python3 controle_flottant.py h FICHIER_EXACT GRAINE NB_ALEATOIRES
Contrôle les pentes exceptionnelles k = 0, 1, 2, M/4, M/2 - 1, M/2 (et, par symétrie, M/2 + 1, M - 1)
et NB_ALEATOIRES valeurs de k tirées au hasard dans [0, M/2]."""
import random, sys, time
import numpy as np
h = int(sys.argv[1]); N = 2 ** (h + 1); M = N // 4
r = {}
for l in open(sys.argv[2]):
    k, v = l.split(); r[int(k)] = int(v)
assert len(r) == M // 2 + 1
z = np.arange(N, dtype=np.int64); t = z.copy()
for _ in range(h):
    t = np.where(t & 1, (3 * t + 1) // 2, t // 2)
e = 1 - 2 * (t & 1).astype(np.float64); E = np.fft.rfft(e)
random.seed(int(sys.argv[3]))
ks = [0, 1, 2, M // 4, M // 2 - 1, M // 2] + [random.randrange(M // 2 + 1) for _ in range(int(sys.argv[4]))]
t0 = time.time(); bad = 0; dev = 0.0
for k in ks:
    a = pow(3, k, N); ai = pow(a, -1, N)
    C = np.fft.irfft(np.conj(np.fft.rfft(e[(ai * z) % N])) * E, n=N)
    dev = max(dev, float(np.abs(C - np.rint(C)).max()))
    v = int(round(float(np.abs(C).max())))
    flag = "" if v == r[k] else "  ECART"
    bad += v != r[k]
    print(f"k={k:7d}  flottant={v:8d}  exact={r[k]:8d}{flag}")
print(f"h={h} : {len(ks)} pentes contrôlées, {bad} désaccord(s) ; écart max à un entier {dev:.2e} ; {time.time() - t0:.0f} s")
