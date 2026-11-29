# Supplemental Material Outline & Technical Appendix Architecture

**Companion to**: *Minimal Conditions and Exact Parity Selection for Subharmonic Memory in Coupled Ordered Multistate Hysterons* (PRL submission draft)

---

## S1. Formal Model Contract & Unified Symbolic One-Sided Event Semantics (`MODEL_SPEC.md` v1.2)
- Ordered $q_i$-state units $S_i = \{v_{i,0} < \dots < v_{i,q_i-1}\} \subset \mathbb{R}$, linear local field $h_i(U,s) = U + b_i + \sum_{j \neq i} C_{ij} s_j$, three-tier coupling hierarchy (`strict_symmetric` $C=C^T$, `weighted_reciprocal` $DC = J = J^T$ with $D > 0$, `non_reciprocal`).
- Scaled Lyapunov potential $\Phi(s;U)$ for arbitrary state spacings $\Delta v_{i,k} > 0$, proving strict single-flip descent $\Delta \Phi < -\alpha_i \Delta v_{i,k} (a_{i,k}-d_{i,k})/2 < 0$ and finite avalanche termination without dynamic self-loops.
- Lexicographic symbolic one-sided field $W = (U^*, \mathrm{dir})$ unifying initial triggering (including simultaneous ties in decoupled Branch C) and avalanche relaxation under a single deterministic memoryless terminating rule $\mathcal{R}(z, U^*, \mathrm{dir})$.
- Strict positive-margin acceptance criteria for avalanche-free witnesses (`MODEL_SPEC.md` §4.2).

## S2. Complete Proof of Theorem 1 (`T1a` v3.1: $N = 2$ Same-Sign Ordered Multistate No-Go)
- Full self-contained reproduction of [theorem_n2_reciprocal_nogo_v3.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/proofs/theorem_n2_reciprocal_nogo_v3.md):
  - **Branch A ($C_{12}C_{21} > 0$, `G-turn` + `G-sep`)**: Proposition 0 (hyperplane codimension & disjoint trigger stability), Lemma 1 (Stable Barrier Invariance at $W$), Corollary 1 (flow & Poincaré monotonicity), Lemma 2 (antichain duality $\preceq_\sigma \leftrightarrow \preceq_{-\sigma}$), Lemma 3 (2D quadrant-crossing obstruction $Q_{\mathrm{I}} \not\to Q_{\mathrm{III}}$).
  - **Branch B ($C_{12} = 0, C_{21} \neq 0$, `G-turn` + `G-cross`) & Branch C ($C_{12}=C_{21}=0$, `G-turn`)**: Lemma 4a (1D non-monotone-threshold direction lock, unique monotone relaxation from strictly stable states, partial-relaxation monotone-jump invariance, 1D $T=1$), Lemma 4b (simultaneous decoupled interleaving & unidirectional cascade invariance).
  - Explicit boundary counterexamples (`tests/test_audit_boundary_cases.py`) demonstrating necessity of strict initial stability (`P0-A`) and `G-cross` (`P0-B`), plus positive verification of 5-state non-monotone partial relaxation, `G-cross` interleaving, and simultaneous decoupled ties.

## S3. Lean 4 Machine-Checked Formalization & Axiom Audit (`lean/`)
- Honest scope statement (per Round 4 independent audit):
  - **Kernel-verified (Lean 4.36.0, 0 `sorry`, 0 `native_decide`, standard core axioms `[propext, Classical.choice, Quot.sound]` only)**: polymorphic `LinOrdCommRing K` order-ring library (`Basic.lean`), scaled weighted-reciprocal Lyapunov energy descent (`Lyapunov.lean`), 1D non-monotone Lemma 4a(1)–(4) (`Lemma4a_1D.lean`), 2D stable barrier invariance, antichain duality, quadrant-crossing obstruction, and stable-domain subtype `theorem1a_branchA_on_domain` deriving `hMono` directly from `hTrace` (`BranchA_2D.lean`), Branch B interleaving invariance & unified `theorem1a_universal_nogo` (`BranchBC_2D.lean`), and exact integer `decide` proofs for `T2b` ($T=5, Q=5, S$-period 5), `T2a` (original & symmetric-drive `[-130,+130]`), `T2c` ($T=3, Q=3$), `Q1`/`Q2` zero-event witnesses, and zero-margin rejection (`Witnesses.lean`).
  - **Analytical bridge**: mapping continuous piecewise-monotone driving protocols under `G-turn`/`G-sep`/`G-cross`/`D` to the finite elementary-trace abstraction (`JointTraceBranchA` / `SameSignRegime`) is proved analytically in S2.
- Clean build & `#print axioms` log archived in [lean_build.log](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/reports/lean_build.log) (16/16 jobs, 22 audited theorems).

