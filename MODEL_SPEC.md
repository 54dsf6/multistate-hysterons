# MODEL_SPEC.md — Formal Mathematical Contract for Linearly Coupled Ordered Multistate Hysterons

- **Project**: `multistate-hysterons`
- **Version**: `v1.1` (2026-11-29; revised per `docs/independent_audit_T1a_T2b.md` §3.4)
- **Scope**: Frozen mathematical definitions, coupling hierarchy, one-sided-limit event semantics, deterministic relaxation contract, robustness margins, and scope boundaries.

---

## 1. General Linearly Coupled Ordered $q$-State Hysteron Model

Consider $N \ge 1$ interacting hysteretic units indexed by $i \in \{1, \dots, N\}$.

### 1.1 State Space
Unit $i$ has a finite totally ordered state space of cardinality $q_i \ge 2$, represented by strictly increasing real values:
$$S_i = \{v_{i,0} < v_{i,1} < \dots < v_{i,q_i-1}\} \subset \mathbb{R}.$$
The global state space is $\mathcal{S} = \prod_{i=1}^N S_i$.
For $s \in \mathcal{S}$ with $s_i = v_{i,k}$:
- The **upward neighbor** (when $k < q_i - 1$) is $s^{(i,+)}$ obtained by replacing $s_i = v_{i,k}$ with $v_{i,k+1}$.
- The **downward neighbor** (when $k > 0$) is $s^{(i,-)}$ obtained by replacing $s_i = v_{i,k}$ with $v_{i,k-1}$.

### 1.2 Linear Local Field & Three-Tier Coupling Hierarchy
Under a global scalar driving field $U \in \mathbb{R}$, unit $i$ experiences the linear local field:
$$h_i(U, s) = U + b_i + \sum_{j=1}^N C_{ij} s_j, \qquad C_{ii} = 0,$$
where $b_i \in \mathbb{R}$ is an intrinsic local bias and $C \in \mathbb{R}^{N \times N}$ is the coupling matrix.

Coupling classes:
1. **Strictly Symmetric (`strict_symmetric`)**: $C = C^T$.
2. **Weighted Reciprocal (`weighted_reciprocal`)**: $\exists\, D = \operatorname{diag}(\alpha_1, \dots, \alpha_N)$ with $\alpha_i > 0$ such that $DC = C^T D = J = J^T$ (equivalently $C = D^{-1} J$).
   - Note for $N = 2$: `weighted_reciprocal` with nonzero coupling is equivalent to $C_{12} C_{21} > 0$. Unidirectional coupling ($C_{12} = 0, C_{21} \neq 0$) is **not** positively symmetrizable and is treated separately in `same_sign` ($C_{12} C_{21} \ge 0$).
3. **Non-Reciprocal (`non_reciprocal`)**: No positive diagonal $D > 0$ satisfies $DC = C^T D$.

### 1.3 Single-Unit Thresholds & Elementary Transitions
Each adjacent link $(k, k+1)$ ($0 \le k \le q_i - 2$) has switching thresholds $d_{i,k} < a_{i,k}$ (strict hysteresis).
- **Elementary transitions** (nearest-neighbor only):
  - Up-transition $s \to s^{(i,+)}$ is **strictly enabled** at $(s, U)$ iff $k < q_i - 1$ and $h_i(U, s) > a_{i,k}$.
  - Down-transition $s \to s^{(i,-)}$ is **strictly enabled** at $(s, U)$ iff $k > 0$ and $h_i(U, s) < d_{i,k-1}$.
- **External trigger thresholds** for state $s$ with $s_i = v_{i,k}$:
  $$U_i^{\uparrow}(s) := a_{i,k} - b_i - \sum_{j \neq i} C_{ij} s_j \quad (k < q_i - 1), \qquad U_i^{\downarrow}(s) := d_{i,k-1} - b_i - \sum_{j \neq i} C_{ij} s_j \quad (k > 0).$$
- **Strict stability at field $U$**: State $s$ is **strictly stable** at $U$ iff every defined stability margin is strictly positive:
  $$m_i^{\uparrow}(s, U) := U_i^{\uparrow}(s) - U > 0 \quad (\forall\, k < q_i - 1), \qquad m_i^{\downarrow}(s, U) := U - U_i^{\downarrow}(s) > 0 \quad (\forall\, k > 0).$$
