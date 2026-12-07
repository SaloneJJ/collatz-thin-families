import Mathlib

/-! Coalescence along thin exponential families in the Collatz problem (J.-J. Salone).
Vérification Lean 4 des énoncés déterministes de l'article. -/

namespace Syracuse

/-- Application raccourcie sur ℤ. -/
def T (n : ℤ) : ℤ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

theorem T_even (y : ℤ) : T (2 * y) = y := by
  unfold T
  split_ifs <;> omega

theorem T_odd (y : ℤ) : T (2 * y + 1) = 3 * y + 2 := by
  unfold T
  split_ifs <;> omega

/-- Section 2 : la paire consécutive (X, X+1), X = 2y, mène en un pas à (y, 3y+2). -/
theorem consecutive_pair (y : ℤ) : T (2 * y) = y ∧ T (2 * y + 1) = 3 * y + 2 :=
  ⟨T_even y, T_odd y⟩

/-- Un pas le long du point fixe -1. -/
theorem T_run (m : ℕ) (q : ℤ) : T (2 ^ (m + 1) * q - 1) = 3 * (2 ^ m * q) - 1 := by
  have h : (2:ℤ) ^ (m + 1) * q - 1 = 2 * (2 ^ m * q - 1) + 1 := by ring
  rw [h, T_odd]; ring

/-- Lemme 3.1 : T^i(2^(i+d) c - 1) = 3^i 2^d c - 1. -/
theorem T_iter_run (d : ℕ) (i : ℕ) (c : ℤ) :
    T^[i] (2 ^ (i + d) * c - 1) = 3 ^ i * 2 ^ d * c - 1 := by
  induction i generalizing c with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply]
    have h : (2:ℤ) ^ (i + 1 + d) * c - 1 = 2 ^ ((i + d) + 1) * c - 1 := by ring
    rw [h, T_run]
    have h2 : (3:ℤ) * (2 ^ (i + d) * c) - 1 = 2 ^ (i + d) * (3 * c) - 1 := by ring
    rw [h2, ih]; ring

/-- Lemme 3.1, forme utilisée : avec y = 3^m c - 1 (m = n - 1),
T^(n-1)(2^(n-1) c - 1) = y et T^n(2^n c - 1) = 3y + 2. -/
theorem reduction_pair (m : ℕ) (c : ℤ) :
    T^[m] (2 ^ m * c - 1) = 3 ^ m * c - 1 ∧
    T^[m + 1] (2 ^ (m + 1) * c - 1) = 3 * (3 ^ m * c - 1) + 2 := by
  constructor
  · have h := T_iter_run 0 m c
    simpa using h
  · have h := T_iter_run 0 (m + 1) c
    simp only [add_zero, pow_zero, mul_one] at h
    rw [h]; ring

/-! Les six lignes du noyau canonique : la relation Y = p X + D est conservée
(p = 3^s impair ; a, b désignent (p-1)/2 et (q-1)/2). -/

theorem row1 (p x D' : ℤ) : T (p * (2 * x) + 2 * D') = p * T (2 * x) + D' := by
  rw [T_even]
  have h : p * (2 * x) + 2 * D' = 2 * (p * x + D') := by ring
  rw [h, T_even]

/-- D = 2D' pair, base impaire : nouveau D = (3D + 1 - p)/2 = 3D' - a. -/
theorem row2 (p a x D' : ℤ) (hp : p = 2 * a + 1) :
    T (p * (2 * x + 1) + 2 * D') = p * T (2 * x + 1) + (3 * D' - a) := by
  subst hp
  rw [T_odd]
  have h : (2 * a + 1) * (2 * x + 1) + 2 * D' = 2 * ((2 * a + 1) * x + a + D') + 1 := by ring
  rw [h, T_odd]; ring

