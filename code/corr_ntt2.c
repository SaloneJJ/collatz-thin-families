/* corr_ntt2.c — numérateurs exacts r_k = N m_h(k) = max_b | sum_{z mod N} e_h(z) e_h(3^k z + b) |,
   N = 2^(h+1), e_h(z) = (-1)^(T^h(z) mod 2), T l'application de Syracuse raccourcie.
   Même algorithme que corr_ntt.c (transformée de Fourier discrète exacte dans F_p), avec le premier
   p = 2013265921 = 15 * 2^27 + 1 (racine primitive 31), ce qui autorise N jusqu'à 2^27, soit h <= 26.
   Les corrélations sont des entiers de [-N, N] et N <= 2^27 < p/2 : la réduction centrée modulo p les redonne exactement.
   p < 2^31 : les sommes u + v tiennent sur 32 bits non signés, les produits sur 64 bits.
   Usage : corr_ntt2 h k_debut k_fin fichier_sortie   (k dans [k_debut, k_fin[ ; sortie « k r_k » ; « - » : sortie standard)
   Compilation : cc -O3 -march=native -o corr_ntt2 corr_ntt2.c
   Mémoire : 16 N octets (h = 24 : 0,5 Go ; h = 25 : 1 Go ; h = 26 : 2 Go). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define P 2013265921ULL
#define G 31ULL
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
    if (argc < 5) { fprintf(stderr, "usage: corr_ntt2 h k0 k1 sortie\n"); return 1; }
    int h = atoi(argv[1]); long k0 = atol(argv[2]), k1 = atol(argv[3]);
    LG = h + 1; N = 1u << LG;
    if (LG > 27 || h < 2) { fprintf(stderr, "h hors de [2, 26]\n"); return 1; }
    rt = malloc(sizeof(uint32_t) * N); rev = malloc(sizeof(uint32_t) * N);
    uint32_t *E = malloc(sizeof(uint32_t) * N), *A = malloc(sizeof(uint32_t) * N);
    if (!rt || !rev || !E || !A) { fprintf(stderr, "mémoire insuffisante\n"); return 1; }
    for (uint32_t i = 0; i < N; i++) { uint32_t r = 0; for (uint32_t b = 0; b < LG; b++) if (i >> b & 1) r |= 1u << (LG - 1 - b); rev[i] = r; }
    for (uint32_t len = 1; len < N; len <<= 1) { uint64_t w = pw(G, (P - 1) / (2 * len), P), c = 1; for (uint32_t j = 0; j < len; j++) { rt[len + j] = (uint32_t)c; c = c * w % P; } }
    /* T^h(z) mod 2 ne dépend que de z mod 2^(h+1) ; 3t+1 reste sous 2^64 : t < 2^27 * (3/2)^26 < 2^43 */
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
        if ((k & 15) == 0) fflush(f);
    }
    fclose(f); return 0;
}
