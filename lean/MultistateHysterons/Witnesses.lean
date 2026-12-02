/-!
# Exact Integer Positive-Margin Machine-Checked Witnesses (`T2b`, `T2a`, `T2c`)

Implements a zero-approximation, exact-integer quasistatic avalanche-free verifier directly
inside Lean 4 (`MODEL_SPEC.md` v1.2 §4.2) and proves by kernel computation (`decide`) with
**zero `sorry`** and **zero extra axioms**:

1. **`T2b_superelastic_b0_symmetric_T5_verified`** (`witnesses/n3_superelastic_b0_symmetric_t5_robust.json`):
   - `b = (0, 0, 0)`, purely superelastic `r = (7, 1, 1) > 0`, `f = (10, 9, 4)`,
     strictly symmetric `C = Cᵀ` (`C₁₂ = -14, C₁₃ = -13, C₂₃ = -9`), symmetric drive `[-10, +10]`.
   - Exact **16 single-unit events**, **0 avalanches**, min post-event stability margin = `1`,
     min competitor threshold gap = `1`, min endpoint stability margin = `2`.
   - Minimal Poincaré period `P` = **5**, half-cycle map `Q = -F_↑` minimal period = **5**,
     and equal-weight macroscopic total strain `S = s₀ + s₁ + s₂` minimal period = **5**!
2. **`T2a_ferroelastic_symmetric_T2_verified`** (`witnesses/n3_tristate_symmetric_t2_robust.json`):
   - `b = (-10, -10, -30)`, `r = (10, -11, 20)`, `f = (50, 30, 30)`, `C_off = (-60, -80, -80)`,
     drive `[-170, +90]`, exact **14 events**, **0 avalanches**, min margin = `1`, minimal period = **2**!
3. **`T2a_symdrive_bnonzero_T2_verified`** (`witnesses/n3_ferroelastic_bnonzero_symdrive_t2_robust.json`):
   - Controlled-variable shift to symmetric drive `[-130, +130]` with `b = (-50, -50, -70)`,
     exact **14 events**, **0 avalanches**, min margin = `1`, minimal period = **2**!
4. **`T2c_ferroelastic_b0_symmetric_T3_verified`** (`witnesses/n3_ferroelastic_b0_symmetric_t3_robust.json`):
   - `b = (0, 0, 0)`, `r = (3, -5, -13)`, `f = (11, 17, 19)`, `C_off = (-16, -24, -4)`,
     symmetric drive `[-28, +28]`, exact **24 events**, **0 avalanches**, min margin = `1`,
     minimal period = **3**!
5. **`zero_margin_regression_rejected`** (`witnesses/n3_tristate_symmetric_t2_original_zeromargin.json`):
   - Confirms the Lean kernel verifier strictly **REJECTS** the zero-margin regression witness!
-/

namespace MultistateHysterons.Witnesses

/-- Ordered 3-state configuration `s ∈ {-1, 0, +1}^3`. -/
structure State3 where
  s0 : Int
  s1 : Int
  s2 : Int
  deriving DecidableEq, Repr

def State3.isValid (s : State3) : Bool :=
  (s.s0 == -1 || s.s0 == 0 || s.s0 == 1) &&
  (s.s1 == -1 || s.s1 == 0 || s.s1 == 1) &&
  (s.s2 == -1 || s.s2 == 0 || s.s2 == 1)

def State3.get (s : State3) (i : Fin 3) : Int :=
  match i with
  | ⟨0, _⟩ => s.s0
  | ⟨1, _⟩ => s.s1
  | ⟨2, _⟩ => s.s2

def State3.addAt (s : State3) (i : Fin 3) (δ : Int) : State3 :=
  match i with
  | ⟨0, _⟩ => { s with s0 := s.s0 + δ }
  | ⟨1, _⟩ => { s with s1 := s.s1 + δ }
  | ⟨2, _⟩ => { s with s2 := s.s2 + δ }

def State3.neg (s : State3) : State3 :=
  ⟨-s.s0, -s.s1, -s.s2⟩

