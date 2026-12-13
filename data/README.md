# Data

License: CC BY 4.0. Comments in the files are in French.

## Part 1 (version 1): Exocet cluster, December 2026

| File | Content |
|---|---|
| `families_summary.txt` | Output of `agrege_familles.py`: for each family and each range, number of exponents whose reduced pair `(y, 3y+2)` is not absorbed, and number without equality at a common time |
| `families_pair_status.csv` | One line per exponent: `family` (`mersenne_c1`, `mersenne_c5`, `mersenne_c7`, `mersenne_c11` for `2^n c - 1`, `Mk` for `2·8^k - 5`), `exponent`, `absorbed` (1 if the pair process is absorbed), `equal_at_common_time` (1 if `T^t(y) = T^t(3y+2)` for some `t`), `common_value` (1 if the two orbits have a common value; `-` when not computed, for `Mk`) |
| `Mk_merger_indices.csv` | For each even `k ≤ 20000`: `a_k`, `b_k` with `S^{a_k}(x_k) = S^{b_k}(3 x_k + 2)`, `S` the accelerated map on odd integers |
| `verification_summary.txt` | Result of the independent check `verif_indices.py` on all 10 000 values |

Ranges: `2 ≤ n ≤ 20000` for `2^n c - 1` (c = 1, 5, 7, 11); even `k ≤ 20000` for `M_k`. For the `Mk` family, the existence of a common value is established by `Mk_merger_indices.csv`. To reproduce one line, run `python3 code/certif_indices.py k k` and check it with `python3 code/verif_indices.py <output>`.

## Part 2 (version 2): workstation, December 2026

| File | Content |
|---|---|
| `2026-12-07_CERTIFICAT_C_h8_h9.txt` (and `code/verif_certificat_minimal.py`, standard library only, prints `-8988`) | Output of `certificat_C.py 8 9`: the exact value of the certificate sum (`-749/128` for `h = 8`, `-8627/256` for `h = 9`) and the classes above `1/3`; independent check by polynomial products over `GF(998244353)` |
| `2026-12-07_MER_bande_certif_k2-20000.txt`, `2026-12-07_MER_bande_certif_k20002-30000.txt`, `2026-12-07_MER_bande_certif_k30002-40000.txt` | Output of `mersenne_bande.py`: one line `R k (2k+1-E) r rank bits trials absorbed` per even `k`, for a witness `2^E - r` (`None` when the band test fails), then a summary line `B`. Every merger is re-verified in exact integer arithmetic. A failure of the band test is not a proof of non-merger. |
| `2026-12-07_SCISSION_N20000_T100_niv11_W1000.txt` | Output of `scission.py 20000 100 11 1000`: local survival exponents of `A_1000` on dyadic intervals up to `t = 204 800` |

For every even `k` with `30 ≤ k ≤ 40000`, the orbit of `M_k` merges at equal rank, above `2^64`, with that of `N_k` (part 1, `k ≤ 20000`), of a Mersenne number `2^E - 1` or of `2^E - 3`, where `|E - 2k - 1| ≤ 32` and `E < 3k + 1` (column `r` gives 1 or 3).

## Version 3: workstation, December 2026

| File | Content |
|---|---|
| `certificates/maxima_hH.txt`, `H = 8, …, 20` | Output of `corr_ntt`: one line `k N·m_H(k)` for `0 ≤ k ≤ 2^(H-2)`; `m_H(M - k) = m_H(k)` |
| `certificates/SHA256SUMS.txt` | SHA-256 fingerprints of these files (`sha256sum -c SHA256SUMS.txt`) |
| `certificates/thresholds_h8-h20.txt` | Output of `seuil_exact.py`: exact roots `θ*_h`, exponents, means of `m_h` (Table 1 of the paper) |
| `certificates/float_check_h20.txt` | Output of `controle_flottant.py 20 maxima_h20.txt 2020 2000`: 2006 sampled values recomputed in floating point, no discrepancy |
| `splitting_campaigns/campaign_seed101.txt` … `seed108.txt` | Eight independent outputs of `scission_campagne.py 6000 100 11 1000 SEED FILE` |
| `splitting_campaigns/analysis_8_campaigns.txt` | Output of `analyse_campagnes.py` on the eight campaigns (Remark "Numerics" of the paper) |

Depth 20: `S_20(27/5000) = -515092459/32768000 < 0`, `θ*_20 = 981197635/182471622656`, `ν(θ*_20) = 546433670333/366905640582 = 1.48930…`. The fingerprint guarantees the identity of `maxima_h20.txt`, not its correctness; the computation can be rerun with `corr_ntt.c`.

## Version 4: workstation, December 2026

| File | Content |
|---|---|
| `certificates_k/certificates_k_A_B.txt.xz` | Output of `p28_certification.py`, sorted by `k`, compressed with `xz`: one line `k s n H c` per even `k` with `A ≤ k ≤ B`. `s` is the Mersenne witness (`-2k ≤ s < k`), `n` the absorption time, `H` the stage horizon, `c` the number of distinct witness classes left at absorption. `None` marks the `k` not handled by the program (`k ≤ 18` and `k = 86`, decided by `exceptions_exactes.py`). |
| `certificates_k/SHA256SUMS.txt` | SHA-256 fingerprints of the uncompressed files |
| `certificates/maxima_h21.txt`, `certificates/maxima_h22.txt`, `certificates/maxima_h23.txt` | Output of `corr_ntt2` (Exocet cluster, job array `p13_corr.slurm`): one line `k N·m_H(k)` for `0 ≤ k ≤ 2^(H-2)`; fingerprints in `certificates/SHA256SUMS_h21_h22.txt` |
| `certificates/thresholds_h21.txt`, `certificates/thresholds_h22.txt`, `certificates/thresholds_h23.txt` | Output of `p13_seuil.py`: exact roots `θ*_21 = 5809281421/1507267182592`, `θ*_22 = 2146309701/776135507968`, `θ*_23 = 50540956869/25441574322176`, exponents `1.49232…`, `1.49448…`, `1.49603…` |
| `certificates/float_check_h21.txt`, `certificates/float_check_h22.txt`, `certificates/float_check_h23.txt` | Output of `controle_flottant.py H FILE SEED 400`: 406 values per depth recomputed in floating point, no discrepancy |
| `certificates_k/verification.txt` | Output of `verif_certificats.py FILE 20000 20000 1` on each file: 20 000 random certificates per file and the longest one, no failure |
| `certificates_k/verification_complete.txt` | Output of `verif_complete.py`: coverage check and check of every certificate |

Even `k` from 2 to 10^7: every even `k ≥ 20` other than 86 (4 999 990 values) is certified; the largest absorption time is `n = 916 029` (`k = 354 704`, `s = -972`). The exceptions `k = 2, 4, 16, 86` are not absorbed by any admissible witness (`exceptions_exactes.py`); their `M_k` reach 1 at times 31, 83, 390, 1608.

