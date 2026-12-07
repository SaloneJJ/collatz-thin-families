#!/usr/bin/env python3
"""Pilote par lots de corr_ntt, pour un environnement où chaque appel est limité en durée.
Découpe k dans [0, M/2] en morceaux, lance NPROC processus corr_ntt en parallèle sur les morceaux non faits,
et s'arrête avant la limite de temps. À relancer jusqu'à « TERMINE ». Fusion : fichier unique « k r_k ».
Usage : python3 lot_ntt.py h BINAIRE DOSSIER_MORCEAUX TAILLE NPROC DUREE_S [FICHIER_FUSION]"""
import os, subprocess, sys, time

h = int(sys.argv[1]); binaire = sys.argv[2]; dos = sys.argv[3]; taille = int(sys.argv[4])
nproc = int(sys.argv[5]); duree = float(sys.argv[6]); fusion = sys.argv[7] if len(sys.argv) > 7 else None
M = 2 ** (h - 1); kmax = M // 2 + 1
os.makedirs(dos, exist_ok=True)
morceaux = [(a, min(a + taille, kmax)) for a in range(0, kmax, taille)]
def nom(a, b): return os.path.join(dos, f"r_h{h}_{a}_{b}.txt")
def fait(a, b):
    f = nom(a, b)
    return os.path.exists(f) and sum(1 for _ in open(f)) == b - a
t0 = time.time(); reste = [m for m in morceaux if not fait(*m)]
en_cours = []; durees = []
while reste or en_cours:
    en_cours = [(p, m, t) for p, m, t in en_cours if p.poll() is None or durees.append(time.time() - t)]
    est = max(durees) if durees else 0
    while reste and len(en_cours) < nproc and time.time() - t0 + 1.3 * est + 2 < duree:
        a, b = reste.pop(0)
        if os.path.exists(nom(a, b)): os.rename(nom(a, b), nom(a, b) + f".incomplet{int(time.time())}")
        with open(nom(a, b), "w") as sortie:   # le pilote ouvre le fichier ; le binaire écrit sur sa sortie standard
            en_cours.append((subprocess.Popen([binaire, str(h), str(a), str(b), "-"], stdout=sortie), (a, b), time.time()))
    if not en_cours: break
    time.sleep(0.2)
faits = [m for m in morceaux if fait(*m)]
print(f"h={h} : {len(faits)}/{len(morceaux)} morceaux faits ; durée d'un morceau ~ {max(durees) if durees else 0:.1f} s ; {time.time() - t0:.0f} s")
if len(faits) == len(morceaux):
    if fusion:
        with open(fusion, "w") as g:
            for a, b in morceaux:
                g.write(open(nom(a, b)).read())
    print("TERMINE")
