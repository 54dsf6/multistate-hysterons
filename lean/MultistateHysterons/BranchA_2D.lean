import MultistateHysterons.Basic

/-!
# Branch A of Theorem 1a (v3.1): Nonzero Same-Sign 2D Ordered Multistate No-Go (`C₁₂ C₂₁ > 0`)

Formalizes `proofs/theorem_n2_reciprocal_nogo_v3.md` §3 (`Lemmas 1, 2, 3`, `Corollary 1`,
and `Theorem 1a — Branch A`) under `MODEL_SPEC.md` v1.2 unified symbolic one-sided field
semantics `(W, D)` over any `LinOrdCommRing K`:

1. **Dual Partial Orders `leSigma` (`≤_σ`) and `leOppSigma` (`≤_{-σ}`)** on `Fin q₁ × Fin q₂`
   for `σ ∈ {+1, -1}` (`SigmaSign`), with `σ C₁₂ > 0` and `σ C₂₁ > 0`.
2. **Lemma 1 (Stable Barrier Invariance at Symbolic Field `W`)**:
   - `stable_barrier_step_le` & `stable_barrier_avalanche_le`: if `y` is stable at `W` and
     `z ≤_σ y`, then every enabled elementary transition `z → z'` at `W` (and hence any
     finite avalanche from `z` at `W`) satisfies `z' ≤_σ y`!
   - `stable_barrier_step_ge` & `stable_barrier_avalanche_ge`: exact dual for `y ≤_σ z`!
3. **Corollary 1 (Flow & Poincaré Map Monotonicity)**:
   - Along any valid finite sequence of disjoint-trigger one-sided events `(W, D)` where the
     non-triggering trajectory is stable at `W`, `≤_σ` is preserved at every step.
4. **Lemma 2 (Antichain Duality)**:
   - Any periodic orbit of a `≤_σ`-monotone map `P` is a `≤_σ`-antichain; in 2D, any two
     distinct `≤_σ`-incomparable states are strictly comparable under `≤_{-σ}`.
5. **Lemma 3 (2D Quadrant-Crossing Obstruction) & Branch A Theorem (`T = 1`)**:
   - If `T ≥ 2`, there exist `u, v` on the periodic orbit with `u <_{-σ} v` and `P(v) <_{-σ} P(u)`.
   - Expanding the cycle into elementary single-unit flips where at each event one trajectory
     steps while the other is a stable barrier at `W`, the first flip leaving Strict Quadrant I
     MUST land in Closed Quadrant II (`v ≤_σ u`) or Closed Quadrant IV (`u ≤_σ v`), after which
     Lemma 1 + flow monotonicity preserves `≤_σ`-comparability to the end of the cycle,
     contradicting `P(v) <_{-σ} P(u)`! Hence **`P(x) = x` (`T = 1`)**!
-/

namespace MultistateHysterons

section BranchA

variable {K : Type} [LinOrdCommRing K]

open LinOrdCommRing

/-- Sign `σ ∈ {+1, -1}` of the same-sign coupling regime (`σ C₁₂ > 0, σ C₂₁ > 0`). -/
inductive SigmaSign where
  | pos : SigmaSign  -- C₁₂ > 0, C₂₁ > 0 (ferromagnetic / cooperative)
  | neg : SigmaSign  -- C₁₂ < 0, C₂₁ < 0 (antiferromagnetic / competitive)
  deriving DecidableEq, Repr

/-- Two-unit ordered multistate hysteron system (`MODEL_SPEC.md` v1.2 §1). -/
structure System2D (K : Type) [LinOrdCommRing K] (q₁ q₂ : Nat) where
  v₁ : Fin q₁ → K
  v₂ : Fin q₂ → K
  v₁_strictMono : ∀ {i j : Fin q₁}, i.val < j.val → v₁ i < v₁ j
  v₂_strictMono : ∀ {i j : Fin q₂}, i.val < j.val → v₂ i < v₂ j
  b₁ : K
  b₂ : K
  C₁₂ : K
  C₂₁ : K
  a₁ : (k : Nat) → k + 1 < q₁ → K
  d₁ : (k : Nat) → k + 1 < q₁ → K
  a₂ : (k : Nat) → k + 1 < q₂ → K
  d₂ : (k : Nat) → k + 1 < q₂ → K
  hyst₁ : ∀ k hk, d₁ k hk < a₁ k hk
  hyst₂ : ∀ k hk, d₂ k hk < a₂ k hk

abbrev State2D (q₁ q₂ : Nat) := Fin q₁ × Fin q₂

namespace System2D

variable {q₁ q₂ : Nat} (sys : System2D K q₁ q₂)

/-- Monotonicity of `v₁` and `v₂` under `≤`. -/
theorem v₁_mono {i j : Fin q₁} (h : i.val ≤ j.val) : sys.v₁ i ≤ sys.v₁ j := by
  by_cases heq : i.val = j.val
  · have : i = j := Fin.ext heq; subst this; exact le_refl _
  · exact le_of_lt (sys.v₁_strictMono (by omega))

theorem v₂_mono {i j : Fin q₂} (h : i.val ≤ j.val) : sys.v₂ i ≤ sys.v₂ j := by
  by_cases heq : i.val = j.val
  · have : i = j := Fin.ext heq; subst this; exact le_refl _
  · exact le_of_lt (sys.v₂_strictMono (by omega))

/-- External switching thresholds (`MODEL_SPEC.md` §1.3):
    `U₁^↑(s) = a₁(k₁) - b₁ - C₁₂ v₂(k₂)`, etc. -/
def UUp₁ (s : State2D q₁ q₂) (hk : s.1.val + 1 < q₁) : K :=
  sys.a₁ s.1.val hk - sys.b₁ - sys.C₁₂ * sys.v₂ s.2

def UDn₁ (s : State2D q₁ q₂) (hk : s.1.val > 0) : K :=
  sys.d₁ (s.1.val - 1) (by omega) - sys.b₁ - sys.C₁₂ * sys.v₂ s.2

def UUp₂ (s : State2D q₁ q₂) (hk : s.2.val + 1 < q₂) : K :=
  sys.a₂ s.2.val hk - sys.b₂ - sys.C₂₁ * sys.v₁ s.1

def UDn₂ (s : State2D q₁ q₂) (hk : s.2.val > 0) : K :=
  sys.d₂ (s.2.val - 1) (by omega) - sys.b₂ - sys.C₂₁ * sys.v₁ s.1

