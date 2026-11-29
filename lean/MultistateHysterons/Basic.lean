/-!
# Basic Definitions for Linearly Coupled Ordered Multistate Hysterons (`MODEL_SPEC.md` v1.2)

This module defines:
1. A lightweight polymorphic linearly ordered commutative ring class `LinOrdCommRing K`
   (instantiated by `Int`, `Rat`, `Real`, etc.) so all analytical theorems (`Lemma 4a`,
   `Lemmas 1–3`, `Theorem 1a`, and `Lyapunov`) hold over any ordered field/ring (in particular `ℝ`)
   with zero Mathlib build overhead and zero extra axioms.
2. Symbolic one-sided event fields `SymField K = K × SweepDir` with their exact lexicographic
   order against `K` (`MODEL_SPEC.md` v1.2 §4.1).
3. Finite periodic orbit & order-preserving bijection lemmas: any order-preserving map on a
   finite totally ordered set has minimal period `T = 1` on every periodic orbit.
-/

namespace MultistateHysterons

/-- Lightweight polymorphic linearly ordered commutative ring (satisfied by `ℤ`, `ℚ`, `ℝ`). -/
class LinOrdCommRing (K : Type) extends Add K, Sub K, Neg K, Mul K, Zero K, One K, LT K, LE K where
  add_comm : ∀ a b : K, a + b = b + a
  add_assoc : ∀ a b c : K, (a + b) + c = a + (b + c)
  add_zero : ∀ a : K, a + 0 = a
  add_neg_cancel : ∀ a : K, a + (-a) = 0
  sub_eq_add_neg : ∀ a b : K, a - b = a + (-b)
  mul_comm : ∀ a b : K, a * b = b * a
  mul_assoc : ∀ a b c : K, (a * b) * c = a * (b * c)
  one_mul : ∀ a : K, 1 * a = a
  left_distrib : ∀ a b c : K, a * (b + c) = a * b + a * c
  le_refl : ∀ a : K, a ≤ a
  le_trans : ∀ {a b c : K}, a ≤ b → b ≤ c → a ≤ c
  le_antisymm : ∀ {a b : K}, a ≤ b → b ≤ a → a = b
  le_total : ∀ a b : K, a ≤ b ∨ b ≤ a
  lt_iff_le_not_le : ∀ {a b : K}, a < b ↔ a ≤ b ∧ ¬ b ≤ a
  add_le_add_left : ∀ {a b : K}, a ≤ b → ∀ c : K, c + a ≤ c + b
  mul_pos : ∀ {a b : K}, (0 : K) < a → (0 : K) < b → (0 : K) < a * b
  zero_lt_one : (0 : K) < (1 : K)

namespace LinOrdCommRing

variable {K : Type} [LinOrdCommRing K]

theorem zero_add (a : K) : 0 + a = a := by
  rw [add_comm, add_zero]

theorem neg_add_cancel (a : K) : (-a) + a = 0 := by
  rw [add_comm, add_neg_cancel]

theorem mul_one (a : K) : a * 1 = a := by
  rw [mul_comm, one_mul]

theorem right_distrib (a b c : K) : (a + b) * c = a * c + b * c := by
  rw [mul_comm, left_distrib, mul_comm c a, mul_comm c b]

theorem mul_zero (a : K) : a * 0 = 0 := by
  have h : a * 0 + a * 0 = a * 0 + 0 := by
    rw [← left_distrib, add_zero, add_zero]
  have h2 : (- (a * 0)) + (a * 0 + a * 0) = (- (a * 0)) + (a * 0 + 0) := congrArg _ h
  rw [← add_assoc, neg_add_cancel, zero_add, ← add_assoc, neg_add_cancel, zero_add] at h2
  exact h2

theorem zero_mul (a : K) : 0 * a = 0 := by
  rw [mul_comm, mul_zero]

theorem mul_neg (a b : K) : a * (-b) = -(a * b) := by
  have h : a * b + a * (-b) = 0 := by
    rw [← left_distrib, add_neg_cancel, mul_zero]
  have h2 : (-(a * b)) + (a * b + a * (-b)) = (-(a * b)) + 0 := congrArg _ h
  rw [← add_assoc, neg_add_cancel, zero_add, add_zero] at h2
  exact h2

