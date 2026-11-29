# MODEL_SPEC.md — Formal Mathematical Contract for Linearly Coupled Ordered Multistate Hysterons

- **Project**: `multistate-hysterons` (Minimal Conditions for Subharmonic Memory in Linearly Coupled Ordered Multistate Hysterons)
- **Version**: `v1.0` (2026-11-29)
- **Scope**: Frozen mathematical definitions, coupling hierarchy, quasistatic event semantics, robustness margins, and scope exclusions. Every solver, witness verifier, proof, and Lean 4 formalization in this repository MUST conform strictly to this specification.

---

## 1. General Linearly Coupled Ordered $q$-State Hysteron Model

Consider $N \ge 1$ interacting hysteretic units indexed by $i \in \{1, \dots, N\}$.

### 1.1 State Space
Unit $i$ has a finite totally ordered state space of cardinality $q_i \ge 2$, represented by an ordered subset $S_i \subset \mathbb{R}$:
- **Standard ordered $q$-state representation**: $S_i = \{0, 1, \dots, q_i - 1\}$ (or integer-shifted, e.g., $S_i = \{-1, 0, +1\}$ for $q_i = 3$).
- The global configuration is $s = (s_1, \dots, s_N) \in \mathcal{S} = \prod_{i=1}^N S_i$.

### 1.2 Linear Local Field & Coupling Hierarchy
Under a global scalar driving field $U \in \mathbb{R}$, unit $i$ experiences the linear local field:
$$h_i(U, s) = U + b_i + \sum_{j=1}^N C_{ij} s_j, \qquad C_{ii} = 0,$$
where $b_i \in \mathbb{R}$ is an intrinsic local bias (e.g., point-defect random stress field in a strain glass) and $C \in \mathbb{R}^{N \times N}$ is the coupling matrix with zero diagonal.

We strictly distinguish **three algebraic coupling classes** (correcting ambiguity in prior literature):
1. **Strictly Symmetric (`strict_symmetric`)**:
   $$C = C^T \quad (C_{ij} = C_{ji}\ \forall i,j).$$
   Corresponds to a conservative bilinear interaction energy $E_{\text{int}} = -\frac{1}{2} s^T C s$ with uniform external-field coupling ($\alpha_i \equiv 1$).
2. **Weighted Reciprocal / Positively Symmetrizable (`weighted_reciprocal`)**:
   There exists a strictly positive diagonal matrix $D = \operatorname{diag}(\alpha_1, \dots, \alpha_N)$ ($\alpha_i > 0$) such that
   $$D C = C^T D = J = J^T \iff C = D^{-1} J.$$
   Corresponds to a conservative interaction energy $E_{\text{int}} = -\frac{1}{2} s^T J s$ with heterogeneous external-field coupling weights (e.g., distinct crystallographic Schmid factors $\alpha_i > 0$ under uniaxial stress).
   - For $N = 2$: `weighted_reciprocal` $\iff C_{12} C_{21} > 0$ or $C_{12} = C_{21} = 0$ (i.e., **same-sign coupling**, with degenerate one-way $C_{12}=0 \neq C_{21}$ handled separately as boundary of same-sign $C_{12} C_{21} \ge 0$).
   - For $N = 3$ with all off-diagonals nonzero: `weighted_reciprocal` $\iff \operatorname{sgn}(C_{ij}) = \operatorname{sgn}(C_{ji})$ for all $i \neq j$ and $C_{12} C_{23} C_{31} = C_{21} C_{32} C_{13}$.
3. **Non-Reciprocal / Non-Symmetrizable (`non_reciprocal`)**:
   No positive diagonal matrix $D > 0$ satisfies $DC = C^T D$.

### 1.3 Single-Unit Switching Thresholds (Ordered Nearest-Neighbor Transitions)
Enumerate $S_i = \{v_{i,0} < v_{i,1} < \dots < v_{i,q_i-1}\}$. Each adjacent link $(k, k+1)$ ($0 \le k \le q_i - 2$) has an up-threshold $a_{i,k}$ and a down-threshold $d_{i,k}$ satisfying strict hysteresis:
$$d_{i,k} < a_{i,k}.$$
- **Allowed elementary transitions** (nearest-neighbor only; direct jumps across intermediate states are NOT elementary transitions):
  - Up-transition $v_{i,k} \to v_{i,k+1}$ is enabled when $h_i(U, s) > a_{i,k}$.
  - Down-transition $v_{i,k+1} \to v_{i,k}$ is enabled when $h_i(U, s) < d_{i,k}$.
