# P28 : certification exacte « M_k n'est pas le plus petit contre-exemple » pour k pair.
# M_k = 2*8^k - 5 ; T^(3k)(M_k) = Y_k = 2*9^k - 5 ; témoins P_s = 2*3^(2k+s) - 1 = T^(2k+s)(2^(2k+1+s) - 1).
# Pour chaque k : cherche (s, n) avec |s| <= R < k, niveau nul (s + o_n(P_s) = o_n(Y)) et T^n(Y_k) = T^n(P_s).
# Alors l'orbite de M_k rejoint celle de 2^E - 1 < M_k, E = 2k+1+s.
# Calcul sur résidus mod 2^P, P = ceil(1,6 H) + 9. Exactitude : au niveau nul,
# T^n(P_s) - T^n(Y) = M / 2^n avec M entier, |M| < 5*3^n ; l'égalité des résidus sur P - n >= 0,6 n + 8 bits force M = 0.
# Même argument entre deux témoins de même niveau : on ne garde qu'un représentant (coalescence du tronc).
# Usage : python3 p28_certification.py K1 K2 SORTIE [PROCESSUS] [DUREE_MAX_S]  (k pairs de K1 à K2 ; reprise automatique)
import sys, os, time
from multiprocessing import Pool
ETAGES=[(256,18),(2048,48),(16384,130),(131072,366),(1048576,1030)]
def essai(k,H,R):
    P=(8*H)//5+9; mod=1<<P
    y=(2*pow(9,k,mod)-5)%mod; a=0
    b=pow(3,2*k-R,mod); z=[]; S=list(range(-R,R+1))
    for s in S: z.append((2*b-1)%mod); b=b*3%mod
    lam=S[:]; pas=8
    for n in range(1,H+1):
        if y&1: a+=1; y=(3*y+1)>>1
        else: y>>=1
        m=(1<<(P-n))-1; ym=y&m
        for i in range(len(z)):
            zi=z[i]
            if zi&1: lam[i]+=1; zi=(3*zi+1)>>1
            else: zi>>=1
            z[i]=zi
            if lam[i]==a and (zi&m)==ym: return (S[i],n,len(z))
        if n%pas==0:
            y=ym; d={}
            for i in range(len(z)):
                c=(lam[i],z[i]&m)
                if c not in d: d[c]=S[i]
            S=list(d.values()); lam=[c[0] for c in d]; z=[c[1] for c in d]
            if n>=512: pas=64
    return None
def un(k):
    for H,R in ETAGES:
        if R>=k: break
        r=essai(k,H,R)
        if r: return (k,r[0],r[1],H,r[2])
    return (k,None,None,None,None)
if __name__=="__main__":
    K1,K2=int(sys.argv[1]),int(sys.argv[2]); out=sys.argv[3]
    npr=int(sys.argv[4]) if len(sys.argv)>4 else None; dmax=float(sys.argv[5]) if len(sys.argv)>5 else 1e18
    fait=set()
    if os.path.exists(out):
        for l in open(out):
            p=l.split()
            if len(p)==5 and p[1]!="None": fait.add(int(p[0]))
    ks=[k for k in range(K1,K2+1) if k%2==0 and k not in fait]
    t0=time.time(); nb=0
    with Pool(npr) as p, open(out,"a") as f:
        for r in p.imap_unordered(un,ks,chunksize=25):
            if r[1] is not None: f.write("%d %d %d %d %d\n"%r); nb+=1
            else: f.write("%d None None None None\n"%r[0])
            if nb%500==0: f.flush()
            if time.time()-t0>dmax: p.terminate(); break
    print("restants avant ce lancement : %d ; certifiés pendant ce lancement : %d ; %.0f s"%(len(ks),nb,time.time()-t0))
