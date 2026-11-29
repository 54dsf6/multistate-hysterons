# MODEL_SPEC.md — Formal Mathematical Contract for Linearly Coupled Ordered Multistate Hysterons

- **Project**: `multistate-hysterons`
- **Version**: `v1.2` (2026-11-29; frozen per `docs/audit_round3_T1a_v3_T3.md` §2.3 & §6)
- **Scope**: Frozen mathematical definitions, coupling hierarchy, unified symbolic one-sided-limit event semantics `(W, D)`, robustness margins for avalanche-free witnesses, and scope boundaries.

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
$$h_i(U, s) = U + b_i + \sum_{j=1}^N C_{ij} s_j, \qquad C_{ii} = 0.$$
Coupling classes:
1. **Strictly Symmetric (`strict_symmetric`)**: $C = C^T$.
2. **Weighted Reciprocal (`weighted_reciprocal`)**: $\exists\, D = \operatorname{diag}(\alpha_1, \dots, \alpha_N)$ with $\alpha_i > 0$ such that $DC = C^T D = J = J^T$. (For $N = 2$ with nonzero coupling: $C_{12} C_{21} > 0$; unidirectional $C_{12}=0, C_{21}\neq 0$ is **not** positively symmetrizable and belongs to the wider `same_sign` class $C_{12} C_{21} \ge 0$.)
3. **Non-Reciprocal (`non_reciprocal`)**: No positive diagonal $D > 0$ satisfies $DC = C^T D$.

### 1.3 Single-Unit Thresholds & Legal Triples
Each adjacent link $(k, k+1)$ ($0 \le k \le q_i - 2$) satisfies strict hysteresis $d_{i,k} < a_{i,k}$.
Define the set of **legal** state-unit-direction triples:
$$\mathcal{L} := \{(s, i, \uparrow) : s_i = v_{i,k},\ k < q_i - 1\} \cup \{(s, i, \downarrow) : s_i = v_{i,k},\ k > 0\},$$
with external switching thresholds:
$$U_i^{\uparrow}(s) := a_{i,k} - b_i - \sum_{j \neq i} C_{ij} s_j, \qquad U_i^{\downarrow}(s) := d_{i,k-1} - b_i - \sum_{j \neq i} C_{ij} s_j.$$
A state $s$ is **strictly stable** at real field $U$ iff every legal margin is strictly positive:
$$m_i^{\uparrow}(s, U) := U_i^{\uparrow}(s) - U > 0, \qquad m_i^{\downarrow}(s, U) := U - U_i^{\downarrow}(s) > 0.$$
The **monotone-threshold subclass (`monotone_thresholds`)** additionally requires $a_{i,0} < \dots < a_{i,q_i-2}$ and $d_{i,0} < \dots < d_{i,q_i-2}$.

---

## 2. Canonical Specializations

- **Binary benchmark (`binary`, $q_i = 2$)**: $S_i = \{0, 1\}$, $b_i = 0$, $d_{i,0} = u_i^- < u_i^+ = a_{i,0}$.
- **Ferroelastic / Strain-Glass ordered 3-state (`ferroelastic_3state`, $q_i = 3$)**: $S_i = \{-1, 0, +1\}$, $-f_i < r_i < f_i$, with $d_{i,0} = -f_i$, $a_{i,0} = -r_i$, $d_{i,1} = +r_i$, $a_{i,1} = +f_i$.
  - **Purely superelastic (`superelastic_3state`)**: $0 < r_i < f_i$ for all $i$ (isolated single-unit double-flag loop has zero residual strain at $h_i = 0$; a frustrated coupled cluster may still retain nonzero equilibrium states at $U = 0$).
  - **Zero-bias (`zero_bias`)**: $b_i = 0$ for all $i$.
- **General 4-threshold 3-state (`general_3state_4th`)**: arbitrary $(d_{i,0}, a_{i,0}, d_{i,1}, a_{i,1})$ with $d_{i,0} < a_{i,0}$, $d_{i,1} < a_{i,1}$, $d_{i,0} < a_{i,1}$.

---

## 3. Lyapunov Energy & Finite Avalanche Termination

For any `weighted_reciprocal` system ($DC = J = J^T$, $\alpha_i > 0$) with arbitrary state spacings $\Delta v_{i,k} := v_{i,k+1} - v_{i,k} > 0$, define at fixed $U$:
$$\Phi(s; U) = -\frac{1}{2} \sum_{i \neq j} J_{ij} s_i s_j - \sum_i \alpha_i (U + b_i) s_i + \sum_i \alpha_i \Psi_i(s_i), \quad \Psi_i(v_{i,k+1}) - \Psi_i(v_{i,k}) = \Delta v_{i,k} \frac{a_{i,k} + d_{i,k}}{2}.$$
Every strictly enabled elementary transition across link $(k, k+1)$ at fixed $U$ lowers $\Phi$ by strictly more than $\alpha_i \Delta v_{i,k}(a_{i,k}-d_{i,k})/2 > 0$, guaranteeing finite termination ($\le |\mathcal{S}|-1$ steps) and absence of dynamic self-loops.

---

## 4. Unified Symbolic One-Sided Event Semantics & Deterministic Relaxation

Let $U: [0, \mathcal{T}] \to \mathbb{R}$ be a continuous piecewise-monotone periodic scalar protocol ($U(0) = U(\mathcal{T})$) with turning points $0 = t_0 < t_1 < \dots < t_M = \mathcal{T}$.

