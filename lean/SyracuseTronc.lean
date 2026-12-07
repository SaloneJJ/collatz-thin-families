import Mathlib

/-! Coalescence along thin exponential families in the Collatz problem (J.-J. Salone), version 2.
Identités déterministes et certificat fini de la seconde partie (tronc de Mersenne). -/

namespace SyracuseTronc

/-- Application raccourcie sur ℤ. -/
def T (n : ℤ) : ℤ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

theorem T_even (y : ℤ) : T (2 * y) = y := by unfold T; split_ifs <;> omega
theorem T_odd (y : ℤ) : T (2 * y + 1) = 3 * y + 2 := by unfold T; split_ifs <;> omega

/-- Un bloc du train le long de {-5, -7} : deux pas impairs puis un pas pair. -/
theorem train_block (W : ℤ) : T^[3] (16 * W - 5) = 18 * W - 5 := by
  have a1 : T (16 * W - 5) = 24 * W - 7 := by unfold T; split_ifs <;> omega
  have a2 : T (24 * W - 7) = 36 * W - 10 := by unfold T; split_ifs <;> omega
  have a3 : T (36 * W - 10) = 18 * W - 5 := by unfold T; split_ifs <;> omega
  simp only [Function.iterate_succ, Function.comp, Function.iterate_zero, id]
  rw [a1, a2, a3]

/-- Lemme des trains (horloge de T) : T^(3k)(2·8^k·c - 5) = 2·9^k·c - 5 ; avec c = 1, T^(3k)(M_k) = Y_k. -/
theorem train_iter (k : ℕ) (c : ℤ) : T^[3 * k] (2 * 8 ^ k * c - 5) = 2 * 9 ^ k * c - 5 := by
  induction k generalizing c with
  | zero => simp
  | succ k ih =>
    have e : 3 * (k + 1) = 3 * k + 3 := by ring
    rw [e, Function.iterate_add_apply]
    have h : (2:ℤ) * 8 ^ (k + 1) * c - 5 = 16 * (8 ^ k * c) - 5 := by ring
    rw [h, train_block]
    have h2 : (18:ℤ) * (8 ^ k * c) - 5 = 2 * 8 ^ k * (9 * c) - 5 := by ring
    rw [h2, ih]; ring

/-- Un pas le long du point fixe -1, et son itération (Lemme des nombres de Mersenne). -/
theorem T_run (m : ℕ) (q : ℤ) : T (2 ^ (m + 1) * q - 1) = 3 * (2 ^ m * q) - 1 := by
  have h : (2:ℤ) ^ (m + 1) * q - 1 = 2 * (2 ^ m * q - 1) + 1 := by ring
  rw [h, T_odd]; ring

theorem T_iter_run (d i : ℕ) (c : ℤ) : T^[i] (2 ^ (i + d) * c - 1) = 3 ^ i * 2 ^ d * c - 1 := by
  induction i generalizing c with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply]
    have h : (2:ℤ) ^ (i + 1 + d) * c - 1 = 2 ^ ((i + d) + 1) * c - 1 := by ring
    rw [h, T_run]
    have h2 : (3:ℤ) * (2 ^ (i + d) * c) - 1 = 2 ^ (i + d) * (3 * c) - 1 := by ring
    rw [h2, ih]; ring

/-- Trains des témoins de Mersenne : T^(n)(2^(n+1) - 1) = 2·3^n - 1, n = 2k + s. -/
theorem mersenne_train (n : ℕ) : T^[n] (2 ^ (n + 1) - 1) = 2 * 3 ^ n - 1 := by
  have h := T_iter_run 1 n 1
  simp only [mul_one, pow_one] at h
  rw [h]; ring

/-- Régénération : sur X = 8^ℓ W, T^(3ℓ)(X - 5) = 9^ℓ W - 5 et T^(3ℓ)(3^s X - 1) = 3^(s+ℓ)(9^ℓ W) - 1. -/
theorem regen_Y (l : ℕ) (W : ℤ) : T^[3 * l] (8 ^ l * W - 5) = 9 ^ l * W - 5 := by
  induction l generalizing W with
  | zero => simp
  | succ l ih =>
    have e : 3 * (l + 1) = 3 * l + 3 := by ring
    rw [e, Function.iterate_add_apply]
    have a1 : T (8 ^ (l + 1) * W - 5) = 12 * (8 ^ l * W) - 7 := by
      have : (8:ℤ) ^ (l + 1) * W = 8 * (8 ^ l * W) := by ring
      rw [this]; unfold T; split_ifs <;> omega
    have a2 : T (12 * (8 ^ l * W) - 7) = 18 * (8 ^ l * W) - 10 := by unfold T; split_ifs <;> omega
    have a3 : T (18 * (8 ^ l * W) - 10) = 9 * (8 ^ l * W) - 5 := by unfold T; split_ifs <;> omega
    simp only [Function.iterate_succ, Function.comp, Function.iterate_zero, id]
    rw [a1, a2, a3]
    have h2 : (9:ℤ) * (8 ^ l * W) - 5 = 8 ^ l * (9 * W) - 5 := by ring
    rw [h2, ih]; ring

