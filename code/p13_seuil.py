#!/usr/bin/env python3
"""P13 : seuil exact theta*_h et exposant nu(theta*_h) à partir des numérateurs r_k = N m_h(k) (sorties de corr_ntt2).
Même définition que seuil_exact.py (certificat (C_theta) de la v3), en arithmétique entière regroupée par valeur de r :
S(theta) = sum_{k mod M} [ w_k (m_h(k) - theta)_+ - (theta - m_h(k))_+ ], w_0 = 5 + log2 M, w_k = 3 (k impair),
4 + v_2(k) (k pair non nul), M = 2^(h-1), N = 2^(h+1), m_h(-k) = m_h(k). theta*_h = racine de S (fraction exacte).
nu(theta) = 3/2 - 2 theta/(1 + theta).
Usage : python3 p13_seuil.py h FICHIER_OU_DOSSIER [...]   (fichiers « k r_k », k de 0 à M/2 ; un dossier = tous ses r_h*.txt)"""
import sys, os, glob
from fractions import Fraction
from collections import defaultdict
h = int(sys.argv[1]); N = 2 ** (h + 1); M = N // 4
noms = []
for a in sys.argv[2:]:
    noms += sorted(glob.glob(os.path.join(a, "r_h%d_*.txt" % h))) if os.path.isdir(a) else [a]
r = [-1] * (M // 2 + 1)
for nom in noms:
    for l in open(nom):
        p = l.split()
        if len(p) == 2:
            k, v = int(p[0]), int(p[1])
            if k <= M // 2:
                assert r[k] in (-1, v), "valeurs contradictoires pour k=%d" % k
                r[k] = v
manq = [k for k in range(M // 2 + 1) if r[k] < 0]
if manq:
    print("INCOMPLET : %d valeurs de k manquantes sur %d (première : %d)" % (len(manq), M // 2 + 1, manq[0])); sys.exit(1)
assert r[0] == N and all(0 <= v <= N for v in r)
W = defaultdict(int); C = defaultdict(int); tot = 0
lgM = M.bit_length() - 1
for k in range(M):
    v = r[k] if k <= M // 2 else r[M - k]
    w = 5 + lgM if k == 0 else (3 if k & 1 else 4 + ((k & -k).bit_length() - 1))
    W[v] += w; C[v] += 1; tot += v
vals = sorted(W)
def NS(t):      # N * S(t/N), t fraction ou entier
    return sum(W[v] * (v - t) if v > t else -C[v] * (t - v) for v in vals)
lo, hi = 0, len(vals) - 1
assert NS(vals[hi]) < 0 < NS(vals[lo])
while hi - lo > 1:
    mid = (lo + hi) // 2
    if NS(vals[mid]) > 0: lo = mid
    else: hi = mid
a, b = vals[lo], vals[hi]; Sa, Sb = NS(a), NS(b)
t = a + Fraction((b - a) * Sa, Sa - Sb)
assert NS(t) == 0
th = t / N; nu = Fraction(3, 2) - 2 * th / (1 + th); moy = Fraction(tot, N * M)
print("h=%d N=%d M=%d" % (h, N, M))
print("  theta*_h = %s ~ %.8f" % (th, float(th)))
print("  nu(theta*_h) = 3/2 - 2 theta*/(1 + theta*) ~ %.6f" % float(nu))
print("  moyenne de m_h = %.6f ; 2^(-h/2) = %.6f ; rapport = %.3f ; theta* 2^(h/2) = %.3f" % (float(moy), 2 ** (-h / 2), float(moy) * 2 ** (h / 2), float(th) * 2 ** (h / 2)))
gros = sorted(((v, k) for k, v in enumerate(r) if 3 * v > N), reverse=True)
print("  classes k <= M/2 avec m_h > 1/3 : %s" % [(k, str(Fraction(v, N))) for v, k in gros])
import math
thh = math.ceil(float(th) * 1e5) / 1e5; nub = math.floor(float(nu) * 1e4) / 1e4
print("LIGNE %d & %.5f & %.4f & %.5f & %.2f\\\\" % (h, thh, nub, float(moy), float(moy) * 2 ** (h / 2)))