theorem neg_mul (a b : K) : (-a) * b = -(a * b) := by
  rw [mul_comm, mul_neg, mul_comm]

theorem neg_neg (a : K) : -(-a) = a := by
  have h : (-a) + (-(-a)) = (-a) + a := by
    rw [add_neg_cancel, neg_add_cancel]
  have h2 : a + ((-a) + (-(-a))) = a + ((-a) + a) := congrArg _ h
  rw [← add_assoc, add_neg_cancel, zero_add, ← add_assoc, add_neg_cancel, zero_add] at h2
  exact h2

theorem neg_add (a b : K) : -(a + b) = (-a) + (-b) := by
  have h : (a + b) + ((-a) + (-b)) = 0 := by
    calc (a + b) + ((-a) + (-b))
        = (a + (-a)) + (b + (-b)) := by
          rw [add_assoc, ← add_assoc b (-a) (-b), add_comm b (-a), add_assoc (-a) b (-b), ← add_assoc]
      _ = 0 + 0 := by rw [add_neg_cancel, add_neg_cancel]
      _ = 0 := add_zero 0
  have h2 : (-(a + b)) + ((a + b) + ((-a) + (-b))) = (-(a + b)) + 0 := congrArg _ h
  rw [← add_assoc, neg_add_cancel, zero_add, add_zero] at h2
  exact h2.symm

theorem neg_sub (a b : K) : -(a - b) = b - a := by
  rw [sub_eq_add_neg, neg_add, neg_neg, add_comm, ← sub_eq_add_neg]

theorem sub_self (a : K) : a - a = 0 := by
  rw [sub_eq_add_neg, add_neg_cancel]

theorem mul_sub (a b c : K) : a * (b - c) = a * b - a * c := by
  rw [sub_eq_add_neg, left_distrib, mul_neg, ← sub_eq_add_neg]

theorem sub_mul (a b c : K) : (a - b) * c = a * c - b * c := by
  rw [mul_comm, mul_sub, mul_comm c a, mul_comm c b]

theorem le_of_lt {a b : K} (h : a < b) : a ≤ b := (lt_iff_le_not_le.mp h).1

theorem not_le_of_lt {a b : K} (h : a < b) : ¬ b ≤ a := (lt_iff_le_not_le.mp h).2

theorem lt_irrefl (a : K) : ¬ a < a := fun h => not_le_of_lt h (le_refl a)

theorem lt_asymm {a b : K} (h : a < b) : ¬ b < a := fun h' => not_le_of_lt h (le_of_lt h')

theorem lt_of_lt_of_le {a b c : K} (hab : a < b) (hbc : b ≤ c) : a < c := by
  rw [lt_iff_le_not_le]
  exact ⟨le_trans (le_of_lt hab) hbc, fun hca => not_le_of_lt hab (le_trans hbc hca)⟩

theorem lt_of_le_of_lt {a b c : K} (hab : a ≤ b) (hbc : b < c) : a < c := by
  rw [lt_iff_le_not_le]
  exact ⟨le_trans hab (le_of_lt hbc), fun hca => not_le_of_lt hbc (le_trans hca hab)⟩

theorem lt_trans {a b c : K} (hab : a < b) (hbc : b < c) : a < c :=
  lt_of_lt_of_le hab (le_of_lt hbc)

theorem lt_of_le_of_ne {a b : K} (hab : a ≤ b) (hne : a ≠ b) : a < b := by
  rw [lt_iff_le_not_le]
  exact ⟨hab, fun hba => hne (le_antisymm hab hba)⟩

theorem ne_of_lt {a b : K} (h : a < b) : a ≠ b :=
  fun heq => lt_irrefl a (heq ▸ h)

