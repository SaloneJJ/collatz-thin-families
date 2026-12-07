#!/usr/bin/env python3
"""Exposant de survie aux grands temps par scission (clonage des survivants à des temps de contrôle).
Noyau de Leen, tronc ±W, fenêtre paresseuse (voir survie_noyau.py).
Temps de contrôle T_k = T0·2^k. À chaque niveau, N trajectoires partent des survivants du niveau précédent
(répartis également, avec des bits futurs indépendants) ; r_k = part qui survit jusqu'à T_{k+1}.
P(A > T_{k+1} | A > T_k) est estimé sans biais par r_k ; exposant local alpha_k = -log2(r_k).
Aussi : distance de niveau au plus proche amas, d/√T, chez les survivants.
Usage : python3 scission.py N T0 NIVEAUX W GRAINE NPROC
Sortie : « K k T_k T_{k+1} lancés survivants parents r alpha d_moy/√T amas<=√T »."""
import math
import random
import sys
from multiprocessing import Pool

from survie_noyau import init, pas


def continue_(arg):
    etats, R, bits, t0, t1, W, graine = arg
    rnd = random.Random(graine)
    etats = set(etats)
    bits = list(bits)
    for t in range(t0, t1):
        while R < W and R + 1 <= t + 1:
            R += 1
            for s in (R, -R):
                e = init(s)
                for b in bits:
                    e = pas(e, b)
                etats.add(e)
        if any(e[1] == 0 and e[2] == 0 for e in etats):
            return None
        b = rnd.getrandbits(1)
        if R < W:
            bits.append(b)
        etats = {pas(e, b) for e in etats}
    if any(e[1] == 0 and e[2] == 0 for e in etats):
        return None
    return (tuple(etats), R, tuple(bits) if R < W else ())


def main():
    N, T0, niveaux, W, g, nproc = map(int, sys.argv[1:7])
    pop = [((init(0),), 0, ())]
    t0 = 0
    with Pool(nproc) as p:
        for k in range(-1, niveaux):
            t1 = T0 if k < 0 else T0 * 2 ** (k + 1)
            n = N * 5 if k < 0 else N
            taches = [(pop[i % len(pop)][0], pop[i % len(pop)][1], pop[i % len(pop)][2], t0, t1, W,
                       g * 10**12 + (k + 2) * 10**9 + i) for i in range(n)]
            surv = [r for r in p.imap_unordered(continue_, taches, chunksize=20) if r is not None]
            r = len(surv) / n
            rt = math.sqrt(t1)
            if surv:
                dm = sum(min(e[1] for e in s[0]) for s in surv) / len(surv) / rt
                am = sum(sum(1 for e in s[0] if e[1] <= rt) for s in surv) / len(surv)
            else:
                dm = am = float("nan")
            alpha = -math.log2(r) if 0 < r and k >= 0 else float("nan")
            print(f"K {k} {t0} {t1} {n} {len(surv)} {len(pop)} {r:.5f} {alpha:.3f} {dm:.3f} {am:.2f}", flush=True)
            if not surv:
                break
            pop = surv
            t0 = t1


if __name__ == "__main__":
    main()