/-- State `y` is stable at symbolic one-sided field `W = (U*, dir)` (`MODEL_SPEC.md` §4.1):
    no legal transition of `y` is enabled at `W` (equivalently `W < U^↑` and `U^↓ < W`). -/
def isStableAtW (W : SymField K) (y : State2D q₁ q₂) : Prop :=
  (∀ hk : y.1.val + 1 < q₁, symLt W (sys.UUp₁ y hk)) ∧
  (∀ hk : y.1.val > 0,      ltSym (sys.UDn₁ y hk) W) ∧
  (∀ hk : y.2.val + 1 < q₂, symLt W (sys.UUp₂ y hk)) ∧
  (∀ hk : y.2.val > 0,      ltSym (sys.UDn₂ y hk) W)

/-- Elementary nearest-neighbor transition `z → z'` enabled at symbolic field `W`. -/
inductive EnabledStepW (W : SymField K) : State2D q₁ q₂ → State2D q₁ q₂ → Prop where
  | up1 (z : State2D q₁ q₂) (hk : z.1.val + 1 < q₁) (hEn : ltSym (sys.UUp₁ z hk) W) :
      EnabledStepW W z (⟨z.1.val + 1, hk⟩, z.2)
  | dn1 (z : State2D q₁ q₂) (hk : z.1.val > 0) (hEn : symLt W (sys.UDn₁ z hk)) :
      EnabledStepW W z (⟨z.1.val - 1, by omega⟩, z.2)
  | up2 (z : State2D q₁ q₂) (hk : z.2.val + 1 < q₂) (hEn : ltSym (sys.UUp₂ z hk) W) :
      EnabledStepW W z (z.1, ⟨z.2.val + 1, hk⟩)
  | dn2 (z : State2D q₁ q₂) (hk : z.2.val > 0) (hEn : symLt W (sys.UDn₂ z hk)) :
      EnabledStepW W z (z.1, ⟨z.2.val - 1, by omega⟩)