theorem regen_P (l s : ℕ) (W : ℤ) :
    T^[3 * l] (3 ^ s * (8 ^ l * W) - 1) = 3 ^ (s + l) * (9 ^ l * W) - 1 := by
  have h := T_iter_run 0 (3 * l) (3 ^ s * W)
  have e : (2:ℤ) ^ (3 * l + 0) * (3 ^ s * W) - 1 = 3 ^ s * (8 ^ l * W) - 1 := by
    rw [add_zero, pow_mul]; norm_num; ring
  rw [e] at h; rw [h]
  have h3 : (3:ℤ) ^ (3 * l) = 3 ^ l * 9 ^ l := by
    rw [show 3 * l = l + 2 * l by ring, pow_add, pow_mul]; norm_num
  rw [h3, pow_add]; ring

/-- Corollaire autonome : sur X = 4w + 1, (T²(X-5), T²(X-1)) = (w-1, w), paire consécutive. -/
theorem consecutive_from_trunk (w : ℤ) : T^[2] (4 * w - 4) = w - 1 ∧ T^[2] (4 * w) = w := by
  have a1 : T (4 * w - 4) = 2 * w - 2 := by unfold T; split_ifs <;> omega
  have a2 : T (2 * w - 2) = w - 1 := by unfold T; split_ifs <;> omega
  have b1 : T (4 * w) = 2 * w := by unfold T; split_ifs <;> omega
  have b2 : T (2 * w) = w := by unfold T; split_ifs <;> omega
  simp only [Function.iterate_succ, Function.comp, Function.iterate_zero, id]
  exact ⟨by rw [a1, a2], by rw [b1, b2]⟩

/-- Proposition d'optimalité, cas A : pour y = 4z, (y, 3y+2) devient (z, 9z+2) en deux pas,
c'est-à-dire l'état (2, 2) ; le pas suivant garde la pente 9 (niveau 2). -/
theorem sharp_A (z : ℤ) : T^[2] (4 * z) = z ∧ T^[2] (3 * (4 * z) + 2) = 9 * z + 2 := by
  have a1 : T (4 * z) = 2 * z := by unfold T; split_ifs <;> omega
  have a2 : T (2 * z) = z := by unfold T; split_ifs <;> omega
  have b1 : T (3 * (4 * z) + 2) = 6 * z + 1 := by unfold T; split_ifs <;> omega
  have b2 : T (6 * z + 1) = 9 * z + 2 := by unfold T; split_ifs <;> omega
  simp only [Function.iterate_succ, Function.comp, Function.iterate_zero, id]
  exact ⟨by rw [a1, a2], by rw [b1, b2]⟩

theorem sharp_A_step3 (v : ℤ) : ∃ D : ℤ, (D = 1 ∨ D = -1) ∧ T (9 * v + 2) = 9 * T v + D := by
  rcases Int.emod_two_eq_zero_or_one v with h | h
  · refine ⟨1, Or.inl rfl, ?_⟩; unfold T; split_ifs <;> omega
  · refine ⟨-1, Or.inr rfl, ?_⟩; unfold T; split_ifs <;> omega

/-- Cas B : pour x = 4a + 1, (x, 3x+2) → (6a+2, 3(6a+2)+2) → (3a+1, 3(3a+1)+1). -/
theorem sharp_B (a : ℤ) :
    T (4 * a + 1) = 6 * a + 2 ∧ T (3 * (4 * a + 1) + 2) = 3 * (6 * a + 2) + 2 ∧
    T (6 * a + 2) = 3 * a + 1 ∧ T (3 * (6 * a + 2) + 2) = 3 * (3 * a + 1) + 1 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> (unfold T; split_ifs <;> omega)