def State3.macroS (s : State3) : Int :=
  s.s0 + s.s1 + s.s2

/-- Parameters for an `N = 3` strictly symmetric (`C = Cᵀ`) ferroelastic 3-state hysteron system. -/
structure Ferro3Params where
  b0 : Int
  b1 : Int
  b2 : Int
  r0 : Int
  r1 : Int
  r2 : Int
  f0 : Int
  f1 : Int
  f2 : Int
  c01 : Int
  c02 : Int
  c12 : Int
  uMin : Int
  uMax : Int
  deriving DecidableEq, Repr

def Ferro3Params.b (p : Ferro3Params) : Fin 3 → Int
  | ⟨0, _⟩ => p.b0
  | ⟨1, _⟩ => p.b1
  | ⟨2, _⟩ => p.b2

def Ferro3Params.r (p : Ferro3Params) : Fin 3 → Int
  | ⟨0, _⟩ => p.r0
  | ⟨1, _⟩ => p.r1
  | ⟨2, _⟩ => p.r2

def Ferro3Params.f (p : Ferro3Params) : Fin 3 → Int
  | ⟨0, _⟩ => p.f0
  | ⟨1, _⟩ => p.f1
  | ⟨2, _⟩ => p.f2

def Ferro3Params.coupField (p : Ferro3Params) (s : State3) : Fin 3 → Int
  | ⟨0, _⟩ => p.c01 * s.s1 + p.c02 * s.s2
  | ⟨1, _⟩ => p.c01 * s.s0 + p.c12 * s.s2
  | ⟨2, _⟩ => p.c02 * s.s0 + p.c12 * s.s1

def Ferro3Params.isValidFerro (p : Ferro3Params) : Bool :=
  p.uMin < p.uMax &&
  (-p.f0 < p.r0 && p.r0 < p.f0) &&
  (-p.f1 < p.r1 && p.r1 < p.f1) &&
  (-p.f2 < p.r2 && p.r2 < p.f2)

def Ferro3Params.isPurelySuperelastic (p : Ferro3Params) : Bool :=
  p.isValidFerro && p.r0 > 0 && p.r1 > 0 && p.r2 > 0

def Ferro3Params.isZeroBiasSymDrive (p : Ferro3Params) : Bool :=
  p.b0 == 0 && p.b1 == 0 && p.b2 == 0 && p.uMin == -p.uMax

/-- External upward switching threshold `U_i^↑(s)` (valid when `s_i < 1`). -/
def Ferro3Params.threshUp (p : Ferro3Params) (s : State3) (i : Fin 3) : Int :=
  let a := if s.get i == -1 then -(p.r i) else p.f i
  a - p.b i - p.coupField s i

/-- External downward switching threshold `U_i^↓(s)` (valid when `s_i > -1`). -/
def Ferro3Params.threshDn (p : Ferro3Params) (s : State3) (i : Fin 3) : Int :=
  let d := if s.get i == 1 then p.r i else -(p.f i)
  d - p.b i - p.coupField s i

/-- Minimum stability margin of state `s` at external field `U` (strictly stable iff `> 0`). -/
def Ferro3Params.minStabMargin (p : Ferro3Params) (s : State3) (U : Int) : Option Int :=
  let units : List (Fin 3) := [⟨0, by decide⟩, ⟨1, by decide⟩, ⟨2, by decide⟩]
  let margins : List Int := units.foldl (fun acc i =>
    let si := s.get i
    let acc1 := if si < 1 then (p.threshUp s i - U) :: acc else acc
    let acc2 := if si > -1 then (U - p.threshDn s i) :: acc1 else acc1
    acc2) []
  match margins with
  | [] => none
  | m :: ms => some (ms.foldl min m)

/-- Result of a single strictly positive-margin avalanche-free half-sweep. -/
structure SweepResult where
  endState : State3
  events : Nat
  minPostMargin : Option Int
  minGap : Option Int
  minEndMargin : Int
  deriving DecidableEq, Repr

def optMin (a b : Option Int) : Option Int :=
  match a, b with
  | none, x => x
  | x, none => x
  | some x, some y => some (min x y)

