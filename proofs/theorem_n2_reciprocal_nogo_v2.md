# Theorem 1a (v2): Universal No-Go Theorem for $N = 2$ Same-Sign / Reciprocal Ordered Multistate Hysterons

- **Version**: `v2.0` (2026-11-29; revised to close all P0 audit items in `docs/independent_audit_T1a_T2b.md` §§3.2–3.4)
- **Model contract**: `MODEL_SPEC.md` (`v1.1`)
- **Audit resolution summary**:
  1. Replaced the informal simultaneous-event clause with an **explicit finite-hyperplane genericity condition `(G)`** for $C_{12}C_{21} > 0$, proving rigorously that distinct states NEVER share a trigger threshold and never hit zero-margin boundaries under one-sided-limit semantics ($U^* \pm 0^+$).
  2. Separated the degenerate boundary $C_{12} C_{21} = 0$ (unidirectional $C_{12}=0, C_{21}\neq 0$ and decoupled $C_{12}=C_{21}=0$) into standalone **Lemmas 4a–4b**, proving 1D period-1 rigidity under piecewise-monotone signals with jumps and **exact interleaving invariance** of monotone 1-unit cascades.
  3. Unified state notation to arbitrary ordered real sets $S_i = \{v_{i,0} < \dots < v_{i,q_i-1}\}$ and explicit deterministic memoryless relaxation rules.

---

## 1. Theorem Statement

Let $N = 2$ linearly coupled ordered multistate hysterons satisfy `MODEL_SPEC.md` v1.1 with finite totally ordered state sets $S_1 = \{v_{1,0} < \dots < v_{1,q_1-1}\} \subset \mathbb{R}$, $S_2 = \{v_{2,0} < \dots < v_{2,q_2-1}\} \subset \mathbb{R}$, local fields $h_1(U,s) = U + b_1 + C_{12} s_2$ and $h_2(U,s) = U + b_2 + C_{21} s_1$, and strict hysteresis $d_{i,k} < a_{i,k}$ on every link (monotone thresholds are **not** required).

Let $U: [0, \mathcal{T}] \to \mathbb{R}$ be any continuous piecewise-monotone periodic scalar protocol with turning points $0 = t_0 < t_1 < \dots < t_M = \mathcal{T}$, evolving under a **deterministic memoryless terminating relaxation rule** $\mathcal{R}(z, U, \text{dir})$ (`MODEL_SPEC.md` §4.1), inducing a well-defined one-cycle Poincaré map $P: \mathcal{S}_{\text{stab}}(U(0)) \to \mathcal{S}_{\text{stab}}(U(0))$.

Assume:
1. **(Same-sign coupling)** $C_{12} C_{21} \ge 0$.
2. **(Explicit finite-hyperplane genericity `(G)`)**:
   - **(G-turn)** No turning-point field equals any state's switching threshold: $U(t_r) \neq U_i^{\uparrow}(s)$ and $U(t_r) \neq U_i^{\downarrow}(s)$ for all $r \in \{0, \dots, M\}$, $s \in \mathcal{S}$, $i \in \{1, 2\}$.
   - **(G-sep)** Whenever $C_{12} C_{21} > 0$, all switching thresholds across distinct state-unit-direction triples are pairwise distinct:
     $$U_i^{\alpha}(s) \neq U_{i'}^{\alpha'}(s') \quad \text{whenever } (s, i, \alpha) \neq (s', i', \alpha'),\quad \alpha, \alpha' \in \{\uparrow, \downarrow\}.$$
   *(Remark: we prove in Proposition 0 below that when $C_{12}C_{21} > 0$, `(G-turn)` and `(G-sep)` exclude only finitely many proper linear hyperplanes in parameter space $(b, a, d, C, U(t_r))$, hence hold on an explicit open dense full-measure set.)*

**Theorem 1a (v2).** *Under hypotheses (1)–(2), every periodic orbit of the one-cycle Poincaré map $P$ has minimal period $T = 1$.*

---

## 2. Proof of Genericity Non-Degeneracy (Case $C_{12} C_{21} > 0$)

