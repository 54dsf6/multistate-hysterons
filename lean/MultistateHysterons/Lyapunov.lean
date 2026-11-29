import MultistateHysterons.Basic

/-!
# Lyapunov Energy & Finite Avalanche Termination (`MODEL_SPEC.md` v1.2 §3)

For any `weighted_reciprocal` system (`D C = J = Jᵀ` with positive weights `α_i > 0`)
and arbitrary ordered state spacings `Δv_{i,k} = v_{i,k+1} - v_{i,k} > 0`, we work with
the scaled Lyapunov potential `2 Φ(s; U)` (avoiding division by 2 so the theorem holds over
every `LinOrdCommRing K`, including `ℤ`, `ℚ`, and `ℝ`):

  `Φ₂(s; U) = - ∑_{i ≠ j} J_{ij} s_i s_j - 2 ∑_i α_i (U + b_i) s_i + ∑_i α_i Ψ₂_i(s_i)`

where `Ψ₂_i(v_{i,k+1}) - Ψ₂_i(v_{i,k}) = (v_{i,k+1} - v_{i,k}) (a_{i,k} + d_{i,k})`.

We prove:
1. **Exact Upward Energy Drop**: Every strictly enabled elementary upward flip `s → s^{(i,+)}`
   at fixed field `U` satisfies:
     `Φ₂(s; U) - Φ₂(s^{(i,+)}; U) > α_i · (v_{i,k+1} - v_{i,k}) · (a_{i,k} - d_{i,k}) > 0`.
2. **Exact Downward Energy Drop**: Every strictly enabled elementary downward flip `s → s^{(i,-)}`
   at fixed field `U` satisfies:
     `Φ₂(s; U) - Φ₂(s^{(i,-)}; U) > α_i · (v_{i,k+1} - v_{i,k}) · (a_{i,k} - d_{i,k}) > 0`.
3. **No Dynamic Self-Loops & Finite Termination**: Along any finite sequence of strictly enabled
   transitions at fixed `U`, `Φ₂` strictly decreases at every step; hence no state can ever be
   revisited, and any avalanche on a finite state space of size `M` terminates in `< M` steps.
-/

namespace MultistateHysterons

section Lyapunov

variable {K : Type} [LinOrdCommRing K]

open LinOrdCommRing

/-- Helper: sum of a function `f : Fin N → K` over `0 .. n-1`. -/
def finSumAux {N : Nat} (f : Fin N → K) : (m : Nat) → m ≤ N → K
  | 0, _ => 0
  | m + 1, hm => finSumAux f m (Nat.le_of_succ_le hm) + f ⟨m, hm⟩

def finSum {N : Nat} (f : Fin N → K) : K :=
  finSumAux f N (Nat.le_refl N)

theorem finSumAux_add {N : Nat} (f g : Fin N → K) (m : Nat) (hm : m ≤ N) :
    finSumAux (fun i => f i + g i) m hm = finSumAux f m hm + finSumAux g m hm := by
  induction m with
  | zero => simp [finSumAux, add_zero]
  | succ m ih =>
    simp only [finSumAux]
    rw [ih]
    -- (a + b) + (c + d) = (a + c) + (b + d)
    calc (finSumAux f m _ + finSumAux g m _) + (f ⟨m, hm⟩ + g ⟨m, hm⟩)
        = finSumAux f m _ + (finSumAux g m _ + (f ⟨m, hm⟩ + g ⟨m, hm⟩)) := add_assoc _ _ _
      _ = finSumAux f m _ + ((finSumAux g m _ + f ⟨m, hm⟩) + g ⟨m, hm⟩) := by rw [add_assoc]
      _ = finSumAux f m _ + ((f ⟨m, hm⟩ + finSumAux g m _) + g ⟨m, hm⟩) := by rw [add_comm (finSumAux g m _) (f ⟨m, hm⟩)]
      _ = finSumAux f m _ + (f ⟨m, hm⟩ + (finSumAux g m _ + g ⟨m, hm⟩)) := by rw [add_assoc]
      _ = (finSumAux f m _ + f ⟨m, hm⟩) + (finSumAux g m _ + g ⟨m, hm⟩) := (add_assoc _ _ _).symm

