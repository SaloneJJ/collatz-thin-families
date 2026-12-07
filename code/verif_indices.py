#!/usr/bin/env python3
"""Vérificateur indépendant des indices de fusion des M_k.
Usage : python3 verif_indices.py [--part NP IP] fichiers...
        (lignes « I k a b » produites par certif_indices.py ; avec --part, on ne vérifie
         que les k tels que (k // 2) % NP == IP, pour répartir le travail sur NP tâches)
Pour chaque k : recalcule x_k à partir de la définition (u = (9^k-1)/2^(j+3), x_k = 2*3^j*u - 1),
contrôle les identités des trains (S^(2k+j)(N_k) = x_k et S^(2k+j+1)(M_k) = 3x_k+2),
puis contrôle S^a(x_k) = S^b(3x_k+2). Affiche le nombre de k vérifiés et les échecs."""
import sys


def S(n):
    assert n % 2 == 1 and n > 0
    m = 3 * n + 1
    while m % 2 == 0:
        m //= 2
    return m


def it(n, r):
    for _ in range(r):
        n = S(n)
    return n


args = sys.argv[1:]
NP, IP = 1, 0
if args and args[0] == "--part":
    NP, IP = int(args[1]), int(args[2])
    args = args[3:]
ok = 0; echecs = []; trains = True
for f in args:
    for l in open(f):
        if not l.startswith("I "):
            continue
        _, k, a, b = l.split()
        k = int(k)
        if (k // 2) % NP != IP:
            continue
        if a == "-":
            echecs.append(k); continue
        a, b = int(a), int(b)
        j = 0
        while (k >> j) % 2 == 0:
            j += 1
        u = (9 ** k - 1) // 2 ** (j + 3)
        x = 2 * 3 ** j * u - 1
        if trains:
            M, N = 2 * 8 ** k - 5, 8 ** k - 5
            if it(N, 2 * k + j) != x or it(M, 2 * k + j + 1) != 3 * x + 2:
                echecs.append(k); continue
        if it(x, a) == it(3 * x + 2, b):
            ok += 1
        else:
            echecs.append(k)
print(f"{ok} valeurs de k vérifiées ; échecs : {echecs[:50]}")
