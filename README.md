# Coalescence along thin exponential families in the Collatz problem

Code, formal verification and data for the paper

> Jean-Jacques Salone, *Coalescence along thin exponential families in the Collatz problem*, preprint, December 2026 (version 2).

The paper has two parts. The first transfers bounds on the coalescence of Collatz orbits to thin exponential families: the numbers `2^n c - 1` (c odd, including the Mersenne numbers) and `M_k = 2·8^k - 5`. For almost every exponent, with an asymptotic rate, the orbit merges with the orbit of an explicit smaller integer. The exponent 1/2 needed there appears in preprints of Leen and of Petojević and Tamura, and the paper also derives it from its own estimates. The second part (new in version 2) uses many witnesses at once, the Mersenne trunk: in the 2-adic model, the absorption time by the whole trunk has a finite mean, while every fixed finite set of witnesses has an infinite mean. The key step is a finite inequality on the autocorrelations of the parity of `T^8` modulo `2^9`, checked in exact arithmetic.

## Contents

| Folder | Content |
|---|---|
| `paper/` | LaTeX source and PDF of the paper |
| `code/` | Python 3 programs and Slurm scripts |
| `lean/` | Lean 4 / Mathlib verification of the deterministic identities and of the certificate |
| `data/` | Summaries and logs of the computations |

Comments in the programs are written in French. All programs use the standard library only, except `certificat_C.py`, which needs NumPy.

### Programs (`code/`)

Part 1 (version 1):

| File | Purpose |
|---|---|
| `campagne_familles.py` | For `2^n c - 1` and `M_k`: absorption of the pair process started at `(y, 3y+2)`, equality at a common time, common value at any times |
| `agrege_familles.py` | Aggregates the outputs of `campagne_familles.py` |
| `certif_indices.py` | For each even `k`, indices `(a_k, b_k)` with `S^{a_k}(x_k) = S^{b_k}(3 x_k + 2)` (accelerated map `S`) |
| `verif_indices.py` | Independent check: recomputes `x_k`, the train identities, and the merger |
| `certif_directe.py` | Earlier direct certification of the mergers (summary only) |
| `*.slurm` | Job arrays (64 tasks) used on the Exocet cluster; adapt the partition and account lines |

Part 2 (version 2):

| File | Purpose |
|---|---|
| `verif_certificat_minimal.py` | Minimal independent check of the certificate, standard library only (Appendix A); prints `-8988` |
| `certificat_C.py` | The certificate of the paper (Lemma "Certificate", Appendix A): the integers `a_k` for `h = 8` and the integer sum `-8988` (that is `-749/128` after division by `3·512`), in exact arithmetic |
| `mersenne_bande.py` | Mersenne witnesses for explicit `k`: merger at equal rank of the orbit of `M_k` with that of `2^E - 1` (or `2^E - 3`), with exact re-verification of every merger |
| `noyau_tronc.py` | The six-row kernel of the pair process, relative to the marked point `Y`, validated against big integers |
| `survie_noyau.py` | Survival of `Y` against the trunk `|s| ≤ W` (used by the next two programs) |
| `scission.py` | Local survival exponents at large times by splitting (cloning of survivors) |
| `budget_tau.py` | Numerical check of the budget `E[τ] ≤ B·xy` for two witnesses |

Examples:

```bash
python3 code/campagne_familles.py mersenne 1 2 700      # expected: 99 not absorbed, 59 without common-time equality
python3 code/campagne_familles.py Mk 2 1200             # expected: 62 not absorbed, 25 without common-time equality
python3 code/certif_indices.py 2 300 > ind.out && python3 code/verif_indices.py ind.out
python3 code/certificat_C.py 8                          # expected: -749/128, exceptional classes 0, ±1, 64±1
python3 code/mersenne_bande.py 2 200 4                  # Mersenne witnesses for even k ≤ 200
```

### Lean (`lean/`)

`SyracuseFamilles.lean` checks the deterministic identities of the paper: the run along the fixed point −1 (`T_iter_run`, `reduction_pair`), the reduction of the consecutive pair to `(y, 3y+2)` (`consecutive_pair`), the conservation of the relation `Y = 3^s X + D` by the six rows of the pair kernel (`row1` to `row4`, `row6`; `row3` covers rows 3 and 5), the two-step absorption (`two_step_absorption`), the algebraic identities of the train theorem (`train_step1`, `train_step2`, `exit_M`, `exit_N`, `pair_xk`) and the recurrence `u_{j+1} = u_j + 2^{j+2} u_j^2` (`lacunary_step`). It was checked with Lean `4.37.0-rc1` and Mathlib at commit `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`; the theorems depend only on `propext`, `Classical.choice` and `Quot.sound`. `SyracuseTronc.lean` (version 2) checks the deterministic identities of part 2: the trains in the clock of `T` (`train_iter`, `mersenne_train`), the absorbing prefixes (`prefix_three`, `prefix_one`, `prefix_last`), the consecutive pair reached from the trunk (`consecutive_from_trunk`), the transitions behind the sharpness of Theorems A and B (`sharp_A`, `sharp_A_step3`, `sharp_B`), the regeneration of the trunk (`regen_Y`, `regen_P`), `81^(2^m) = 1 + 2^(m+4) u` with `u` odd (`lte_81`), and the certificate itself (`certificate : certSum = -8988`, by `native_decide`, which adds its compilation axiom). Same Lean and Mathlib versions.

The probabilistic arguments, the other lifting-the-exponent lemmas and the counting arguments are not formalized.

To check it inside a Lean project that depends on Mathlib:

```bash
lake env lean lean/SyracuseFamilles.lean
lake env lean lean/SyracuseTronc.lean
```

## Computations

Part 1 was run on the Exocet cluster of the Centre Commun de Calcul Intensif, Université des Antilles: exponents up to 20 000 for `2^n c - 1` (c = 1, 5, 7, 11) and for the even `k` of `M_k`; for every exponent a common value of the two orbits was found. Part 2 (certificate, Mersenne witnesses up to `k = 40 000`, simulations) was run on a workstation, and the Lean files were checked there.

## How to cite

See `CITATION.cff`. Archived versions: DOI [`10.5281/zenodo.24912432`](https://doi.org/10.5281/zenodo.24912432) (Zenodo; this DOI resolves to the latest version).

## Use of artificial intelligence

AI assistance was used in the mathematical research and preparation of this work (language models Claude Sonnet 5.5 and Claude Fable 5.2, Anthropic), including the programs and the Lean proofs. The author checked everything and is responsible for it.

## Licenses

Code: MIT (`LICENSE`). Data, paper and documentation: CC BY 4.0.