theorem finSum_add {N : Nat} (f g : Fin N → K) :
    finSum (fun i => f i + g i) = finSum f + finSum g :=
  finSumAux_add f g N (Nat.le_refl N)

theorem finSumAux_sub {N : Nat} (f g : Fin N → K) (m : Nat) (hm : m ≤ N) :
    finSumAux (fun i => f i - g i) m hm = finSumAux f m hm - finSumAux g m hm := by
  induction m with
  | zero => simp [finSumAux, sub_self]
  | succ m ih =>
    simp only [finSumAux]
    rw [ih]
    rw [sub_eq_add_neg, sub_eq_add_neg, sub_eq_add_neg, neg_add]
    calc (finSumAux f m _ + -finSumAux g m _) + (f ⟨m, hm⟩ + -g ⟨m, hm⟩)
        = finSumAux f m _ + (-finSumAux g m _ + (f ⟨m, hm⟩ + -g ⟨m, hm⟩)) := add_assoc _ _ _
      _ = finSumAux f m _ + ((-finSumAux g m _ + f ⟨m, hm⟩) + -g ⟨m, hm⟩) := by rw [add_assoc]
      _ = finSumAux f m _ + ((f ⟨m, hm⟩ + -finSumAux g m _) + -g ⟨m, hm⟩) := by rw [add_comm (-finSumAux g m _) (f ⟨m, hm⟩)]
      _ = finSumAux f m _ + (f ⟨m, hm⟩ + (-finSumAux g m _ + -g ⟨m, hm⟩)) := by rw [add_assoc]
      _ = (finSumAux f m _ + f ⟨m, hm⟩) + (-finSumAux g m _ + -g ⟨m, hm⟩) := (add_assoc _ _ _).symm

theorem finSum_sub {N : Nat} (f g : Fin N → K) :
    finSum (fun i => f i - g i) = finSum f - finSum g :=
  finSumAux_sub f g N (Nat.le_refl N)

theorem finSumAux_zero {N : Nat} (m : Nat) (hm : m ≤ N) :
    finSumAux (fun _ : Fin N => (0 : K)) m hm = 0 := by
  induction m with
  | zero => rfl
  | succ m ih => simp [finSumAux, ih, add_zero]

theorem finSumAux_congr {N : Nat} {f g : Fin N → K} (h : ∀ i, f i = g i) (m : Nat) (hm : m ≤ N) :
    finSumAux f m hm = finSumAux g m hm := by
  induction m with
  | zero => rfl
  | succ m ih => simp [finSumAux, ih, h]

theorem finSum_congr {N : Nat} {f g : Fin N → K} (h : ∀ i, f i = g i) :
    finSum f = finSum g :=
  finSumAux_congr h N (Nat.le_refl N)

theorem finSumAux_mul_left {N : Nat} (c : K) (f : Fin N → K) (m : Nat) (hm : m ≤ N) :
    finSumAux (fun i => c * f i) m hm = c * finSumAux f m hm := by
  induction m with
  | zero => simp [finSumAux, mul_zero]
  | succ m ih => simp [finSumAux, ih, left_distrib]

theorem finSum_mul_left {N : Nat} (c : K) (f : Fin N → K) :
    finSum (fun i => c * f i) = c * finSum f :=
  finSumAux_mul_left c f N (Nat.le_refl N)