- **Stability of state $s$ at field $U$**:
  - **Strict stability**: For every $i$ with $s_i = v_{i,k}$:
    - if $k < q_i - 1$, then $h_i(U, s) < a_{i,k}$ (up-margin $a_{i,k} - h_i > 0$);
    - if $k > 0$, then $h_i(U, s) > d_{i,k-1}$ (down-margin $h_i - d_{i,k-1} > 0$).
  - An intermediate state $v_{i,k}$ ($0 < k < q_i - 1$) has a nonempty local stability window iff $d_{i,k-1} < a_{i,k}$.
- **Monotone-threshold subclass** (`monotone_thresholds`): $a_{i,0} < a_{i,1} < \dots < a_{i,q_i-2}$ and $d_{i,0} < d_{i,1} < \dots < d_{i,q_i-2}$. Any relaxation permitting $a_{i,k+1} < a_{i,k}$ or $d_{i,k+1} < d_{i,k}$ is explicitly tagged `non_monotone_thresholds`.

---

## 2. Canonical Specializations

### 2.1 Binary Benchmark (`binary`, $q_i = 2$)
$S_i = \{0, 1\}$, $b_i = 0$ (absorbed into thresholds), $d_{i,0} = u_i^- < u_i^+ = a_{i,0}$. Matches Meulblok & van Hecke (NJP 2026, `arXiv:2505.09517`) and Teunisse & van Hecke (RSOS 2025, `arXiv:2404.11344`).

### 2.2 Ferroelastic / Strain-Glass Ordered 3-State Model (`ferroelastic_3state`, $q_i = 3$)
$S_i = \{-1, 0, +1\}$ (austenite $0$, twin martensitic variants $\pm 1$), parameterized by $(b_i, r_i, f_i)$ with $-f_i < r_i < f_i$:
- Low link $(-1 \leftrightarrow 0)$: $d_{i,0} = -f_i$, $a_{i,0} = -r_i$.
- High link $(0 \leftrightarrow +1)$: $d_{i,1} = +r_i$, $a_{i,1} = +f_i$.
- Explicit stability conditions at field $h_i = U + b_i + \sum_{j \neq i} C_{ij} s_j$:
  - $s_i = -1$: strictly stable iff $h_i < -r_i$ (triggers $-1 \to 0$ at $U_{\text{up}} = -r_i - b_i - \sum_j C_{ij} s_j$).
  - $s_i = 0$: strictly stable iff $-f_i < h_i < +f_i$ (triggers $0 \to +1$ at $U_{\text{up}} = f_i - b_i - \sum_j C_{ij} s_j$; triggers $0 \to -1$ at $U_{\text{dn}} = -f_i - b_i - \sum_j C_{ij} s_j$).
  - $s_i = +1$: strictly stable iff $h_i > +r_i$ (triggers $+1 \to 0$ at $U_{\text{dn}} = r_i - b_i - \sum_j C_{ij} s_j$).
- **Subclasses**:
  - **Purely superelastic (`superelastic_3state`)**: $0 < r_i < f_i$ for all $i$ (zero residual strain at $h_i = 0$; standard double-flag loop). Note this automatically satisfies `monotone_thresholds` ($-r_i < f_i$ and $-f_i < r_i$).
  - **Zero-bias inversion-symmetric (`zero_bias`)**: $b_i = 0$ for all $i$. Under $R(s) = -s$, the dynamics is $\mathbb{Z}_2$-equivariant: $h_i(-U, -s) = -h_i(U, s)$.
- **General 4-threshold 3-state (`general_3state_4th`)**: arbitrary $(d_{i,0}, a_{i,0}, d_{i,1}, a_{i,1})$ with $d_{i,0} < a_{i,0}$, $d_{i,1} < a_{i,1}$, $d_{i,0} < a_{i,1}$.

---

## 3. Lyapunov Energy & Avalanche Termination Lemma

For any **weighted reciprocal** (`weighted_reciprocal`, including `strict_symmetric` with $\alpha_i = 1$) ordered $q$-state system with $D C = J = J^T$ ($\alpha_i > 0$) and constant step sizes $\Delta v_i = 1$ (e.g. $S_i = \{0, 1, \dots, q_i - 1\}$ or $\{-1, 0, +1\}$):

Define the piecewise-linear Lyapunov energy functional at fixed $U$:
$$\Phi(s; U) = -\frac{1}{2} \sum_{i \neq j} J_{ij} s_i s_j - \sum_i \alpha_i (U + b_i) s_i + \sum_i \alpha_i \Psi_i(s_i),$$
where $\Psi_i(v_{i,k+1}) - \Psi_i(v_{i,k}) = \frac{a_{i,k} + d_{i,k}}{2}$.
(For `ferroelastic_3state` with $\alpha_i = 1$: $\Psi_i(s_i) = \frac{f_i + r_i}{2} |s_i|$.)

