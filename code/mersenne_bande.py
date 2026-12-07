#!/usr/bin/env python3
"""Énoncé Mersenne (MER) : pour tout k pair, l'orbite de M_k = 2^(3k+1) - 5 rejoint, à rang égal,
celle d'un témoin 2^A - r (r = 1 ou 3), A < 3k + 1, avant le bas de l'orbite.

Ordre de recherche : profondeur d = 3k + 1 - A par |d - k| croissant (bande des témoins de Mersenne :
au rang 2k, 2^(2k+1) - 1 vaut Y_k + 4), r = 1 puis 3. Arrêt à la première fusion haute
(première valeur commune > SEUIL bits). Un témoin dont l'orbite entre dans celle d'un témoin déjà
essayé sans succès est abandonné (il ne fera pas mieux).
Empreinte d'une valeur : (nombre de bits, 64 bits de poids faible, hash) ; coïncidence confirmée
sur la valeur suivante.

Chaque fusion trouvée est revérifiée en entiers exacts (𝒯^rang(M_k) = 𝒯^rang(m)) : la sortie est un
certificat que M_k n'est pas le plus petit contre-exemple (m < M_k, orbites confondues au-dessus de 2^SEUIL).

Usage : python3 mersenne_bande.py K1 K2 [NPROC=9] [MAXESSAIS=6000] [SEUIL=64]
Sortie : « R k d-k r rang bits essais absorbe? » (d-k = None si échec), puis bilan « B ».
"""
import sys
import time
from multiprocessing import Pool

M64 = (1 << 64) - 1


def S(n):
    n = 3 * n + 1
    return n >> ((n & -n).bit_length() - 1)


def emp(a):
    return (a.bit_length(), a & M64, hash(a))


def traite(arg):
    k, maxessais, seuil = arg
    A0 = 3 * k + 1
    M = (1 << A0) - 5
    d = {}
    a, t = M, 0
    while True:
        d.setdefault(emp(a), t)
        if a == 1:
            break
        a = S(a)
        t += 1
    vus = set()
    essais = 0
    for e in range(0, 3 * k + 1):
        for s in ((0,) if e == 0 else (e, -e)):
            dd = k + s
            A = A0 - dd
            if A < 4 or A >= A0:
                continue
            for r in (1, 3):
                m = (1 << A) - r
                essais += 1
                b, tt = m, 0
                while True:
                    x = emp(b)
                    if x in vus:
                        break
                    vus.add(x)
                    rg = d.get(x)
                    if rg is not None:
                        c = S(b) if b != 1 else 1
                        if b == 1 or d.get(emp(c)) == rg + 1:
                            if b.bit_length() > seuil and rg == tt:
                                # vérification exacte (certificat) : 𝒯^rg(M_k) == 𝒯^rg(m), en entiers
                                u, v = M, m
                                for _ in range(rg):
                                    u, v = S(u), S(v)
                                if u != v or u != b:
                                    raise RuntimeError(f"faux positif k={k} A={A} r={r}")
                                return k, s, r, rg, b.bit_length(), essais
                            break
                    if b == 1:
                        break
                    b = S(b)
                    tt += 1
                if essais >= maxessais:
                    return k, None, None, None, None, essais
    return k, None, None, None, None, essais


def main():
    k1, k2 = int(sys.argv[1]), int(sys.argv[2])
    nproc = int(sys.argv[3]) if len(sys.argv) > 3 else 9
    maxessais = int(sys.argv[4]) if len(sys.argv) > 4 else 6000
    seuil = int(sys.argv[5]) if len(sys.argv) > 5 else 64
    ks = list(range(k1 + (k1 % 2), k2 + 1, 2))
    t0 = time.time()
    n = ech = 0
    with Pool(nproc) as p:
        for k, s, r, rg, bits, essais in p.imap_unordered(traite, [(k, maxessais, seuil) for k in ks], chunksize=1):
            n += 1
            ech += s is None
            print(f"R {k} {s} {r} {rg} {bits} {essais}", flush=True)
    print(f"B k pairs [{k1},{k2}] : {n} ; échecs (aucune fusion haute à rang égal en {maxessais} essais) : {ech} ; "
          f"durée {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
