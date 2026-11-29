import MultistateHysterons.Basic

/-!
# Lemma 4a: 1D Ordered q-State Hysteron Under Monotone Jumps & Partial Relaxation

Formalizes `proofs/theorem_n2_reciprocal_nogo_v3.md` §4 (Lemma 4a(1)–(4)) over any
`LinOrdCommRing K`, **WITHOUT** assuming threshold monotonicity (`a_0 < a_1 < ...` is NOT assumed):
only strict link hysteresis `d k < a k` is required.

Key proved theorems:
1. `dir_lock_up` & `dir_lock_dn` (Lemma 4a(1)): after an upward (resp. downward) elementary
   step at fixed `H`, reversing is strictly disabled.
2. `targetUp_spec` & `partial_relaxation_monotone_jump_up` (Lemma 4a(2)–(3)):
   Starting from a strictly stable state `k` at `H₀`, for ANY strictly increasing sequence
   `H₀ < H₁ < ... < Hₘ` avoiding thresholds, ANY arbitrary partial-relaxation schedule at
   intermediate fields `H₁, ..., Hₘ₋₁` followed by full relaxation at `Hₘ` ALWAYS terminates
   at the exact same unique state `targetUp u Hₘ k`! (And exact dual `targetDn` for decreasing.)
3. `targetUp_mono` & `targetDn_mono` & `oneD_periodic_T1` (Lemma 4a(4)):
   Both `targetUp` and `targetDn` preserve state order `k ≤ ℓ`; hence any finite composition
   of monotone jumps and continuous monotone sweeps preserves `≤` on `Fin q`, so every periodic
   orbit has minimal period `T = 1`.
-/

namespace MultistateHysterons

section Lemma4a

variable {K : Type} [LinOrdCommRing K]

open LinOrdCommRing

/-- A single ordered `q`-state hysteron (`q ≥ 1`) with arbitrary link thresholds `d_k < a_k`
    (no threshold monotonicity assumed!). -/
structure Unit1D (K : Type) [LinOrdCommRing K] (q : Nat) where
  hq : q ≥ 1
  a : (k : Nat) → k + 1 < q → K
  d : (k : Nat) → k + 1 < q → K
  hyst : ∀ (k : Nat) (hk : k + 1 < q), d k hk < a k hk

/-- Field `H` avoids all switching thresholds of `u`. -/
def avoidsThresholds {q : Nat} (u : Unit1D K q) (H : K) : Prop :=
  ∀ (k : Nat) (hk : k + 1 < q), H ≠ u.a k hk ∧ H ≠ u.d k hk

/-- State `k : Fin q` is strictly stable at real field `H`. -/
def isStrictlyStable1D {q : Nat} (u : Unit1D K q) (H : K) (k : Fin q) : Prop :=
  (∀ (hk : k.val + 1 < q), H < u.a k.val hk) ∧
  (∀ (hk : k.val > 0), u.d (k.val - 1) (by omega) < H)

/-- Upward elementary flip `k → k + 1` is strictly enabled at `H`. -/
def enabledUp1D {q : Nat} (u : Unit1D K q) (H : K) (k : Fin q) (hk : k.val + 1 < q) : Prop :=
  u.a k.val hk < H

/-- Downward elementary flip `k → k - 1` is strictly enabled at `H`. -/
def enabledDn1D {q : Nat} (u : Unit1D K q) (H : K) (k : Fin q) (hk : k.val > 0) : Prop :=
  H < u.d (k.val - 1) (by omega)

/-- Elementary enabled transition `k → k'` at fixed real field `H`. -/
inductive Step1D {q : Nat} (u : Unit1D K q) (H : K) : Fin q → Fin q → Prop where
  | up (k : Fin q) (hk : k.val + 1 < q) (hEn : enabledUp1D u H k hk) :
      Step1D u H k ⟨k.val + 1, hk⟩
  | dn (k : Fin q) (hk : k.val > 0) (hEn : enabledDn1D u H k hk) :
      Step1D u H k ⟨k.val - 1, by omega⟩

