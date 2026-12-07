#!/usr/bin/env python3
"""Vérificateur court et indépendant du certificat de profondeur h (bibliothèque standard seule).
Entrée : le fichier des maxima « k r_k » (r_k = N m_h(k), k de 0 à M/2), sortie de corr_ntt.c.
Il recalcule séparément, sans le code de seuil_exact.py :
  1. l'empreinte SHA-256 du fichier ;
  2. la complétude (k = 0..M/2, chacun une fois), les bornes 0 <= r_k <= N, r_0 = N ;
  3. la symétrisation r_{M-k} = r_k ;
  4. la somme rationnelle S_h(theta) en entiers, pour theta = num/den donné ;
  5. la racine exacte theta*_h, par une méthode directe (balayage des valeurs triées et formule fermée sur chaque morceau affine),
     puis nu(theta*_h) = 3/2 - 2 theta*/(1 + theta*).
Usage : python3 verif_seuil_minimal.py h FICHIER num den"""
import hashlib, sys
from fractions import Fraction

h = int(sys.argv[1]); fichier = sys.argv[2]; theta = Fraction(int(sys.argv[3]), int(sys.argv[4]))
N = 2 ** (h + 1); M = N // 4
print("SHA-256 :", hashlib.sha256(open(fichier, "rb").read()).hexdigest())
r = {}
for ligne in open(fichier):
    k, v = map(int, ligne.split())
    assert k not in r, "k en double"
    r[k] = v
assert sorted(r) == list(range(M // 2 + 1)), "k manquants ou en trop"
assert r[0] == N and all(0 <= v <= N for v in r.values())
R = [r[k] if k <= M // 2 else r[M - k] for k in range(M)]          # symétrisation
assert all(R[k] == R[M - k] for k in range(1, M))
def v2(k):
    n = 0
    while k % 2 == 0: k //= 2; n += 1
    return n
w = [h + 4] + [3 if k % 2 else 4 + v2(k) for k in range(1, M)]

# S_h(theta) en entiers : den * N * S = sum w (den r - num N)_+ - (num N - den r)_+
num, den = theta.numerator, theta.denominator
SN = sum(wk * max(den * rk - num * N, 0) - max(num * N - den * rk, 0) for rk, wk in zip(R, w))
S = Fraction(SN, den * N)
print(f"S_{h}({theta}) = {S} = {float(S):.6f}  ({'< 0' if S < 0 else '>= 0'})")

# racine : sur un morceau ou theta est strictement entre deux valeurs consécutives v_i < v_{i+1} de r/N,
# S(theta) = (sum_{r >= v_{i+1}} w r + sum_{r <= v_i} r)/N - theta (sum_{r >= v_{i+1}} w + #{r <= v_i})
paires = sorted(zip(R, w))
vals = sorted(set(R))
haut_wr = sum(rk * wk for rk, wk in paires); haut_w = sum(wk for _, wk in paires)
bas_r = 0; bas_n = 0; idx = 0; racine = None
for i, v in enumerate(vals):
    while idx < len(paires) and paires[idx][0] == v:          # v passe du côté « bas »
        rk, wk = paires[idx]
        haut_wr -= rk * wk; haut_w -= wk; bas_r += rk; bas_n += 1; idx += 1
    cand = Fraction(haut_wr + bas_r, N * (haut_w + bas_n))
    sup = Fraction(vals[i + 1], N) if i + 1 < len(vals) else Fraction(1)
    if Fraction(v, N) <= cand <= sup:
        racine = cand; break
assert racine is not None
nu = Fraction(3, 2) - 2 * racine / (1 + racine)
print(f"theta*_{h} = {racine} = {float(racine):.8f}")
print(f"nu(theta*_{h}) = {nu} = {float(nu):.8f}")