## S4. Exact Rational Farkas/Gordan Certificate Bundles & Zero-Dependency Replay (`certificates/`)
- Formal statement of Gordan's / Farkas' alternative for homogeneous strict linear systems: $\exists x \in \mathbb{R}^n,\, Ax > 0 \iff \neg \exists y \ge 0,\, \sum y_j = 1,\, A^T y = 0$.
- Proof of 100% losslessness of the $(Z_k \times S_3)$ canonical minimum-vertex reduction for `T3 (Full)` (NO invalid $Z_2$ quotient on $\mathcal{L}$, NO depth cap).
- Complete inventory of the three independently audited certificate bundles verified under `python3 -O scripts/verify_certificates.py q4 n2_tristate t3_full` (85,135 total exact rational systems, zero `numpy`/`scipy` dependencies):
  1. `certificates/q4/` (`T3 Q4`, 17,427 systems: 1,794 SAT int + 4,386 Farkas + 11,247 opposite-row);
  2. `certificates/n2_tristate/` (`T1c`, $N=2$ arbitrary $C_{12}, C_{21} \in \mathbb{R}$, uniform spacing $S_i=\{-1,0,+1\}$, single up/down sweep, $T=2\dots 9$, 6,737 systems: 510 SAT int + 118 Farkas + 6,109 opposite-row);
  3. `certificates/t3_full/` (`T3 Full`, 60,971 systems: 20,013 SAT int + 22,627 Farkas + 18,331 opposite-row; canonical simple-cycle prefix extinction at 7 vertices; exact minimal $Q$-spectrum $\{1,2,3,5\} \implies T \in \{1,3,5\}$).
- Cross-verification against independent scalar basis evaluator (`reports/round4_independent_rows.py`, 100% match across all 804 `T3` and 106 `T1c` half-paths).

## S5. Complete Exact Witness Tables, Event Sequences & Exact 6-Binary Embedding (`witnesses/`, `tests/`)
- Full parameter tables, exact switching thresholds $U^*$, post-event margins, competitor gaps, endpoint margins, and macroscopic observables for:
  - `T2b` (`n3_superelastic_b0_symmetric_t5_robust.json`),
  - **Exact 6-binary strictly symmetric embedding of `T2b`** ($s_i = x_i + y_i - 1$, zero intra-pair coupling, block inter-pair $K_{2i+\alpha, 2j+\beta} = C_{ij}$, $a=(-34,-17,-24,-14,-23,-18)$, $d=(-37,-20,-32,-22,-26,-21)$, 16 events, 0 avalanches, $T=5$, no illegal $(0,1)$; independently verified in `tests/test_t2b_6binary_embedding.py`),
  - `T2b-2D-Lattice` (`n3_superelastic_b0_st_venant_2d_lattice_t5_robust.json`),
  - `T2a` & `T2a-SymDrive` (`n3_tristate_symmetric_t2_robust.json`, `n3_ferroelastic_bnonzero_symdrive_t2_robust.json`),
  - `T2c` (`n3_ferroelastic_b0_symmetric_t3_robust.json`),
  - `B1` weighted-reciprocal binary control (`n3_binary_weighted_reciprocal_t2_robust.json`),
  - `Q1` & `Q2` zero-event witnesses, and the zero-margin negative control.
- Explicit self-contained proof of the **$Q(O) = O$ Orbit-Parity Lemma** separating pure $\mathbb{Z}_2$ equivariance ($P = Q^2$, which forbids only self-dual even-$T$ orbits) from the `T3 Full` polyhedral exclusion of all partner-pair even cycles ($Q(O) \neq O$, $k = 2T$).

## S6. Elastic Compatibility Kernel Derivations (`C2`)
- 2D square-to-rectangle St. Venant compatibility kernel $C_{ij} = -A_0 \cos(4\theta_{ij})/r_{ij}^2 = -A_0(\Delta x^4 - 6\Delta x^2\Delta y^2 + \Delta y^4)/(\Delta x^2+\Delta y^2)^3$: proof of exact rationality on $\mathbb{Z}^2$ and full geometry of the 38 lattice hits, highlighting $\mathbf{r}_1=(0,0), \mathbf{r}_2=(-4,1), \mathbf{r}_3=(3,1)$ (7.72% normalized margin).
- Exact contraction of the 3D isotropic Kelvin Green's tensor $G_{ik}(\mathbf{r})$ for deviatoric pure-shear Eshelby force dipoles $P = \mathrm{diag}(+1,-1,0)$ yielding $C_{ij}^{\mathrm{3D}}(\mathbf{r}) \propto -[(-4+8\nu) - 12\nu(n_x^2+n_y^2) + 15(n_x^2-n_y^2)^2]/r^3$, demonstrating 19 $\mathbb{Z}^3$ hits at $\nu=1/3$ (best margin 4.96%).

## S7. Macroscopic Observables, Disorder Robustness & Multi-Cluster Ensemble Readout (`C3`)
- Exact thermodynamic identity $\mathcal{A}_n = \int_{-U_0}^{+U_0}(S_\downarrow(U) - S_\uparrow(U))\,dU = W_n - U_{\min}(S_{\text{end}} - S_{\text{lo}})$ and total $T$-cycle dissipation $\sum_{n=1}^T \mathcal{A}_n = \sum_{n=1}^T W_n > 0$.
- Disorder survival curves ($\sigma \in [0.5\%, 15\%]$, 2,000 trials/point) and analytical $1/\sqrt{M}$ vs $O(1)$ phase-synchronized ensemble scaling for experimental readout (nanobeam XRD, nanoindentation, calorimetry, acoustic emission).
