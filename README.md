# Coalescence along thin exponential families in the Collatz problem

Code, formal verification and data for the paper

> Jean-Jacques Salone, *Coalescence along thin exponential families in the Collatz problem*, preprint, December 2026.

The paper transfers recent bounds on the coalescence of Collatz orbits (Said Duran; Leen; Petojević and Tamura) to thin exponential families: the numbers `2^n c - 1` (c odd, including the Mersenne numbers) and `M_k = 2·8^k - 5`. For almost every exponent, with an asymptotic rate, the orbit merges with the orbit of an explicit smaller integer.

## Contents

| Folder | Content |
|---|---|
| `paper/` | LaTeX source and PDF of the paper |
| `code/` | Python 3 programs (standard library only) and Slurm scripts |
| `lean/` | Lean 4 / Mathlib verification of the deterministic identities |
| `data/` | Summaries and logs of the computations |

Comments in the programs are written in French.

### Programs (`code/`)

| File | Purpose |
|---|---|
| `campagne_familles.py` | For `2^n c - 1` and `M_k`: absorption of the pair process started at `(y, 3y+2)`, equality at a common time, common value at any times |
| `agrege_familles.py` | Aggregates the outputs of `campagne_familles.py` |
| `certif_indices.py` | For each even `k`, indices `(a_k, b_k)` with `S^{a_k}(x_k) = S^{b_k}(3 x_k + 2)` (accelerated map `S`) |
| `verif_indices.py` | Independent check: recomputes `x_k`, the train identities, and the merger |
| `certif_directe.py` | Earlier direct certification of the mergers (summary only) |
| `*.slurm` | Job arrays (64 tasks) used on the Exocet cluster; adapt the partition and account lines |

Examples:

```bash
python3 code/campagne_familles.py mersenne 1 2 700      # expected: 99 not absorbed, 59 without common-time equality
python3 code/campagne_familles.py Mk 2 1200             # expected: 62 not absorbed, 25 without common-time equality
python3 code/certif_indices.py 2 300 > ind.out && python3 code/verif_indices.py ind.out
```

### Lean (`lean/`)

`SyracuseFamilles.lean` checks the deterministic identities of the paper: the run along the fixed point −1 (Lemma 3.1), the reduction of the consecutive pair to `(y, 3y+2)`, the conservation of the relation `Y = 3^s X + D` by the six rows of the pair kernel, the two-step absorption, the algebraic identities of the train theorem and the recurrence `u_{j+1} = u_j + 2^{j+2} u_j^2`. It was checked with Lean `4.37.0-rc1` and Mathlib; the theorems depend only on `propext`, `Classical.choice` and `Quot.sound`. The probabilistic input, the lifting-the-exponent lemmas and the counting arguments are not formalized.

To check it inside a Lean project that depends on Mathlib:

```bash
lake env lean lean/SyracuseFamilles.lean
```

## Computations

Run on the Exocet cluster of the Centre Commun de Calcul Intensif, Université des Antilles. Exponents up to 20 000 for `2^n c - 1` (c = 1, 5, 7, 11) and for the even `k` of `M_k`; for every exponent a common value of the two orbits was found.

## How to cite

See `CITATION.cff`. Archived version: DOI [`10.5281/zenodo.24912432`](https://doi.org/10.5281/zenodo.24912432) (Zenodo).

## Use of artificial intelligence

AI assistance was used in the mathematical research and preparation of this work (language model Claude, Anthropic), including the programs and the Lean proofs. The author checked everything and is responsible for it.

## Licenses

Code: MIT (`LICENSE`). Data, paper and documentation: CC BY 4.0.