### Proposition 0 (No Structural Coincidences When $C_{12} C_{21} > 0$)
*Assume $C_{12} \neq 0$ and $C_{21} \neq 0$. For any two distinct triples $(s, i, \alpha) \neq (s', i', \alpha')$ with $s, s' \in S_1 \times S_2$, $i, i' \in \{1, 2\}$, and $\alpha, \alpha' \in \{\uparrow, \downarrow\}$, the equation $U_i^{\alpha}(s) = U_{i'}^{\alpha'}(s')$ is either impossible (never holds) or defines a proper linear hyperplane in the parameter space $(b, a, d, C)$.*

**Proof.** Write $U_i^{\alpha}(s) = \theta_{i,k}^{\alpha} - b_i - C_{i, 3-i} s_{3-i}$, where $\theta_{i,k}^{\uparrow} = a_{i,k}$ (for $s_i = v_{i,k}$) and $\theta_{i,k}^{\downarrow} = d_{i,k-1}$.
- **Case A**: $(i, s_i, \alpha) = (i', s'_{i'}, \alpha')$. Since $(s, i, \alpha) \neq (s', i', \alpha')$, we must have $s_{3-i} \neq s'_{3-i}$. Then
  $$U_i^{\alpha}(s) - U_i^{\alpha}(s') = -C_{i, 3-i} (s_{3-i} - s'_{3-i}) \neq 0$$
  automatically because $C_{i,3-i} \neq 0$ and $s_{3-i} \neq s'_{3-i}$! Thus equality is strictly impossible.
- **Case B**: $(i, s_i, \alpha) \neq (i', s'_{i'}, \alpha')$. Then the single-unit threshold parameters $\theta_{i,k}^{\alpha}$ and $\theta_{i',k'}^{\alpha'}$ are distinct independent coordinates of $(a, d)$ (unless $i = i'$, $\alpha \neq \alpha'$, and the same link $d_{i,k} < a_{i,k}$ is compared — in which case $s_{3-i} = s'_{3-i}$ gives $a_{i,k} - d_{i,k} > 0$, impossible, and $s_{3-i} \neq s'_{3-i}$ gives $a_{i,k} - d_{i,k} = C_{i,3-i}(s_{3-i} - s'_{3-i})$, a proper hyperplane!). In every remaining subcase, the coefficient of $\theta_{i,k}^{\alpha}$ is $+1$ and that of $\theta_{i',k'}^{\alpha'}$ is $-1$, defining a proper linear hyperplane.

Since $\mathcal{S}$ is finite, there are at most $(4 q_1 q_2)^2$ proper hyperplanes, so `(G-sep)` holds on an open dense full-measure subset of $\{C_{12}C_{21} > 0\}$. $\square$

### Consequence of `(G-sep)` + `(G-turn)` for One-Sided-Limit Semantics
Whenever $C_{12} C_{21} > 0$ and `(G)` holds:
1. **Strict event separation**: If two trajectories $x(t)$ and $y(t)$ are in distinct states $x \neq y$ at time $t$, then the sets of switching thresholds of $x$ and $y$ are **strictly disjoint**. Hence at any trigger instant $t^*$ where one trajectory (say $x$) triggers at $U^* = U_i^{\alpha}(x)$, the other trajectory $y$ is **strictly stable** at $U^*$ (every margin of $y$ at $U^*$ is strictly $> 0$), and remains strictly stable at $U^* \pm \varepsilon$ for all sufficiently small $\varepsilon > 0$.
2. **No zero-margin avalanche boundaries**: At trigger field $U^* = U_i^{\alpha}(x)$, for any state $z \in \mathcal{S}$ visited during the subsequent avalanche at $U^* \pm 0^+$, every threshold $U_j^{\beta}(z)$ with $(z, j, \beta) \neq (x, i, \alpha)$ satisfies $U_j^{\beta}(z) \neq U^*$. (And $(x, i, \alpha)$ itself is no longer at $x$ once flipped; if $x$ were ever revisited at $U^*$, finite termination would fail — impossible by the Lyapunov Lemma in `MODEL_SPEC.md` §3.) Therefore, at every avalanche step of $x$ at $U^* \pm 0^+$, every enabled transition is **strictly enabled** at exact field $U^*$ (never relying on an equality tie), and the right/left-sided limit $U^* \pm 0^+$ coincides identically with exact strict-inequality evaluation at $U^*$.
3. **Confluence**: If $x(t) = y(t)$ at any instant, deterministic memoryless evolution guarantees $x(\tau) = y(\tau)$ for all $\tau \ge t$.

---

## 3. Proof for Strictly Coupled Same-Sign Case ($C_{12} C_{21} > 0$)

Let $\sigma \in \{+1, -1\}$ satisfy $\sigma C_{12} > 0$ and $\sigma C_{21} > 0$. Define the **invariant partial order** $\preceq_\sigma$ and **transverse partial order** $\preceq_{-\sigma}$ on $S_1 \times S_2$:
$$(x_1, x_2) \preceq_\sigma (y_1, y_2) \iff x_1 \le y_1 \ \wedge\ \sigma x_2 \le \sigma y_2,$$
$$(x_1, x_2) \preceq_{-\sigma} (y_1, y_2) \iff x_1 \le y_1 \ \wedge\ \sigma x_2 \ge \sigma y_2.$$

### Lemma 1 (Stable Barrier Invariance Under $\preceq_\sigma$)
*Fix any field $U \in \mathbb{R}$, and let $y = (y_1, y_2)$ be strictly stable at $U$.*
1. *If $z \preceq_\sigma y$, then every strictly enabled elementary transition $z \to z'$ at field $U$ satisfies $z' \preceq_\sigma y$.*
2. *Dually, if $y \preceq_\sigma z$, then every strictly enabled elementary transition $z \to z'$ at field $U$ satisfies $y \preceq_\sigma z'$.*

**Proof.** We prove (1); (2) is dual. Let $z = (z_1, z_2) \preceq_\sigma y$ ($z_1 \le y_1$, $\sigma z_2 \le \sigma y_2$).
- **Unit 1 flip**: Because transitions are nearest-neighbor ($v_{1,k} \to v_{1,k \pm 1}$), $z'_1 > y_1$ can occur only if $z_1 = y_1 = v_{1,k}$ and unit 1 flips upward. Then
  $$h_1(U, z) - h_1(U, y) = (\sigma C_{12}) \cdot \sigma(z_2 - y_2) \le 0,$$
  so $h_1(U, z) \le h_1(U, y) < a_{1,k}$ (strict stability of $y$), forbidding the upward flip.
- **Unit 2 flip**: Moving $\sigma z'_2 > \sigma y_2$ via a nearest-neighbor flip can occur only if $z_2 = y_2 = v_{2,\ell}$ and unit 2 flips in the direction increasing $\sigma s_2$. Then
  $$\sigma \big(h_2(U, z) - h_2(U, y)\big) = (\sigma C_{21})(z_1 - y_1) \le 0.$$
  - If $\sigma = +1$: $h_2(U, z) \le h_2(U, y) < a_{2,\ell}$, forbidding $v_{2,\ell} \to v_{2,\ell+1}$.
  - If $\sigma = -1$: $h_2(U, z) \ge h_2(U, y) > d_{2,\ell-1}$, forbidding $v_{2,\ell} \to v_{2,\ell-1}$.

By induction on the finite number of strictly enabled avalanche steps at fixed $U$ (guaranteed by Proposition 0 + Lyapunov termination), the entire avalanche from $z$ remains $\preceq_\sigma y$ (respectively $\succeq_\sigma y$), independently of tie-breaking rule $\mathcal{R}$. $\square$

### Corollary 1 (Monotonicity of the Quasistatic Flow and Poincaré Map)
*Assume $C_{12} C_{21} > 0$ and `(G)`. If two stable states at time $t_0$ satisfy $x(t_0) \preceq_\sigma y(t_0)$, then $x(t) \preceq_\sigma y(t)$ for all $t \ge t_0$. In particular, $P$ is $\preceq_\sigma$-monotone.*

**Proof.** Between switching events, $x(t)$ and $y(t)$ are constant. If at some $t$, $x(t) = y(t)$, confluence keeps $x(\tau) = y(\tau)$ for all $\tau \ge t$. Otherwise $x(t) \neq y(t)$, so by Proposition 0 (Consequence 1), at the next switching instant $t^*$, exactly one trajectory (say $x$) triggers at $U^*$ while $y$ is strictly stable at $U^*$, and every avalanche step of $x$ at $U^* \pm 0^+$ is strictly enabled at $U^*$ (Consequence 2). By Lemma 1, $x(t^{*+}) \preceq_\sigma y(t^*)$ (and symmetrically if $y$ triggers). By induction over the finitely many events in $[t_0, t]$, $x(t) \preceq_\sigma y(t)$. $\square$

### Lemma 2 (Periodic Orbits Are $\preceq_\sigma$-Antichains and $\preceq_{-\sigma}$-Chains)
*Every periodic orbit $O = \{x^{(0)}, \dots, x^{(T-1)}\}$ of $P$ is a $\preceq_\sigma$-antichain and therefore strictly totally ordered under $\preceq_{-\sigma}$.*

**Proof.** If $x^{(a)} \prec_\sigma x^{(b)}$ with $d = (b-a) \bmod T \in \{1, \dots, T-1\}$, iterating the $\preceq_\sigma$-monotone map $P^d$ yields $x^{(a)} \prec_\sigma P^d(x^{(a)}) \preceq_\sigma \dots \preceq_\sigma P^{Td}(x^{(a)}) = x^{(a)}$, contradicting antisymmetry. For $N=2$ and totally ordered $S_1, S_2$, any two $\preceq_\sigma$-incomparable points $x, y$ satisfy $x_1 \neq y_1$, $x_2 \neq y_2$, and $(y_1 - x_1) \cdot \sigma(y_2 - x_2) < 0$, which is precisely strict comparability under $\preceq_{-\sigma}$. $\square$

### Lemma 3 (2D Quadrant-Crossing Obstruction)
*Assume $C_{12} C_{21} > 0$ and `(G)`. Then $T = 1$.*

**Proof.** Suppose for contradiction $T \ge 2$. Since $O$ is a finite $\preceq_{-\sigma}$-chain (Lemma 2) and $P|_O$ is a $T$-cycle ($T \ge 2$), $P|_O$ cannot preserve $\preceq_{-\sigma}$; hence there exist $u, v \in O$ with $u \prec_{-\sigma} v$ and $P(v) \prec_{-\sigma} P(u)$.
Define $\Delta(t) := (v_1(t) - u_1(t),\, -\sigma(v_2(t) - u_2(t))) \in \mathbb{R}^2$.
- Strict Quadrant I ($\Delta_1 > 0, \Delta_2 > 0$): $u \prec_{-\sigma} v$.
- Strict Quadrant III ($\Delta_1 < 0, \Delta_2 < 0$): $v \prec_{-\sigma} u$.
- Closed Quadrant II ($\Delta_1 \le 0, \Delta_2 \ge 0$): $v \preceq_\sigma u$.
- Closed Quadrant IV ($\Delta_1 \ge 0, \Delta_2 \le 0$): $u \preceq_\sigma v$.

Expand the finitely many events of $u(t)$ and $v(t)$ in $[0, \mathcal{T}]$ into a chronological sequence of elementary single-unit flips $k = 0, 1, \dots, K$. Because $u(0) \neq v(0)$ and $P(u) \neq P(v)$, confluence guarantees $u(t) \neq v(t)$ at every time $t \in [0, \mathcal{T}]$. Therefore, by Proposition 0, at every event $t^*$ where one trajectory flips (possibly executing a finite avalanche of elementary steps), the other trajectory is strictly stable at $U^* = U(t^*)$.

Let $k^* \ge 1$ be the first elementary step at which $\Delta(k^*)$ leaves strict Quadrant I. Since step $k^*$ is a single-unit flip of one trajectory (say $u$, while $v$ is strictly stable at $U^*$), **only one coordinate** of $\Delta$ changes at step $k^*$. Hence $\Delta(k^*)$ cannot enter strict Quadrant III directly; it must land in Closed Quadrant II ($v \preceq_\sigma u(k^*)$) or Closed Quadrant IV ($u(k^*) \preceq_\sigma v$).
By **Lemma 1**, every remaining strictly enabled avalanche step of $u$ at $U^*$ preserves this $\preceq_\sigma$ comparability against the stable barrier $v$. By **Corollary 1**, $\preceq_\sigma$ comparability is then preserved for all $t \in [t^*, \mathcal{T}]$, forcing $P(u)$ and $P(v)$ to be $\preceq_\sigma$-comparable — contradicting $\Delta(\mathcal{T}) \in \text{strict Quadrant III}$ ($P(v) \prec_{-\sigma} P(u)$). Thus $T = 1$. $\square$

---

## 4. Standalone Proof for Unidirectional & Decoupled Boundary ($C_{12} C_{21} = 0$)

When $C_{12} C_{21} = 0$, Proposition 0 fails because states sharing a decoupled coordinate have **structurally identical thresholds**. We handle this boundary completely and independently via 1D monotone dynamics.

### Lemma 4a (1D Single Ordered $q$-State Hysteron Under Piecewise-Monotone Periodic Signal With Jumps)
*Let a single ordered $q$-state hysteron $s \in S = \{v_0 < \dots < v_{q-1}\}$ (with arbitrary strict hysteresis $d_k < a_k$, monotone or non-monotone) be driven by a periodic scalar signal $H(t)$ ($H(t + \mathcal{T}) = H(t)$) that is piecewise monotone with finitely many jump discontinuities (and avoids exact threshold coincidences at endpoints/post-jump values). Then:*
1. *(Unique deterministic fixed-field relaxation)* *At any fixed field $H \notin \{a_k, d_k\}$, every sequence of enabled elementary nearest-neighbor flips from any state $s \in S$ terminates at a **unique** stable state $R_H(s) \in S$ (independent of any tie-breaking, as at most one direction is enabled for a single unit), and $x \le y \implies R_H(x) \le R_H(y)$.*
2. *(Monotone jump composition / interleaving invariance)* *If $s$ is stable at $H_0$ and $H_0 < H_1 < \dots < H_m$ (or $H_0 > H_1 > \dots > H_m$), then $R_{H_m} \circ \dots \circ R_{H_1}(s) = R_{H_m}(s)$.*
3. *(No multiperiodicity in 1D)* *Every periodic orbit of the 1D Poincaré map $P_{1\text{D}}: S \to S$ has minimal period $T = 1$.*

**Proof.**
1. For a single unit at state $v_k$ and field $H \notin \{a_k, d_k\}$: because $d_k < a_k$, if $H > a_k$ triggers $v_k \to v_{k+1}$, then $H > a_k > d_k$, so downward return $v_{k+1} \to v_k$ is strictly forbidden; the unit can only continue monotonically upward until the first index $m > k$ with $H < a_m$ (or $m = q - 1$), which satisfies $d_{m-1} < a_{m-1} < H < a_m$ and is thus strictly stable! Dually, if $H < d_{k-1}$, it moves monotonically downward until the first $m < k$ with $H > d_{m-1}$ (or $m = 0$), which is strictly stable.
   To check order preservation $x \le y \implies R_H(x) \le R_H(y)$: if $x = y$, trivial. If $x < y$ and $R_H(x) > R_H(y)$, then $x$ must relax strictly upward past $R_H(y) = v_m$ (so $H > a_m$) while $R_H(y) = v_m$ is stable at $H$ (so $H < a_m$), contradiction!
2. Suppose $s = v_k$ is stable at $H_0$ and $H_0 < H_1 < \dots < H_m$. Since $d_{k-1} < H_0 < H_1$, $R_{H_1}(s)$ can only move upward to the first index $k_1 \ge k$ with $H_1 < a_{k_1}$ (every $j \in [k, k_1-1]$ has $a_j < H_1 < H_m$). By induction, $R_{H_m} \circ \dots \circ R_{H_1}(s)$ stops at the first index $k_m \ge k$ with $H_m < a_{k_m}$, which is identically $R_{H_m}(s)$. The decreasing case $H_0 > H_1 > \dots > H_m$ is exact dual.
3. Along every continuous monotone segment of $H(t)$ (between jumps), two trajectories $x \le y$ preserve $x(t) \le y(t)$ (once $x = y$ they coalesce, and nearest-neighbor flips cannot jump over a strictly stable $y$ because at $x = y$ they share the identical field $H(t)$ and identical thresholds). Across every jump discontinuity $H^- \to H^+$, part (1) preserves $x \le y \implies R_{H^+}(x) \le R_{H^+}(y)$. Thus $P_{1\text{D}}$ is order-preserving on the finite totally ordered set $S$. Any order-preserving bijection of a finite totally ordered subset $O \subseteq S$ is the identity, so $T = 1$. $\square$

### Lemma 4b (Unidirectional $C_{12} = 0, C_{21} \neq 0$ and Decoupled $C_{12} = C_{21} = 0$)
*Assume $C_{12} C_{21} = 0$ and generic thresholds avoiding coincidences at turning points and post-jump fields. Then every periodic orbit of the 2-unit system has minimal period $T = 1$.*

**Proof.** By relabeling units if necessary, assume $C_{12} = 0$.
1. **Unit 1 is autonomous**: $h_1(U, s) = U + b_1$ is independent of $s_2$. On any periodic orbit of $(s_1, s_2)$, unit 1's projection evolves under the continuous periodic signal $U(t) + b_1$, so by **Lemma 4a(3)**, $s_1(t)$ has period 1: $s_1(t + \mathcal{T}) = s_1(t)$ for all $t$.
2. **Interleaving invariance when $C_{21} \neq 0$**: Whenever unit 1 triggers at field $U^*$ and executes a 1D cascade $s_1^{(0)} \to s_1^{(1)} \to \dots \to s_1^{(m)}$ (strictly monotone by Lemma 4a(1)), the effective field $h_2 = U^* + b_2 + C_{21} s_1$ moves **monotonically** from $H_0 = U^* + b_2 + C_{21} s_1^{(0)}$ through $H_1, \dots, H_m = U^* + b_2 + C_{21} s_1^{(m)}$. Before unit 1 triggers, $s_2$ is stable at $H_0$. By **Lemma 4a(2)**, regardless of how a deterministic scheduler interleaves relaxation steps of unit 2 with the intermediate steps $s_1^{(1)}, \dots, s_1^{(m)}$ of unit 1's cascade, unit 2 ALWAYS lands on the **exact same unique state** $R_{H_m}(s_2)$!
3. **Unit 2 is driven by an autonomous periodic signal with jumps**: Consequently, on any periodic orbit of $(s_1, s_2)$, unit 2 sees the fixed period-1 piecewise-monotone signal with jumps $H_2(t) := U(t) + b_2 + C_{21} s_1(t)$ (if $C_{21} = 0$, $H_2(t) = U(t) + b_2$ is continuous). Applying **Lemma 4a(3)** to unit 2 yields $s_2(t + \mathcal{T}) = s_2(t)$, hence $T = 1$. $\square$

Combining **Lemma 3** ($C_{12} C_{21} > 0$) and **Lemma 4b** ($C_{12} C_{21} = 0$) completes the proof of **Theorem 1a (v2)**. $\blacksquare$

---

## 5. Counterexamples Demonstrating the Boundaries of Theorem 1a

*(Wording refined per audit §3.4: these counterexamples delineate the boundaries of the theorem rather than claiming independent necessity of every individual sub-clause.)*
1. **Crossing $N = 2 \to N = 3$ (while preserving strict symmetry $C = C^T$ and zero avalanches)**: `witnesses/n3_tristate_symmetric_t2_robust.json` ($T=2$), `witnesses/n3_ferroelastic_b0_symmetric_t3_robust.json` ($T=3$), and `witnesses/n3_superelastic_b0_symmetric_t5_robust.json` ($T=5$, independently verified PASS).
2. **Crossing $C_{12} C_{21} \ge 0 \to C_{12} C_{21} < 0$ (non-reciprocal, with non-monotone thresholds & avalanches at $N = 2, q = 4$)**: $C_{12} = 1.600, C_{21} = -0.860$ produces a $T = 2$ orbit under `most_unstable_first` relaxation. *(Notably, for $N = 2, q = 3$ **avalanche-free** orbits, even non-reciprocal $C_{12}C_{21} < 0$ yields 0 multiperiodic orbits across all $T = 2 \dots 9$; see `scripts/solve_completeness_suite.py`.)*
3. **Leaving the ordered single-unit linear-field class**: Unordered 4-state *togglerons* (Meulblok & van Hecke, NJP 2026) already achieve $T = 2$ at $N = 1$.
