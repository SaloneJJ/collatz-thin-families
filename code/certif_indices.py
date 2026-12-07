#!/usr/bin/env python3
"""Indices de fusion pour les M_k, k pair : pour chaque k, a_k et b_k avec
S^{a_k}(x_k) = S^{b_k}(3 x_k + 2), S application accélérée sur les impairs, a_k + b_k minimal
au sens suivant : b_k est le premier rang où l'orbite de 3x_k+2 rencontre celle de x_k,
et a_k le rang de ce point dans l'orbite de x_k.
Usage : python3 certif_indices.py K1 K2 [NP IP]   (k pairs de K1 à K2 ; partie IP sur NP)
Sortie : une ligne « I k a_k b_k » par k (ou « I k - - » si rien n'est trouvé), puis un bilan.
Vérification indépendante : verif_indices.py."""
import sys, time


def S(n):
    n = 3 * n + 1
    return n >> ((n & -n).bit_length() - 1)


def x_k(k):
    j = (k & -k).bit_length() - 1
    u = (9 ** k - 1) >> (j + 3)
    return 2 * 3 ** j * u - 1


def indices(k, maxpas=10**7):
    x = x_k(k)
    vus = {}
    a, s = x, 0
    while a not in vus and s < maxpas:
        vus[a] = s
        if a == 1:
            break
        a, s = S(a), s + 1
    b, t = 3 * x + 2, 0
    while b not in vus and t < maxpas:
        b, t = S(b), t + 1
    return (vus[b], t) if b in vus else (None, None)


K1, K2 = int(sys.argv[1]), int(sys.argv[2])
NP = int(sys.argv[3]) if len(sys.argv) > 3 else 1
IP = int(sys.argv[4]) if len(sys.argv) > 4 else 0
t0 = time.time(); ok = 0; bad = []; mx = 0
for k in range(K1 + (K1 % 2), K2 + 1, 2):
    if (k // 2) % NP != IP:
        continue
    a, b = indices(k)
    if a is None:
        bad.append(k); print(f"I {k} - -", flush=True)
    else:
        ok += 1; mx = max(mx, a + b); print(f"I {k} {a} {b}", flush=True)
print(f"B k pairs de {K1} à {K2} (partie {IP}/{NP}) : {ok} certifiés, non certifiés : {bad[:20]} ; "
      f"max a+b = {mx} ; durée {time.time() - t0:.0f} s")
