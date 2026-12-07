#!/usr/bin/env python3
"""Survie du point marqué Y face au tronc de Mersenne, par le noyau de Leen (petits entiers).
Voir noyau_tronc.py (validé contre les grands entiers). Tronc : témoins s dans [-W, W].
Fenêtre paresseuse : un témoin à distance |s| ne peut pas être absorbé avant le temps |s| ; il est ajouté
au temps |s| - 1 en rejouant les bits. Les états identiques (témoins fusionnés entre eux) sont regroupés.

Usage : python3 survie_noyau.py NTIRAGES TMAX W GRAINE NPROC
Sortie : histogramme des temps d'absorption en classes logarithmiques (fichier texte sur stdout) :
  ligne « S t survivants » pour une grille de temps, puis « N ntirages ».
"""
import random
import sys
from multiprocessing import Pool

P3 = [3 ** i for i in range(4000)]


def pas(e, b):
    o, s, D = e
    d = D & 1
    eps = b if o == 1 else b ^ d
    if d == 0:
        if eps == 0:
            return (o, s, D >> 1)
        return (o, s, (3 * D + 1 - P3[s]) >> 1)
    if s >= 1:
        if eps == 0:
            return (o, s + 1, (3 * D + 1) >> 1)
        return (o, s - 1, (D - P3[s - 1]) >> 1)
    if eps == 0:
        return (o, 1, (3 * D + 1) >> 1)
    return (-o, 1, (1 - 3 * D) >> 1)


def init(s):
    return (1, s, 5 * P3[s] - 1) if s >= 0 else (-1, -s, P3[-s] - 5)


def temps_absorption(graine, TMAX, W):
    rnd = random.Random(graine)
    bits = []
    etats = {init(0)}
    R = 0
    for t in range(TMAX + 1):
        # ajouter les témoins à distance R+1 <= t+1
        while R < W and R + 1 <= t + 1:
            R += 1
            for s in (R, -R):
                e = init(s)
                for b in bits:
                    e = pas(e, b)
                etats.add(e)
        for e in etats:
            if e[1] == 0 and e[2] == 0:
                return t
        b = rnd.getrandbits(1)
        bits.append(b) if R < W else None
        etats = {pas(e, b) for e in etats}
    return -1


def lot(arg):
    g0, n, TMAX, W = arg
    return [temps_absorption(g0 + i, TMAX, W) for i in range(n)]


def main():
    n, TMAX, W, g, nproc = map(int, sys.argv[1:6])
    taille = 2000
    lots = [(g * 10**9 + i * taille, min(taille, n - i * taille), TMAX, W) for i in range((n + taille - 1) // taille)]
    grille = sorted({int(round(10 ** (k / 8))) for k in range(8, int(8 * 6) + 1)})
    grille = [t for t in grille if t <= TMAX]
    surv = [0] * len(grille)
    tot = 0
    with Pool(nproc) as p:
        for res in p.imap_unordered(lot, lots):
            tot += len(res)
            for a in res:
                for i, t in enumerate(grille):
                    if a < 0 or a > t:
                        surv[i] += 1
    for t, s in zip(grille, surv):
        print("S", t, s)
    print("N", tot)


if __name__ == "__main__":
    main()
