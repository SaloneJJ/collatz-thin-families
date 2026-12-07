#!/usr/bin/env python3
"""Contrôle numérique du budget E[tau] <= C·xy (article, Proposition « Budget »), y compris écarts déséquilibrés.
Témoins aux niveaux -x et +y ; tau = premier contact ; E[tau ∧ U] avec U = 400 (x+y)^2.
Usage : python3 budget_tau.py NTIRAGES x1,y1 x2,y2 ..."""
import sys, random, math
from multiprocessing import Pool
from survie_noyau import init, pas

def lot(args):
    x, y, n, graine = args
    rnd = random.Random(graine); U = 400 * (x + y) ** 2
    s = s2 = 0; tronq = 0
    for _ in range(n):
        a, b = init(-x), init(y); t = 0
        while t < U and a[1] != 0 and b[1] != 0:
            bit = rnd.getrandbits(1); a, b = pas(a, bit), pas(b, bit); t += 1
        if t >= U: tronq += 1
        s += t; s2 += t * t
    return s, s2, tronq

if __name__ == "__main__":
    n = int(sys.argv[1]); W = 8
    with Pool(W) as P:
        for xy in sys.argv[2:]:
            x, y = map(int, xy.split(","))
            res = P.map(lot, [(x, y, n // W, 7919 * i + 101 * x + y) for i in range(W)])
            N = W * (n // W); S = sum(r[0] for r in res); S2 = sum(r[1] for r in res); tr = sum(r[2] for r in res)
            m = S / N; se = math.sqrt(max(S2 / N - m * m, 0) / N)
            print(f"x={x:4d} y={y:4d}  E[tau∧U]={m:10.1f} ± {se:7.1f}   /xy = {m/(x*y):6.2f} ± {se/(x*y):5.2f}   tronqués {tr}/{N}", flush=True)
