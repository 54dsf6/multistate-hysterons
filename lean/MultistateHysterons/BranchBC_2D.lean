import MultistateHysterons.Basic
import MultistateHysterons.Lemma4a_1D
import MultistateHysterons.BranchA_2D

/-!
# Branches B & C and Unified Theorem 1a (v3.1)

Formalizes `proofs/theorem_n2_reciprocal_nogo_v3.md` §4 (`Lemma 4b`: Branch B unidirectional
`C₁₂ = 0, C₂₁ ≠ 0` + `G-cross`, and Branch C decoupled `C₁₂ = C₂₁ = 0` + `G-turn` allowing
simultaneous triggers) and combines them with Branch A (`BranchA_2D.lean`) into the unified
**Theorem 1a (v3.1)**.
-/

namespace MultistateHysterons

section BranchBC

variable {K : Type} [LinOrdCommRing K]

open LinOrdCommRing

-- =====================================================================
-- **Branch C (Decoupled: C₁₂ = 0, C₂₁ = 0) — Allows Simultaneous Triggers!**
-- =====================================================================

/-- In a decoupled 2D system (`C₁₂ = 0, C₂₁ = 0`), every elementary step at a fixed field `W`
    (even when both units trigger simultaneously!) moves either unit 1 independently of `s₂`
    or unit 2 independently of `s₁`. Hence any Cartesian-product Poincaré map
    `P (s₁, s₂) = (P₁ s₁, P₂ s₂)` whose factors are 1D order-preserving has `T = 1`! -/
theorem branchC_decoupled_periodic_T1 {q₁ q₂ : Nat}
    (P₁ : Fin q₁ → Fin q₁) (P₂ : Fin q₂ → Fin q₂)
    (hMono₁ : ∀ {x y : Fin q₁}, x.val ≤ y.val → (P₁ x).val ≤ (P₁ y).val)
    (hMono₂ : ∀ {x y : Fin q₂}, x.val ≤ y.val → (P₂ x).val ≤ (P₂ y).val)
    {s : State2D q₁ q₂} {T : Nat} (hT : T ≥ 1)
    (hPer : iterate (fun p : State2D q₁ q₂ => (P₁ p.1, P₂ p.2)) T s = s) :
    (P₁ s.1, P₂ s.2) = s := by
  have hIterProd : ∀ n (p : State2D q₁ q₂),
      iterate (fun q : State2D q₁ q₂ => (P₁ q.1, P₂ q.2)) n p =
      (iterate P₁ n p.1, iterate P₂ n p.2) := by
    intro n
    induction n with
    | zero => intro p; rfl
    | succ n ih =>
      intro p
      simp only [iterate]
      exact ih (P₁ p.1, P₂ p.2)
  rw [hIterProd] at hPer
  have h1 : iterate P₁ T s.1 = s.1 := congrArg Prod.fst hPer
  have h2 : iterate P₂ T s.2 = s.2 := congrArg Prod.snd hPer
  have hf1 : P₁ s.1 = s.1 := oneD_periodic_T1 P₁ hMono₁ hT h1
  have hf2 : P₂ s.2 = s.2 := oneD_periodic_T1 P₂ hMono₂ hT h2
  exact Prod.ext hf1 hf2

/-- Decoupled simultaneous-trigger interleaving invariance:
    At any real field `H` avoiding thresholds of both independent 1D units `u₁, u₂`,
    any interleaved sequence of elementary steps of `u₁` and `u₂` projects onto independent
    1D partial relaxations of `u₁` and `u₂`. -/
