# Data

Computations run on the Exocet cluster (Centre Commun de Calcul Intensif, Université des Antilles), December 2026. License: CC BY 4.0.

| File | Content |
|---|---|
| `families_summary.txt` | Output of `agrege_familles.py`: for each family and each range, number of exponents whose reduced pair `(y, 3y+2)` is not absorbed, and number without equality at a common time (comments in French) |
| `families_pair_status.csv` | One line per exponent: `family` (`mersenne_c1`, `mersenne_c5`, `mersenne_c7`, `mersenne_c11` for `2^n c - 1`, `Mk` for `2·8^k - 5`), `exponent`, `absorbed` (1 if the pair process is absorbed), `equal_at_common_time` (1 if `T^t(y) = T^t(3y+2)` for some `t`), `common_value` (1 if the two orbits have a common value; `-` when not computed, for `Mk`) |
| `Mk_merger_indices.csv` | For each even `k ≤ 20000`: `a_k`, `b_k` with `S^{a_k}(x_k) = S^{b_k}(3 x_k + 2)`, `S` the accelerated map on odd integers |
| `verification_summary.txt` | Result of the independent check `verif_indices.py` on all 10 000 values |

Ranges: `2 ≤ n ≤ 20000` for `2^n c - 1` (c = 1, 5, 7, 11); even `k ≤ 20000` for `M_k`. For the `Mk` family, the existence of a common value is established by `Mk_merger_indices.csv`.

To reproduce one line of `Mk_merger_indices.csv`, run `python3 code/certif_indices.py k k` and check it with `python3 code/verif_indices.py <output>`.
