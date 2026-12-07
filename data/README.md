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