def insertAsc (x : Int × Fin 3) : List (Int × Fin 3) → List (Int × Fin 3)
  | [] => [x]
  | y :: ys => if x.1 ≤ y.1 then x :: y :: ys else y :: insertAsc x ys

def sortAsc : List (Int × Fin 3) → List (Int × Fin 3)
  | [] => []
  | x :: xs => insertAsc x (sortAsc xs)

def insertDesc (x : Int × Fin 3) : List (Int × Fin 3) → List (Int × Fin 3)
  | [] => [x]
  | y :: ys => if x.1 ≥ y.1 then x :: y :: ys else y :: insertDesc x ys

def sortDesc : List (Int × Fin 3) → List (Int × Fin 3)
  | [] => []
  | x :: xs => insertDesc x (sortDesc xs)

def allDistinct {α : Type} [BEq α] : List α → Bool
  | [] => true
  | x :: xs => !(xs.any (· == x)) && allDistinct xs

/-- Exact avalanche-free upward sweep from `uMin` to `uMax` (`MODEL_SPEC.md` §4.2).
    Returns `none` if ANY margin, competitor gap, monotonicity, or post-event stability is `≤ 0`! -/
def runUpSweepAux (p : Ferro3Params) : Nat → State3 → Int → Nat → Option Int → Option Int → Option SweepResult
  | 0, _, _, _, _, _ => none
  | fuel + 1, s, curU, nEv, minPM, minG =>
    let units : List (Fin 3) := [⟨0, by decide⟩, ⟨1, by decide⟩, ⟨2, by decide⟩]
    let cands : List (Int × Fin 3) := units.filterMap fun i =>
      if s.get i < 1 then some (p.threshUp s i, i) else none
    let sorted := sortAsc cands
    match sorted with
    | [] =>
      match p.minStabMargin s p.uMax with
      | some em => if em > 0 then some ⟨s, nEv, minPM, minG, em⟩ else none
      | none => none
    | (uStar, unit) :: rest =>
      if uStar > p.uMax then
        -- No more triggers before uMax; verify endpoint stability at uMax
        match p.minStabMargin s p.uMax with
        | some em => if em > 0 then some ⟨s, nEv, minPM, minG, em⟩ else none
        | none => none
      else if uStar == p.uMax || uStar ≤ curU then
        none -- turning-point coincidence or non-monotone trigger
      else
        -- Check strict competitor gap
        let gapOpt : Option Int :=
          match rest with
          | [] => some 1000000 -- sentinel when no competitor exists (ignored below if none)
          | (uNext, _) :: _ => some (uNext - uStar)
        let gapOk : Bool :=
          match rest with
          | [] => true
          | (uNext, _) :: _ => uNext - uStar > 0
        if !gapOk then none
        else
          let minG' :=
            match rest with
            | [] => minG
            | (uNext, _) :: _ => optMin minG (some (uNext - uStar))
          let sNext := s.addAt unit 1
          match p.minStabMargin sNext uStar with
          | none => none
          | some pm =>
            if pm ≤ 0 then none -- AVALANCHE or zero margin -> REJECT!
            else
              let _ := gapOpt
              runUpSweepAux p fuel sNext uStar (nEv + 1) (optMin minPM (some pm)) minG'

def runUpSweep (p : Ferro3Params) (s0 : State3) : Option SweepResult :=
  if !p.isValidFerro || !s0.isValid then none
  else
    match p.minStabMargin s0 p.uMin with
    | none => none
    | some em0 =>
      if em0 ≤ 0 then none
      else
        match runUpSweepAux p 8 s0 p.uMin 0 none none with
        | none => none
        | some res => some { res with minEndMargin := min em0 res.minEndMargin }

