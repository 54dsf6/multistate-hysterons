import MultistateHysterons.Basic
import MultistateHysterons.Lyapunov
import MultistateHysterons.Lemma4a_1D
import MultistateHysterons.BranchA_2D
import MultistateHysterons.BranchBC_2D
import MultistateHysterons.Witnesses

/-!
# MultistateHysterons — Lean 4 Formalization Root Module

Imports all formally verified components of the `multistate-hysterons` project:
1. `MultistateHysterons.Basic` — Polymorphic `LinOrdCommRing`, symbolic one-sided field `(W, D)`,
   and finite periodic orbit antichain / total-order theorems.
2. `MultistateHysterons.Lyapunov` — Weighted-reciprocal Lyapunov potential `Φ₂`, exact single-flip
   descent theorems (up & down), and non-revisitation / finite avalanche termination.
3. `MultistateHysterons.Lemma4a_1D` — 1D ordered `q`-state hysteron (non-monotone thresholds allowed):
   direction lock, unique monotone relaxation, arbitrary partial-relaxation monotone-jump invariance,
   order preservation, and 1D `T = 1`.
4. `MultistateHysterons.BranchA_2D` — 2D nonzero same-sign (`C₁₂ C₂₁ > 0`) dual partial orders,
   Stable Barrier Invariance at symbolic field `W`, Antichain Duality, 2D Quadrant-Crossing
   Obstruction, and `theorem1a_branchA` (`T = 1`).
5. `MultistateHysterons.BranchBC_2D` — Branch B (unidirectional + `G-cross`), Branch C (decoupled +
   simultaneous trigger interleaving), and unified `theorem1a_universal_nogo`.
6. `MultistateHysterons.Witnesses` — Kernel-verified exact integer positive-margin proofs for
   `T2b` (`b=0`, purely superelastic, `T=5`), `T2a` (`T=2` & sym-drive `[-130,+130]`), `T2c` (`T=3`),
   and negative rejection of the zero-margin regression witness.
-/