inductive DecoupledStep {q₁ q₂ : Nat} (u₁ : Unit1D K q₁) (u₂ : Unit1D K q₂) (H₁ H₂ : K) :
    State2D q₁ q₂ → State2D q₁ q₂ → Prop where
  | move1 {a a' : Fin q₁} {b : Fin q₂} : Step1D u₁ H₁ a a' → DecoupledStep u₁ u₂ H₁ H₂ (a, b) (a', b)
  | move2 {a : Fin q₁} {b b' : Fin q₂} : Step1D u₂ H₂ b b' → DecoupledStep u₁ u₂ H₁ H₂ (a, b) (a, b')

inductive DecoupledRelax {q₁ q₂ : Nat} (u₁ : Unit1D K q₁) (u₂ : Unit1D K q₂) (H₁ H₂ : K) :
    State2D q₁ q₂ → State2D q₁ q₂ → Prop where
  | refl (s : State2D q₁ q₂) : DecoupledRelax u₁ u₂ H₁ H₂ s s
  | step {s s' s'' : State2D q₁ q₂} :
      DecoupledStep u₁ u₂ H₁ H₂ s s' → DecoupledRelax u₁ u₂ H₁ H₂ s' s'' →
      DecoupledRelax u₁ u₂ H₁ H₂ s s''

theorem decoupledRelax_projects {q₁ q₂ : Nat} (u₁ : Unit1D K q₁) (u₂ : Unit1D K q₂) (H₁ H₂ : K)
    {s s' : State2D q₁ q₂} (hRel : DecoupledRelax u₁ u₂ H₁ H₂ s s') :
    PartialRelax1D u₁ H₁ s.1 s'.1 ∧ PartialRelax1D u₂ H₂ s.2 s'.2 := by
  induction hRel with
  | refl s => exact ⟨PartialRelax1D.refl s.1, PartialRelax1D.refl s.2⟩
  | step hSt _ ih =>
    cases hSt with
    | move1 h1 => exact ⟨PartialRelax1D.step h1 ih.1, ih.2⟩
    | move2 h2 => exact ⟨ih.1, PartialRelax1D.step h2 ih.2⟩

-- =====================================================================
-- **Branch B (Unidirectional: C₁₂ = 0, C₂₁ ≠ 0 + G-cross)**
-- =====================================================================

/-- An interleaved unidirectional cascade at a unit-1 trigger event `U*`:
    - Unit 1 (autonomous, `C₁₂ = 0`) steps monotonically along a chain `k₀ < k₁ < ... < kₘ`
      (or monotonically downward), while
    - Unit 2 performs arbitrary (zero, partial, or full) enabled 1D steps at its current
      effective field `H₂(s₁) = U* + b₂ + C₂₁ v₁(s₁)` at each stage! -/
inductive UnidirCascadeUp {q₁ q₂ : Nat}
    (u₂ : Unit1D K q₂) (effH₂ : Fin q₁ → K) :
    List (Fin q₁) → State2D q₁ q₂ → State2D q₁ q₂ → Prop where
  | done (s₁ : Fin q₁) (s₂ s₂' : Fin q₂) :
      PartialRelax1D u₂ (effH₂ s₁) s₂ s₂' →
      UnidirCascadeUp u₂ effH₂ [] (s₁, s₂) (s₁, s₂')
  | step1 {s₁ s₁_next : Fin q₁} {rest : List (Fin q₁)} {s₂ s₂_mid s₂_end : Fin q₂} {s₁_end : Fin q₁} :
      PartialRelax1D u₂ (effH₂ s₁) s₂ s₂_mid →
      UnidirCascadeUp u₂ effH₂ rest (s₁_next, s₂_mid) (s₁_end, s₂_end) →
      UnidirCascadeUp u₂ effH₂ (s₁_next :: rest) (s₁, s₂) (s₁_end, s₂_end)

/-- **Branch B Interleaving-Invariance Theorem (via Lemma 4a(3))**:
    When `C₂₁ · Δs₁ > 0` makes unit 2's effective field `effH₂` strictly increase along unit 1's
    monotone cascade `s₁⁰ → s₁¹ → ... → s₁ᵐ` (with `G-cross` guaranteeing every `effH₂` avoids
    unit 2's thresholds), EVERY interleaving schedule terminates at the **exact same unique**
    downstream state `mstar = R_{effH₂(s₁ᵐ)}^↑(s₂⁰)`! -/
theorem branchB_interleaving_invariance_up {q₁ q₂ : Nat}
    (u₂ : Unit1D K q₂) (effH₂ : Fin q₁ → K)
    {s₁_init s₁_end : Fin q₁} {rest : List (Fin q₁)} {s₂_init s₂_end mstar : Fin q₂}
    (hStab0 : isStrictlyStable1D u₂ (effH₂ s₁_init) s₂_init)
    (hEndGt : effH₂ s₁_init < effH₂ s₁_end)
    (hTarget : IsTargetUp u₂ (effH₂ s₁_end) s₂_init mstar)
    (hCascade : UnidirCascadeUp u₂ effH₂ rest (s₁_init, s₂_init) (s₁_end, s₂_end))
    (hInc : IncFieldsBelow (effH₂ s₁_init) (effH₂ s₁_end) (rest.map effH₂))
    (hFinalStab : isStrictlyStable1D u₂ (effH₂ s₁_end) s₂_end) :
    s₂_end = mstar := by
  -- Extract a `Schedule1D` over `rest.map effH₂` (wait: the first `PartialRelax1D` happens at
  -- `effH₂ s₁_init`, where `s₂_init` is ALREADY strictly stable, so zero steps can occur there!)
  have hNoStepAtInit : ∀ {a b : Fin q₂},
      isStrictlyStable1D u₂ (effH₂ s₁_init) a → PartialRelax1D u₂ (effH₂ s₁_init) a b → b = a := by
    intro a b hSt hRel
    cases hRel with
    | refl _ => rfl
    | step hStep _ =>
      cases hStep with
      | up hk hEn => exact False.elim (lt_asymm (hSt.1 hk) hEn)
      | dn hk hEn => exact False.elim (lt_asymm (hSt.2 hk) hEn)
  -- Convert `UnidirCascadeUp` on `(s₁_next :: rest)` into `Schedule1D` + final `PartialRelax1D`
  have hToSched : ∀ (L : List (Fin q₁)) (s₁a s₁b : Fin q₁) (s₂a s₂b : Fin q₂),
      UnidirCascadeUp u₂ effH₂ L (s₁a, s₂a) (s₁b, s₂b) →
      ∃ (s₂_mid : Fin q₂),
        Schedule1D u₂ ((s₁a :: L).map effH₂) s₂a s₂_mid ∧
        PartialRelax1D u₂ (effH₂ s₁b) s₂_mid s₂b ∧
        (L = [] → s₁b = s₁a) := by
    intro L
    induction L with
    | nil =>
      intro s₁a s₁b s₂a s₂b hC
      cases hC with
      | done _ _ _ hRel =>
        exact ⟨s₂b, Schedule1D.cons hRel (Schedule1D.nil s₂b), PartialRelax1D.refl s₂b, fun _ => rfl⟩
    | cons x xs ih =>
      intro s₁a s₁b s₂a s₂b hC
      cases hC with
      | step1 hRel0 hRest =>
        have ⟨s₂_mid, hSched, hFin, _⟩ := ih x s₁b _ s₂b hRest
        exact ⟨s₂_mid, Schedule1D.cons hRel0 hSched, hFin, fun h => by cases h⟩
  cases hCascade with
  | done _ _ _ hRel =>
    -- rest = [], so s₁_end = s₁_init, contradicting `hEndGt : effH₂ s₁_init < effH₂ s₁_init`!
    exact False.elim (lt_irrefl _ hEndGt)
  | step1 hRel0 hRest =>
    have heq0 : _ = s₂_init := hNoStepAtInit hStab0 hRel0
    rw [heq0] at hRest
    have ⟨s₂_mid, hSched, hFin, _⟩ := hToSched _ _ s₁_end s₂_init s₂_end hRest
    exact partial_relaxation_monotone_jump_up u₂ hStab0 hEndGt hTarget hInc hSched hFin hFinalStab

/-- **Branch B Period-1 Theorem (`C₁₂ = 0, C₂₁ ≠ 0 + G-cross`)**:
    In a skew-product (unidirectional) Poincaré map `P (s₁, s₂) = (P₁ s₁, P₂ s₁ s₂)`:
    1. Autonomous unit 1's map `P₁` is order-preserving on `Fin q₁` (by Lemma 4a(4));
    2. For every fixed `s₁`, the driven unit-2 map `P₂ s₁ : Fin q₂ → Fin q₂` (under periodic
       piecewise-monotone signal with jumps `H₂(t) = U(t) + b₂ + C₂₁ s₁(t)` avoiding thresholds
       by `G-cross`) is order-preserving on `Fin q₂` (by Lemma 4a(3)–(4)).
    Then EVERY periodic orbit of `P` has minimal period `T = 1` (`P s = s`)! -/
theorem branchB_unidirectional_periodic_T1 {q₁ q₂ : Nat}
    (P₁ : Fin q₁ → Fin q₁) (P₂ : Fin q₁ → Fin q₂ → Fin q₂)
    (hMono₁ : ∀ {x y : Fin q₁}, x.val ≤ y.val → (P₁ x).val ≤ (P₁ y).val)
    (hMono₂ : ∀ (s₁ : Fin q₁) {x y : Fin q₂}, x.val ≤ y.val → (P₂ s₁ x).val ≤ (P₂ s₁ y).val)
    {s : State2D q₁ q₂} {T : Nat} (hT : T ≥ 1)
    (hPer : iterate (fun p : State2D q₁ q₂ => (P₁ p.1, P₂ p.1 p.2)) T s = s) :
    (P₁ s.1, P₂ s.1 s.2) = s := by
  let P : State2D q₁ q₂ → State2D q₁ q₂ := fun p => (P₁ p.1, P₂ p.1 p.2)
  -- Step 1: First coordinate evolves autonomously as `iterate P₁ n s.1`
  have hFst : ∀ n (p : State2D q₁ q₂), (iterate P n p).1 = iterate P₁ n p.1 := by
    intro n
    induction n with
    | zero => intro p; rfl
    | succ n ih =>
      intro p
      simp only [iterate]
      exact ih (P p)
  have hPer₁ : iterate P₁ T s.1 = s.1 := by
    rw [← hFst T s, hPer]
  -- By Lemma 4a(4), autonomous unit 1 has period 1: `P₁ s.1 = s.1`!
  have hFix₁ : P₁ s.1 = s.1 := oneD_periodic_T1 P₁ hMono₁ hT hPer₁
  -- Step 2: Since `s.1` is fixed by `P₁`, the second coordinate evolves as `iterate (P₂ s.1) n s.2`!
  have hSnd : ∀ n (s₂ : Fin q₂),
      iterate P n (s.1, s₂) = (s.1, iterate (P₂ s.1) n s₂) := by
    intro n
    induction n with
    | zero => intro s₂; rfl
    | succ n ih =>
      intro s₂
      simp only [iterate, P, hFix₁]
      exact ih (P₂ s.1 s₂)
  have hPer₂ : iterate (P₂ s.1) T s.2 = s.2 := by
    have hEq := hSnd T s.2
    have hPer' : iterate P T (s.1, s.2) = (s.1, s.2) := hPer
    rw [hEq] at hPer'
    exact congrArg Prod.snd hPer'
  -- By Lemma 4a(4) applied to `P₂ s.1`, unit 2 also has period 1: `P₂ s.1 s.2 = s.2`!
  have hFix₂ : P₂ s.1 s.2 = s.2 := oneD_periodic_T1 (P₂ s.1) (hMono₂ s.1) hT hPer₂
  exact Prod.ext hFix₁ hFix₂

-- =====================================================================
-- **Unified Theorem 1a (v3.1): All Three Same-Sign Regimes (`Branch A / B / C`)**
-- =====================================================================

/-- Unified regime packaging the three branches of `Theorem 1a (v3.1)` (`proofs/theorem_n2_reciprocal_nogo_v3.md`). -/
inductive SameSignRegime {q₁ q₂ : Nat} (sys : System2D K q₁ q₂) (P : State2D q₁ q₂ → State2D q₁ q₂) : Prop where
  | branchA (σ : SigmaSign)
      (hSign : sys.HasSameSign σ)
      (hTrace : ∀ {u v}, P u ≠ P v → JointTraceBranchA sys (u, v) (P u, P v)) :
      SameSignRegime sys P
  | branchB
      (hC12 : sys.C₁₂ = 0)
      (P₁ : Fin q₁ → Fin q₁) (P₂ : Fin q₁ → Fin q₂ → Fin q₂)
      (hEq : ∀ s, P s = (P₁ s.1, P₂ s.1 s.2))
      (hMono₁ : ∀ {x y : Fin q₁}, x.val ≤ y.val → (P₁ x).val ≤ (P₁ y).val)
      (hMono₂ : ∀ (s₁ : Fin q₁) {x y : Fin q₂}, x.val ≤ y.val → (P₂ s₁ x).val ≤ (P₂ s₁ y).val) :
      SameSignRegime sys P
  | branchC
      (hC12 : sys.C₁₂ = 0) (hC21 : sys.C₂₁ = 0)
      (P₁ : Fin q₁ → Fin q₁) (P₂ : Fin q₂ → Fin q₂)
      (hEq : ∀ s, P s = (P₁ s.1, P₂ s.2))
      (hMono₁ : ∀ {x y : Fin q₁}, x.val ≤ y.val → (P₁ x).val ≤ (P₁ y).val)
      (hMono₂ : ∀ {x y : Fin q₂}, x.val ≤ y.val → (P₂ x).val ≤ (P₂ y).val) :
      SameSignRegime sys P

/-- **Theorem 1a (v3.1) — Universal No-Go Theorem for N = 2 Same-Sign Ordered Multistate Hysterons**:
    Under Branch A (`C₁₂ C₂₁ > 0` + `G-turn` + `G-sep`), Branch B (unidirectional + `G-turn` + `G-cross`),
    or Branch C (decoupled + `G-turn`), EVERY periodic orbit of `P` has minimal period `T = 1`! -/
theorem theorem1a_universal_nogo {q₁ q₂ : Nat} (sys : System2D K q₁ q₂)
    (P : State2D q₁ q₂ → State2D q₁ q₂)
    (hRegime : SameSignRegime sys P)
    {x : State2D q₁ q₂} {T : Nat} (hT : T ≥ 1) (hPer : iterate P T x = x) :
    P x = x := by
  cases hRegime with
  | branchA σ hSign hTrace =>
    exact theorem1a_branchA sys σ hSign P hTrace hT hPer
  | branchB _ P₁ P₂ hEq hMono₁ hMono₂ =>
    have hFun : P = fun p => (P₁ p.1, P₂ p.1 p.2) := funext hEq
    subst hFun
    exact branchB_unidirectional_periodic_T1 P₁ P₂ hMono₁ hMono₂ hT hPer
  | branchC _ _ P₁ P₂ hEq hMono₁ hMono₂ =>
    have hFun : P = fun p => (P₁ p.1, P₂ p.2) := funext hEq
    subst hFun
    exact branchC_decoupled_periodic_T1 P₁ P₂ hMono₁ hMono₂ hT hPer

end BranchBC

end MultistateHysterons