/-- Exact avalanche-free downward sweep from `uMax` to `uMin`. -/
def runDnSweepAux (p : Ferro3Params) : Nat → State3 → Int → Nat → Option Int → Option Int → Option SweepResult
  | 0, _, _, _, _, _ => none
  | fuel + 1, s, curU, nEv, minPM, minG =>
    let units : List (Fin 3) := [⟨0, by decide⟩, ⟨1, by decide⟩, ⟨2, by decide⟩]
    let cands : List (Int × Fin 3) := units.filterMap fun i =>
      if s.get i > -1 then some (p.threshDn s i, i) else none
    let sorted := sortDesc cands
    match sorted with
    | [] =>
      match p.minStabMargin s p.uMin with
      | some em => if em > 0 then some ⟨s, nEv, minPM, minG, em⟩ else none
      | none => none
    | (uStar, unit) :: rest =>
      if uStar < p.uMin then
        match p.minStabMargin s p.uMin with
        | some em => if em > 0 then some ⟨s, nEv, minPM, minG, em⟩ else none
        | none => none
      else if uStar == p.uMin || uStar ≥ curU then
        none
      else
        let gapOk : Bool :=
          match rest with
          | [] => true
          | (uNext, _) :: _ => uStar - uNext > 0
        if !gapOk then none
        else
          let minG' :=
            match rest with
            | [] => minG
            | (uNext, _) :: _ => optMin minG (some (uStar - uNext))
          let sNext := s.addAt unit (-1)
          match p.minStabMargin sNext uStar with
          | none => none
          | some pm =>
            if pm ≤ 0 then none
            else runDnSweepAux p fuel sNext uStar (nEv + 1) (optMin minPM (some pm)) minG'

def runDnSweep (p : Ferro3Params) (s0 : State3) : Option SweepResult :=
  if !p.isValidFerro || !s0.isValid then none
  else
    match p.minStabMargin s0 p.uMax with
    | none => none
    | some em0 =>
      if em0 ≤ 0 then none
      else
        match runDnSweepAux p 8 s0 p.uMax 0 none none with
        | none => none
        | some res => some { res with minEndMargin := min em0 res.minEndMargin }

/-- One full quasistatic cycle `P = F_↓ ∘ F_↑` with strict positive margins & zero avalanches. -/
def runOneCycle (p : Ferro3Params) (s0 : State3) : Option (State3 × State3 × Nat × Option Int × Option Int × Int) :=
  match runUpSweep p s0 with
  | none => none
  | some up =>
    match runDnSweep p up.endState with
    | none => none
    | some dn =>
      some (up.endState, dn.endState, up.events + dn.events,
            optMin up.minPostMargin dn.minPostMargin,
            optMin up.minGap dn.minGap,
            min up.minEndMargin dn.minEndMargin)

/-- Summary of a verified robust avalanche-free periodic orbit.
    `minPostMargin` and `minGap` are `Option Int` (`none` when vacuously empty, e.g., zero-event
    fixed points or single-candidate steps), avoiding artificial sentinel truncation. -/
structure OrbitCert where
  period : Nat
  totalEvents : Nat
  minPostMargin : Option Int
  minGap : Option Int
  minEndMargin : Int
  lowStates : List State3
  macroSMin : List Int
  deriving DecidableEq, Repr

def optPosOk : Option Int → Bool
  | none => true
  | some m => m > 0

def verifyOrbitAux (p : Ferro3Params) (sInit : State3) :
    Nat → State3 → List State3 → Nat → Option Int → Option Int → Option Int → Option OrbitCert
  | 0, sCur, accStates, totEv, minPM, minG, minEMOpt =>
    if sCur == sInit then
      let states := accStates.reverse
      if states.isEmpty || !allDistinct states then none
      else
        match minEMOpt with
        | none => none
        | some minEM =>
          if optPosOk minPM && optPosOk minG && minEM > 0 then
            some ⟨states.length, totEv, minPM, minG, minEM, states, states.map State3.macroS⟩
          else none
    else none
  | k + 1, sCur, accStates, totEv, minPM, minG, minEMOpt =>
    match runOneCycle p sCur with
    | none => none
    | some (_, sNext, ev, pm, g, em) =>
      verifyOrbitAux p sInit k sNext (sCur :: accStates) (totEv + ev)
        (optMin minPM pm) (optMin minG g) (optMin minEMOpt (some em))