/-- Arbitrary finite (possibly empty) partial relaxation sequence at fixed field `H`. -/
inductive PartialRelax1D {q : Nat} (u : Unit1D K q) (H : K) : Fin q → Fin q → Prop where
  | refl (k : Fin q) : PartialRelax1D u H k k
  | step {k k' k'' : Fin q} :
      Step1D u H k k' → PartialRelax1D u H k' k'' → PartialRelax1D u H k k''

/-- **Lemma 4a(1) (Direction lock after upward step)**:
    After flipping `k → k + 1` at `H` (`a_k < H`), flipping back down (`H < d_k`) is impossible
    since `d_k < a_k < H`. -/
theorem dir_lock_up {q : Nat} (u : Unit1D K q) (H : K) (k : Fin q) (hk : k.val + 1 < q)
    (hEn : enabledUp1D u H k hk) :
    ¬ enabledDn1D u H ⟨k.val + 1, hk⟩ (by simp) := by
  intro hDn
  have h1 : u.d k.val hk < H := lt_trans (u.hyst k.val hk) hEn
  have h2 : H < u.d k.val hk := by simpa [enabledDn1D] using hDn
  exact lt_asymm h1 h2

/-- **Lemma 4a(1) (Direction lock after downward step)**:
    After flipping `k → k - 1` at `H` (`H < d_{k-1}`), flipping back up (`a_{k-1} < H`) is
    impossible since `H < d_{k-1} < a_{k-1}`. -/
theorem dir_lock_dn {q : Nat} (u : Unit1D K q) (H : K) (k : Fin q) (hk : k.val > 0)
    (hEn : enabledDn1D u H k hk) :
    ¬ enabledUp1D u H ⟨k.val - 1, by omega⟩ (by simp; omega) := by
  intro hUp
  have h1 : H < u.a (k.val - 1) (by omega) := lt_trans hEn (u.hyst (k.val - 1) (by omega))
  have h2 : u.a (k.val - 1) (by omega) < H := by simpa [enabledUp1D] using hUp
  exact lt_asymm h1 h2

-- =====================================================================
-- Canonical Upward & Downward Monotone Targets `R_H^↑` and `R_H^↓`
-- =====================================================================

/-- Predicate: `m` is the unique upward relaxation target from `k` at field `H`:
    - `k ≤ m`
    - every link `r` with `k ≤ r < m` has `a_r < H` (unblocked)
    - if `m + 1 < q` then `H < a_m` (blocked at `m`). -/
def IsTargetUp {q : Nat} (u : Unit1D K q) (H : K) (k m : Fin q) : Prop :=
  k.val ≤ m.val ∧
  (∀ (r : Nat) (hr : r + 1 < q), k.val ≤ r → r < m.val → u.a r hr < H) ∧
  (∀ (hm : m.val + 1 < q), H < u.a m.val hm)

/-- Predicate: `m` is the unique downward relaxation target from `k` at field `H`:
    - `m ≤ k`
    - every link `r` with `m ≤ r < k` has `H < d_r` (unblocked)
    - if `m > 0` then `d_{m-1} < H` (blocked at `m`). -/
def IsTargetDn {q : Nat} (u : Unit1D K q) (H : K) (k m : Fin q) : Prop :=
  m.val ≤ k.val ∧
  (∀ (r : Nat) (hr : r + 1 < q), m.val ≤ r → r < k.val → H < u.d r hr) ∧
  (∀ (hm : m.val > 0), u.d (m.val - 1) (by omega) < H)

/-- Uniqueness of `IsTargetUp`. -/
theorem isTargetUp_unique {q : Nat} (u : Unit1D K q) (H : K) (k m₁ m₂ : Fin q)
    (h1 : IsTargetUp u H k m₁) (h2 : IsTargetUp u H k m₂) : m₁ = m₂ := by
  apply Fin.ext
  apply Classical.byContradiction
  intro hne
  rcases Nat.lt_or_gt_of_ne hne with hlt | hgt
  · have hm1 : m₁.val + 1 < q := by omega
    have ha1 : H < u.a m₁.val hm1 := h1.2.2 hm1
    have ha2 : u.a m₁.val hm1 < H := h2.2.1 m₁.val hm1 h1.1 hlt
    exact lt_asymm ha1 ha2
  · have hm2 : m₂.val + 1 < q := by omega
    have ha2 : H < u.a m₂.val hm2 := h2.2.2 hm2
    have ha1 : u.a m₂.val hm2 < H := h1.2.1 m₂.val hm2 h2.1 hgt
    exact lt_asymm ha2 ha1

/-- Uniqueness of `IsTargetDn`. -/
theorem isTargetDn_unique {q : Nat} (u : Unit1D K q) (H : K) (k m₁ m₂ : Fin q)
    (h1 : IsTargetDn u H k m₁) (h2 : IsTargetDn u H k m₂) : m₁ = m₂ := by
  apply Fin.ext
  apply Classical.byContradiction
  intro hne
  rcases Nat.lt_or_gt_of_ne hne with hlt | hgt
  · have hm2 : m₂.val > 0 := by omega
    have hm2k : m₂.val ≤ k.val := h2.1
    have hd2 : u.d (m₂.val - 1) (by omega) < H := h2.2.2 hm2
    have hd1 : H < u.d (m₂.val - 1) (by omega) := h1.2.1 (m₂.val - 1) (by omega) (by omega) (by omega)
    exact lt_asymm hd2 hd1
  · have hm1 : m₁.val > 0 := by omega
    have hm1k : m₁.val ≤ k.val := h1.1
    have hd1 : u.d (m₁.val - 1) (by omega) < H := h1.2.2 hm1
    have hd2 : H < u.d (m₁.val - 1) (by omega) := h2.2.1 (m₁.val - 1) (by omega) (by omega) (by omega)
    exact lt_asymm hd1 hd2

/-- Existence of `IsTargetUp` whenever `H` avoids thresholds. -/
theorem exists_isTargetUp {q : Nat} (u : Unit1D K q) (H : K) (hAv : avoidsThresholds u H) (k : Fin q) :
    ∃ m : Fin q, IsTargetUp u H k m := by
  -- Strong induction on `q - 1 - k.val`
  suffices ∀ d : Nat, ∀ (k : Fin q), q - 1 - k.val = d → ∃ m : Fin q, IsTargetUp u H k m from
    this (q - 1 - k.val) k rfl
  intro d
  induction d with
  | zero =>
    intro k hk
    refine ⟨k, Nat.le_refl _, fun r _ h1 h2 => by omega, fun hlt => by omega⟩
  | succ d ih =>
    intro k hk
    have hk1 : k.val + 1 < q := by omega
    rcases lt_trichotomy H (u.a k.val hk1) with hlt | heq | hgt
    · exact ⟨k, Nat.le_refl _, fun r _ h1 h2 => by omega, fun _ => hlt⟩
    · exact False.elim ((hAv k.val hk1).1 heq)
    · have ⟨m, hm⟩ := ih ⟨k.val + 1, hk1⟩ (by simp; omega)
      have hm1 : k.val + 1 ≤ m.val := hm.1
      refine ⟨m, by omega, ?_, hm.2.2⟩
      intro r hr hkr hrm
      by_cases hreq : r = k.val
      · subst hreq; exact hgt
      · exact hm.2.1 r hr (by simp; omega) hrm

/-- Existence of `IsTargetDn` whenever `H` avoids thresholds. -/
theorem exists_isTargetDn {q : Nat} (u : Unit1D K q) (H : K) (hAv : avoidsThresholds u H) (k : Fin q) :
    ∃ m : Fin q, IsTargetDn u H k m := by
  suffices ∀ d : Nat, ∀ (k : Fin q), k.val = d → ∃ m : Fin q, IsTargetDn u H k m from
    this k.val k rfl
  intro d
  induction d with
  | zero =>
    intro k hk
    refine ⟨k, Nat.le_refl _, fun r _ h1 h2 => by omega, fun hgt => by omega⟩
  | succ d ih =>
    intro k hk
    have hk0 : k.val > 0 := by omega
    have hk1 : (k.val - 1) + 1 < q := by omega
    rcases lt_trichotomy (u.d (k.val - 1) hk1) H with hlt | heq | hgt
    · exact ⟨k, Nat.le_refl _, fun r _ h1 h2 => by omega, fun _ => hlt⟩
    · exact False.elim ((hAv (k.val - 1) hk1).2 heq.symm)
    · have ⟨m, hm⟩ := ih ⟨k.val - 1, by omega⟩ (by simp; omega)
      have hm1 : m.val ≤ k.val - 1 := hm.1
      refine ⟨m, by omega, ?_, hm.2.2⟩
      intro r hr hmr hrk
      by_cases hreq : r = k.val - 1
      · subst hreq; exact hgt
      · exact hm.2.1 r hr hmr (by simp; omega)

/-- **Order preservation of `IsTargetUp` (used in Lemma 4a(4))**:
    If `k₁ ≤ k₂` then `m₁ ≤ m₂`. -/
theorem isTargetUp_mono {q : Nat} (u : Unit1D K q) (H : K) {k₁ k₂ m₁ m₂ : Fin q}
    (hle : k₁.val ≤ k₂.val) (h1 : IsTargetUp u H k₁ m₁) (h2 : IsTargetUp u H k₂ m₂) :
    m₁.val ≤ m₂.val := by
  apply Classical.byContradiction
  intro hgt
  have hlt : m₂.val < m₁.val := by omega
  have hm2 : m₂.val + 1 < q := by omega
  have hBlock : H < u.a m₂.val hm2 := h2.2.2 hm2
  have hPass : u.a m₂.val hm2 < H := h1.2.1 m₂.val hm2 (Nat.le_trans hle h2.1) hlt
  exact lt_asymm hBlock hPass

/-- **Order preservation of `IsTargetDn` (used in Lemma 4a(4))**:
    If `k₁ ≤ k₂` then `m₁ ≤ m₂`. -/
theorem isTargetDn_mono {q : Nat} (u : Unit1D K q) (H : K) {k₁ k₂ m₁ m₂ : Fin q}
    (hle : k₁.val ≤ k₂.val) (h1 : IsTargetDn u H k₁ m₁) (h2 : IsTargetDn u H k₂ m₂) :
    m₁.val ≤ m₂.val := by
  apply Classical.byContradiction
  intro hgt
  have hlt : m₂.val < m₁.val := by omega
  have hm1 : m₁.val > 0 := by omega
  have hBlock : u.d (m₁.val - 1) (by omega) < H := h1.2.2 hm1
  have hPass : H < u.d (m₁.val - 1) (by omega) :=
    h2.2.1 (m₁.val - 1) (by omega) (by omega) (Nat.lt_of_lt_of_le (by omega) (Nat.le_trans h1.1 hle))
  exact lt_asymm hBlock hPass

-- =====================================================================
-- **Lemma 4a(3): Partial-Relaxation Monotone-Jump Invariance**
-- =====================================================================

/-- Single-step invariant under upward monotone jump:
    If `k ≤ ℓ ≤ m*`, `H ≤ H_fin`, `m* = R_{H_fin}^↑(k)`, and downward flips are disabled at `(ℓ, H)`,
    then ANY single enabled step `ℓ → ℓ'` at `H` MUST be upward, keeps `k ≤ ℓ' ≤ m*`, and keeps
    downward flips disabled at `(ℓ', H)`. -/
theorem step_up_invariant {q : Nat} (u : Unit1D K q) {H H_fin : K} (hH : H ≤ H_fin)
    {k mstar ℓ ℓ' : Fin q}
    (hm : IsTargetUp u H_fin k mstar)
    (hRange : k.val ≤ ℓ.val ∧ ℓ.val ≤ mstar.val)
    (hNoDn : ∀ (hpos : ℓ.val > 0), u.d (ℓ.val - 1) (by omega) < H)
    (hStep : Step1D u H ℓ ℓ') :
    (k.val ≤ ℓ'.val ∧ ℓ'.val ≤ mstar.val) ∧
    (∀ (hpos : ℓ'.val > 0), u.d (ℓ'.val - 1) (by omega) < H) := by
  cases hStep with
  | dn hk hEn =>
    exact False.elim (lt_asymm (hNoDn hk) hEn)
  | up hk hEn =>
    have hlt_m : ℓ.val < mstar.val := by
      apply Classical.byContradiction
      intro hge
      have heq : ℓ.val = mstar.val := by omega
      have hm_lt : mstar.val + 1 < q := by omega
      have hBlock : H_fin < u.a mstar.val hm_lt := hm.2.2 hm_lt
      have hEn' : u.a mstar.val hm_lt < H := by
        have hEqA : u.a ℓ.val hk = u.a mstar.val hm_lt := by
          have : ∀ (n₁ n₂ : Nat) (h : n₁ = n₂) (p1 : n₁ + 1 < q) (p2 : n₂ + 1 < q), u.a n₁ p1 = u.a n₂ p2 := by
            intro n₁ n₂ h _ _; subst h; rfl
          exact this _ _ heq hk hm_lt
        rw [← hEqA]; exact hEn
      exact lt_asymm (lt_of_le_of_lt hH hBlock) hEn'
    refine ⟨⟨by simp; omega, by simp; omega⟩, ?_⟩
    intro _
    have h1 : u.d ℓ.val hk < u.a ℓ.val hk := u.hyst ℓ.val hk
    simpa using lt_trans h1 hEn

/-- Arbitrary partial relaxation at intermediate field `H ≤ H_fin` preserves the upward invariant! -/
theorem partialRelax_up_invariant {q : Nat} (u : Unit1D K q) {H H_fin : K} (hH : H ≤ H_fin)
    {k mstar ℓ ℓ' : Fin q}
    (hm : IsTargetUp u H_fin k mstar)
    (hRange : k.val ≤ ℓ.val ∧ ℓ.val ≤ mstar.val)
    (hNoDn : ∀ (hpos : ℓ.val > 0), u.d (ℓ.val - 1) (by omega) < H)
    (hRel : PartialRelax1D u H ℓ ℓ') :
    (k.val ≤ ℓ'.val ∧ ℓ'.val ≤ mstar.val) ∧
    (∀ (hpos : ℓ'.val > 0), u.d (ℓ'.val - 1) (by omega) < H) := by
  induction hRel with
  | refl _ => exact ⟨hRange, hNoDn⟩
  | step hSt _ ih =>
    have ⟨hR', hD'⟩ := step_up_invariant u hH hm hRange hNoDn hSt
    exact ih hR' hD'

/-- Multi-stage partial-relaxation schedule over an increasing list of fields `Hs`:
    at each field `H ∈ Hs`, the unit performs ANY (zero, partial, or full) enabled relaxation. -/
inductive Schedule1D {q : Nat} (u : Unit1D K q) : List K → Fin q → Fin q → Prop where
  | nil (s : Fin q) : Schedule1D u [] s s
  | cons {H : K} {Hs : List K} {s s₁ s₂ : Fin q} :
      PartialRelax1D u H s s₁ → Schedule1D u Hs s₁ s₂ → Schedule1D u (H :: Hs) s s₂

/-- Helper: a list of fields is strictly increasing starting strictly above `H_prev` and bounded by `H_fin`. -/
def IncFieldsBelow (H_prev H_fin : K) : List K → Prop
  | [] => True
  | H :: Hs => H_prev < H ∧ H ≤ H_fin ∧ IncFieldsBelow H H_fin Hs

/-- **Lemma 4a(3) (Upward Partial-Relaxation Monotone-Jump Invariance)**:
    Let `k` be strictly stable at `H₀`, and let `Hs` be ANY strictly increasing list of
    intermediate fields in `(H₀, H_fin]` with final full relaxation at `H_fin` (resulting in a
    state `s_end` strictly stable at `H_fin`). Then `s_end` is **ALWAYS IDENTICALLY** `mstar`,
    the unique target `R_{H_fin}^↑(k)`! (No threshold monotonicity assumed!) -/
theorem partial_relaxation_monotone_jump_up {q : Nat} (u : Unit1D K q)
    {H₀ H_fin : K} {Hs : List K} {k mstar s_mid s_end : Fin q}
    (hStab0 : isStrictlyStable1D u H₀ k)
    (hLt : H₀ < H_fin)
    (hm : IsTargetUp u H_fin k mstar)
    (hInc : IncFieldsBelow H₀ H_fin Hs)
    (hSched : Schedule1D u Hs k s_mid)
    (hFinalRel : PartialRelax1D u H_fin s_mid s_end)
    (hFinalStab : isStrictlyStable1D u H_fin s_end) :
    s_end = mstar := by
  -- Induction along `Hs` maintains: `k ≤ s ≤ mstar` and `∀ hpos, d(s-1) < H_cur`
  have hMid :
      ∀ (H_cur : K) (L : List K) (s_a s_b : Fin q),
        H_cur ≤ H_fin →
        (k.val ≤ s_a.val ∧ s_a.val ≤ mstar.val) →
        (∀ (hpos : s_a.val > 0), u.d (s_a.val - 1) (by omega) < H_cur) →
        IncFieldsBelow H_cur H_fin L →
        Schedule1D u L s_a s_b →
        (k.val ≤ s_b.val ∧ s_b.val ≤ mstar.val) ∧
        (∀ (hpos : s_b.val > 0), u.d (s_b.val - 1) (by omega) < H_fin) := by
    intro H_cur L
    induction L generalizing H_cur with
    | nil =>
      intro s_a s_b hLe hR hNoDn _ hS
      cases hS
      exact ⟨hR, fun hpos => lt_of_lt_of_le (hNoDn hpos) hLe⟩
    | cons H rest ih =>
      intro s_a s_b _ hR hNoDn hI hS
      rcases hI with ⟨hGt, hLe, hRest⟩
      cases hS with
      | cons hPart hRestSched =>
        have hNoDnH : ∀ (hpos : s_a.val > 0), u.d (s_a.val - 1) (by omega) < H :=
          fun hpos => lt_trans (hNoDn hpos) hGt
        have ⟨hR1, hNoDn1⟩ := partialRelax_up_invariant u hLe hm hR hNoDnH hPart
        exact ih H _ _ hLe hR1 hNoDn1 hRest hRestSched
  have ⟨hR_mid, hNoDn_mid⟩ :=
    hMid H₀ Hs k s_mid (le_of_lt hLt) ⟨Nat.le_refl _, hm.1⟩ hStab0.2 hInc hSched
  have ⟨hR_end, _⟩ :=
    partialRelax_up_invariant u (le_refl H_fin) hm hR_mid hNoDn_mid hFinalRel
  -- Since `s_end ≤ mstar` AND `s_end` is strictly stable at `H_fin`, we cannot have `s_end < mstar`
  apply Fin.ext
  apply Classical.byContradiction
  intro hne
  have hlt : s_end.val < mstar.val := by omega
  have hltq : s_end.val + 1 < q := by omega
  have hBlock : H_fin < u.a s_end.val hltq := hFinalStab.1 hltq
  have hPass : u.a s_end.val hltq < H_fin := hm.2.1 s_end.val hltq hR_end.1 hlt
  exact lt_asymm hBlock hPass

/-- Exact dual: single-step invariant under downward monotone jump. -/
theorem step_dn_invariant {q : Nat} (u : Unit1D K q) {H_fin H : K} (hH : H_fin ≤ H)
    {k mstar ℓ ℓ' : Fin q}
    (hm : IsTargetDn u H_fin k mstar)
    (hRange : mstar.val ≤ ℓ.val ∧ ℓ.val ≤ k.val)
    (hNoUp : ∀ (hlt : ℓ.val + 1 < q), H < u.a ℓ.val hlt)
    (hStep : Step1D u H ℓ ℓ') :
    (mstar.val ≤ ℓ'.val ∧ ℓ'.val ≤ k.val) ∧
    (∀ (hlt : ℓ'.val + 1 < q), H < u.a ℓ'.val hlt) := by
  cases hStep with
  | up hk hEn =>
    exact False.elim (lt_asymm (hNoUp hk) hEn)
  | dn hk hEn =>
    have hgt_m : mstar.val < ℓ.val := by
      apply Classical.byContradiction
      intro hle
      have heq : ℓ.val = mstar.val := by omega
      have hm_pos : mstar.val > 0 := by omega
      have hBlock : u.d (mstar.val - 1) (by omega) < H_fin := hm.2.2 hm_pos
      have hEn' : H < u.d (mstar.val - 1) (by omega) := by
        have hEqD : u.d (ℓ.val - 1) (by omega) = u.d (mstar.val - 1) (by omega) := by
          have : ∀ (n₁ n₂ : Nat) (h : n₁ = n₂) (p1 : n₁ + 1 < q) (p2 : n₂ + 1 < q), u.d n₁ p1 = u.d n₂ p2 := by
            intro n₁ n₂ h _ _; subst h; rfl
          exact this _ _ (by omega) _ _
        rw [← hEqD]; exact hEn
      exact lt_asymm (lt_of_lt_of_le hBlock hH) hEn'
    refine ⟨⟨by simp; omega, by simp; omega⟩, ?_⟩
    intro hlt'
    have h1 : u.d (ℓ.val - 1) (by omega) < u.a (ℓ.val - 1) (by omega) := u.hyst (ℓ.val - 1) (by omega)
    simpa using lt_trans hEn h1

theorem partialRelax_dn_invariant {q : Nat} (u : Unit1D K q) {H_fin H : K} (hH : H_fin ≤ H)
    {k mstar ℓ ℓ' : Fin q}
    (hm : IsTargetDn u H_fin k mstar)
    (hRange : mstar.val ≤ ℓ.val ∧ ℓ.val ≤ k.val)
    (hNoUp : ∀ (hlt : ℓ.val + 1 < q), H < u.a ℓ.val hlt)
    (hRel : PartialRelax1D u H ℓ ℓ') :
    (mstar.val ≤ ℓ'.val ∧ ℓ'.val ≤ k.val) ∧
    (∀ (hlt : ℓ'.val + 1 < q), H < u.a ℓ'.val hlt) := by
  induction hRel with
  | refl _ => exact ⟨hRange, hNoUp⟩
  | step hSt _ ih =>
    have ⟨hR', hU'⟩ := step_dn_invariant u hH hm hRange hNoUp hSt
    exact ih hR' hU'

def DecFieldsAbove (H_prev H_fin : K) : List K → Prop
  | [] => True
  | H :: Hs => H < H_prev ∧ H_fin ≤ H ∧ DecFieldsAbove H H_fin Hs

/-- **Lemma 4a(3) (Downward Partial-Relaxation Monotone-Jump Invariance)**:
    Exact dual for strictly decreasing sequences `H₀ > H₁ > ... > H_fin`. -/
theorem partial_relaxation_monotone_jump_dn {q : Nat} (u : Unit1D K q)
    {H₀ H_fin : K} {Hs : List K} {k mstar s_mid s_end : Fin q}
    (hStab0 : isStrictlyStable1D u H₀ k)
    (hGt : H_fin < H₀)
    (hm : IsTargetDn u H_fin k mstar)
    (hDec : DecFieldsAbove H₀ H_fin Hs)
    (hSched : Schedule1D u Hs k s_mid)
    (hFinalRel : PartialRelax1D u H_fin s_mid s_end)
    (hFinalStab : isStrictlyStable1D u H_fin s_end) :
    s_end = mstar := by
  have hMid :
      ∀ (H_cur : K) (L : List K) (s_a s_b : Fin q),
        H_fin ≤ H_cur →
        (mstar.val ≤ s_a.val ∧ s_a.val ≤ k.val) →
        (∀ (hlt : s_a.val + 1 < q), H_cur < u.a s_a.val hlt) →
        DecFieldsAbove H_cur H_fin L →
        Schedule1D u L s_a s_b →
        (mstar.val ≤ s_b.val ∧ s_b.val ≤ k.val) ∧
        (∀ (hlt : s_b.val + 1 < q), H_fin < u.a s_b.val hlt) := by
    intro H_cur L
    induction L generalizing H_cur with
    | nil =>
      intro s_a s_b hLe hR hNoUp _ hS
      cases hS
      exact ⟨hR, fun hlt => lt_of_le_of_lt hLe (hNoUp hlt)⟩
    | cons H rest ih =>
      intro s_a s_b _ hR hNoUp hD hS
      rcases hD with ⟨hLt, hGe, hRest⟩
      cases hS with
      | cons hPart hRestSched =>
        have hNoUpH : ∀ (hlt : s_a.val + 1 < q), H < u.a s_a.val hlt :=
          fun hlt => lt_trans hLt (hNoUp hlt)
        have ⟨hR1, hNoUp1⟩ := partialRelax_dn_invariant u hGe hm hR hNoUpH hPart
        exact ih H _ _ hGe hR1 hNoUp1 hRest hRestSched
  have ⟨hR_mid, hNoUp_mid⟩ :=
    hMid H₀ Hs k s_mid (le_of_lt hGt) ⟨hm.1, Nat.le_refl _⟩ hStab0.1 hDec hSched
  have ⟨hR_end, _⟩ :=
    partialRelax_dn_invariant u (le_refl H_fin) hm hR_mid hNoUp_mid hFinalRel
  apply Fin.ext
  apply Classical.byContradiction
  intro hne
  have hgt : mstar.val < s_end.val := by omega
  have hpos : s_end.val > 0 := by omega
  have hBlock : u.d (s_end.val - 1) (by omega) < H_fin := hFinalStab.2 hpos
  have hPass : H_fin < u.d (s_end.val - 1) (by omega) :=
    hm.2.1 (s_end.val - 1) (by omega) (by omega) (by omega)
  exact lt_asymm hBlock hPass

/-- **Lemma 4a(4) (1D Order Preservation & Minimal Period `T = 1`)**:
    Any Poincaré map `P : Fin q → Fin q` that is a composition of upward/downward monotone
    segment maps (hence order-preserving on `Fin q`) satisfies `P(x) = x` for every periodic
    state `x` (`T = 1`). -/
theorem oneD_periodic_T1 {q : Nat} (P : Fin q → Fin q)
    (hMono : ∀ {x y : Fin q}, x.val ≤ y.val → (P x).val ≤ (P y).val)
    {x : Fin q} {T : Nat} (hT : T ≥ 1) (hPer : iterate P T x = x) :
    P x = x := by
  exact periodic_monotone_total_fixed
    (R := fun a b : Fin q => a.val ≤ b.val)
    (fun _ => Nat.le_refl _)
    (fun h1 h2 => Nat.le_trans h1 h2)
    (fun h1 h2 => Fin.ext (Nat.le_antisymm h1 h2))
    (fun a b => Nat.le_total a.val b.val)
    hMono hT hPer

end Lemma4a

end MultistateHysterons