### 4.1 Unified Event & Relaxation Semantics `(W, D)`
At any trigger field $U^* \in \mathbb{R}$ on a sweep of direction $\mathrm{dir} \in \{+1, -1\}$, define the **symbolic one-sided field** $W = (U^*, \mathrm{dir})$ ordered lexicographically against $\mathbb{R}$:
- $r < (U^*, +1) \iff r \le U^*$ and $(U^*, +1) < r \iff U^* < r$;
- $r < (U^*, -1) \iff r < U^*$ and $(U^*, -1) < r \iff U^* \le r$.

A legal transition $(z, i, \uparrow) \in \mathcal{L}$ is **enabled at $W$** iff $U_i^{\uparrow}(z) < W$; $(z, i, \downarrow) \in \mathcal{L}$ is **enabled at $W$** iff $U_i^{\downarrow}(z) > W$. (Equivalently, strict-inequality evaluation at $U^* + \mathrm{dir}\cdot\varepsilon$ for every sufficiently small $\varepsilon > 0$.) A state $z$ is **stable at $W$** iff it has no enabled transitions at $W$.

**Unified Quasistatic Step** on an increasing segment $U: U_{\text{start}} \to U_{\text{end}}$ ($U_{\text{start}} < U_{\text{end}}$) from a state $s$ strictly stable at $U_{\text{start}}$:
1. Compute $U^* := \min \{ U_i^{\uparrow}(s) : (s, i, \uparrow) \in \mathcal{L} \}$ (with $\min \emptyset = +\infty$).
2. If $U^* > U_{\text{end}}$, the segment terminates at $(s, U_{\text{end}})$. (Turning-point coincidence $U^* = U_{\text{end}}$ is excluded by `(G-turn)`.)
3. If $U^* < U_{\text{end}}$, advance to symbolic field $W = (U^*, +1)$ and relax $s$ using the **single unified deterministic memoryless terminating one-sided relaxation rule** $\mathcal{R}(z, U^*, \mathrm{dir})$:
   - Starting from $z^{(0)} = s$, while $z^{(m)}$ has one or more enabled transitions at $W$ (including the case of simultaneous tied minimizers, e.g., in decoupled Branch C), apply $z^{(m+1)} = \mathcal{R}(z^{(m)}, U^*, \mathrm{dir})$ until reaching a state $s_{\mathrm{end}}$ stable at $W$.
   - Continue scanning strictly above $U^*$ on $(U^*, U_{\text{end}}]$.
4. Downward segments ($U_{\text{start}} > U_{\text{end}}$) are exact duals using $U^* = \max \{ U_i^{\downarrow}(s) : (s, i, \downarrow) \in \mathcal{L} \}$ and $W = (U^*, -1)$.

**Well-definedness of Poincaré Map $P$**: Whenever `(G-turn)` holds and every reachable event along $[0, \mathcal{T}]$ from $\mathcal{S}_{\mathrm{stab}}(U(0))$ has finite event count and terminating well-defined $\mathcal{R}$ (guaranteed under each branch of `Theorem 1a v3`, and for all robust avalanche-free witnesses), the one-cycle evolution defines a single-valued map $P: \mathcal{S}_{\mathrm{stab}}(U(0)) \to \mathcal{S}_{\mathrm{stab}}(U(0))$, and two trajectories occupying the same stable state at the same driving phase $(t, \mathrm{dir})$ coalesce identically.

### 4.2 Strict Positive-Margin Acceptance Criterion (Robust Avalanche-Free Witnesses)
For any **avalanche-free robust witness** (stronger than general `(W, D)` semantics), exact rational arithmetic (`fractions.Fraction`) MUST additionally verify:
1. Every turning-point state has strictly positive stability margin $> 0$;
2. Every event threshold $U^*$ is strictly monotone along its half-sweep, strictly interior to $(U_{\min}, U_{\max})$, and has a **unique** trigger unit with strictly positive gap $> 0$ to all competing same-direction thresholds;
3. Immediately after the single trigger flip at $U^*$, every legal up/down transition of the new state has strictly positive stability margin $> 0$ (zero avalanches, hence completely independent of tie-breaking rule $\mathcal{R}$).

---

## 5. Scope Boundaries & Prior-Literature Alignment

- **Isolated unit property**: By `proofs/theorem_n2_reciprocal_nogo_v3.md` Lemma 4a(4), an isolated ordered $q$-state unit ($N=1$) has minimal period $T = 1$ on $\mathcal{S}_{\mathrm{stab}}(H(0))$ under any generic periodic scalar driving protocol. *(Note: $T = 1$ is distinct from full Return-Point Memory; monotone-threshold isolated units additionally satisfy full RPM.)*
- **Non-ordered multistate units**: 4-state *togglerons* (Meulblok & van Hecke, NJP 2026, `arXiv:2505.09517`) and 2D non-monotone three-well switches under vectorial driving (Lindeman et al., PRL 2023, `arXiv:2210.13341`) lie outside the ordered linear-field class defined in §1.
- **Binary benchmark scope**: The `arXiv:2505.09517` Table SI counts ($N=3$ strictly symmetric: $0$ classes; $N=4$ strictly symmetric: $62$ $T=2$, $6$ $T=3$, $0$ $T \ge 4$) apply strictly to **fundamental (avalanche-free) orbits**, not general avalanche dynamics.