def verifyRobustOrbit (p : Ferro3Params) (sInit : State3) (T : Nat) : Option OrbitCert :=
  verifyOrbitAux p sInit T sInit [] 0 none none none

/-- Check minimal period of a list of integers (e.g. macroscopic total strain `S = ∑ s_i`). -/
def hasMinimalPeriod (xs : List Int) (T : Nat) : Bool :=
  xs.length == T &&
  (List.range T).all fun d =>
    if d == 0 || T % d != 0 then true
    else !(xs == (xs.drop d ++ xs.take d))

-- =====================================================================
-- 1. CROWN WITNESS `T2b`: b=0, Purely Superelastic, C=Cᵀ, Sym-Drive, T=5
-- =====================================================================

def paramsT2b : Ferro3Params :=
  { b0 := 0, b1 := 0, b2 := 0
    r0 := 7, r1 := 1, r2 := 1
    f0 := 10, f1 := 9, f2 := 4
    c01 := -14, c02 := -13, c12 := -9
    uMin := -10, uMax := 10 }

def initT2b : State3 := ⟨1, -1, -1⟩

/-- Half-cycle map `Q(s) = -F_↑(s)` for `T2b`. -/
def halfCycleQ (p : Ferro3Params) (s : State3) : Option State3 :=
  match runUpSweep p s with
  | none => none
  | some res => some res.endState.neg

def checkQPeriod5 (p : Ferro3Params) (s0 : State3) : Bool :=
  match halfCycleQ p s0 with
  | none => false
  | some s1 =>
    match halfCycleQ p s1 with
    | none => false
    | some s2 =>
      match halfCycleQ p s2 with
      | none => false
      | some s3 =>
        match halfCycleQ p s3 with
        | none => false
        | some s4 =>
          match halfCycleQ p s4 with
          | none => false
          | some s5 =>
            s5 == s0 && allDistinct [s0, s1, s2, s3, s4]

/-- **Machine-Checked Theorem (`T2b` Crown Witness)**:
    The zero-bias (`b = 0`), purely superelastic (`r = (7,1,1) > 0`), strictly symmetric
    (`C = Cᵀ`), symmetric-drive (`[-10, +10]`) `N = 3` ordered 3-state hysteron system has a
    strict positive-margin avalanche-free orbit with:
    - Exact minimal Poincaré period `T = 5` (exceeding binary strictly symmetric `N = 4` ceiling `T_max = 3`)
    - Exact minimal half-cycle `Q`-period = `5`
    - Exact minimal macroscopic strain `S = ∑ s_i` period = `5` (`[-1, -1, 0, -1, -1]`)
    - Exactly `16` single-unit events, `0` avalanches, `minPostMargin = 1`, `minGap = 1`, `minEndMargin = 2`. -/
theorem T2b_superelastic_b0_symmetric_T5_verified :
    paramsT2b.isPurelySuperelastic = true ∧
    paramsT2b.isZeroBiasSymDrive = true ∧
    checkQPeriod5 paramsT2b initT2b = true ∧
    verifyRobustOrbit paramsT2b initT2b 5 =
      some {
        period := 5
        totalEvents := 16
        minPostMargin := some 1
        minGap := some 1
        minEndMargin := 2
        lowStates := [⟨1, -1, -1⟩, ⟨0, -1, 0⟩, ⟨-1, 0, 1⟩, ⟨-1, 1, -1⟩, ⟨0, 0, -1⟩]
        macroSMin := [-1, -1, 0, -1, -1]
      } ∧
    hasMinimalPeriod [-1, -1, 0, -1, -1] 5 = true := by
  decide

-- =====================================================================
-- 2. WITNESS `T2a`: Ferroelastic Strictly Symmetric T=2 (Original & Sym-Drive)
-- =====================================================================

def paramsT2a : Ferro3Params :=
  { b0 := -10, b1 := -10, b2 := -30
    r0 := 10, r1 := -11, r2 := 20
    f0 := 50, f1 := 30, f2 := 30
    c01 := -60, c02 := -80, c12 := -80
    uMin := -170, uMax := 90 }

