#!/usr/bin/env python3
"""Tronc de Mersenne dans le modèle de Haar : simulation par le noyau à six lignes de Leen.

Cadre : section « Many witnesses: the Mersenne trunk » de l'article. U Haar dans Z_2, V = U + 1.
  Tronc de Mersenne : P_n = 3^n V - 1, n dans Z.     Point marqué : Y = 3^m V - 5 = P_m - 4.
Relativement à Y, le point P_{m+s} est dans l'état orienté (o, |s|, D) :
  s >= 0 : P = 3^s Y + D,   D = 5·3^s - 1          (o = +1, base Y)
  s <  0 : Y = 3^|s| P + D, D = 3^|s| - 5          (o = -1, base P)
Un pas de T sur tous les points : noyau canonique (Leen, prop. pair:kernel), piloté par la parité b de Y,
qui est une suite de bits équilibrés indépendants (Y Haar). Si la base est P : parité(P) = b xor (D mod 2).
Absorption : état (0, 0) (mêmes valeurs, mêmes nombres de pas impairs : fusion à rang égal).

Fonctions : pas(etat, b) ; etat_initial(s) ; validation() contre les grands entiers.
"""
import random


def etat_initial(s):
    if s >= 0:
        return (1, s, 5 * 3 ** s - 1)
    return (-1, -s, 3 ** (-s) - 5)


def pas(etat, b):
    """Un pas du noyau. etat = (o, s, D) ; b = parité de Y. Renvoie le nouvel état."""
    o, s, D = etat
    if s == 0 and D == 0:
        return etat
    d = D & 1
    eps = b if o == 1 else b ^ d          # parité de la base
    if d == 0:
        if eps == 0:
            return (o, s, D >> 1)
        return (o, s, (3 * D + 1 - 3 ** s) >> 1)
    if s >= 1:
        if eps == 0:
            return (o, s + 1, (3 * D + 1) >> 1)
        return (o, s - 1, (D - 3 ** (s - 1)) >> 1)
    if eps == 0:
        return (o, 1, (3 * D + 1) >> 1)
    return (-o, 1, (1 - 3 * D) >> 1)


def T(n):
    return n >> 1 if n & 1 == 0 else (3 * n + 1) >> 1


def validation(graine=1, B=3000, m=40, W=12, TMAX=1500):
    """Compare les temps d'absorption du noyau à la fusion directe sur de grands entiers : mêmes valeurs
    au même instant de T, et niveau signé nul (o_t(P) + s = o_t(Y) : P part avec s facteurs 3 d'avance)."""
    rnd = random.Random(graine)
    U = rnd.getrandbits(B) | (1 << (B - 1))
    V = U + 1
    Y = 3 ** m * V - 5
    pts = {s: 3 ** (m + s) * V - 1 for s in range(-W, W + 1)}
    # direct
    direct = {s: -1 for s in pts}
    y, oy = Y, 0
    cur = {s: (p, 0) for s, p in pts.items()}
    bits = []
    for t in range(TMAX + 1):
        for s, (p, op) in cur.items():
            if direct[s] < 0 and p == y and op + s == oy:
                direct[s] = t
        bits.append(y & 1)
        oy += y & 1
        y = T(y)
        cur = {s: (T(p), op + (p & 1)) for s, (p, op) in cur.items()}
    # noyau
    noyau = {s: -1 for s in pts}
    et = {s: etat_initial(s) for s in pts}
    for t in range(TMAX + 1):
        for s, e in et.items():
            if noyau[s] < 0 and e[1] == 0 and e[2] == 0:
                noyau[s] = t
        et = {s: pas(e, bits[t]) for s, e in et.items()}
    return direct == noyau, direct, noyau


if __name__ == "__main__":
    ok = True
    for g in range(1, 21):
        a, d, n = validation(graine=g)
        ok &= a
        if not a:
            print("ÉCART graine", g, [(s, d[s], n[s]) for s in d if d[s] != n[s]][:5])
    print("validation sur 20 graines :", "identique" if ok else "ÉCARTS")
    a, d, n = validation(graine=3)
    print("exemple (graine 3) :", sorted(d.items()))
