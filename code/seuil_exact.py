#!/usr/bin/env python3
"""Seuil exact theta*_h du certificat (C_theta) à partir des numérateurs exacts r_k = N m_h(k) (sorties de corr_ntt).
(C_theta) : S(theta) = sum_{k mod M} [ w_k (m_h(k) - theta)_+ - (theta - m_h(k))_+ ] < 0,
w_0 = 5 + log2 M, w_k = 3 (k impair), 4 + v_2(k) (k pair non nul) ; M = 2^(h-1), N = 2^(h+1), m_h(-k) = m_h(k).
S est affine par morceaux et strictement décroissante : theta*_h est sa racine, calculée en fractions exactes.
(C_theta) vaut pour tout theta > theta*_h. Deux exposants sont affichés :
 - borne plus faible (première esquisse) : gamma < (1 - 3 theta)/(1 + 3 theta), nu = 1 + gamma/2 ;
 - article, section 10 : gamma < (1 - 3 theta)/(1 + theta), nu(theta) = 3/2 - 2 theta/(1 + theta).
Dernière ligne « LIGNE ... » : ligne de tableau LaTeX (theta* arrondi par excès, nu(theta*) par défaut).
Usage : python3 seuil_exact.py h FICHIER [FICHIER ...] [-- num den]   (fichiers « k r_k », k de 0 à M/2 au moins)"""
import sys
from fractions import Fraction


def main():
    args = sys.argv[1:]
    extra = None
    if "--" in args:
        i = args.index("--"); extra = Fraction(int(args[i + 1]), int(args[i + 2])); args = args[:i]
    h = int(args[0]); N = 2 ** (h + 1); M = N // 4
    r = {}
    for nom in args[1:]:
        for l in open(nom):
            p = l.split()
            if len(p) == 2:
                k, v = int(p[0]), int(p[1])
                assert r.get(k, v) == v, "valeurs contradictoires pour k=%d" % k
                r[k] = v
    manq = [k for k in range(M // 2 + 1) if k not in r]
    assert not manq, "k manquants : %d (premier %d)" % (len(manq), manq[0])
    R = [r[k] if k <= M // 2 else r[M - k] for k in range(M)]
    assert R[0] == N and all(0 <= v <= N for v in R)
    w = [5 + (M.bit_length() - 1) if k == 0 else (3 if k & 1 else 4 + ((k & -k).bit_length() - 1)) for k in range(M)]

    def S(th):  # th fraction ; calcul entier : N*S
        t = th * N
        return sum(wk * (rk - t) if rk > t else -(t - rk) for rk, wk in zip(R, w)) / N

    # racine exacte : S affine entre deux valeurs consécutives de r/N
    vals = sorted(set(R))
    lo, hi = 0, len(vals) - 1          # S(vals[lo]/N) > 0 > S(vals[hi]/N) à établir
    assert S(Fraction(vals[hi], N)) < 0 < S(Fraction(vals[lo], N))
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if S(Fraction(vals[mid], N)) > 0: lo = mid
        else: hi = mid
    a, b = Fraction(vals[lo], N), Fraction(vals[hi], N); Sa, Sb = S(a), S(b)
    th = a + (b - a) * Sa / (Sa - Sb) if Sa != Sb else a
    assert S(th) == 0
    g = (1 - 3 * th) / (1 + 3 * th)
    moy = Fraction(sum(R), N * M)
    print(f"h={h} N={N} M={M}")
    print(f"  theta*_h = {th} ~ {float(th):.8f}")
    print(f"  gamma* = (1-3theta*)/(1+3theta*) ~ {float(g):.6f} ; nu* = 1 + gamma*/2 ~ {float(1 + g / 2):.6f}")
    nu = Fraction(3, 2) - 2 * th / (1 + th)
    print(f"  nouveau : gamma(theta*) = (1-3theta*)/(1+theta*) ~ {float((1 - 3 * th) / (1 + th)):.6f} ; nu(theta*) = 3/2 - 2theta*/(1+theta*) ~ {float(nu):.6f}")
    print(f"  moyenne de m_h = {float(moy):.6f} ; 2^(-h/2) = {2 ** (-h / 2):.6f} ; rapport = {float(moy) * 2 ** (h / 2):.3f}")
    gros = sorted(((v, k) for k, v in enumerate(R) if 3 * v > N), reverse=True)
    print(f"  classes avec m_h > 1/3 : {[(k, str(Fraction(v, N))) for v, k in gros]}")
    print(f"  max de m_h hors de ces classes : {float(Fraction(max(v for v in R if 3 * v <= N), N)):.6f}")
    if extra is not None:
        val = S(extra); g2 = (1 - 3 * extra) / (1 + 3 * extra)
        print(f"  theta = {extra} : S(theta) = {val} ~ {float(val):.6f} ({'NEGATIVE' if val < 0 else 'non negative'}) ; gamma < {float(g2):.6f} ; nu < {float(1 + g2 / 2):.6f}")
        print(f"     nouveau : nu(theta) = {Fraction(3, 2) - 2 * extra / (1 + extra)} ~ {float(Fraction(3, 2) - 2 * extra / (1 + extra)):.6f}")
    import math
    haut = math.ceil(th * 10**5) / 10**5; bas = math.floor(nu * 10**4) / 10**4
    print(f"LIGNE {h} & {haut:.5f} & {bas:.4f} & {float(moy):.5f} & {float(moy) * 2 ** (h / 2):.2f}\\\\")


if __name__ == "__main__":
    main()