def initT2a : State3 := ⟨-1, -1, -1⟩

/-- **Machine-Checked Theorem (`T2a` Witness)**:
    `N = 3` strictly symmetric ferroelastic 3-state system achieves robust avalanche-free `T = 2`
    with `14` events, `minPostMargin = 1`, `minGap = 9`, `minEndMargin = 10`, and macro `S` period `2`. -/
theorem T2a_ferroelastic_symmetric_T2_verified :
    paramsT2a.isValidFerro = true ∧
    verifyRobustOrbit paramsT2a initT2a 2 =
      some {
        period := 2
        totalEvents := 14
        minPostMargin := some 1
        minGap := some 9
        minEndMargin := 10
        lowStates := [⟨-1, -1, -1⟩, ⟨0, -1, -1⟩]
        macroSMin := [-3, -2]
      } ∧
    hasMinimalPeriod [-3, -2] 2 = true := by
  decide

def paramsT2aSymDrive : Ferro3Params :=
  { b0 := -50, b1 := -50, b2 := -70
    r0 := 10, r1 := -11, r2 := 20
    f0 := 50, f1 := 30, f2 := 30
    c01 := -60, c02 := -80, c12 := -80
    uMin := -130, uMax := 130 }

/-- **Machine-Checked Theorem (`T2a` Controlled Symmetric-Drive Witness)**:
    Under strictly symmetric drive `[-130, +130]` with nonzero bias `b = (-50, -50, -70)`,
    robust avalanche-free `T = 2` exists (`14` events, `minPostMargin = 1`, `minGap = 9`, `minEndMargin = 10`). -/
theorem T2a_symdrive_bnonzero_T2_verified :
    paramsT2aSymDrive.isValidFerro = true ∧
    (paramsT2aSymDrive.uMin == -paramsT2aSymDrive.uMax) = true ∧
    verifyRobustOrbit paramsT2aSymDrive initT2a 2 =
      some {
        period := 2
        totalEvents := 14
        minPostMargin := some 1
        minGap := some 9
        minEndMargin := 10
        lowStates := [⟨-1, -1, -1⟩, ⟨0, -1, -1⟩]
        macroSMin := [-3, -2]
      } := by
  decide

-- =====================================================================
-- 3. WITNESS `T2c`: Zero-Bias Ferroelastic Strictly Symmetric T=3 (and Q=3!)
-- =====================================================================

def paramsT2c : Ferro3Params :=
  { b0 := 0, b1 := 0, b2 := 0
    r0 := 3, r1 := 2, r2 := -3
    f0 := 13, f1 := 3, f2 := 10
    c01 := -16, c02 := -13, c12 := -11
    uMin := -28, uMax := 28 }

def initT2c : State3 := ⟨-1, 0, -1⟩

def checkQPeriod3 (p : Ferro3Params) (s0 : State3) : Bool :=
  match halfCycleQ p s0 with
  | none => false
  | some s1 =>
    match halfCycleQ p s1 with
    | none => false
    | some s2 =>
      match halfCycleQ p s2 with
      | none => false
      | some s3 =>
        s3 == s0 && allDistinct [s0, s1, s2]

/-- **Machine-Checked Theorem (`T2c` Witness)**:
    Zero-bias strictly symmetric symmetric-drive `[-28, +28]` ferroelastic `T = 3` (`24` events,
    `0` avalanches, `minPostMargin = 1`, `minGap = 1`, `minEndMargin = 2`, exact `Q`-period = `3`). -/
theorem T2c_ferroelastic_b0_symmetric_T3_verified :
    paramsT2c.isValidFerro = true ∧
    paramsT2c.isZeroBiasSymDrive = true ∧
    checkQPeriod3 paramsT2c initT2c = true ∧
    verifyRobustOrbit paramsT2c initT2c 3 =
      some {
        period := 3
        totalEvents := 24
        minPostMargin := some 1
        minGap := some 1
        minEndMargin := 2
        lowStates := [⟨-1, 0, -1⟩, ⟨-1, -1, 0⟩, ⟨0, -1, -1⟩]
        macroSMin := [-2, -2, -2]
      } := by
  decide

