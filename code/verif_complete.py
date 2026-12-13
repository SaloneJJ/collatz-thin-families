#!/usr/bin/env python3
"""Complete check of the certificates of Theorem E: coverage and every line.
Coverage: the set of certified k equals the even k in [20, 10^7] except 86, each exactly once;
the lines without certificate ("None") are exactly the even k <= 18 and k = 86.
Every certificate is checked with check() of verif_certificats.py (exact integers for k <= 20000,
independent residues otherwise; no code shared with p28_certification.py).
Usage: python3 verif_complete.py DATA_DIR [NPROC]"""
import sys, os, lzma, glob
from multiprocessing import Pool
from verif_certificats import check

def work(args):
    k, s, n = args
    return None if check(k, s, n, 20000) else (k, s, n)

if __name__ == "__main__":
    d = sys.argv[1]; nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    files = sorted(glob.glob(os.path.join(d, "certificates_k_*.txt.xz")))
    cert, none, dup = {}, set(), 0
    for f in files:
        with lzma.open(f, "rt") as h:
            for line in h:
                p = line.split()
                if len(p) < 4: continue
                k = int(p[0])
                if p[1] == "None":
                    none.add(k); continue
                if k in cert: dup += 1
                cert[k] = (int(p[1]), int(p[2]))
    expected = set(range(20, 10**7 + 1, 2)) - {86}
    expected_none = set(range(2, 19, 2)) | {86}
    print("files:", len(files))
    print("certified k:", len(cert), "; expected:", len(expected), "; duplicates:", dup)
    print("coverage of certified k:", "OK" if set(cert) == expected else
          "MISMATCH missing=%d extra=%d" % (len(expected - set(cert)), len(set(cert) - expected)))
    print("lines without certificate:", sorted(none), "->", "OK" if none == expected_none else "MISMATCH")
    jobs = sorted(((k, s, n) for k, (s, n) in cert.items()), key=lambda x: -x[2])
    with Pool(nproc) as P:
        bad = [r for r in P.imap_unordered(work, jobs, chunksize=64) if r is not None]
    print("certificates checked:", len(jobs), "; failures:", len(bad))
    for b in bad[:10]: print("  FAILURE:", b)