/-- Multi-step finite avalanche at symbolic field `W`. -/
inductive AvalancheW (W : SymField K) : State2D q₁ q₂ → State2D q₁ q₂ → Prop where
  | refl (z : State2D q₁ q₂) : AvalancheW W z z
  | step {z z' z'' : State2D q₁ q₂} :
      sys.EnabledStepW W z z' → AvalancheW W z' z'' → AvalancheW W z z''

/-- Same-sign coupling predicate for sign `σ`. -/
def HasSameSign (σ : SigmaSign) : Prop :=
  match σ with
  | .pos => (0 : K) < sys.C₁₂ ∧ (0 : K) < sys.C₂₁
  | .neg => sys.C₁₂ < (0 : K) ∧ sys.C₂₁ < (0 : K)

end System2D

-- =====================================================================
-- Dual Partial Orders `≤_σ` and `≤_{-σ}` on `State2D q₁ q₂`
-- =====================================================================

/-- Primary partial order `x ≤_σ y`:
    - `σ = pos`: `x₁ ≤ y₁ ∧ x₂ ≤ y₂`
    - `σ = neg`: `x₁ ≤ y₁ ∧ y₂ ≤ x₂` -/
def leSigma {q₁ q₂ : Nat} (σ : SigmaSign) (x y : State2D q₁ q₂) : Prop :=
  match σ with
  | .pos => x.1.val ≤ y.1.val ∧ x.2.val ≤ y.2.val
  | .neg => x.1.val ≤ y.1.val ∧ y.2.val ≤ x.2.val

/-- Dual (transverse) partial order `x ≤_{-σ} y`:
    - `σ = pos`: `x₁ ≤ y₁ ∧ y₂ ≤ x₂`
    - `σ = neg`: `x₁ ≤ y₁ ∧ x₂ ≤ y₂` -/
def leOppSigma {q₁ q₂ : Nat} (σ : SigmaSign) (x y : State2D q₁ q₂) : Prop :=
  match σ with
  | .pos => x.1.val ≤ y.1.val ∧ y.2.val ≤ x.2.val
  | .neg => x.1.val ≤ y.1.val ∧ x.2.val ≤ y.2.val

/-- Strict transverse order `x <_{-σ} y` (Strict Quadrant I for `v - u`):
    both coordinates strictly separated with opposite `σ`-weighted signs! -/
def ltOppStrict {q₁ q₂ : Nat} (σ : SigmaSign) (x y : State2D q₁ q₂) : Prop :=
  match σ with
  | .pos => x.1.val < y.1.val ∧ y.2.val < x.2.val
  | .neg => x.1.val < y.1.val ∧ x.2.val < y.2.val

theorem leSigma_refl {q₁ q₂ : Nat} (σ : SigmaSign) (x : State2D q₁ q₂) : leSigma σ x x := by
  cases σ <;> exact ⟨Nat.le_refl _, Nat.le_refl _⟩

theorem leSigma_trans {q₁ q₂ : Nat} (σ : SigmaSign) {x y z : State2D q₁ q₂}
    (h1 : leSigma σ x y) (h2 : leSigma σ y z) : leSigma σ x z := by
  cases σ
  · exact ⟨Nat.le_trans h1.1 h2.1, Nat.le_trans h1.2 h2.2⟩
  · exact ⟨Nat.le_trans h1.1 h2.1, Nat.le_trans h2.2 h1.2⟩

theorem leSigma_antisymm {q₁ q₂ : Nat} (σ : SigmaSign) {x y : State2D q₁ q₂}
    (h1 : leSigma σ x y) (h2 : leSigma σ y x) : x = y := by
  cases x; cases y
  cases σ
  · exact Prod.ext (Fin.ext (Nat.le_antisymm h1.1 h2.1)) (Fin.ext (Nat.le_antisymm h1.2 h2.2))
  · exact Prod.ext (Fin.ext (Nat.le_antisymm h1.1 h2.1)) (Fin.ext (Nat.le_antisymm h2.2 h1.2))

theorem leOppSigma_refl {q₁ q₂ : Nat} (σ : SigmaSign) (x : State2D q₁ q₂) : leOppSigma σ x x := by
  cases σ <;> exact ⟨Nat.le_refl _, Nat.le_refl _⟩

theorem leOppSigma_trans {q₁ q₂ : Nat} (σ : SigmaSign) {x y z : State2D q₁ q₂}
    (h1 : leOppSigma σ x y) (h2 : leOppSigma σ y z) : leOppSigma σ x z := by
  cases σ
  · exact ⟨Nat.le_trans h1.1 h2.1, Nat.le_trans h2.2 h1.2⟩
  · exact ⟨Nat.le_trans h1.1 h2.1, Nat.le_trans h1.2 h2.2⟩

theorem leOppSigma_antisymm {q₁ q₂ : Nat} (σ : SigmaSign) {x y : State2D q₁ q₂}
    (h1 : leOppSigma σ x y) (h2 : leOppSigma σ y x) : x = y := by
  cases x; cases y
  cases σ
  · exact Prod.ext (Fin.ext (Nat.le_antisymm h1.1 h2.1)) (Fin.ext (Nat.le_antisymm h2.2 h1.2))
  · exact Prod.ext (Fin.ext (Nat.le_antisymm h1.1 h2.1)) (Fin.ext (Nat.le_antisymm h1.2 h2.2))

/-- **2D Antichain Duality (Lemma 2 core)**:
    Two states `x, y` are `≤_σ`-incomparable (`¬ leSigma σ x y ∧ ¬ leSigma σ y x`) iff they
    are strictly comparable under `ltOppStrict σ` (`x <_{-σ} y ∨ y <_{-σ} x`)! -/
theorem incomparable_iff_ltOppStrict {q₁ q₂ : Nat} (σ : SigmaSign) (x y : State2D q₁ q₂) :
    (¬ leSigma σ x y ∧ ¬ leSigma σ y x) ↔ (ltOppStrict σ x y ∨ ltOppStrict σ y x) := by
  cases σ <;> simp only [leSigma, ltOppStrict] <;> constructor <;> intro h <;> omega

-- =====================================================================
-- **Lemma 1: Stable Barrier Invariance at Symbolic Field `W`**
-- =====================================================================

omit [LinOrdCommRing K] in
private theorem fn_eq_of_val_eq {q : Nat} (f : (k : Nat) → k + 1 < q → K)
    {n₁ n₂ : Nat} (h : n₁ = n₂) (p1 : n₁ + 1 < q) (p2 : n₂ + 1 < q) :
    f n₁ p1 = f n₂ p2 := by
  subst h; rfl

/-- **Lemma 1(1) (Single Step, `z ≤_σ y`)**:
    Under same-sign coupling `HasSameSign σ`, if `y` is stable at symbolic field `W` and
    `z ≤_σ y`, then ANY enabled elementary transition `z → z'` at `W` satisfies `z' ≤_σ y`. -/
theorem stable_barrier_step_le {q₁ q₂ : Nat} (sys : System2D K q₁ q₂) (σ : SigmaSign)
    (hSign : sys.HasSameSign σ) (W : SymField K) {z z' y : State2D q₁ q₂}
    (hStab : sys.isStableAtW W y) (hle : leSigma σ z y) (hStep : sys.EnabledStepW W z z') :
    leSigma σ z' y := by
  cases hStep with
  | up1 hk hEn =>
    cases σ with
    | pos =>
      rcases hle with ⟨h1, h2⟩
      by_cases heq : z.1.val = y.1.val
      · -- z₁ = y₁, z₂ ≤ y₂, C₁₂ > 0 => UUp₁ y ≤ UUp₁ z => symLt W (UUp₁ z) contradicts ltSym (UUp₁ z) W!
        have hyk : y.1.val + 1 < q₁ := by omega
        have hEqA : sys.a₁ z.1.val hk = sys.a₁ y.1.val hyk := fn_eq_of_val_eq sys.a₁ heq hk hyk
        have hC : (0 : K) ≤ sys.C₁₂ := le_of_lt hSign.1
        have hv : sys.v₂ z.2 ≤ sys.v₂ y.2 := sys.v₂_mono h2
        have hMul : sys.C₁₂ * sys.v₂ z.2 ≤ sys.C₁₂ * sys.v₂ y.2 := mul_le_mul_of_nonneg_left hv hC
        have hU : sys.UUp₁ y hyk ≤ sys.UUp₁ z hk := by
          unfold System2D.UUp₁
          rw [hEqA]
          exact sub_le_sub_left hMul (sys.a₁ y.1.val hyk - sys.b₁)
        have hStabZ : symLt W (sys.UUp₁ z hk) := symLt_of_symLt_of_le (hStab.1 hyk) hU
        exact False.elim ((ltSym_iff_not_symLt _ _).mp hEn hStabZ)
      · exact ⟨by simp; omega, h2⟩
    | neg =>
      rcases hle with ⟨h1, h2⟩
      by_cases heq : z.1.val = y.1.val
      · -- z₁ = y₁, y₂ ≤ z₂, C₁₂ < 0 => C₁₂ v₂(z₂) ≤ C₁₂ v₂(y₂) => UUp₁ y ≤ UUp₁ z!
        have hyk : y.1.val + 1 < q₁ := by omega
        have hEqA : sys.a₁ z.1.val hk = sys.a₁ y.1.val hyk := fn_eq_of_val_eq sys.a₁ heq hk hyk
        have hC : sys.C₁₂ ≤ (0 : K) := le_of_lt hSign.1
        have hv : sys.v₂ y.2 ≤ sys.v₂ z.2 := sys.v₂_mono h2
        have hMul : sys.C₁₂ * sys.v₂ z.2 ≤ sys.C₁₂ * sys.v₂ y.2 := mul_le_mul_of_nonpos_left hv hC
        have hU : sys.UUp₁ y hyk ≤ sys.UUp₁ z hk := by
          unfold System2D.UUp₁
          rw [hEqA]
          exact sub_le_sub_left hMul (sys.a₁ y.1.val hyk - sys.b₁)
        have hStabZ : symLt W (sys.UUp₁ z hk) := symLt_of_symLt_of_le (hStab.1 hyk) hU
        exact False.elim ((ltSym_iff_not_symLt _ _).mp hEn hStabZ)
      · exact ⟨by simp; omega, h2⟩
  | dn1 hk _ =>
    cases σ <;> exact ⟨by simp; have := hle.1; omega, hle.2⟩
  | up2 hk hEn =>
    cases σ with
    | pos =>
      rcases hle with ⟨h1, h2⟩
      by_cases heq : z.2.val = y.2.val
      · have hyk : y.2.val + 1 < q₂ := by omega
        have hEqA : sys.a₂ z.2.val hk = sys.a₂ y.2.val hyk := fn_eq_of_val_eq sys.a₂ heq hk hyk
        have hC : (0 : K) ≤ sys.C₂₁ := le_of_lt hSign.2
        have hv : sys.v₁ z.1 ≤ sys.v₁ y.1 := sys.v₁_mono h1
        have hMul : sys.C₂₁ * sys.v₁ z.1 ≤ sys.C₂₁ * sys.v₁ y.1 := mul_le_mul_of_nonneg_left hv hC
        have hU : sys.UUp₂ y hyk ≤ sys.UUp₂ z hk := by
          unfold System2D.UUp₂
          rw [hEqA]
          exact sub_le_sub_left hMul (sys.a₂ y.2.val hyk - sys.b₂)
        have hStabZ : symLt W (sys.UUp₂ z hk) := symLt_of_symLt_of_le (hStab.2.2.1 hyk) hU
        exact False.elim ((ltSym_iff_not_symLt _ _).mp hEn hStabZ)
      · exact ⟨h1, by simp; omega⟩
    | neg =>
      -- σ = neg: leSigma means z₁ ≤ y₁ ∧ y₂ ≤ z₂; increasing z₂ preserves y₂ ≤ z₂ + 1 trivially!
      exact ⟨hle.1, by simp; have := hle.2; omega⟩
  | dn2 hk hEn =>
    cases σ with
    | pos =>
      -- σ = pos: leSigma means z₁ ≤ y₁ ∧ z₂ ≤ y₂; decreasing z₂ preserves z₂ - 1 ≤ y₂ trivially!
      exact ⟨hle.1, by simp; have := hle.2; omega⟩
    | neg =>
      rcases hle with ⟨h1, h2⟩
      by_cases heq : z.2.val = y.2.val
      · -- z₂ = y₂, z₁ ≤ y₁, C₂₁ < 0 => C₂₁ v₁(y₁) ≤ C₂₁ v₁(z₁) => UDn₂ z ≤ UDn₂ y => ltSym (UDn₂ z) W!
        have hyk : y.2.val > 0 := by omega
        have hEqD : sys.d₂ (z.2.val - 1) (by omega) = sys.d₂ (y.2.val - 1) (by omega) :=
          fn_eq_of_val_eq sys.d₂ (by omega) _ _
        have hC : sys.C₂₁ ≤ (0 : K) := le_of_lt hSign.2
        have hv : sys.v₁ z.1 ≤ sys.v₁ y.1 := sys.v₁_mono h1
        have hMul : sys.C₂₁ * sys.v₁ y.1 ≤ sys.C₂₁ * sys.v₁ z.1 := mul_le_mul_of_nonpos_left hv hC
        have hU : sys.UDn₂ z hk ≤ sys.UDn₂ y hyk := by
          unfold System2D.UDn₂
          rw [hEqD]
          exact sub_le_sub_left hMul (sys.d₂ (y.2.val - 1) (by omega) - sys.b₂)
        have hStabZ : ltSym (sys.UDn₂ z hk) W := ltSym_of_le_of_ltSym hU (hStab.2.2.2 hyk)
        exact False.elim ((symLt_iff_not_ltSym _ _).mp hEn hStabZ)
      · exact ⟨h1, by simp; omega⟩

/-- **Lemma 1(2) (Single Step, Dual `y ≤_σ z`)**:
    Under same-sign coupling `HasSameSign σ`, if `y` is stable at symbolic field `W` and
    `y ≤_σ z`, then ANY enabled elementary transition `z → z'` at `W` satisfies `y ≤_σ z'`. -/
theorem stable_barrier_step_ge {q₁ q₂ : Nat} (sys : System2D K q₁ q₂) (σ : SigmaSign)
    (hSign : sys.HasSameSign σ) (W : SymField K) {z z' y : State2D q₁ q₂}
    (hStab : sys.isStableAtW W y) (hge : leSigma σ y z) (hStep : sys.EnabledStepW W z z') :
    leSigma σ y z' := by
  cases hStep with
  | up1 _ _ =>
    cases σ <;> exact ⟨by simp; have := hge.1; omega, hge.2⟩
  | dn1 hk hEn =>
    cases σ with
    | pos =>
      rcases hge with ⟨h1, h2⟩
      by_cases heq : z.1.val = y.1.val
      · have hyk : y.1.val > 0 := by omega
        have hEqD : sys.d₁ (z.1.val - 1) (by omega) = sys.d₁ (y.1.val - 1) (by omega) :=
          fn_eq_of_val_eq sys.d₁ (by omega) _ _
        have hC : (0 : K) ≤ sys.C₁₂ := le_of_lt hSign.1
        have hv : sys.v₂ y.2 ≤ sys.v₂ z.2 := sys.v₂_mono h2
        have hMul : sys.C₁₂ * sys.v₂ y.2 ≤ sys.C₁₂ * sys.v₂ z.2 := mul_le_mul_of_nonneg_left hv hC
        have hU : sys.UDn₁ z hk ≤ sys.UDn₁ y hyk := by
          unfold System2D.UDn₁
          rw [hEqD]
          exact sub_le_sub_left hMul (sys.d₁ (y.1.val - 1) (by omega) - sys.b₁)
        have hStabZ : ltSym (sys.UDn₁ z hk) W := ltSym_of_le_of_ltSym hU (hStab.2.1 hyk)
        exact False.elim ((symLt_iff_not_ltSym _ _).mp hEn hStabZ)
      · exact ⟨by simp; omega, h2⟩
    | neg =>
      rcases hge with ⟨h1, h2⟩
      by_cases heq : z.1.val = y.1.val
      · have hyk : y.1.val > 0 := by omega
        have hEqD : sys.d₁ (z.1.val - 1) (by omega) = sys.d₁ (y.1.val - 1) (by omega) :=
          fn_eq_of_val_eq sys.d₁ (by omega) _ _
        have hC : sys.C₁₂ ≤ (0 : K) := le_of_lt hSign.1
        have hv : sys.v₂ z.2 ≤ sys.v₂ y.2 := sys.v₂_mono h2
        have hMul : sys.C₁₂ * sys.v₂ y.2 ≤ sys.C₁₂ * sys.v₂ z.2 := mul_le_mul_of_nonpos_left hv hC
        have hU : sys.UDn₁ z hk ≤ sys.UDn₁ y hyk := by
          unfold System2D.UDn₁
          rw [hEqD]
          exact sub_le_sub_left hMul (sys.d₁ (y.1.val - 1) (by omega) - sys.b₁)
        have hStabZ : ltSym (sys.UDn₁ z hk) W := ltSym_of_le_of_ltSym hU (hStab.2.1 hyk)
        exact False.elim ((symLt_iff_not_ltSym _ _).mp hEn hStabZ)
      · exact ⟨by simp; omega, h2⟩
  | up2 hk hEn =>
    cases σ with
    | pos =>
      exact ⟨hge.1, by simp; have := hge.2; omega⟩
    | neg =>
      rcases hge with ⟨h1, h2⟩
      by_cases heq : z.2.val = y.2.val
      · have hyk : y.2.val + 1 < q₂ := by omega
        have hEqA : sys.a₂ z.2.val hk = sys.a₂ y.2.val hyk := fn_eq_of_val_eq sys.a₂ heq hk hyk
        have hC : sys.C₂₁ ≤ (0 : K) := le_of_lt hSign.2
        have hv : sys.v₁ y.1 ≤ sys.v₁ z.1 := sys.v₁_mono h1
        have hMul : sys.C₂₁ * sys.v₁ z.1 ≤ sys.C₂₁ * sys.v₁ y.1 := mul_le_mul_of_nonpos_left hv hC
        have hU : sys.UUp₂ y hyk ≤ sys.UUp₂ z hk := by
          unfold System2D.UUp₂
          rw [hEqA]
          exact sub_le_sub_left hMul (sys.a₂ y.2.val hyk - sys.b₂)
        have hStabZ : symLt W (sys.UUp₂ z hk) := symLt_of_symLt_of_le (hStab.2.2.1 hyk) hU
        exact False.elim ((ltSym_iff_not_symLt _ _).mp hEn hStabZ)
      · exact ⟨h1, by simp; omega⟩
  | dn2 hk hEn =>
    cases σ with
    | pos =>
      rcases hge with ⟨h1, h2⟩
      by_cases heq : z.2.val = y.2.val
      · have hyk : y.2.val > 0 := by omega
        have hEqD : sys.d₂ (z.2.val - 1) (by omega) = sys.d₂ (y.2.val - 1) (by omega) :=
          fn_eq_of_val_eq sys.d₂ (by omega) _ _
        have hC : (0 : K) ≤ sys.C₂₁ := le_of_lt hSign.2
        have hv : sys.v₁ y.1 ≤ sys.v₁ z.1 := sys.v₁_mono h1
        have hMul : sys.C₂₁ * sys.v₁ y.1 ≤ sys.C₂₁ * sys.v₁ z.1 := mul_le_mul_of_nonneg_left hv hC
        have hU : sys.UDn₂ z hk ≤ sys.UDn₂ y hyk := by
          unfold System2D.UDn₂
          rw [hEqD]
          exact sub_le_sub_left hMul (sys.d₂ (y.2.val - 1) (by omega) - sys.b₂)
        have hStabZ : ltSym (sys.UDn₂ z hk) W := ltSym_of_le_of_ltSym hU (hStab.2.2.2 hyk)
        exact False.elim ((symLt_iff_not_ltSym _ _).mp hEn hStabZ)
      · exact ⟨h1, by simp; omega⟩
    | neg =>
      exact ⟨hge.1, by simp; have := hge.2; omega⟩

/-- **Lemma 1 (Full Finite Avalanche, `z ≤_σ y`)**:
    Every finite avalanche from `z` at `W` stays `≤_σ y` against any stable barrier `y`. -/
theorem stable_barrier_avalanche_le {q₁ q₂ : Nat} (sys : System2D K q₁ q₂) (σ : SigmaSign)
    (hSign : sys.HasSameSign σ) (W : SymField K) {z z_end y : State2D q₁ q₂}
    (hStab : sys.isStableAtW W y) (hle : leSigma σ z y) (hAv : sys.AvalancheW W z z_end) :
    leSigma σ z_end y := by
  induction hAv with
  | refl _ => exact hle
  | step hSt _ ih => exact ih (stable_barrier_step_le sys σ hSign W hStab hle hSt)

/-- **Lemma 1 (Full Finite Avalanche, Dual `y ≤_σ z`)**. -/
theorem stable_barrier_avalanche_ge {q₁ q₂ : Nat} (sys : System2D K q₁ q₂) (σ : SigmaSign)
    (hSign : sys.HasSameSign σ) (W : SymField K) {z z_end y : State2D q₁ q₂}
    (hStab : sys.isStableAtW W y) (hge : leSigma σ y z) (hAv : sys.AvalancheW W z z_end) :
    leSigma σ y z_end := by
  induction hAv with
  | refl _ => exact hge
  | step hSt _ ih => exact ih (stable_barrier_step_ge sys σ hSign W hStab hge hSt)

-- =====================================================================
-- **Corollary 1 & Lemma 3: Joint Single-Step Trace & Quadrant-Crossing Obstruction**
-- =====================================================================

/-- A single chronological elementary step of a pair of non-coalescing trajectories `(u, v)`
    under Branch A (`G-sep` + `D`, Proposition 0(2)(i)):
    at every elementary event step `W`, either `u` executes an enabled single-unit flip while
    `v` is strictly stable at `W`, OR `v` executes an enabled single-unit flip while `u` is
    strictly stable at `W`! -/
inductive JointStepBranchA {q₁ q₂ : Nat} (sys : System2D K q₁ q₂) :
    (State2D q₁ q₂ × State2D q₁ q₂) → (State2D q₁ q₂ × State2D q₁ q₂) → Prop where
  | moveLeft {u u' v : State2D q₁ q₂} (W : SymField K)
      (hStabV : sys.isStableAtW W v) (hStepU : sys.EnabledStepW W u u') :
      JointStepBranchA sys (u, v) (u', v)
  | moveRight {u v v' : State2D q₁ q₂} (W : SymField K)
      (hStabU : sys.isStableAtW W u) (hStepV : sys.EnabledStepW W v v') :
      JointStepBranchA sys (u, v) (u, v')

/-- Finite chronological sequence of Branch-A joint elementary steps over one full cycle. -/
inductive JointTraceBranchA {q₁ q₂ : Nat} (sys : System2D K q₁ q₂) :
    (State2D q₁ q₂ × State2D q₁ q₂) → (State2D q₁ q₂ × State2D q₁ q₂) → Prop where
  | refl (p : State2D q₁ q₂ × State2D q₁ q₂) : JointTraceBranchA sys p p
  | step {p p' p'' : State2D q₁ q₂ × State2D q₁ q₂} :
      JointStepBranchA sys p p' → JointTraceBranchA sys p' p'' → JointTraceBranchA sys p p''

/-- **Corollary 1 (Trace Monotonicity)**:
    Along any Branch-A joint trace, `u ≤_σ v` is preserved (`u_end ≤_σ v_end`), and dually
    `v ≤_σ u` is preserved (`v_end ≤_σ u_end`)! -/
theorem jointTrace_preserves_leSigma {q₁ q₂ : Nat} (sys : System2D K q₁ q₂) (σ : SigmaSign)
    (hSign : sys.HasSameSign σ) {u v u' v' : State2D q₁ q₂}
    (hTrace : JointTraceBranchA sys (u, v) (u', v')) :
    (leSigma σ u v → leSigma σ u' v') ∧ (leSigma σ v u → leSigma σ v' u') := by
  suffices ∀ p p', JointTraceBranchA sys p p' →
      (leSigma σ p.1 p.2 → leSigma σ p'.1 p'.2) ∧ (leSigma σ p.2 p.1 → leSigma σ p'.2 p'.1) from
    this (u, v) (u', v') hTrace
  intro p p' hT
  induction hT with
  | refl _ => exact ⟨id, id⟩
  | step hSt _ ih =>
    constructor
    · intro hle
      apply ih.1
      cases hSt with
      | moveLeft W hStabV hStepU =>
        exact stable_barrier_step_le sys σ hSign W hStabV hle hStepU
      | moveRight W hStabU hStepV =>
        exact stable_barrier_step_ge sys σ hSign W hStabU hle hStepV
    · intro hge
      apply ih.2
      cases hSt with
      | moveLeft W hStabV hStepU =>
        exact stable_barrier_step_ge sys σ hSign W hStabV hge hStepU
      | moveRight W hStabU hStepV =>
        exact stable_barrier_step_le sys σ hSign W hStabU hge hStepV

/-- **Single-Unit Step Geometry**:
    An elementary step `z → z'` changes at most one coordinate by ±1. -/
theorem enabledStep_single_coord {q₁ q₂ : Nat} {sys : System2D K q₁ q₂} {W : SymField K}
    {z z' : State2D q₁ q₂} (h : sys.EnabledStepW W z z') :
    (z'.2 = z.2) ∨ (z'.1 = z.1) := by
  cases h with
  | up1 _ _ => exact Or.inl rfl
  | dn1 _ _ => exact Or.inl rfl
  | up2 _ _ => exact Or.inr rfl
  | dn2 _ _ => exact Or.inr rfl

/-- **Key Topological Step of Lemma 3 (No Direct QI → QIII Jump)**:
    Starting from `u <_{-σ} v` (Strict Quadrant I), a single elementary step of EITHER `u`
    or `v` can NEVER jump directly to `v' <_{-σ} u'` (Strict Quadrant III); if it leaves
    Strict Quadrant I, it MUST land in Closed Quadrant II (`v' ≤_σ u'`) or Closed Quadrant IV
    (`u' ≤_σ v'`)! -/
theorem single_step_no_QI_to_QIII {q₁ q₂ : Nat} (sys : System2D K q₁ q₂) (σ : SigmaSign)
    {u v u' v' : State2D q₁ q₂}
    (hQI : ltOppStrict σ u v)
    (hStep : JointStepBranchA sys (u, v) (u', v')) :
    ltOppStrict σ u' v' ∨ leSigma σ u' v' ∨ leSigma σ v' u' := by
  -- Either coordinate 1 is unchanged (`u'.1 = u.1 ∧ v'.1 = v.1`) or coordinate 2 is unchanged!
  have hCoord : (u'.1 = u.1 ∧ v'.1 = v.1) ∨ (u'.2 = u.2 ∧ v'.2 = v.2) := by
    cases hStep with
    | moveLeft _ _ hStepU =>
      rcases enabledStep_single_coord hStepU with h2 | h1
      · exact Or.inr ⟨h2, rfl⟩
      · exact Or.inl ⟨h1, rfl⟩
    | moveRight _ _ hStepV =>
      rcases enabledStep_single_coord hStepV with h2 | h1
      · exact Or.inr ⟨rfl, h2⟩
      · exact Or.inl ⟨rfl, h1⟩
  cases σ with
  | pos =>
    rcases hQI with ⟨h1, h2⟩
    rcases hCoord with ⟨h1u, h1v⟩ | ⟨h2u, h2v⟩
    · -- u'.1 < v'.1 still holds! Check whether v'.2 < u'.2 or u'.2 ≤ v'.2
      have h1' : u'.1.val < v'.1.val := by rw [h1u, h1v]; exact h1
      by_cases h2' : v'.2.val < u'.2.val
      · exact Or.inl ⟨h1', h2'⟩
      · exact Or.inr (Or.inl ⟨Nat.le_of_lt h1', by omega⟩)
    · -- v'.2 < u'.2 still holds! Check whether u'.1 < v'.1 or v'.1 ≤ u'.1
      have h2' : v'.2.val < u'.2.val := by rw [h2u, h2v]; exact h2
      by_cases h1' : u'.1.val < v'.1.val
      · exact Or.inl ⟨h1', h2'⟩
      · exact Or.inr (Or.inr ⟨by omega, Nat.le_of_lt h2'⟩)
  | neg =>
    rcases hQI with ⟨h1, h2⟩
    rcases hCoord with ⟨h1u, h1v⟩ | ⟨h2u, h2v⟩
    · -- u'.1 < v'.1 still holds! Check whether u'.2 < v'.2 or v'.2 ≤ u'.2
      have h1' : u'.1.val < v'.1.val := by rw [h1u, h1v]; exact h1
      by_cases h2' : u'.2.val < v'.2.val
      · exact Or.inl ⟨h1', h2'⟩
      · exact Or.inr (Or.inl ⟨Nat.le_of_lt h1', by omega⟩)
    · -- u'.2 < v'.2 still holds! Check whether u'.1 < v'.1 or v'.1 ≤ u'.1
      have h2' : u'.2.val < v'.2.val := by rw [h2u, h2v]; exact h2
      by_cases h1' : u'.1.val < v'.1.val
      · exact Or.inl ⟨h1', h2'⟩
      · exact Or.inr (Or.inr ⟨by omega, Nat.le_of_lt h2'⟩)

/-- **Lemma 3 (2D Quadrant-Crossing Obstruction)**:
    Under Branch A (`HasSameSign σ`), NO valid joint elementary trace can ever reverse a
    strict transverse pair from `u <_{-σ} v` (Strict Quadrant I) to `v' <_{-σ} u'` (Strict
    Quadrant III)! -/
theorem quadrant_crossing_obstruction {q₁ q₂ : Nat} (sys : System2D K q₁ q₂) (σ : SigmaSign)
    (hSign : sys.HasSameSign σ) {u v u' v' : State2D q₁ q₂}
    (hTrace : JointTraceBranchA sys (u, v) (u', v'))
    (hStart : ltOppStrict σ u v) :
    ¬ ltOppStrict σ v' u' := by
  suffices ∀ p p', JointTraceBranchA sys p p' → ltOppStrict σ p.1 p.2 → ¬ ltOppStrict σ p'.2 p'.1 from
    this (u, v) (u', v') hTrace hStart
  intro p p' hT
  induction hT with
  | refl p =>
    intro hQI hQIII
    cases σ <;> simp only [ltOppStrict] at hQI hQIII <;> omega
  | step hSt hRest ih =>
    intro hQI
    rcases single_step_no_QI_to_QIII sys σ hQI hSt with hStillQI | hComp1 | hComp2
    · exact ih hStillQI
    · -- Landed in Closed Quadrant IV (`p'.1 ≤_σ p'.2`): preserved to endpoint!
      have hEnd : leSigma σ _ _ := (jointTrace_preserves_leSigma sys σ hSign hRest).1 hComp1
      intro hQIII
      have hIncomp := (incomparable_iff_ltOppStrict σ _ _).mpr (Or.inr hQIII)
      exact hIncomp.1 hEnd
    · -- Landed in Closed Quadrant II (`p'.2 ≤_σ p'.1`): preserved to endpoint!
      have hEnd : leSigma σ _ _ := (jointTrace_preserves_leSigma sys σ hSign hRest).2 hComp2
      intro hQIII
      have hIncomp := (incomparable_iff_ltOppStrict σ _ _).mpr (Or.inr hQIII)
      exact hIncomp.2 hEnd

-- =====================================================================
-- **Theorem 1a — Branch A: Every Periodic Orbit Has Minimal Period `T = 1`**
-- =====================================================================

/-- **Theorem 1a — Branch A on Stable Domain `Dom` (`C₁₂ C₂₁ > 0`)**:
    Let `P` be defined ONLY on a forward-invariant stable subset `Dom` (modeling `S_stab(U(0))`,
    without requiring any global extension to unstable states). Assume that for every pair of
    states `u, v ∈ Dom` with `P u ≠ P v`, one cycle evolves `(u, v)` to `(P u, P v)` via a finite
    Branch-A joint elementary trace.
    - `≤_σ`-monotonicity (`Corollary 1`) is **derived directly** from `hTrace` + `jointTrace_preserves_leSigma`.
    - Then EVERY periodic orbit of `P` on `Dom` has minimal period `T = 1` (`P x = x`)! -/
theorem theorem1a_branchA_on_domain {q₁ q₂ : Nat} (sys : System2D K q₁ q₂) (σ : SigmaSign)
    (hSign : sys.HasSameSign σ)
    (Dom : State2D q₁ q₂ → Prop)
    (P : { s : State2D q₁ q₂ // Dom s } → { s : State2D q₁ q₂ // Dom s })
    (hTrace : ∀ {u v : { s : State2D q₁ q₂ // Dom s }},
      (P u).1 ≠ (P v).1 → JointTraceBranchA sys (u.1, v.1) ((P u).1, (P v).1))
    {x : { s : State2D q₁ q₂ // Dom s }} {T : Nat} (hT : T ≥ 1) (hPer : iterate P T x = x) :
    P x = x := by
  have hMono : ∀ {u v : { s : State2D q₁ q₂ // Dom s }},
      leSigma σ u.1 v.1 → leSigma σ (P u).1 (P v).1 := by
    intro u v hle
    by_cases hpEq : (P u).1 = (P v).1
    · rw [hpEq]; exact leSigma_refl σ _
    · exact (jointTrace_preserves_leSigma sys σ hSign (hTrace hpEq)).1 hle
  have hAntichain : ∀ a b : Nat, leSigma σ (iterate P a x).1 (iterate P b x).1 →
      iterate P a x = iterate P b x := by
    intro a b hle
    have hPerA : iterate P T (iterate P a x) = iterate P a x := by
      rw [← iterate_add, Nat.add_comm a T, iterate_add, hPer]
    by_cases hab : a ≤ b
    · have hk : iterate P (b - a) (iterate P a x) = iterate P b x := by
        rw [← iterate_add]; congr 1; omega
      rw [← hk] at hle ⊢
      exact (periodic_monotone_antichain
        (R := fun u v : { s // Dom s } => leSigma σ u.1 v.1)
        (fun u => leSigma_refl σ u.1)
        (fun h1 h2 => leSigma_trans σ h1 h2)
        (fun h1 h2 => Subtype.ext (leSigma_antisymm σ h1 h2))
        hMono hT hPerA (b - a) hle).symm
    · have hPerB : iterate P T (iterate P b x) = iterate P b x := by
        rw [← iterate_add, Nat.add_comm b T, iterate_add, hPer]
      have hk : iterate P (a - b) (iterate P b x) = iterate P a x := by
        rw [← iterate_add]; congr 1; omega
      rw [← hk] at hle ⊢
      exact periodic_monotone_antichain
        (R := fun u v : { s // Dom s } => leSigma σ v.1 u.1)
        (fun u => leSigma_refl σ u.1)
        (fun h1 h2 => leSigma_trans σ h2 h1)
        (fun h1 h2 => Subtype.ext (leSigma_antisymm σ h2 h1))
        (fun h => hMono h) hT hPerB (a - b) hle
  let Orbit := { y : { s : State2D q₁ q₂ // Dom s } // ∃ k : Nat, y = iterate P k x }
  let P_orb : Orbit → Orbit := fun ⟨y, hy⟩ =>
    ⟨P y, by rcases hy with ⟨k, hk⟩; exact ⟨k + 1, by rw [iterate_succ_apply, hk]⟩⟩
  have hIterOrb : ∀ n (z : Orbit), (iterate P_orb n z).1 = iterate P n z.1 := by
    intro n
    induction n with
    | zero => intro z; rfl
    | succ n ih =>
      intro z
      simp only [iterate]
      exact ih (P_orb z)
  have hTotalOrb : ∀ a b : Orbit, leOppSigma σ a.1.1 b.1.1 ∨ leOppSigma σ b.1.1 a.1.1 := by
    intro ⟨u, ⟨ku, hku⟩⟩ ⟨v, ⟨kv, hkv⟩⟩
    by_cases heq : u.1 = v.1
    · rw [heq]; exact Or.inl (leOppSigma_refl σ _)
    · have hIncomp : ¬ leSigma σ u.1 v.1 ∧ ¬ leSigma σ v.1 u.1 := by
        constructor
        · intro h; subst hku; subst hkv; exact heq (congrArg Subtype.val (hAntichain ku kv h))
        · intro h; subst hku; subst hkv; exact heq (congrArg Subtype.val (hAntichain kv ku h)).symm
      rcases (incomparable_iff_ltOppStrict σ u.1 v.1).mp hIncomp with hlt | hgt
      · left; cases σ <;> exact ⟨Nat.le_of_lt hlt.1, Nat.le_of_lt hlt.2⟩
      · right; cases σ <;> exact ⟨Nat.le_of_lt hgt.1, Nat.le_of_lt hgt.2⟩
  have hMonoOrb : ∀ {a b : Orbit}, leOppSigma σ a.1.1 b.1.1 → leOppSigma σ (P_orb a).1.1 (P_orb b).1.1 := by
    intro ⟨u, ⟨ku, hku⟩⟩ ⟨v, ⟨kv, hkv⟩⟩ hle
    change leOppSigma σ (P u).1 (P v).1
    by_cases heq : u.1 = v.1
    · have huv : u = v := Subtype.ext heq
      subst huv; exact leOppSigma_refl σ _
    · by_cases hpEq : (P u).1 = (P v).1
      · rw [hpEq]; exact leOppSigma_refl σ _
      · have hIncompUV : ¬ leSigma σ u.1 v.1 ∧ ¬ leSigma σ v.1 u.1 := by
          constructor
          · intro h; subst hku; subst hkv; exact heq (congrArg Subtype.val (hAntichain ku kv h))
          · intro h; subst hku; subst hkv; exact heq (congrArg Subtype.val (hAntichain kv ku h)).symm
        have hStrictUV : ltOppStrict σ u.1 v.1 := by
          rcases (incomparable_iff_ltOppStrict σ u.1 v.1).mp hIncompUV with h1 | h2
          · exact h1
          · exfalso
            have hge : leOppSigma σ v.1 u.1 := by
              cases σ <;> exact ⟨Nat.le_of_lt h2.1, Nat.le_of_lt h2.2⟩
            exact heq (leOppSigma_antisymm σ hle hge)
        have hIncompPUV : ¬ leSigma σ (P u).1 (P v).1 ∧ ¬ leSigma σ (P v).1 (P u).1 := by
          have hpu : P u = iterate P (ku + 1) x := by rw [iterate_succ_apply, hku]
          have hpv : P v = iterate P (kv + 1) x := by rw [iterate_succ_apply, hkv]
          constructor
          · intro h; rw [hpu, hpv] at h
            exact hpEq (congrArg Subtype.val (by rw [hpu, hpv]; exact hAntichain _ _ h))
          · intro h; rw [hpu, hpv] at h
            exact hpEq (congrArg Subtype.val (by rw [hpu, hpv]; exact (hAntichain _ _ h).symm))
        rcases (incomparable_iff_ltOppStrict σ (P u).1 (P v).1).mp hIncompPUV with hPres | hRev
        · cases σ <;> exact ⟨Nat.le_of_lt hPres.1, Nat.le_of_lt hPres.2⟩
        · exact False.elim (quadrant_crossing_obstruction sys σ hSign (hTrace hpEq) hStrictUV hRev)
  let x₀ : Orbit := ⟨x, ⟨0, rfl⟩⟩
  have hPerOrb : iterate P_orb T x₀ = x₀ := by
    apply Subtype.ext
    rw [hIterOrb]
    exact hPer
  have hFix := periodic_monotone_total_fixed
    (R := fun a b : Orbit => leOppSigma σ a.1.1 b.1.1)
    (fun a => leOppSigma_refl σ a.1.1)
    (fun h1 h2 => leOppSigma_trans σ h1 h2)
    (fun h1 h2 => Subtype.ext (Subtype.ext (leOppSigma_antisymm σ h1 h2)))
    hTotalOrb
    hMonoOrb hT hPerOrb
  exact congrArg Subtype.val hFix

/-- **Theorem 1a — Branch A (Global Domain Corollary, `C₁₂ C₂₁ > 0`)**:
    Follows immediately from `theorem1a_branchA_on_domain` with `Dom := fun _ => True`
    (deriving `≤_σ`-monotonicity directly from `hTrace`). -/
theorem theorem1a_branchA {q₁ q₂ : Nat} (sys : System2D K q₁ q₂) (σ : SigmaSign)
    (hSign : sys.HasSameSign σ)
    (P : State2D q₁ q₂ → State2D q₁ q₂)
    (hTrace : ∀ {u v}, P u ≠ P v → JointTraceBranchA sys (u, v) (P u, P v))
    {x : State2D q₁ q₂} {T : Nat} (hT : T ≥ 1) (hPer : iterate P T x = x) :
    P x = x := by
  let P_dom : { s : State2D q₁ q₂ // True } → { s : State2D q₁ q₂ // True } :=
    fun s => ⟨P s.1, trivial⟩
  have hIter : ∀ n (s : { s : State2D q₁ q₂ // True }), (iterate P_dom n s).1 = iterate P n s.1 := by
    intro n
    induction n with
    | zero => intro s; rfl
    | succ n ih => intro s; simp only [iterate]; exact ih (P_dom s)
  have hPerDom : iterate P_dom T ⟨x, trivial⟩ = ⟨x, trivial⟩ := by
    apply Subtype.ext; rw [hIter]; exact hPer
  have hFix := theorem1a_branchA_on_domain sys σ hSign (fun _ => True) P_dom
    (fun hne => hTrace hne) hT hPerDom
  exact congrArg Subtype.val hFix

end BranchA

end MultistateHysterons