/-- If `f` vanishes everywhere except possibly at `i₀`, then `finSum f = f i₀`. -/
theorem finSumAux_single {N : Nat} (f : Fin N → K) (i₀ : Fin N)
    (h0 : ∀ j : Fin N, j ≠ i₀ → f j = 0) (m : Nat) (hm : m ≤ N) :
    finSumAux f m hm = if i₀.val < m then f i₀ else 0 := by
  induction m with
  | zero => simp [finSumAux]
  | succ m ih =>
    simp only [finSumAux]
    rw [ih]
    by_cases hlt : i₀.val < m
    · have hlt' : i₀.val < m + 1 := Nat.lt_succ_of_lt hlt
      have hne : (⟨m, hm⟩ : Fin N) ≠ i₀ := by intro heq; have hval := congrArg Fin.val heq; simp at hval; omega
      simp [hlt, hlt', h0 _ hne, add_zero]
    · by_cases heq : i₀.val = m
      · have hlt' : i₀.val < m + 1 := by omega
        have hfin : (⟨m, hm⟩ : Fin N) = i₀ := Fin.ext heq.symm
        simp [hlt, hlt', hfin, zero_add]
      · have hlt' : ¬ (i₀.val < m + 1) := by omega
        have hne : (⟨m, hm⟩ : Fin N) ≠ i₀ := by intro h'; have hval := congrArg Fin.val h'; simp at hval; omega
        simp [hlt, hlt', h0 _ hne, add_zero]

theorem finSum_single {N : Nat} (f : Fin N → K) (i₀ : Fin N)
    (h0 : ∀ j : Fin N, j ≠ i₀ → f j = 0) :
    finSum f = f i₀ := by
  unfold finSum
  rw [finSumAux_single f i₀ h0 N (Nat.le_refl N)]
  simp [i₀.isLt]

/-- Core algebraic identity for a single-unit flip `s → s'` at unit `i₀` under symmetric `J`
    with zero diagonal (`J_{i₀, i₀} = 0`):
    `∑_i ∑_j J_{ij} s'_i s'_j - ∑_i ∑_j J_{ij} s_i s_j = 2 · (s'_{i₀} - s_{i₀}) · ∑_j J_{i₀,j} s_j`. -/
theorem quad_form_single_flip_diff {N : Nat} (J : Fin N → Fin N → K)
    (hSym : ∀ i j, J i j = J j i)
    (hDiag : ∀ i, J i i = 0)
    (s s' : Fin N → K) (i₀ : Fin N)
    (hOther : ∀ j, j ≠ i₀ → s' j = s j) :
    finSum (fun i => finSum (fun j => J i j * (s' i * s' j)))
      - finSum (fun i => finSum (fun j => J i j * (s i * s j)))
    = (s' i₀ - s i₀) * finSum (fun j => J i₀ j * s j)
      + (s' i₀ - s i₀) * finSum (fun j => J i₀ j * s j) := by
  rw [← finSum_sub]
  -- Split outer sum into `i = i₀` and `i ≠ i₀`
  have hDiff : ∀ i : Fin N,
      finSum (fun j => J i j * (s' i * s' j)) - finSum (fun j => J i j * (s i * s j))
      = (if i = i₀ then (s' i₀ - s i₀) * finSum (fun j => J i₀ j * s j) else 0)
        + (s' i₀ - s i₀) * (J i₀ i * s i) := by
    intro i
    rw [← finSum_sub]
    by_cases hi : i = i₀
    · rw [hi]
      have hterm : ∀ j : Fin N,
          J i₀ j * (s' i₀ * s' j) - J i₀ j * (s i₀ * s j)
          = (s' i₀ - s i₀) * (J i₀ j * s j) := by
        intro j
        by_cases hj : j = i₀
        · rw [hj, hDiag, zero_mul, zero_mul, sub_self, zero_mul, mul_zero]
        · rw [hOther j hj]
          calc J i₀ j * (s' i₀ * s j) - J i₀ j * (s i₀ * s j)
              = s' i₀ * (J i₀ j * s j) - s i₀ * (J i₀ j * s j) := by
                rw [← mul_assoc (J i₀ j) (s' i₀) (s j), mul_comm (J i₀ j) (s' i₀), mul_assoc (s' i₀) (J i₀ j) (s j),
                    ← mul_assoc (J i₀ j) (s i₀) (s j), mul_comm (J i₀ j) (s i₀), mul_assoc (s i₀) (J i₀ j) (s j)]
            _ = (s' i₀ - s i₀) * (J i₀ j * s j) := (sub_mul _ _ _).symm
      rw [finSum_congr hterm, finSum_mul_left]
      simp [hDiag, zero_mul, mul_zero, add_zero]
    · have hterm : ∀ j : Fin N,
          j ≠ i₀ → J i j * (s' i * s' j) - J i j * (s i * s j) = 0 := by
        intro j hj
        rw [hOther i hi, hOther j hj, sub_self]
      rw [finSum_single _ i₀ hterm]
      simp only [hi, ↓reduceIte, zero_add]
      rw [hOther i hi, hSym i i₀]
      calc J i₀ i * (s i * s' i₀) - J i₀ i * (s i * s i₀)
          = s' i₀ * (J i₀ i * s i) - s i₀ * (J i₀ i * s i) := by
            rw [mul_comm (s i) (s' i₀), ← mul_assoc (J i₀ i) (s' i₀) (s i), mul_comm (J i₀ i) (s' i₀), mul_assoc (s' i₀) (J i₀ i) (s i),
                mul_comm (s i) (s i₀), ← mul_assoc (J i₀ i) (s i₀) (s i), mul_comm (J i₀ i) (s i₀), mul_assoc (s i₀) (J i₀ i) (s i)]
        _ = (s' i₀ - s i₀) * (J i₀ i * s i) := (sub_mul _ _ _).symm
  rw [finSum_congr hDiff, finSum_add]
  have h1 : finSum (fun i => if i = i₀ then (s' i₀ - s i₀) * finSum (fun j => J i₀ j * s j) else 0)
      = (s' i₀ - s i₀) * finSum (fun j => J i₀ j * s j) := by
    rw [finSum_single _ i₀ (fun j hj => by simp [hj])]
    simp
  rw [h1, finSum_mul_left]

/-- Scaled Lyapunov potential `Φ₂(s; U) = 2 Φ(s; U)` for a weighted-reciprocal system. -/
def lyapunov2 {N : Nat} (J : Fin N → Fin N → K) (α b : Fin N → K)
    (Psi2 : (i : Fin N) → K → K) (U : K) (s : Fin N → K) : K :=
  - finSum (fun i => finSum (fun j => J i j * (s i * s j)))
  - (finSum (fun i => α i * ((U + b i) * s i)) + finSum (fun i => α i * ((U + b i) * s i)))
  + finSum (fun i => α i * Psi2 i (s i))

/-- Exact energy drop identity for a single-unit flip `s → s'` at unit `i₀`,
    where `J_{i₀,j} = α_{i₀} C_{i₀,j}` and `h_{i₀}(U, s) = U + b_{i₀} + ∑_j C_{i₀,j} s_j`:
    `Φ₂(s; U) - Φ₂(s'; U) = α_{i₀} · ( (s'_{i₀} - s_{i₀}) · (2 h_{i₀}(U, s)) - (Ψ₂_{i₀}(s'_{i₀}) - Ψ₂_{i₀}(s_{i₀})) )`. -/
theorem lyapunov2_single_flip_identity {N : Nat}
    (C J : Fin N → Fin N → K) (α b : Fin N → K) (Psi2 : (i : Fin N) → K → K)
    (hSym : ∀ i j, J i j = J j i)
    (hDiag : ∀ i, J i i = 0)
    (hWeighted : ∀ i j, J i j = α i * C i j)
    (U : K) (s s' : Fin N → K) (i₀ : Fin N)
    (hOther : ∀ j, j ≠ i₀ → s' j = s j) :
    lyapunov2 J α b Psi2 U s - lyapunov2 J α b Psi2 U s'
    = α i₀ * (
        (s' i₀ - s i₀) * ((U + b i₀ + finSum (fun j => C i₀ j * s j))
                          + (U + b i₀ + finSum (fun j => C i₀ j * s j)))
        - (Psi2 i₀ (s' i₀) - Psi2 i₀ (s i₀))
      ) := by
  let Q := fun x : Fin N → K => finSum (fun i => finSum (fun j => J i j * (x i * x j)))
  let L := fun x : Fin N → K => finSum (fun i => α i * ((U + b i) * x i))
  let P := fun x : Fin N → K => finSum (fun i => α i * Psi2 i (x i))
  have hQ : Q s' - Q s = (s' i₀ - s i₀) * (α i₀ * finSum (fun j => C i₀ j * s j))
                       + (s' i₀ - s i₀) * (α i₀ * finSum (fun j => C i₀ j * s j)) := by
    have := quad_form_single_flip_diff J hSym hDiag s s' i₀ hOther
    have hJc : finSum (fun j => J i₀ j * s j) = α i₀ * finSum (fun j => C i₀ j * s j) := by
      rw [← finSum_mul_left]
      exact finSum_congr (fun j => by rw [hWeighted, mul_assoc])
    simpa [Q, hJc] using this
  have hL : L s' - L s = α i₀ * ((U + b i₀) * (s' i₀ - s i₀)) := by
    show finSum (fun i => α i * ((U + b i) * s' i)) - finSum (fun i => α i * ((U + b i) * s i)) = _
    rw [← finSum_sub]
    rw [finSum_single _ i₀ (fun j hj => by rw [hOther j hj, sub_self])]
    rw [← mul_sub, ← mul_sub]
  have hP : P s - P s' = α i₀ * (Psi2 i₀ (s i₀) - Psi2 i₀ (s' i₀)) := by
    show finSum (fun i => α i * Psi2 i (s i)) - finSum (fun i => α i * Psi2 i (s' i)) = _
    rw [← finSum_sub]
    rw [finSum_single _ i₀ (fun j hj => by rw [hOther j hj, sub_self])]
    rw [← mul_sub]
  -- Assemble (-Q s - (L s + L s) + P s) - (-Q s' - (L s' + L s') + P s')
  --        = (Q s' - Q s) + (L s' - L s) + (L s' - L s) + (P s - P s')
  have hExpand : (-Q s - (L s + L s) + P s) - (-Q s' - (L s' + L s') + P s')
      = (Q s' - Q s) + ((L s' - L s) + (L s' - L s)) + (P s - P s') := by
    simp only [sub_eq_add_neg, neg_add, neg_neg]
    have add4 : ∀ x y z w : K, (x + y) + (z + w) = (x + z) + (y + w) := by
      intro x y z w
      calc (x + y) + (z + w)
          = x + (y + (z + w)) := add_assoc _ _ _
        _ = x + ((y + z) + w) := by rw [← add_assoc y z w]
        _ = x + ((z + y) + w) := by rw [add_comm y z]
        _ = x + (z + (y + w)) := by rw [add_assoc z y w]
        _ = (x + z) + (y + w) := (add_assoc _ _ _).symm
    have rearrange : ∀ a b c d e f : K,
        (-a + (-b + -b) + c) + (d + (e + e) + -f)
        = (d + -a) + ((e + -b) + (e + -b)) + (c + -f) := by
      intro a b c d e f
      calc (-a + (-b + -b) + c) + (d + (e + e) + -f)
          = ((-a + (-b + -b)) + (d + (e + e))) + (c + -f) := add4 _ _ _ _
        _ = ((-a + d) + ((-b + -b) + (e + e))) + (c + -f) := by rw [add4 (-a) (-b + -b) d (e + e)]
        _ = ((d + -a) + ((-b + e) + (-b + e))) + (c + -f) := by rw [add_comm (-a) d, add4 (-b) (-b) e e]
        _ = (d + -a) + ((e + -b) + (e + -b)) + (c + -f) := by rw [add_comm (-b) e]
    exact rearrange (Q s) (L s) (P s) (Q s') (L s') (P s')
  change (-Q s - (L s + L s) + P s) - (-Q s' - (L s' + L s') + P s') = _
  rw [hExpand, hQ, hL, hP]
  let Δs := s' i₀ - s i₀
  let h_lin := U + b i₀
  let h_coup := finSum (fun j => C i₀ j * s j)
  let α₀ := α i₀
  change (Δs * (α₀ * h_coup) + Δs * (α₀ * h_coup)) + (α₀ * (h_lin * Δs) + α₀ * (h_lin * Δs)) + α₀ * (Psi2 i₀ (s i₀) - Psi2 i₀ (s' i₀))
       = α₀ * (Δs * ((h_lin + h_coup) + (h_lin + h_coup)) - (Psi2 i₀ (s' i₀) - Psi2 i₀ (s i₀)))
  have h1 : Δs * (α₀ * h_coup) = α₀ * (Δs * h_coup) := by
    rw [← mul_assoc, mul_comm Δs α₀, mul_assoc]
  have h2 : α₀ * (h_lin * Δs) = α₀ * (Δs * h_lin) := by
    rw [mul_comm h_lin Δs]
  rw [h1, h2]
  have h3 : (α₀ * (Δs * h_coup) + α₀ * (Δs * h_coup))
          + (α₀ * (Δs * h_lin) + α₀ * (Δs * h_lin))
          = α₀ * (Δs * ((h_lin + h_coup) + (h_lin + h_coup))) := by
    rw [← left_distrib α₀ (Δs * h_coup) (Δs * h_coup),
        ← left_distrib α₀ (Δs * h_lin) (Δs * h_lin),
        ← left_distrib α₀ (Δs * h_coup + Δs * h_coup) (Δs * h_lin + Δs * h_lin)]
    congr 1
    rw [left_distrib Δs (h_lin + h_coup) (h_lin + h_coup), left_distrib Δs h_lin h_coup]
    calc (Δs * h_coup + Δs * h_coup) + (Δs * h_lin + Δs * h_lin)
        = (Δs * h_lin + Δs * h_lin) + (Δs * h_coup + Δs * h_coup) := add_comm _ _
      _ = Δs * h_lin + (Δs * h_lin + (Δs * h_coup + Δs * h_coup)) := add_assoc _ _ _
      _ = Δs * h_lin + ((Δs * h_lin + Δs * h_coup) + Δs * h_coup) := by rw [← add_assoc (Δs * h_lin) (Δs * h_coup) (Δs * h_coup)]
      _ = Δs * h_lin + ((Δs * h_coup + Δs * h_lin) + Δs * h_coup) := by rw [add_comm (Δs * h_lin) (Δs * h_coup)]
      _ = Δs * h_lin + (Δs * h_coup + (Δs * h_lin + Δs * h_coup)) := by rw [add_assoc (Δs * h_coup) (Δs * h_lin) (Δs * h_coup)]
      _ = (Δs * h_lin + Δs * h_coup) + (Δs * h_lin + Δs * h_coup) := (add_assoc _ _ _).symm
  rw [h3, ← left_distrib, ← neg_sub (Psi2 i₀ (s' i₀)) (Psi2 i₀ (s i₀)), ← sub_eq_add_neg]

/-- **Lyapunov Strict Descent Theorem (Upward Elementary Flip, `MODEL_SPEC.md` §3)**:
    If `s → s'` is a strictly enabled upward flip across link `(v_k → v_{k+1})` at unit `i₀`,
    i.e., `Δv = s'_{i₀} - s_{i₀} > 0`, `h_{i₀}(U, s) > a`, `d < a`, `α_{i₀} > 0`, and
    `Ψ₂_{i₀}(s'_{i₀}) - Ψ₂_{i₀}(s_{i₀}) = Δv · (a + d)`, then:
      `Φ₂(s; U) - Φ₂(s'; U) > α_{i₀} · Δv · (a - d) > 0`. -/
theorem lyapunov2_strict_descent_up {N : Nat}
    (C J : Fin N → Fin N → K) (α b : Fin N → K) (Psi2 : (i : Fin N) → K → K)
    (hSym : ∀ i j, J i j = J j i)
    (hDiag : ∀ i, J i i = 0)
    (hWeighted : ∀ i j, J i j = α i * C i j)
    (U : K) (s s' : Fin N → K) (i₀ : Fin N)
    (hOther : ∀ j, j ≠ i₀ → s' j = s j)
    (a d : K)
    (hα : (0 : K) < α i₀)
    (hΔv : (0 : K) < s' i₀ - s i₀)
    (hHyst : d < a)
    (hPsi : Psi2 i₀ (s' i₀) - Psi2 i₀ (s i₀) = (s' i₀ - s i₀) * (a + d))
    (hEnabled : a < U + b i₀ + finSum (fun j => C i₀ j * s j)) :
    α i₀ * ((s' i₀ - s i₀) * (a - d)) < lyapunov2 J α b Psi2 U s - lyapunov2 J α b Psi2 U s'
    ∧ (0 : K) < lyapunov2 J α b Psi2 U s - lyapunov2 J α b Psi2 U s' := by
  rw [lyapunov2_single_flip_identity C J α b Psi2 hSym hDiag hWeighted U s s' i₀ hOther, hPsi]
  let h_loc := U + b i₀ + finSum (fun j => C i₀ j * s j)
  let Δv := s' i₀ - s i₀
  have h1 : a + a < h_loc + h_loc := add_lt_add hEnabled hEnabled
  have h2 : a - d < (h_loc + h_loc) - (a + d) := by
    have h3 : (a + a) - (a + d) < (h_loc + h_loc) - (a + d) := sub_lt_sub_right h1 (a + d)
    have h4 : (a + a) - (a + d) = a - d := by
      rw [sub_eq_add_neg, neg_add, sub_eq_add_neg]
      calc (a + a) + (-a + -d)
          = a + (a + (-a + -d)) := add_assoc _ _ _
        _ = a + ((a + -a) + -d) := by rw [← add_assoc a (-a) (-d)]
        _ = a + (0 + -d) := by rw [add_neg_cancel]
        _ = a + -d := by rw [zero_add]
    rwa [h4] at h3
  have h3 : Δv * (a - d) < Δv * (h_loc + h_loc) - Δv * (a + d) := by
    rw [← mul_sub]
    exact mul_lt_mul_of_pos_left h2 hΔv
  have h4 := mul_lt_mul_of_pos_left h3 hα
  have hPos : (0 : K) < α i₀ * (Δv * (a - d)) :=
    mul_pos hα (mul_pos hΔv (sub_pos.mpr hHyst))
  exact ⟨h4, lt_trans hPos h4⟩

/-- **Lyapunov Strict Descent Theorem (Downward Elementary Flip, `MODEL_SPEC.md` §3)**:
    If `s → s'` is a strictly enabled downward flip across link `(v_{k+1} → v_k)` at unit `i₀`,
    i.e., `Δv = s_{i₀} - s'_{i₀} > 0`, `h_{i₀}(U, s) < d`, `d < a`, `α_{i₀} > 0`, and
    `Ψ₂_{i₀}(s_{i₀}) - Ψ₂_{i₀}(s'_{i₀}) = Δv · (a + d)`, then:
      `Φ₂(s; U) - Φ₂(s'; U) > α_{i₀} · Δv · (a - d) > 0`. -/
theorem lyapunov2_strict_descent_dn {N : Nat}
    (C J : Fin N → Fin N → K) (α b : Fin N → K) (Psi2 : (i : Fin N) → K → K)
    (hSym : ∀ i j, J i j = J j i)
    (hDiag : ∀ i, J i i = 0)
    (hWeighted : ∀ i j, J i j = α i * C i j)
    (U : K) (s s' : Fin N → K) (i₀ : Fin N)
    (hOther : ∀ j, j ≠ i₀ → s' j = s j)
    (a d : K)
    (hα : (0 : K) < α i₀)
    (hΔv : (0 : K) < s i₀ - s' i₀)
    (hHyst : d < a)
    (hPsi : Psi2 i₀ (s i₀) - Psi2 i₀ (s' i₀) = (s i₀ - s' i₀) * (a + d))
    (hEnabled : U + b i₀ + finSum (fun j => C i₀ j * s j) < d) :
    α i₀ * ((s i₀ - s' i₀) * (a - d)) < lyapunov2 J α b Psi2 U s - lyapunov2 J α b Psi2 U s'
    ∧ (0 : K) < lyapunov2 J α b Psi2 U s - lyapunov2 J α b Psi2 U s' := by
  rw [lyapunov2_single_flip_identity C J α b Psi2 hSym hDiag hWeighted U s s' i₀ hOther]
  let h_loc := U + b i₀ + finSum (fun j => C i₀ j * s j)
  let Δv := s i₀ - s' i₀
  have hs_neg : s' i₀ - s i₀ = -Δv := (neg_sub (s i₀) (s' i₀)).symm
  have hPsi_neg : Psi2 i₀ (s' i₀) - Psi2 i₀ (s i₀) = -(Δv * (a + d)) := by
    rw [← neg_sub (Psi2 i₀ (s i₀)) (Psi2 i₀ (s' i₀)), hPsi]
  have hEqRHS : (s' i₀ - s i₀) * (h_loc + h_loc) - (Psi2 i₀ (s' i₀) - Psi2 i₀ (s i₀))
      = Δv * ((a + d) - (h_loc + h_loc)) := by
    rw [hs_neg, hPsi_neg, neg_mul, sub_eq_add_neg, neg_neg, add_comm, ← sub_eq_add_neg, ← mul_sub]
  change α i₀ * (Δv * (a - d)) < α i₀ * ((s' i₀ - s i₀) * (h_loc + h_loc) - (Psi2 i₀ (s' i₀) - Psi2 i₀ (s i₀)))
       ∧ (0 : K) < α i₀ * ((s' i₀ - s i₀) * (h_loc + h_loc) - (Psi2 i₀ (s' i₀) - Psi2 i₀ (s i₀)))
  rw [hEqRHS]
  have h1 : h_loc + h_loc < d + d := add_lt_add hEnabled hEnabled
  have h2 : a - d < (a + d) - (h_loc + h_loc) := by
    have h3 : (a + d) - (d + d) < (a + d) - (h_loc + h_loc) := sub_lt_sub_left h1 (a + d)
    have h4 : (a + d) - (d + d) = a - d := by
      rw [sub_eq_add_neg, neg_add, sub_eq_add_neg]
      calc (a + d) + (-d + -d)
          = a + (d + (-d + -d)) := add_assoc _ _ _
        _ = a + ((d + -d) + -d) := by rw [← add_assoc d (-d) (-d)]
        _ = a + (0 + -d) := by rw [add_neg_cancel]
        _ = a + -d := by rw [zero_add]
    rwa [h4] at h3
  have h3 := mul_lt_mul_of_pos_left h2 hΔv
  have h4 := mul_lt_mul_of_pos_left h3 hα
  have hPos : (0 : K) < α i₀ * (Δv * (a - d)) :=
    mul_pos hα (mul_pos hΔv (sub_pos.mpr hHyst))
  exact ⟨h4, lt_trans hPos h4⟩

/-- Any sequence of states along which a Lyapunov potential `Φ` strictly decreases is injective
    (no state can ever be revisited, excluding dynamic self-loops and guaranteeing termination
    on any finite state space). -/
theorem strict_descent_no_revisit {S : Type} (Φ : S → K) (seq : Nat → S)
    (hStep : ∀ n, Φ (seq (n + 1)) < Φ (seq n)) :
    ∀ i j, i < j → Φ (seq j) < Φ (seq i) := by
  intro i j hij
  induction j with
  | zero => omega
  | succ j ih =>
    by_cases h : i = j
    · subst h; exact hStep i
    · have hij' : i < j := by omega
      exact lt_trans (hStep j) (ih hij')

theorem strict_descent_injective {S : Type} (Φ : S → K) (seq : Nat → S)
    (hStep : ∀ n, Φ (seq (n + 1)) < Φ (seq n)) :
    ∀ i j, seq i = seq j → i = j := by
  intro i j heq
  apply Classical.byContradiction
  intro hne
  rcases Nat.lt_or_gt_of_ne hne with hlt | hgt
  · have h := strict_descent_no_revisit Φ seq hStep i j hlt
    rw [heq] at h
    exact lt_irrefl _ h
  · have h := strict_descent_no_revisit Φ seq hStep j i hgt
    rw [heq] at h
    exact lt_irrefl _ h

end Lyapunov

end MultistateHysterons