theorem not_lt {a b : K} : ¬ a < b ↔ b ≤ a := by
  constructor
  · intro h
    rcases le_total a b with hab | hba
    · by_cases h' : b ≤ a
      · exact h'
      · exact False.elim (h (lt_iff_le_not_le.mpr ⟨hab, h'⟩))
    · exact hba
  · intro hba hab
    exact not_le_of_lt hab hba

theorem not_le {a b : K} : ¬ a ≤ b ↔ b < a := by
  constructor
  · intro h
    rcases le_total a b with hab | hba
    · exact False.elim (h hab)
    · exact lt_iff_le_not_le.mpr ⟨hba, h⟩
  · exact not_le_of_lt

theorem lt_trichotomy (a b : K) : a < b ∨ a = b ∨ b < a := by
  rcases le_total a b with hab | hba
  · rcases le_total b a with hba | hnab
    · exact Or.inr (Or.inl (le_antisymm hab hba))
    · by_cases heq : a = b
      · exact Or.inr (Or.inl heq)
      · exact Or.inl (lt_of_le_of_ne hab heq)
  · by_cases heq : b = a
    · exact Or.inr (Or.inl heq.symm)
    · exact Or.inr (Or.inr (lt_of_le_of_ne hba heq))

theorem add_le_add_right {a b : K} (h : a ≤ b) (c : K) : a + c ≤ b + c := by
  rw [add_comm a c, add_comm b c]
  exact add_le_add_left h c

theorem add_le_add {a b c d : K} (h1 : a ≤ b) (h2 : c ≤ d) : a + c ≤ b + d :=
  le_trans (add_le_add_right h1 c) (add_le_add_left h2 b)

theorem add_lt_add_left {a b : K} (h : a < b) (c : K) : c + a < c + b := by
  rw [lt_iff_le_not_le]
  refine ⟨add_le_add_left (le_of_lt h) c, fun hle => not_le_of_lt h ?_⟩
  have h1 := add_le_add_left hle (-c)
  rw [← add_assoc, neg_add_cancel, zero_add, ← add_assoc, neg_add_cancel, zero_add] at h1
  exact h1

theorem add_lt_add_right {a b : K} (h : a < b) (c : K) : a + c < b + c := by
  rw [add_comm a c, add_comm b c]
  exact add_lt_add_left h c

theorem add_lt_add {a b c d : K} (h1 : a < b) (h2 : c < d) : a + c < b + d :=
  lt_trans (add_lt_add_right h1 c) (add_lt_add_left h2 b)

theorem neg_le_neg {a b : K} (h : a ≤ b) : -b ≤ -a := by
  have h1 := add_le_add_left h ((-a) + (-b))
  have hl : (-a) + (-b) + a = -b := by
    rw [add_comm (-a) (-b), add_assoc, neg_add_cancel, add_zero]
  have hr : (-a) + (-b) + b = -a := by
    rw [add_assoc, neg_add_cancel, add_zero]
  rw [hl, hr] at h1
  exact h1

theorem neg_lt_neg {a b : K} (h : a < b) : -b < -a := by
  rw [lt_iff_le_not_le]
  refine ⟨neg_le_neg (le_of_lt h), fun hle => not_le_of_lt h ?_⟩
  have h1 := neg_le_neg hle
  rw [neg_neg, neg_neg] at h1
  exact h1

theorem sub_pos {a b : K} : (0 : K) < b - a ↔ a < b := by
  constructor
  · intro h
    have h1 := add_lt_add_right h a
    rw [zero_add, sub_eq_add_neg, add_assoc, neg_add_cancel, add_zero] at h1
    exact h1
  · intro h
    have h1 := add_lt_add_right h (-a)
    rw [add_neg_cancel, ← sub_eq_add_neg] at h1
    exact h1

theorem sub_nonneg {a b : K} : (0 : K) ≤ b - a ↔ a ≤ b := by
  constructor
  · intro h
    have h1 := add_le_add_right h a
    rw [zero_add, sub_eq_add_neg, add_assoc, neg_add_cancel, add_zero] at h1
    exact h1
  · intro h
    have h1 := add_le_add_right h (-a)
    rw [add_neg_cancel, ← sub_eq_add_neg] at h1
    exact h1

theorem sub_nonpos {a b : K} : a - b ≤ (0 : K) ↔ a ≤ b := by
  constructor
  · intro h
    have h1 := add_le_add_right h b
    rw [zero_add, sub_eq_add_neg, add_assoc, neg_add_cancel, add_zero] at h1
    exact h1
  · intro h
    have h1 := add_le_add_right h (-b)
    rw [add_neg_cancel, ← sub_eq_add_neg] at h1
    exact h1

theorem sub_le_sub_right {a b : K} (h : a ≤ b) (c : K) : a - c ≤ b - c := by
  rw [sub_eq_add_neg, sub_eq_add_neg]
  exact add_le_add_right h (-c)

theorem sub_le_sub_left {a b : K} (h : a ≤ b) (c : K) : c - b ≤ c - a := by
  rw [sub_eq_add_neg, sub_eq_add_neg]
  exact add_le_add_left (neg_le_neg h) c

theorem sub_lt_sub_right {a b : K} (h : a < b) (c : K) : a - c < b - c := by
  rw [sub_eq_add_neg, sub_eq_add_neg]
  exact add_lt_add_right h (-c)

theorem sub_lt_sub_left {a b : K} (h : a < b) (c : K) : c - b < c - a := by
  rw [sub_eq_add_neg, sub_eq_add_neg]
  exact add_lt_add_left (neg_lt_neg h) c

theorem mul_nonneg {a b : K} (ha : (0 : K) ≤ a) (hb : (0 : K) ≤ b) : (0 : K) ≤ a * b := by
  by_cases ha0 : a = 0
  · rw [ha0, zero_mul]; exact le_refl 0
  · by_cases hb0 : b = 0
    · rw [hb0, mul_zero]; exact le_refl 0
    · exact le_of_lt (mul_pos (lt_of_le_of_ne ha (Ne.symm ha0)) (lt_of_le_of_ne hb (Ne.symm hb0)))

theorem mul_nonpos_of_nonneg_of_nonpos {a b : K} (ha : (0 : K) ≤ a) (hb : b ≤ (0 : K)) : a * b ≤ 0 := by
  have hb' : (0 : K) ≤ -b := by
    have := neg_le_neg hb
    have h0 : -(0 : K) = 0 := by
      have h := add_neg_cancel (0 : K); rw [zero_add] at h; exact h
    rw [h0] at this; exact this
  have hmul : (0 : K) ≤ a * (-b) := mul_nonneg ha hb'
  rw [mul_neg] at hmul
  have h2 := neg_le_neg hmul
  rw [neg_neg] at h2
  have h0 : -(0 : K) = 0 := by
    have h := add_neg_cancel (0 : K); rw [zero_add] at h; exact h
  rw [h0] at h2
  exact h2

theorem mul_le_mul_of_nonneg_left {a b c : K} (h : a ≤ b) (hc : (0 : K) ≤ c) : c * a ≤ c * b := by
  have h1 : (0 : K) ≤ c * (b - a) := mul_nonneg hc (sub_nonneg.mpr h)
  rw [mul_sub] at h1
  exact sub_nonneg.mp h1

theorem mul_lt_mul_of_pos_left {a b c : K} (h : a < b) (hc : (0 : K) < c) : c * a < c * b := by
  have h1 : (0 : K) < c * (b - a) := mul_pos hc (sub_pos.mpr h)
  rw [mul_sub] at h1
  exact sub_pos.mp h1

theorem mul_le_mul_of_nonpos_left {a b c : K} (h : a ≤ b) (hc : c ≤ (0 : K)) : c * b ≤ c * a := by
  have h0 : -(0 : K) = 0 := by
    have h' := add_neg_cancel (0 : K); rw [zero_add] at h'; exact h'
  have hc' : (0 : K) ≤ -c := by have := neg_le_neg hc; rw [h0] at this; exact this
  have h1 := mul_le_mul_of_nonneg_left h hc'
  rw [neg_mul, neg_mul] at h1
  have h2 := neg_le_neg h1
  rw [neg_neg, neg_neg] at h2
  exact h2

end LinOrdCommRing

/-- `Int` is a `LinOrdCommRing`. -/
instance : LinOrdCommRing Int where
  add_comm := Int.add_comm
  add_assoc := Int.add_assoc
  add_zero := Int.add_zero
  add_neg_cancel := Int.add_right_neg
  sub_eq_add_neg := by intro a b; omega
  mul_comm := Int.mul_comm
  mul_assoc := Int.mul_assoc
  one_mul := Int.one_mul
  left_distrib := Int.mul_add
  le_refl := Int.le_refl
  le_trans := @Int.le_trans
  le_antisymm := @Int.le_antisymm
  le_total := Int.le_total
  lt_iff_le_not_le := by
    intro a b; omega
  add_le_add_left := by
    intro a b h c; omega
  mul_pos := fun ha hb => Int.mul_pos ha hb
  zero_lt_one := by decide

-- =====================================================================
-- Symbolic One-Sided Event Field `W = (U*, dir)` (`MODEL_SPEC.md` v1.2 §4.1)
-- =====================================================================

/-- Sweep direction `dir ∈ {+1, -1}` (upward vs downward). -/
inductive SweepDir where
  | up : SweepDir
  | dn : SweepDir
  deriving DecidableEq, Repr

/-- Symbolic one-sided event field `W = (U*, dir)` representing `U* + dir * 0⁺`. -/
structure SymField (K : Type) where
  field : K
  dir : SweepDir
  deriving DecidableEq, Repr

/-- Lexicographic comparison `r < W` (`MODEL_SPEC.md` §4.1):
  - `r < (U*, +1)  ↔  r ≤ U*`
  - `r < (U*, -1)  ↔  r < U*` -/
def ltSym {K : Type} [LinOrdCommRing K] (r : K) (W : SymField K) : Prop :=
  match W.dir with
  | .up => r ≤ W.field
  | .dn => r < W.field

/-- Lexicographic comparison `W < r` (`MODEL_SPEC.md` §4.1):
  - `(U*, +1) < r  ↔  U* < r`
  - `(U*, -1) < r  ↔  U* ≤ r` -/
def symLt {K : Type} [LinOrdCommRing K] (W : SymField K) (r : K) : Prop :=
  match W.dir with
  | .up => W.field < r
  | .dn => W.field ≤ r

/-- Exact complementarity of the lexicographic order against `K`:
    for every `r : K` and `W : SymField K`, either `r < W` or `W < r`, and never both! -/
theorem ltSym_iff_not_symLt {K : Type} [LinOrdCommRing K] (r : K) (W : SymField K) :
    ltSym r W ↔ ¬ symLt W r := by
  cases hdir : W.dir with
  | up =>
    simp [ltSym, symLt, hdir]
    exact LinOrdCommRing.not_lt.symm
  | dn =>
    simp [ltSym, symLt, hdir]
    exact LinOrdCommRing.not_le.symm

theorem symLt_iff_not_ltSym {K : Type} [LinOrdCommRing K] (W : SymField K) (r : K) :
    symLt W r ↔ ¬ ltSym r W := by
  cases hdir : W.dir with
  | up =>
    simp [ltSym, symLt, hdir]
    exact LinOrdCommRing.not_le.symm
  | dn =>
    simp [ltSym, symLt, hdir]
    exact LinOrdCommRing.not_lt.symm

/-- Monotonicity of `ltSym` in the real threshold argument. -/
theorem ltSym_of_le_of_ltSym {K : Type} [LinOrdCommRing K] {r₁ r₂ : K} {W : SymField K}
    (hle : r₁ ≤ r₂) (h : ltSym r₂ W) : ltSym r₁ W := by
  cases hdir : W.dir with
  | up =>
    simp only [ltSym, hdir] at h ⊢
    exact LinOrdCommRing.le_trans hle h
  | dn =>
    simp only [ltSym, hdir] at h ⊢
    exact LinOrdCommRing.lt_of_le_of_lt hle h

/-- Monotonicity of `symLt` in the real threshold argument. -/
theorem symLt_of_symLt_of_le {K : Type} [LinOrdCommRing K] {r₁ r₂ : K} {W : SymField K}
    (h : symLt W r₁) (hle : r₁ ≤ r₂) : symLt W r₂ := by
  cases hdir : W.dir with
  | up =>
    simp only [symLt, hdir] at h ⊢
    exact LinOrdCommRing.lt_of_lt_of_le h hle
  | dn =>
    simp only [symLt, hdir] at h ⊢
    exact LinOrdCommRing.le_trans h hle

-- =====================================================================
-- General Finite Periodic Orbit Lemmas (Used by Lemma 4a(4) & Lemma 2)
-- =====================================================================

/-- Iterate a function `n` times. -/
def iterate {α : Type} (f : α → α) : Nat → α → α
  | 0, x => x
  | n + 1, x => iterate f n (f x)

theorem iterate_add {α : Type} (f : α → α) (m n : Nat) (x : α) :
    iterate f (m + n) x = iterate f n (iterate f m x) := by
  induction m generalizing x with
  | zero => simp [iterate]
  | succ m ih =>
    have : (m + 1) + n = (m + n) + 1 := by omega
    rw [this, iterate, iterate, ih]

theorem iterate_succ_apply {α : Type} (f : α → α) (n : Nat) (x : α) :
    iterate f (n + 1) x = f (iterate f n x) := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih =>
    simp only [iterate]
    exact ih (f x)

/-- If `f` preserves a partial order `R` (reflexive, transitive, antisymmetric) and `x` is
    periodic (`f^T(x) = x`, `T ≥ 1`), then the orbit of `x` is an `R`-antichain:
    no two distinct orbit points can be strictly comparable! -/
theorem periodic_monotone_antichain {α : Type} {R : α → α → Prop}
    (hRefl : ∀ a, R a a)
    (hTrans : ∀ {a b c}, R a b → R b c → R a c)
    (hAntisymm : ∀ {a b}, R a b → R b a → a = b)
    {f : α → α} (hMono : ∀ {a b}, R a b → R (f a) (f b))
    {x : α} {T : Nat} (hT : T ≥ 1) (hPer : iterate f T x = x) :
    ∀ k : Nat, R x (iterate f k x) → iterate f k x = x := by
  have hIterMono : ∀ m {a b}, R a b → R (iterate f m a) (iterate f m b) := by
    intro m
    induction m with
    | zero => intro a b h; exact h
    | succ m ih => intro a b h; exact ih (hMono h)
  have hIterPer : ∀ q : Nat, iterate f (q * T) x = x := by
    intro q
    induction q with
    | zero => simp [iterate]
    | succ q ih =>
      have : (q + 1) * T = q * T + T := by rw [Nat.add_mul, Nat.one_mul]
      rw [this, iterate_add, ih, hPer]
  intro k hxk
  -- By induction on m, x ≤ f^{m*k}(x) and f^k(x) ≤ f^{(m+1)*k}(x)
  have hChain : ∀ m : Nat, R x (iterate f (m * k) x) := by
    intro m
    induction m with
    | zero => simp [iterate]; exact hRefl x
    | succ m ih =>
      have : (m + 1) * k = m * k + k := by rw [Nat.add_mul, Nat.one_mul]
      rw [this, iterate_add]
      exact hTrans hxk (hIterMono k ih)
  -- For T ≥ 1, f^k(x) ≤ f^{T*k}(x) = f^{k*T}(x) = x!
  have hT1 : T = (T - 1) + 1 := by omega
  have hStep : R (iterate f k x) (iterate f (T * k) x) := by
    have hmul : T * k = (T - 1) * k + k := by
      conv => lhs; rw [hT1, Nat.add_mul, Nat.one_mul]
    rw [hmul, iterate_add]
    exact hIterMono k (hChain (T - 1))
  have hEq : iterate f (T * k) x = x := by
    rw [Nat.mul_comm]
    exact hIterPer k
  rw [hEq] at hStep
  exact (hAntisymm hxk hStep).symm

/-- Corollary: Any order-preserving map `f` on a totally ordered set satisfies `f(x) = x`
    for every periodic point `x` (`T = 1`)! -/
theorem periodic_monotone_total_fixed {α : Type} {R : α → α → Prop}
    (hRefl : ∀ a, R a a)
    (hTrans : ∀ {a b c}, R a b → R b c → R a c)
    (hAntisymm : ∀ {a b}, R a b → R b a → a = b)
    (hTotal : ∀ a b, R a b ∨ R b a)
    {f : α → α} (hMono : ∀ {a b}, R a b → R (f a) (f b))
    {x : α} {T : Nat} (hT : T ≥ 1) (hPer : iterate f T x = x) :
    f x = x := by
  rcases hTotal x (f x) with hle | hge
  · have := periodic_monotone_antichain hRefl hTrans hAntisymm hMono hT hPer 1 hle
    simpa [iterate] using this
  · -- Dual order R' a b := R b a
    have hDual := periodic_monotone_antichain
      (R := fun a b => R b a)
      hRefl (fun h1 h2 => hTrans h2 h1) (fun h1 h2 => hAntisymm h2 h1)
      (fun h => hMono h) hT hPer 1 hge
    simpa [iterate] using hDual

end MultistateHysterons