**Lemma (Strict Energy Descent & Finite Termination)**:
At fixed $U$, every valid elementary single-unit transition $s \to s'$ satisfies:
$$\Delta \Phi = \Phi(s'; U) - \Phi(s; U) < -\alpha_i \frac{a_{i,k} - d_{i,k}}{2} < 0.$$
Consequently, for every weighted-reciprocal system, every asynchronous sequence of valid single-unit transitions at fixed $U$ visits no state twice and terminates in at most $|\mathcal{S}| - 1$ steps. **Dynamic self-loops are strictly impossible.**

---

## 4. Quasistatic Cyclic Driving & Orbit Semantics

Fix driving turning points $U_{\min} < U_{\max}$. A full cycle consists of an up-sweep $U: U_{\min} \to U_{\max}$ followed by a down-sweep $U: U_{\max} \to U_{\min}$.

### 4.1 Event-Driven Quasistatic Dynamics
- **Up-sweep** from strictly stable state $s$ at field $U$:
  1. Compute all enabled up-thresholds $U_i^{\uparrow}(s)$ for units $i$ with $s_i < v_{i,q_i-1}$.
  2. Let $U^* = \min_i U_i^{\uparrow}(s)$. If $U^* > U_{\max}$, no further flip occurs and the up-sweep ends at $(s, U_{\max})$.
  3. If $U^* < U_{\max}$ and the minimizer $i^*$ is unique (no tie), advance $U \leftarrow U^*$ and flip $s_{i^*} \to s_{i^*} + 1$.
  4. **Relaxation at fixed $U^*$ (right-sided limit $U^* + 0^+$)**:
     - **Avalanche-free (fundamental) orbit**: Immediately after the single flip, the new state $s'$ is **strictly stable** at $U^*$ (every allowed transition from $s'$ has strictly positive margin $> 0$).
     - **General avalanche semantics**: If one or more units are unstable at $(s', U^*)$, relax by elementary single-unit transitions until reaching a stable state. Specific tie-breaking rules (`unambiguous`, `most_unstable_first`, `arbitrary_asynchronous`) MUST always be explicitly stated in theorem hypotheses.
- **Down-sweep** from strictly stable state $s$ at field $U$: exact dual, taking $U^* = \max_i U_i^{\downarrow}(s)$ until $U^* < U_{\min}$.

### 4.2 Poincaré Map, Period $T$, and Robust Positive-Margin Acceptance
- Let $P: \mathcal{S}_{\text{stab}}(U_{\min}) \to \mathcal{S}_{\text{stab}}(U_{\min})$ be the one-cycle Poincaré map $P = F_{\downarrow} \circ F_{\uparrow}$.
- A state $A \in \mathcal{S}_{\text{stab}}(U_{\min})$ lies on a **periodic orbit of minimal period $T \ge 1$** iff $P^T(A) = A$ and $P^m(A) \neq A$ for all $1 \le m < T$.
- **Strict Positive-Margin Robustness Certificate** (mandatory for all published avalanche-free witnesses):
  Using exact rational arithmetic (`fractions.Fraction`), a witness is accepted as **open-neighborhood robust** iff:
  1. Every endpoint state (at $U_{\min}$ and $U_{\max}$) has strictly positive stability margin $> 0$;
  2. Every event threshold $U^*$ is strictly monotone along its half-sweep, strictly interior to $(U_{\min}, U_{\max})$, and strictly separated from all competing thresholds in the same direction (gap $> 0$);
  3. Immediately after every single-unit flip at $U^*$, EVERY allowed transition of the new state has strictly positive stability margin $> 0$.

---

## 5. Scope Exclusions (Explicit Boundaries)

To ensure exact alignment with `arXiv:2505.09517` (Meulblok & van Hecke, NJP 2026) and `arXiv:2210.13341` (Lindeman et al., PRL 2023):
- Our theorems apply to **ordered, linearly coupled multistate hysterons** where a single isolated unit ($N=1$) strictly obeys Return-Point Memory (RPM).
- Non-ordered internal state machines whose isolated $N=1$ unit already violates RPM or produces $T \ge 2$ (e.g., 4-state *togglerons*) and 2D non-monotone multi-well switches under vectorial driving are explicitly **outside** the scope of Theorem 1 ($N=2$ no-go).
- Binary encoding $s_i = x_i + y_i - 1$ maps $N$ ordered 3-state units into $2N$ constrained binary bits sharing identical local fields; we never claim a reduction in binary bit count, only in physical hysteretic units $N$ and fundamental period ceiling under reciprocal coupling.