/-- Préfixes absorbants (niveau 0, points z et z + d). -/
theorem prefix_three (a b : ℤ) :
    T^[2] (4 * a + 2 + (4 * b + 3)) - T^[2] (4 * a + 2) = 3 * b + 2 := by
  have a1 : T (4 * a + 2) = 2 * a + 1 := by unfold T; split_ifs <;> omega
  have a2 : T (2 * a + 1) = 3 * a + 2 := by unfold T; split_ifs <;> omega
  have b1 : T (4 * a + 2 + (4 * b + 3)) = 6 * (a + b) + 8 := by unfold T; split_ifs <;> omega
  have b2 : T (6 * (a + b) + 8) = 3 * (a + b) + 4 := by unfold T; split_ifs <;> omega
  simp only [Function.iterate_succ, Function.comp, Function.iterate_zero, id]
  rw [a1, a2, b1, b2]; ring

theorem prefix_one (a b : ℤ) :
    T^[2] (4 * a + 1 + (4 * b + 1)) - T^[2] (4 * a + 1) = 3 * b + 1 := by
  have a1 : T (4 * a + 1) = 6 * a + 2 := by unfold T; split_ifs <;> omega
  have a2 : T (6 * a + 2) = 3 * a + 1 := by unfold T; split_ifs <;> omega
  have b1 : T (4 * a + 1 + (4 * b + 1)) = 2 * (a + b) + 1 := by unfold T; split_ifs <;> omega
  have b2 : T (2 * (a + b) + 1) = 3 * (a + b) + 2 := by unfold T; split_ifs <;> omega
  simp only [Function.iterate_succ, Function.comp, Function.iterate_zero, id]
  rw [a1, a2, b1, b2]; ring

theorem prefix_last (a : ℤ) : T^[3] (8 * a + 4) = T^[3] (8 * a + 4 + 1) := by
  have a1 : T (8 * a + 4) = 4 * a + 2 := by unfold T; split_ifs <;> omega
  have a2 : T (4 * a + 2) = 2 * a + 1 := by unfold T; split_ifs <;> omega
  have a3 : T (2 * a + 1) = 3 * a + 2 := by unfold T; split_ifs <;> omega
  have b1 : T (8 * a + 4 + 1) = 12 * a + 8 := by unfold T; split_ifs <;> omega
  have b2 : T (12 * a + 8) = 6 * a + 4 := by unfold T; split_ifs <;> omega
  have b3 : T (6 * a + 4) = 3 * a + 2 := by unfold T; split_ifs <;> omega
  simp only [Function.iterate_succ, Function.comp, Function.iterate_zero, id]
  rw [a1, a2, a3, b1, b2, b3]

/-- Transfert du Théorème D : 81^(2^m) = 1 + 2^(m+4) u avec u impair. -/
theorem lte_81 (m : ℕ) : ∃ u : ℤ, (81:ℤ) ^ (2 ^ m) = 1 + 2 ^ (m + 4) * u ∧ u % 2 = 1 := by
  induction m with
  | zero => exact ⟨5, by norm_num, by norm_num⟩
  | succ m ih =>
    obtain ⟨u, hu, hodd⟩ := ih
    refine ⟨u + 2 ^ (m + 3) * u ^ 2, ?_, ?_⟩
    · rw [pow_succ, pow_mul, hu]; ring
    · have : (2:ℤ) ^ (m + 3) = 2 * 2 ^ (m + 2) := by ring
      rw [this]
      have h2 : (2 * 2 ^ (m + 2) * u ^ 2) % 2 = 0 := by
        rw [mul_assoc]; exact Int.mul_emod_right _ _
      omega

/-! Certificat fini (Lemme « Certificate », annexe A), h = 8, N = 512. -/

def Tn (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

def e8 (z : ℕ) : ℤ := if (Tn^[8] z) % 2 = 0 then 1 else -1

def corr (k b : ℕ) : ℤ :=
  (List.range 512).foldl (fun acc z => acc + e8 z * e8 ((3 ^ k % 512 * z + b) % 512)) 0

def ak (k : ℕ) : ℕ := (List.range 512).foldl (fun acc b => max acc (corr k b).natAbs) 0

def v2 (n : ℕ) : ℕ := if h : n = 0 then 0 else if n % 2 = 1 then 0 else 1 + v2 (n / 2)
termination_by n
decreasing_by omega

def wk (k : ℕ) : ℤ := if k = 0 then 12 else if k % 2 = 1 then 3 else 4 + (v2 k : ℤ)

def certSum : ℤ :=
  (List.range 128).foldl (fun acc k =>
    let a : ℤ := ak k
    acc + wk k * max (3 * a - 512) 0 - max (512 - 3 * a) 0) 0

theorem certificate : certSum = -8988 := by native_decide

end SyracuseTronc
