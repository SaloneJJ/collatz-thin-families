#!/usr/bin/env python3
"""Agrège les sorties de campagne_familles.py : python3 agrege_familles.py logs/fam_*.out
Affiche, par famille, le nombre de paires non absorbées et sans égalité à temps commun jusqu'à divers seuils,
et la liste des exposants sans fusion directe trouvée (il ne doit y en avoir aucun)."""
import sys
from collections import defaultdict

res = defaultdict(dict)
for f in sys.argv[1:]:
    for l in open(f):
        if l.startswith("R "):
            _, fam, e, crit, eg, d = l.split()
            res[fam][int(e)] = (int(crit), int(eg), d)
for fam, d in sorted(res.items()):
    es = sorted(d)
    print(f"{fam} : {len(es)} exposants de {es[0]} à {es[-1]}")
    for s in [200, 500, 1000, 2000, 3000, 5000, 10000, 20000]:
        sel = [e for e in es if e <= s]
        if sel and s <= es[-1] + 1:
            na = sum(1 for e in sel if d[e][0] == 0)
            ne = sum(1 for e in sel if d[e][1] == 0)
            print(f"  jusqu'à {s} : {len(sel)} exposants ; non absorbés {na} ({100 * na / len(sel):.2f} %) ;"
                  f" sans égalité à temps commun {ne} ({100 * ne / len(sel):.2f} %)")
    sans = [e for e in es if d[e][2] in ("0", "?")]
    print(f"  sans fusion directe trouvée : {sans[:50]}")
