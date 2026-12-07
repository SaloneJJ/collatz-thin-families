/* corr_ntt.c — numérateurs exacts r_k = N m_h(k) = max_b | sum_{z mod N} e_h(z) e_h(3^k z + b) |,
   N = 2^(h+1), e_h(z) = (-1)^(T^h(z) mod 2), T l'application de Syracuse raccourcie.
   Arithmétique entière exacte : transformée de Fourier discrète dans F_p, p = 998244353 (p - 1 = 2^23 * 119).
   Les corrélations sont des entiers de [-N, N] et N <= 2^22 < p/2 : la réduction centrée modulo p les redonne exactement.
   Identité utilisée : avec E[xi] = sum_z e(z) w^(xi z), la corrélation R[b'] = sum_z e(z) e(a(z + b')) a pour transformée
   E[-xi] E[a^{-1} xi] ; b' = a^{-1} b parcourt Z/N, et une transformée directe au lieu de l'inverse change b' en -b' :
   le maximum en b est le même.
   Usage : corr_ntt h k_debut k_fin fichier_sortie     (k dans [k_debut, k_fin[ ; sortie « k r_k », une ligne par k ;
   fichier_sortie « - » : sortie standard)
   Compilation : cc -O3 -o corr_ntt corr_ntt.c */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define P 998244353ULL
static uint64_t pw(uint64_t a, uint64_t e, uint64_t m) { uint64_t r = 1 % m; a %= m; while (e) { if (e & 1) r = (__uint128_t)r * a % m; a = (__uint128_t)a * a % m; e >>= 1; } return r; }
static uint32_t *rt; static uint32_t *rev; static uint32_t N, LG;
static void ntt(uint32_t *a) {
    for (uint32_t i = 0; i < N; i++) if (i < rev[i]) { uint32_t t = a[i]; a[i] = a[rev[i]]; a[rev[i]] = t; }
    for (uint32_t len = 1; len < N; len <<= 1) {
        const uint32_t *w = rt + len;
        for (uint32_t i = 0; i < N; i += 2 * len)
            for (uint32_t j = 0; j < len; j++) {
                uint32_t u = a[i + j]; uint32_t v = (uint64_t)a[i + j + len] * w[j] % P;
                uint32_t s = u + v; if (s >= P) s -= P;
                uint32_t d = u >= v ? u - v : u + (uint32_t)P - v;
                a[i + j] = s; a[i + j + len] = d;
            }
    }
}
int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: corr_ntt h k0 k1 sortie\n"); return 1; }
    int h = atoi(argv[1]); long k0 = atol(argv[2]), k1 = atol(argv[3]);
    LG = h + 1; N = 1u << LG;
    if (LG > 22) { fprintf(stderr, "h trop grand\n"); return 1; }
    rt = malloc(sizeof(uint32_t) * N); rev = malloc(sizeof(uint32_t) * N);
    uint32_t *E = malloc(sizeof(uint32_t) * N), *A = malloc(sizeof(uint32_t) * N);
    for (uint32_t i = 0; i < N; i++) { uint32_t r = 0; for (uint32_t b = 0; b < LG; b++) if (i >> b & 1) r |= 1u << (LG - 1 - b); rev[i] = r; }
    for (uint32_t len = 1; len < N; len <<= 1) { uint64_t w = pw(3, (P - 1) / (2 * len), P), c = 1; for (uint32_t j = 0; j < len; j++) { rt[len + j] = (uint32_t)c; c = c * w % P; } }
    for (uint32_t z = 0; z < N; z++) { uint64_t t = z; for (int i = 0; i < h; i++) t = (t & 1) ? (3 * t + 1) / 2 : t / 2; E[z] = (t & 1) ? (uint32_t)(P - 1) : 1u; }
    ntt(E);
    uint64_t ninv = pw(N, P - 2, P);
    FILE *f = (argv[4][0] == '-' && argv[4][1] == 0) ? stdout : fopen(argv[4], "a"); if (!f) { perror("sortie"); return 1; }
    uint32_t mask = N - 1;
    for (long k = k0; k < k1; k++) {
        uint64_t a = pw(3, (uint64_t)k, N), ainv = pw(a, N / 4 - 1, N);
        if ((a * ainv & mask) != 1) { fprintf(stderr, "inverse faux\n"); return 2; }
        for (uint32_t xi = 0; xi < N; xi++) A[xi] = (uint64_t)E[(N - xi) & mask] * E[(uint32_t)(ainv * xi) & mask] % P;
        ntt(A);
        uint32_t best = 0;
        for (uint32_t b = 0; b < N; b++) { uint64_t v = (uint64_t)A[b] * ninv % P; uint32_t m = v > P / 2 ? (uint32_t)(P - v) : (uint32_t)v; if (m > best) best = m; }
        if (best > N) { fprintf(stderr, "valeur hors de [-N, N] : k=%ld\n", k); return 3; }
        fprintf(f, "%ld %u\n", k, best);
        if ((k & 63) == 0) fflush(f);
    }
    fclose(f); return 0;
}