/-- D = 2D'+1 impair, base paire : niveau s+1, nouveau D = (3D+1)/2 = 3D'+2 (lignes 3 et 5). -/
theorem row3 (p x D' : ℤ) :
    T (p * (2 * x) + (2 * D' + 1)) = (3 * p) * T (2 * x) + (3 * D' + 2) := by
  rw [T_even]
  have h : p * (2 * x) + (2 * D' + 1) = 2 * (p * x + D') + 1 := by ring
  rw [h, T_odd]; ring

/-- D = 2D'+1 impair, s ≥ 1 (p = 3q, q = 2b+1), base impaire :
niveau s-1, nouveau D = (D - q)/2 = D' - b. -/
theorem row4 (q b x D' : ℤ) (hq : q = 2 * b + 1) :
    T (3 * q * (2 * x + 1) + (2 * D' + 1)) = q * T (2 * x + 1) + (D' - b) := by
  subst hq
  rw [T_odd]
  have h : 3 * (2 * b + 1) * (2 * x + 1) + (2 * D' + 1)
      = 2 * (3 * (2 * b + 1) * x + 3 * b + 2 + D') := by ring
  rw [h, T_even]; ring

/-- Ligne 6 : s = 0, D = 2D'+1, base impaire : échange des rôles,
T(X) = 3 T(Y) + (1 - 3D)/2, avec (1 - 3D)/2 = -3D' - 1. -/
theorem row6 (x D' : ℤ) :
    T (2 * x + 1) = 3 * T ((2 * x + 1) + (2 * D' + 1)) + (-3 * D' - 1) := by
  rw [T_odd]
  have h : (2 * x + 1) + (2 * D' + 1) = 2 * (x + D' + 1) := by ring
  rw [h, T_even]; ring

/-- Remarque 3.3 : si y ≡ 2 (mod 4), les orbites de y et 3y+2 coïncident après deux pas. -/
theorem two_step_absorption (z : ℤ) :
    T (T (4 * z + 2)) = T (T (3 * (4 * z + 2) + 2)) := by
  have h1 : 4 * z + 2 = 2 * (2 * z + 1) := by ring
  have h2 : 3 * (4 * z + 2) + 2 = 2 * (2 * (3 * z + 2)) := by ring
  rw [h2, h1]
  simp only [T_even, T_odd]

/-- y = -1 vérifie y = 3y + 2 et T(-1) = -1 (égalité sans absorption). -/
theorem minus_one : (3 * (-1 : ℤ) + 2 = -1) ∧ T (-1) = -1 := by
  constructor
  · norm_num
  · unfold T; decide

/-! Théorème 4.1 : identités algébriques du train le long de {-5, -7}. -/

theorem train_step1 (c : ℤ) (i m : ℕ) :
    3 * (2 * c * 9 ^ i * 8 ^ (m + 1) - 5) + 1 = 2 * (3 * c * 9 ^ i * 8 ^ (m + 1) - 7) := by ring

theorem train_step2 (c : ℤ) (i m : ℕ) :
    3 * (3 * c * 9 ^ i * 8 ^ (m + 1) - 7) + 1 = 4 * (2 * c * 9 ^ (i + 1) * 8 ^ m - 5) := by ring

/-- Sortie du train pour M_k, avec 9^k = 1 + 2^(j+3) u. -/
theorem exit_M (j : ℕ) (u N9 : ℤ) (h : N9 = 1 + 2 ^ (j + 3) * u) :
    3 * (2 * N9 - 5) + 1 = 2 * (3 * N9 - 7) ∧
    3 * N9 - 7 = 4 * (3 * 2 ^ (j + 1) * u - 1) := by
  subst h; constructor <;> ring

/-- Sortie du train pour N_k : 8·9^(k-1) - 5, avec 9^k = 9·P = 1 + 2^(j+3) u. -/
theorem exit_N (j : ℕ) (u P : ℤ) (h : 9 * P = 1 + 2 ^ (j + 3) * u) :
    3 * (8 * P - 5) + 1 = 2 * (12 * P - 7) ∧
    3 * (12 * P - 7) + 1 = 16 * (2 ^ (j + 1) * u - 1) := by
  constructor
  · ring
  · have e : (2:ℤ) ^ (j + 3) = 4 * 2 ^ (j + 1) := by ring
    rw [e] at h; linarith

/-- Fin du second train : 3 x_k + 2 = -1 + 2·3^(j+1) u pour x_k = 2·3^j u - 1. -/
theorem pair_xk (j : ℕ) (u : ℤ) :
    3 * (2 * 3 ^ j * u - 1) + 2 = -1 + 2 * 3 ^ (j + 1) * u := by ring

/-- Proposition 4.4 : u_{j+1} = u_j + 2^(j+2) u_j^2, pour X = 9^(2^j r) = 1 + 2^(j+3) u_j. -/
theorem lacunary_step (j : ℕ) (u X : ℤ) (h : X = 1 + 2 ^ (j + 3) * u) :
    X ^ 2 - 1 = 2 ^ (j + 4) * (u + 2 ^ (j + 2) * u ^ 2) := by
  subst h; ring

end Syracuse