- **Monotone-threshold subclass (`monotone_thresholds`)**: $a_{i,0} < \dots < a_{i,q_i-2}$ and $d_{i,0} < \dots < d_{i,q_i-2}$. Without this restriction, the model is tagged `non_monotone_thresholds`.

---

## 2. Canonical Specializations

- **Binary benchmark (`binary`, $q_i = 2$)**: $S_i = \{0, 1\}$, $b_i = 0$, $d_{i,0} = u_i^- < u_i^+ = a_{i,0}$.
- **Ferroelastic / Strain-Glass ordered 3-state (`ferroelastic_3state`, $q_i = 3$)**: $S_i = \{-1, 0, +1\}$, $-f_i < r_i < f_i$, with $d_{i,0} = -f_i$, $a_{i,0} = -r_i$, $d_{i,1} = +r_i$, $a_{i,1} = +f_i$.
  - **Purely superelastic (`superelastic_3state`)**: $0 < r_i < f_i$ for all $i$. *(Refers to the isolated single-unit hysteresis loop having zero residual strain at $h_i = 0$; a frustrated coupled cluster may still retain nonzero equilibrium states at $U = 0$.)*
  - **Zero-bias (`zero_bias`)**: $b_i = 0$ for all $i$.
- **General 4-threshold 3-state (`general_3state_4th`)**: arbitrary $(d_{i,0}, a_{i,0}, d_{i,1}, a_{i,1})$ with $d_{i,0} < a_{i,0}$, $d_{i,1} < a_{i,1}$, $d_{i,0} < a_{i,1}$.

---

## 3. Lyapunov Energy & Finite Avalanche Termination

For any `weighted_reciprocal` system ($DC = J = J^T$, $\alpha_i > 0$) with **arbitrary** state spacings $\Delta v_{i,k} := v_{i,k+1} - v_{i,k} > 0$, define at fixed $U$:
$$\Phi(s; U) = -\frac{1}{2} \sum_{i \neq j} J_{ij} s_i s_j - \sum_i \alpha_i (U + b_i) s_i + \sum_i \alpha_i \Psi_i(s_i),$$
where $\Psi_i(v_{i,0}) = 0$ and $\Psi_i(v_{i,k+1}) - \Psi_i(v_{i,k}) = \Delta v_{i,k} \cdot \frac{a_{i,k} + d_{i,k}}{2}$.

**Lemma (Strict Energy Descent).** At fixed $U$, every strictly enabled elementary transition $s \to s^{(i,\pm)}$ across link $(k, k+1)$ satisfies
$$\Delta \Phi = \Phi(s^{(i,\pm)}; U) - \Phi(s; U) < -\alpha_i \Delta v_{i,k} \frac{a_{i,k} - d_{i,k}}{2} < 0.$$
Hence every asynchronous sequence of strictly enabled elementary transitions at fixed $U$ terminates in at most $|\mathcal{S}| - 1$ steps; dynamic self-loops are impossible.

---

## 4. Quasistatic One-Sided-Limit Event Semantics & Deterministic Relaxation

Let $U: [0, \mathcal{T}] \to \mathbb{R}$ be a continuous piecewise-monotone periodic scalar driving protocol ($U(0) = U(\mathcal{T})$) with turning points $0 = t_0 < t_1 < \dots < t_M = \mathcal{T}$.

