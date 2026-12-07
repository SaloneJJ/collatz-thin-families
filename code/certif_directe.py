"""Certification directe des M_k = 2*8^k - 5, k pair : on cherche la jonction des orbites
entières de x_k et de 3x_k+2 (théorème des trains), d'où celle de M_k et de N_k = 2^{3k}-5 < M_k.
Usage : python3 certif_directe.py K1 K2 [NP IP]   (k pairs de K1 à K2 ; partie IP sur NP)"""
import sys, time
def T(n):
    n=3*n+1
    return n>>((n&-n).bit_length()-1)
def certif(k, maxsteps=10**7):
    j=(k&-k).bit_length()-1
    u=(9**k-1)>>(j+3)
    x=2*3**j*u-1; z=3*x+2
    seen={}; a=x; s=0
    while a not in seen and s<maxsteps:
        seen[a]=s
        if a==1: break
        a=T(a); s+=1
    b=z; t=0
    while b not in seen and t<maxsteps:
        b=T(b); t+=1
    if b in seen: return seen[b],t,j
    return None,None,j
K1,K2=int(sys.argv[1]),int(sys.argv[2])
NP=int(sys.argv[3]) if len(sys.argv)>3 else 1
IP=int(sys.argv[4]) if len(sys.argv)>4 else 0
t0=time.time(); ok=0; bad=[]; maxs=0
for k in range(K1+(K1%2),K2+1,2):
    if (k//2)%NP!=IP: continue
    s,t,j=certif(k)
    if s is None: bad.append(k)
    else: ok+=1; maxs=max(maxs,s+t)
print(f"k pairs de {K1} à {K2} (partie {IP}/{NP}) : {ok} certifiés, non certifiés : {bad[:20]} ; plus long s+t = {maxs} ; durée {time.time()-t0:.0f} s")
