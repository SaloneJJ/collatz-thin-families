"""Certificat (C) d'autocorrélation (article, Lemme « Certificate » et annexe A).
Calcul exact (entiers, fractions) : m_h(k) = max_b |(1/N) sum_z e_h(z) e_h(3^k z + b)|, e_h(z) = (-1)^{T^h(z) mod 2}, N = 2^{h+1}, M = N/4.
Critère : sum_k [ w_k (m_h(k) - 1/3)_+ - (1/3 - m_h(k))_+ ] < 0.
Usage : python3 certificat_C.py 8 9
"""
import sys
import numpy as np
from fractions import Fraction

def membre_gauche(h):
    N = 2**(h+1); M = N//4
    z = np.arange(N, dtype=np.int64); t = z.copy()
    for _ in range(h):
        t = np.where(t & 1, (3*t+1)//2, t//2)
    e = (1 - 2*(t & 1)).astype(np.int64)
    assert e.sum() == 0
    m = []
    for k in range(M):                      # tous les k, sans symétrie
        a = pow(3, k, N)
        best = max(abs(int((e*e[(a*z+b) % N]).sum())) for b in range(N))
        m.append(Fraction(best, N))
    tiers = Fraction(1, 3); total = Fraction(0); mauvais = []
    for k in range(M):
        w = 5+(M.bit_length()-1) if k == 0 else (3 if k & 1 else 4+((k & -k).bit_length()-1))
        total += w*max(m[k]-tiers, 0) - max(tiers-m[k], 0)
        if m[k] > tiers: mauvais.append((k, m[k], w))
    return total, mauvais

if __name__ == "__main__":
    for h in map(int, sys.argv[1:] or ["8"]):
        tot, mv = membre_gauche(h)
        print(f"h={h}  membre gauche de (C) = {tot} = {float(tot):.6f}")
        print("  classes au-dessus de 1/3 :", [(k, str(mk), w) for k, mk, w in mv])
