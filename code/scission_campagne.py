#!/usr/bin/env python3
"""P11 : une campagne de scission indépendante, sur un seul processus, avec reprise.
Même algorithme que scission.py (clonage des survivants aux temps T0·2^k, tronc ±W) ; la graine distingue les campagnes.
On lance plusieurs campagnes à graines différentes ; la dispersion entre campagnes donne l'erreur réelle sur l'exposant
local alpha_k = -log2 P(A > T_{k+1} | A > T_k), sans hypothèse d'indépendance entre clones d'un même survivant.
Usage : python3 scission_campagne.py N T0 NIVEAUX W GRAINE FICHIER_SORTIE
Sortie (ajoutée ligne à ligne) : « K k T_k T_{k+1} lancés survivants parents r alpha d_moy/√T amas<=√T ».
Reprise : l'état de la population est gardé dans FICHIER_SORTIE.pkl après chaque niveau."""
import math
import os
import pickle
import sys

from scission import continue_


def main():
    N, T0, niveaux, W, g = map(int, sys.argv[1:6])
    sortie = sys.argv[6]
    etat = sortie + ".pkl"
    if os.path.exists(etat):
        with open(etat, "rb") as f:
            k0, pop, t0 = pickle.load(f)
    else:
        from survie_noyau import init
        k0, pop, t0 = -1, [((init(0),), 0, ())], 0
    for k in range(k0, niveaux):
        t1 = T0 if k < 0 else T0 * 2 ** (k + 1)
        n = N * 5 if k < 0 else N
        surv = []
        for i in range(n):
            p = pop[i % len(pop)]
            r = continue_((p[0], p[1], p[2], t0, t1, W, g * 10**12 + (k + 2) * 10**9 + i))
            if r is not None:
                surv.append(r)
        r = len(surv) / n
        rt = math.sqrt(t1)
        if surv:
            dm = sum(min(e[1] for e in s[0]) for s in surv) / len(surv) / rt
            am = sum(sum(1 for e in s[0] if e[1] <= rt) for s in surv) / len(surv)
        else:
            dm = am = float("nan")
        alpha = -math.log2(r) if 0 < r and k >= 0 else float("nan")
        with open(sortie, "a") as f:
            f.write(f"K {k} {t0} {t1} {n} {len(surv)} {len(pop)} {r:.5f} {alpha:.3f} {dm:.3f} {am:.2f}\n")
        if not surv:
            break
        pop = surv
        t0 = t1
        with open(etat + ".tmp", "wb") as f:
            pickle.dump((k + 1, pop, t0), f)
        os.replace(etat + ".tmp", etat)


if __name__ == "__main__":
    main()
