#!/usr/bin/env python3
"""P11 : dispersion entre campagnes de scission indépendantes (sorties de scission_campagne.py).
Pour chaque niveau k : r_k de chaque campagne, moyenne, écart-type entre campagnes, erreur type de la moyenne ;
exposant local alpha_k = -log2(r_k) de la moyenne des r, avec son erreur type (méthode delta) ;
comparaison avec l'erreur binomiale d'une campagne (qui ignore la dépendance entre clones d'un même survivant).
Usage : python3 analyse_campagnes.py FICHIER [FICHIER ...]"""
import math
import sys

camp = []
for nom in sys.argv[1:]:
    d = {}
    for l in open(nom):
        p = l.split()
        if p and p[0] == "K":
            d[int(p[1])] = (int(p[2]), int(p[3]), int(p[4]), int(p[5]), float(p[9]), float(p[10]))
    camp.append(d)
niv = sorted(set.intersection(*[set(d) for d in camp]))
n = len(camp)
print(f"{n} campagnes ; niveaux communs : {niv[0]} à {niv[-1]}")
print("  T_k -> T_k+1      r moyen   e.t. entre   binomial   rapport   alpha    ± err.type   [min ; max des alpha]   d/√T   amas")
for k in niv:
    rs = [d[k][3] / d[k][2] for d in camp]
    m = sum(rs) / n
    sd = math.sqrt(sum((r - m) ** 2 for r in rs) / (n - 1)) if n > 1 else float("nan")
    N = camp[0][k][2]
    binom = math.sqrt(m * (1 - m) / N)
    se = sd / math.sqrt(n)
    al = -math.log2(m); seal = se / (m * math.log(2))
    als = [-math.log2(r) for r in rs]
    dm = sum(d[k][4] for d in camp) / n; am = sum(d[k][5] for d in camp) / n
    t0, t1 = camp[0][k][0], camp[0][k][1]
    print(f"{t0:7d} -> {t1:7d}   {m:.5f}   {sd:.5f}      {binom:.5f}    {sd / binom:5.2f}    {al:.3f}   ± {seal:.3f}      [{min(als):.3f} ; {max(als):.3f}]      {dm:.3f}  {am:.2f}")