-- =====================================================================
-- 3a2. PURELY SUPERELASTIC (`r_i > 0`) ZERO-BIAS `T = 3` (`Q = 3`) WITNESS
-- =====================================================================

def paramsT2cSuperelastic : Ferro3Params :=
  { b0 := 0, b1 := 0, b2 := 0
    r0 := 1, r1 := 8, r2 := 9
    f0 := 29, f1 := 26, f2 := 18
    c01 := -32, c02 := -37, c12 := -41
    uMin := -97, uMax := 97 }

def initT2cSuperelastic : State3 := ⟨-1, -1, -1⟩

/-- **Machine-Checked Purely Superelastic `T = 3` (`Q = 3`) Witness**:
    Completes the exact purely superelastic (`r_i > 0`) period spectrum `T ∈ {1, 3, 5}`
    with `28` single-unit events, zero avalanches, margins `(1, 1, 1)`, and visible `S_lo = (-3, -2, -2)`. -/
theorem T2c_superelastic_b0_symmetric_T3_verified :
    paramsT2cSuperelastic.isPurelySuperelastic = true ∧
    paramsT2cSuperelastic.isZeroBiasSymDrive = true ∧
    halfCycleQ paramsT2cSuperelastic ⟨-1, -1, -1⟩ = some ⟨0, -1, -1⟩ ∧
    halfCycleQ paramsT2cSuperelastic ⟨0, -1, -1⟩ = some ⟨-1, 0, -1⟩ ∧
    halfCycleQ paramsT2cSuperelastic ⟨-1, 0, -1⟩ = some ⟨-1, -1, -1⟩ ∧
    verifyRobustOrbit paramsT2cSuperelastic initT2cSuperelastic 3 =
      some {
        period := 3
        totalEvents := 28
        minPostMargin := some 1
        minGap := some 1
        minEndMargin := 1
        lowStates := [⟨-1, -1, -1⟩, ⟨-1, 0, -1⟩, ⟨0, -1, -1⟩]
        macroSMin := [-3, -2, -2]
      } ∧
    hasMinimalPeriod [-3, -2, -2] 3 = true := by
  decide

-- =====================================================================
-- 3a3. 2D SAINT-VENANT LATTICE `T = 5` (`Q = 5`) INTEGER WITNESS (`T2b-2D`)
-- =====================================================================

def paramsT2b2D : Ferro3Params :=
  { b0 := 0, b1 := 0, b2 := 0
    r0 := 1048606, r1 := 287091, r2 := 152303
    f0 := 1380553, f1 := 1228250, f2 := 484250
    c01 := -1972250, c02 := -1685159, c12 := -1228250
    uMin := -1380553, uMax := 1380553 }

/-- **Machine-Checked 2D Saint-Venant Crystal-Lattice `T = 5` (`Q = 5`) Witness**:
    Exact integer realization at `r1=(0,0), r2=(-4,1), r3=(3,1)` with `16` events,
    zero avalanches, margins `(179644, 152303, 152303)`. -/
theorem T2b_st_venant_2d_lattice_T5_verified :
    paramsT2b2D.isPurelySuperelastic = true ∧
    paramsT2b2D.isZeroBiasSymDrive = true ∧
    halfCycleQ paramsT2b2D ⟨1, -1, -1⟩ = some ⟨-1, 1, -1⟩ ∧
    halfCycleQ paramsT2b2D ⟨-1, 1, -1⟩ = some ⟨0, -1, 0⟩ ∧
    halfCycleQ paramsT2b2D ⟨0, -1, 0⟩ = some ⟨0, 0, -1⟩ ∧
    halfCycleQ paramsT2b2D ⟨0, 0, -1⟩ = some ⟨-1, 0, 1⟩ ∧
    halfCycleQ paramsT2b2D ⟨-1, 0, 1⟩ = some ⟨1, -1, -1⟩ ∧
    verifyRobustOrbit paramsT2b2D initT2b 5 =
      some {
        period := 5
        totalEvents := 16
        minPostMargin := some 179644
        minGap := some 152303
        minEndMargin := 152303
        lowStates := [⟨1, -1, -1⟩, ⟨0, -1, 0⟩, ⟨-1, 0, 1⟩, ⟨-1, 1, -1⟩, ⟨0, 0, -1⟩]
        macroSMin := [-1, -1, 0, -1, -1]
      } ∧
    hasMinimalPeriod [-1, -1, 0, -1, -1] 5 = true := by
  decide

