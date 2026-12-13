#!/usr/bin/env python3
"""Independent check of the certificates of p28_certification.py (lines "k s n H [classes]").
For each checked line: -2k <= s < k, and Y_k = 2*9^k - 5 is absorbed by P_s = 2*3^(2k+s) - 1 at time n.
k <= KEXACT: exact integer arithmetic. k > KEXACT: residues modulo 2^B, B = n + ceil(0.585 n) + 4; at level 0,
T^n(P_s) - T^n(Y) = M / 2^n with M an integer, |M| < 5*3^n < 2^(B), so congruence of the n-th iterates
modulo 2^(B - n) forces equality (Proposition "exact residue test" of version 4).
This program shares no code with p28_certification.py.
Usage: python3 verif_certificats.py FILE [SAMPLE] [KEXACT] [SEED]   (SAMPLE = 0: every line)"""
import sys, random, math

def check(k, s, n, kexact):
    if not (-2 * k <= s < k):
        return False
    if k <= kexact:
        y = 2 * 9 ** k - 5; p = 2 * 3 ** (2 * k + s) - 1; lev = s
        for _ in range(n):
            if y & 1: lev -= 1; y = (3 * y + 1) >> 1
            else: y >>= 1
            if p & 1: lev += 1; p = (3 * p + 1) >> 1
            else: p >>= 1
        return y == p and lev == 0
    B = n + math.ceil(0.585 * n) + 4; mod = 1 << B
    y = (2 * pow(9, k, mod) - 5) % mod; p = (2 * pow(3, 2 * k + s, mod) - 1) % mod; lev = s
    for _ in range(n):
        if y & 1: lev -= 1; y = (3 * y + 1) >> 1
        else: y >>= 1
        if p & 1: lev += 1; p = (3 * p + 1) >> 1
        else: p >>= 1
    m = (1 << (B - n)) - 1
    return lev == 0 and (y & m) == (p & m)

if __name__ == "__main__":
    f = sys.argv[1]; sample = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    kexact = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    rnd = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
    lines = [l.split() for l in open(f)]
    lines = [p for p in lines if len(p) >= 4 and p[1] != "None"]
    todo = lines if sample == 0 or sample >= len(lines) else rnd.sample(lines, sample)
    longest = max(lines, key=lambda p: int(p[2]))
    if longest not in todo: todo.append(longest)
    bad = [p for p in todo if not check(int(p[0]), int(p[1]), int(p[2]), kexact)]
    print("%s: %d certificates, %d checked (including the longest, k=%s, n=%s), %d failures"
          % (f, len(lines), len(todo), longest[0], longest[2], len(bad)))
    for p in bad[:10]: print("  FAILURE:", " ".join(p))
