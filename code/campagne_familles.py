#!/usr/bin/env python3
"""Campagne Exocet sur les familles minces (article SALONE_Coalescence_thin_families_Collatz).

Usage :
  python3 campagne_familles.py mersenne c N1 N2 [NP IP]
      familles 2^n c - 1 (c impair), N1 <= n <= N2 ; pour chaque n :
      contrôle de T^n(2^n c-1) = 3 y + 2 et T^(n-1)(2^(n-1) c-1) = y, y = 3^(n-1) c - 1 ;
      absorption : l'état canonique (1, 2) de la paire (y, 3y+2) atteint (0, 0) (critère) ;
      égalité : T^t(y) = T^t(3y+2) pour un t (peut arriver sans absorption, dans le cycle {1, 2}) ;
      fusion directe : les orbites de y et 3y+2 se rencontrent (temps quelconques).
  python3 campagne_familles.py Mk K1 K2 [NP IP]
      k pairs de K1 à K2 ; absorption et égalité seulement (la fusion directe est faite par certif_directe.py).

Partie IP sur NP : on garde les valeurs d'indice i (rang dans l'intervalle) avec i % NP == IP.
Sortie : une ligne « R <famille> <exposant> <absorption 0/1> <égalité 0/1> <direct 0/1/-> »
par valeur,
puis une ligne de bilan « B ... ». Agrégation : agrege_familles.py.
"""
import sys
import time


def T(n):
    return n >> 1 if n % 2 == 0 else (3 * n + 1) >> 1


def S(n):  # application accélérée sur les impairs
    n = 3 * n + 1
    return n >> ((n & -n).bit_length() - 1)


def statut(y):
    """Paire (y, 3y+2), état initial (1, 2) du noyau canonique.
    Renvoie (absorption, égalité) :
      absorption : l'état atteint (0, 0), c'est-à-dire égalité des valeurs au même instant
                   avec niveau signé nul (critère du théorème) ;
      égalité    : égalité des valeurs au même instant (peut arriver sans absorption,
                   quand les deux orbites entrent en phase dans le cycle {1, 2})."""
    a, b, niv = y, 3 * y + 2, 1
    while True:
        if a == b:
            return niv == 0, True
        if a <= 2 and b <= 2:
            return False, False
        niv += (b & 1) - (a & 1)
        a, b = T(a), T(b)


def impair(n):
    return n >> ((n & -n).bit_length() - 1)


def fusion_directe(y, maxpas=10**7):
    vus = set()
    a = impair(y)
    for _ in range(maxpas):
        vus.add(a)
        if a == 1:
            break
        a = S(a)
    b = impair(3 * y + 2)
    for _ in range(maxpas):
        if b in vus:
            return True
        if b == 1:
            return 1 in vus
        b = S(b)
    return None


def x_k(k):
    j = (k & -k).bit_length() - 1
    u = (9 ** k - 1) >> (j + 3)
    return 2 * 3 ** j * u - 1


def main():
    mode = sys.argv[1]
    t0 = time.time()
    if mode == "mersenne":
        c, a, b = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        valeurs = list(range(max(a, 2), b + 1))
        fam = f"mersenne_c{c}"
    elif mode == "Mk":
        a, b = int(sys.argv[2]), int(sys.argv[3])
        valeurs = list(range(a + (a % 2), b + 1, 2))
        fam = "Mk"
    else:
        sys.exit(__doc__)
    NP = int(sys.argv[-2]) if len(sys.argv) >= 7 or (mode == "Mk" and len(sys.argv) >= 6) else 1
    IP = int(sys.argv[-1]) if NP > 1 else 0
    nb = ech_crit = ech_eg = ech_dir = 0
    for i, e in enumerate(valeurs):
        if i % NP != IP:
            continue
        if mode == "mersenne":
            assert c % 2 == 1
            y = 3 ** (e - 1) * c - 1
            X = (1 << e) * c - 1
            for _ in range(e):
                X = T(X)
            Y = (1 << (e - 1)) * c - 1
            for _ in range(e - 1):
                Y = T(Y)
            assert X == 3 * y + 2 and Y == y, e
            crit, eg = statut(y)
            d = True if eg else fusion_directe(y)
            dtxt = "1" if d else ("0" if d is False else "?")
        else:
            crit, eg = statut(x_k(e))
            dtxt = "-"
        nb += 1
        ech_crit += not crit
        ech_eg += not eg
        ech_dir += dtxt in ("0", "?")
        print(f"R {fam} {e} {int(crit)} {int(eg)} {dtxt}", flush=True)
    print(f"B {fam} [{a},{b}] partie {IP}/{NP} : {nb} valeurs, non absorbées {ech_crit}, sans égalité à temps commun {ech_eg}, "
          f"fusion directe non trouvée {ech_dir}, durée {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