-- =====================================================================
-- 3b. ZERO-EVENT ACHIEVABILITY WITNESSES FOR `Q = 1` AND `Q = 2` (`T = 1`)
-- =====================================================================

def paramsQ1 : Ferro3Params :=
  { b0 := 0, b1 := 0, b2 := 0
    r0 := 1, r1 := 1, r2 := 1
    f0 := 3, f1 := 3, f2 := 3
    c01 := 0, c02 := 0, c12 := 0
    uMin := -1, uMax := 1 }

def paramsQ2 : Ferro3Params :=
  { b0 := 0, b1 := 0, b2 := 0
    r0 := 1, r1 := 1, r2 := 1
    f0 := 3, f1 := 3, f2 := 3
    c01 := -4, c02 := 0, c12 := 0
    uMin := -1, uMax := 1 }

/-- **Machine-Checked Witness (`Q = 1`, `T = 1`, zero events)**:
    Completes explicit achievability of `Q ∈ {1, 2, 3, 5}` in `T3 (Full)`. -/
theorem Q1_zero_event_verified :
    paramsQ1.isPurelySuperelastic = true ∧
    paramsQ1.isZeroBiasSymDrive = true ∧
    halfCycleQ paramsQ1 ⟨0, 0, 0⟩ = some ⟨0, 0, 0⟩ ∧
    verifyRobustOrbit paramsQ1 ⟨0, 0, 0⟩ 1 =
      some {
        period := 1
        totalEvents := 0
        minPostMargin := none
        minGap := none
        minEndMargin := 2
        lowStates := [⟨0, 0, 0⟩]
        macroSMin := [0]
      } := by
  decide

/-- **Machine-Checked Witness (`Q = 2`, `T = 1`, zero events)**:
    `Q(1,-1,0) = (-1,1,0)` and `Q(-1,1,0) = (1,-1,0)`, so `Q`-period = `2` and `P = Q²`-period = `1`. -/
theorem Q2_zero_event_verified :
    paramsQ2.isPurelySuperelastic = true ∧
    paramsQ2.isZeroBiasSymDrive = true ∧
    halfCycleQ paramsQ2 ⟨1, -1, 0⟩ = some ⟨-1, 1, 0⟩ ∧
    halfCycleQ paramsQ2 ⟨-1, 1, 0⟩ = some ⟨1, -1, 0⟩ ∧
    verifyRobustOrbit paramsQ2 ⟨1, -1, 0⟩ 1 =
      some {
        period := 1
        totalEvents := 0
        minPostMargin := none
        minGap := none
        minEndMargin := 2
        lowStates := [⟨1, -1, 0⟩]
        macroSMin := [0]
      } := by
  decide

-- =====================================================================
-- 4. NEGATIVE REGRESSION CONTROL: Zero-Margin Witness MUST Be Rejected
-- =====================================================================

def paramsZeroMarginRegression : Ferro3Params :=
  { b0 := -1, b1 := -1, b2 := -3
    r0 := 1, r1 := -1, r2 := 2
    f0 := 5, f1 := 3, f2 := 3
    c01 := -6, c02 := -8, c12 := -8
    uMin := -17, uMax := 9 }

/-- **Machine-Checked Negative Control**:
    The historical zero-margin candidate (`r = (1, -1, 2)`) is strictly REJECTED (`none`). -/
theorem zero_margin_regression_rejected :
    verifyRobustOrbit paramsZeroMarginRegression ⟨-1, -1, -1⟩ 2 = none := by
  decide

end MultistateHysterons.Witnesses
