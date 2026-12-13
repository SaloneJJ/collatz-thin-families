#!/usr/bin/env python3
"""Exact decision for small k and for k = 86 (Theorem E of version 4).
For even k, Y_k = 2*9^k - 5 = T^(3k)(M_k) and P_s = 2*3^(2k+s) - 1 = T^(2k+s)(2^(2k+1+s) - 1), with -2k <= s < k
(admissible witnesses: P_s is an integer and 2^(2k+1+s) - 1 < M_k = 2*8^k - 5).
Y is absorbed by P_s at time n if T^n(Y) = T^n(P_s) and s + o_n(P_s) - o_n(Y) = 0 (o_n = number of odd terms
among the first n). Both orbits are followed in exact integers until they enter the cycle {1, 2}. After that, in
opposite phases the values are never equal (the level difference oscillates); in the same phase the values are equal
and the level difference is constant. So a finite search decides absorption at every time.
Usage: python3 exceptions_exactes.py [k ...]      (default: 2 4 ... 18 and 86)"""
import sys

def T(x):
    return x >> 1 if x % 2 == 0 else (3 * x + 1) >> 1

def orbit(x):
    vals, odd = [x], [0]
    while x != 1:
        odd.append(odd[-1] + (x & 1)); x = T(x); vals.append(x)
    return vals, odd            # vals[-1] = 1; afterwards 2, 1, 2, ... with one odd step every two steps

def at(o, n):
    vals, odd = o; L = len(vals) - 1
    if n <= L:
        return vals[n], odd[n]
    r = n - L
    return (1 if r % 2 == 0 else 2), odd[L] + (r + 1) // 2

def decide(k):
    oy = orbit(2 * 9 ** k - 5); best = None
    for s in range(-2 * k, k):
        ow = orbit(2 * 3 ** (2 * k + s) - 1)
        for n in range(max(len(oy[0]), len(ow[0])) + 4):
            a, oa = at(oy, n); b, ob = at(ow, n)
            if a == b and s + ob - oa == 0:
                if best is None or n < best[1]:
                    best = (s, n, a)
                break
    return best, len(oy[0]) - 1

if __name__ == "__main__":
    ks = [int(a) for a in sys.argv[1:]] or list(range(2, 20, 2)) + [86]
    for k in ks:
        b, t1 = decide(k)
        if b:
            print("k=%d absorbed: s=%d, n=%d, common value %d (Y_k reaches 1 at time %d)" % (k, b[0], b[1], b[2], t1))
        else:
            print("k=%d NOT absorbed by any admissible witness -2k <= s < k (Y_k reaches 1 at time %d)" % (k, t1))