### 4.1 One-Sided-Limit Quasistatic Evolution
On an increasing segment $U: U_{\text{start}} \to U_{\text{end}}$ ($U_{\text{start}} < U_{\text{end}}$) starting from a strictly stable state $s$ at $U_{\text{start}}$:
1. Compute $U^* := \min \{ U_i^{\uparrow}(s) : s_i < v_{i,q_i-1} \}$ (with $\min \emptyset = +\infty$).
2. **Termination**: If $U^* > U_{\text{end}}$, the segment terminates at $(s, U_{\text{end}})$. Boundary coincidence $U^* = U_{\text{end}}$ is rejected as non-generic (non-robust endpoint).
3. **Triggering**: If $U^* < U_{\text{end}}$ and the minimizer $i^*$ is unique (no competing tie $U_j^{\uparrow}(s) = U^*$ for $j \neq i^*$), the field advances to the **right-sided limit $U^* + 0^+$** and executes the elementary trigger flip $s \to s^{(i^*,+)}$.
4. **Fixed-field relaxation at $U^* + 0^+$**:
   - At $U^* + 0^+$, a transition $z \to z^{(j,+)}$ is enabled if $U_j^{\uparrow}(z) \le U^*$ (strictly if $< U^*$), and $z \to z^{(j,-)}$ is enabled if $U_j^{\downarrow}(z) > U^*$.
   - **Avalanche-free (fundamental) event**: Immediately after $s \to s^{(i^*,+)}$, the state $s^{(i^*,+)}$ is **strictly stable** at $U^*$ ($m_j^{\uparrow}(s^{(i^*,+)}, U^*) > 0$ and $m_j^{\downarrow}(s^{(i^*,+)}, U^*) > 0$ for all $j$), so no avalanche occurs.
   - **Deterministic memoryless avalanche relaxation**: When avalanches occur, a **deterministic relaxation rule** is a fixed function $\mathcal{R}(z, U, \text{dir})$ that, given any unstable state $z$, field $U$, and sweep direction $\text{dir} \in \{+1, -1\}$, selects a unique enabled elementary transition (e.g., `most_unstable_first`), with **no hidden history dependence** outside $(z, U, \text{dir})$. Under a terminating deterministic memoryless rule, the one-cycle evolution defines a single-valued Poincaré map $P: \mathcal{S}_{\text{stab}}(U(0)) \to \mathcal{S}_{\text{stab}}(U(0))$, and two trajectories reaching the same state at the same $(t, \text{dir})$ coalesce identically. *(Non-deterministic asynchronous choice is a transition relation, not a function, and is outside single-valued Poincaré map statements unless explicitly stated.)*

Downward segments ($U_{\text{start}} > U_{\text{end}}$) are defined by the exact dual using $U^* = \max \{ U_i^{\downarrow}(s) : s_i > v_{i,0} \}$ and the **left-sided limit $U^* - 0^+$**.

### 4.2 Strict Positive-Margin Acceptance Criterion (Avalanche-Free Witnesses)
A rational witness is certified **open-neighborhood robust** (relative open neighborhood within its constrained parameter manifold, e.g. $b=0$ or $C=C^T$) iff, in exact rational arithmetic (`fractions.Fraction`):
1. Every turning-point state has strictly positive stability margin $> 0$;
2. Every event threshold $U^*$ is strictly monotone along its half-sweep, strictly interior to $(U_{\min}, U_{\max})$, and strictly separated from all competing same-direction thresholds (gap $> 0$);
3. Immediately after every elementary flip at $U^*$, every allowed up/down transition of the new state has strictly positive stability margin $> 0$.

---

## 5. Scope Boundaries & Prior-Literature Alignment

- **Isolated unit property**: As proved in `proofs/theorem_n2_reciprocal_nogo_v2.md` Lemma 4a, a single isolated ordered $q$-state unit ($N=1$) has $T = 1$ under any periodic scalar driving protocol. *(Note: $T = 1$ does not by itself imply full Return-Point Memory under non-monotone thresholds; monotone-threshold isolated units additionally satisfy full RPM.)*
- **Non-ordered multistate units**: 4-state *togglerons* (Meulblok & van Hecke, NJP 2026, `arXiv:2505.09517`) and 2D non-monotone three-well switches under vectorial driving (Lindeman et al., PRL 2023, `arXiv:2210.13341`) lie outside the ordered linear-field class defined in §1.
- **Binary benchmark scope**: The `arXiv:2505.09517` Table SI counts ($N=3$ strictly symmetric: $0$ classes; $N=4$ strictly symmetric: $62$ $T=2$, $6$ $T=3$, $0$ $T \ge 4$) apply strictly to **fundamental (avalanche-free) orbits**, not general avalanche dynamics.
