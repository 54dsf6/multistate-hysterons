# Theorem 1a: Universal No-Go Theorem for $N = 2$ Same-Sign / Reciprocal Ordered Multistate Hysterons

- **Status**: Complete mathematical proof (ready for peer audit & Lean 4 formalization)
- **Model contract**: `MODEL_SPEC.md` (v1.0)
- **Key novelty**: Establishes that for $N = 2$ linearly coupled ordered multistate hysterons of **arbitrary** state multiplicities $q_1, q_2 \ge 2$ (including $q_1 = q_2 = 3$ ferroelastic/superelastic hysterons), **no periodic scalar driving protocol can produce a multiperiodic orbit ($T \ge 2$)** whenever the couplings have the same sign ($C_{12} C_{21} \ge 0$, covering 100% of strictly symmetric and weighted-reciprocal conservative energy landscapes).

---

## 1. Theorem Statement

Let $N = 2$ linearly coupled ordered multistate hysterons have finite totally ordered state sets
$$S_1 = \{v_{1,0} < v_{1,1} < \dots < v_{1,q_1-1}\} \subset \mathbb{R}, \qquad S_2 = \{v_{2,0} < v_{2,1} < \dots < v_{2,q_2-1}\} \subset \mathbb{R},$$
with local fields
$$h_1(U, s) = U + b_1 + C_{12} s_2, \qquad h_2(U, s) = U + b_2 + C_{21} s_1,$$
and nearest-neighbor elementary switching thresholds $d_{i,k} < a_{i,k}$ for all $i \in \{1, 2\}$ and $0 \le k \le q_i - 2$ (threshold monotonicity $a_{i,k} < a_{i,k+1}$ or $d_{i,k} < d_{i,k+1}$ is **not** required).

Assume:
1. **(Same-sign / reciprocal coupling)** $C_{12} C_{21} \ge 0$ (this includes all strictly symmetric $C_{12} = C_{21}$, all weighted-reciprocal $C_{12} = J_{12}/\alpha_1, C_{21} = J_{12}/\alpha_2$ with $\alpha_1, \alpha_2 > 0$, and all decoupled/one-way couplings).
2. **(Generic non-degenerate quasistatic driving)** $U: [0, \mathcal{T}] \to \mathbb{R}$ is any continuous periodic scalar protocol ($U(0) = U(\mathcal{T})$, piecewise monotone with finitely many turning points — not restricted to a single sawtooth $[U_{\min}, U_{\max}]$) such that along any pair of trajectories on a periodic orbit, distinct states do not simultaneously trigger opposing units at an identical threshold value $U^*$ (measure-zero degeneracy excluded).
3. **(Terminating single-unit elementary dynamics)** Every transition proceeds by elementary nearest-neighbor single-unit flips ($v_{i,k} \to v_{i,k \pm 1}$); any avalanche at fixed $U$ terminates in finitely many elementary steps under an arbitrary deterministic tie-breaking rule. *(Note: when $C_{12}C_{21} > 0$, finite termination is automatically guaranteed by the Lyapunov energy descent lemma in `MODEL_SPEC.md` §3.)*

**Theorem 1a.** *Under assumptions (1)–(3), every periodic orbit of the one-cycle Poincaré map $P$ has minimal period $T = 1$.*

---

## 2. Proof

Because $C_{12} C_{21} \ge 0$, there exists a sign $\sigma \in \{+1, -1\}$ such that $\sigma C_{12} \ge 0$ and $\sigma C_{21} \ge 0$:
- $\sigma = +1$ corresponds to **ferromagnetic** ($C_{12} \ge 0, C_{21} \ge 0$),
- $\sigma = -1$ corresponds to **antiferromagnetic** ($C_{12} \le 0, C_{21} \le 0$).
(If $C_{12} = C_{21} = 0$, either sign works.)

Define two dual partial orders on $S_1 \times S_2$:
- The **invariant order** $\preceq_\sigma$:
  $$(x_1, x_2) \preceq_\sigma (y_1, y_2) \iff x_1 \le y_1 \quad \text{and} \quad \sigma x_2 \le \sigma y_2.$$
  Explicitly: for $\sigma = +1$, $(x_1, x_2) \le (y_1, y_2)$; for $\sigma = -1$, $x_1 \le y_1$ and $x_2 \ge y_2$ ($\preceq_{\text{AF}}$).
- The **transverse order** $\preceq_{-\sigma}$:
  $$(x_1, x_2) \preceq_{-\sigma} (y_1, y_2) \iff x_1 \le y_1 \quad \text{and} \quad \sigma x_2 \ge \sigma y_2.$$

We establish three elementary lemmas.

---

### Lemma 1 (Positive Invariance of $\preceq_\sigma$ Against Any Stable Barrier)
*Fix any scalar field $U \in \mathbb{R}$, and suppose $y = (y_1, y_2) \in S_1 \times S_2$ is strictly stable at $U$.*
1. *If $z \preceq_\sigma y$, then no valid elementary nearest-neighbor single-unit transition from $z$ at field $U$ can produce a state $z'$ violating $z' \preceq_\sigma y$.*
2. *Dually, if $y \preceq_\sigma z$, then no valid elementary nearest-neighbor single-unit transition from $z$ at field $U$ can produce a state $z'$ violating $y \preceq_\sigma z'$.*

**Proof of Lemma 1.**
We prove (1); the proof of (2) is identical with inequalities reversed. Let $z = (z_1, z_2) \preceq_\sigma y$, so $z_1 \le y_1$ and $\sigma z_2 \le \sigma y_2$.
- **Flip of unit 1**: Since elementary transitions are nearest-neighbor ($v_{1,k} \to v_{1,k \pm 1}$), a single flip of unit 1 can violate $z'_1 \le y_1$ **only if** $z_1 = y_1 = v_{1,k}$ and unit 1 flips upward ($v_{1,k} \to v_{1,k+1}$). However, when $z_1 = y_1$:
  $$h_1(U, z) - h_1(U, y) = C_{12}(z_2 - y_2) = (\sigma C_{12}) \cdot \sigma(z_2 - y_2) \le 0,$$
  because $\sigma C_{12} \ge 0$ and $\sigma z_2 \le \sigma y_2$. Since $y$ is strictly stable at $U$, $h_1(U, y) < a_{1,k}$, hence $h_1(U, z) \le h_1(U, y) < a_{1,k}$. Thus upward switching of unit 1 from $z$ is forbidden.
- **Flip of unit 2**: A single nearest-neighbor flip of unit 2 can violate $\sigma z'_2 \le \sigma y_2$ **only if** $z_2 = y_2 = v_{2,\ell}$ and unit 2 moves in the direction of increasing $\sigma s_2$ (upward if $\sigma = +1$, downward if $\sigma = -1$). Compute:
  $$\sigma \big(h_2(U, z) - h_2(U, y)\big) = (\sigma C_{21})(z_1 - y_1) \le 0,$$
  because $\sigma C_{21} \ge 0$ and $z_1 \le y_1$.
  - If $\sigma = +1$: $h_2(U, z) \le h_2(U, y) < a_{2,\ell}$, so unit 2 cannot flip upward.
  - If $\sigma = -1$: $h_2(U, z) \ge h_2(U, y) > d_{2,\ell-1}$, so unit 2 cannot flip downward.

Hence $z' \preceq_\sigma y$ in all cases. By induction on the number of avalanche steps, **every** valid relaxation trajectory starting from $z \preceq_\sigma y$ at fixed $U$ stays inside $\{w : w \preceq_\sigma y\}$ (and dually for $y \preceq_\sigma z$), regardless of tie-breaking rule. $\square$

---

### Corollary 1 (Monotonicity of the Quasistatic Flow and Poincaré Map)
*If two stable states at time $t_0$ satisfy $x(t_0) \preceq_\sigma y(t_0)$, then along any generic non-degenerate driving protocol $U(t)$ ($t \ge t_0$), $x(t) \preceq_\sigma y(t)$ holds for all $t \ge t_0$. In particular, the one-cycle Poincaré map $P$ is $\preceq_\sigma$-monotone: $x \preceq_\sigma y \implies P(x) \preceq_\sigma P(y)$.*

**Proof.** Between discrete switching events, $x(t)$ and $y(t)$ are constant. At any switching instant $t^*$ where one trajectory (say $x$) loses stability at $U(t^*)$ while $y$ remains strictly stable, Lemma 1(1) implies that every step of the avalanche of $x$ — and therefore its final stable state $x(t^{*+})$ — satisfies $x(t^{*+}) \preceq_\sigma y(t^*)$. Symmetrically, if $y$ loses stability while $x$ remains stable, Lemma 1(2) preserves $x(t^*) \preceq_\sigma y(t^{*+})$. (If $x$ and $y$ coincide on a decoupled unit with $C_{12}=0$ or $C_{21}=0$ and switch simultaneously, both coordinates move identically, preserving equality.) By induction over the finitely many events in $[t_0, t]$, $x(t) \preceq_\sigma y(t)$. $\square$

---

### Lemma 2 (Periodic Orbits Are $\preceq_\sigma$-Antichains, Hence $\preceq_{-\sigma}$-Chains)
*Let $O = \{x^{(0)}, x^{(1)}, \dots, x^{(T-1)}\}$ be a periodic orbit of $P$ of minimal period $T \ge 1$. Then:*
1. *$O$ is an antichain under $\preceq_\sigma$ (no two distinct elements of $O$ are comparable under $\preceq_\sigma$).*
2. *Because $N = 2$ and $S_1, S_2$ are totally ordered, $O$ is **totally ordered** under the transverse order $\preceq_{-\sigma}$ (with both coordinates strictly changing between any two distinct elements of $O$).*

**Proof.**
1. Suppose for contradiction $x^{(a)} \prec_\sigma x^{(b)}$ for $a \neq b$. Put $d = (b - a) \bmod T \in \{1, \dots, T-1\}$. Since $P$ is $\preceq_\sigma$-monotone (Corollary 1), $P^d$ is $\preceq_\sigma$-monotone. Iterating $P^d$ yields
   $$x^{(a)} \prec_\sigma P^d(x^{(a)}) \preceq_\sigma P^{2d}(x^{(a)}) \preceq_\sigma \dots \preceq_\sigma P^{Td}(x^{(a)}) = x^{(a)},$$
   which implies $x^{(a)} \prec_\sigma x^{(a)}$, contradicting irreflexivity of $\prec_\sigma$.
2. For any two distinct points $x = (x_1, x_2)$ and $y = (y_1, y_2)$ in $S_1 \times S_2$: if $x_1 = y_1$ or $x_2 = y_2$, then $x$ and $y$ are comparable under $\preceq_\sigma$! Hence $\preceq_\sigma$-incomparability implies $x_1 \neq y_1$ and $x_2 \neq y_2$ with opposite signs of $(y_1 - x_1)$ and $\sigma(y_2 - x_2)$, i.e., either $x \prec_{-\sigma} y$ (with $x_1 < y_1, \sigma x_2 > \sigma y_2$) or $y \prec_{-\sigma} x$ (with $x_1 > y_1, \sigma x_2 < \sigma y_2$). Thus $\preceq_{-\sigma}$ restricts to a strict total order on $O$. $\square$

---

### Lemma 3 (2D Quadrant-Crossing Obstruction)
*Suppose $T \ge 2$. Then there exists a pair of states $u, v \in O$ that becomes $\preceq_\sigma$-comparable during the cycle $[0, \mathcal{T}]$, forcing a contradiction.*

**Proof of Theorem 1a.**
Suppose for contradiction $T \ge 2$. By Lemma 2(2), list the distinct elements of $O$ in strictly increasing $\preceq_{-\sigma}$ order:
$$z^{(1)} \prec_{-\sigma} z^{(2)} \prec_{-\sigma} \dots \prec_{-\sigma} z^{(T)}.$$
Since $P$ is a $T$-cycle ($T \ge 2$) on this finite totally ordered set, $P$ cannot be order-preserving for $\preceq_{-\sigma}$ (the only order-preserving bijection of a finite totally ordered set is the identity). Therefore there exist $u, v \in O$ such that
$$u \prec_{-\sigma} v \qquad \text{and} \qquad P(v) \prec_{-\sigma} P(u).$$
Define the rotated difference vector along the combined sequence of elementary transitions of $u(t)$ and $v(t)$ over $t \in [0, \mathcal{T}]$:
$$\Delta(t) := \big(v_1(t) - u_1(t),\; -\sigma (v_2(t) - u_2(t))\big) \in \mathbb{R}^2.$$
Observe the exact correspondence between the four closed quadrants of $\Delta = (\Delta_1, \Delta_2)$ and the two partial orders:
- **Strict Quadrant I** ($\Delta_1 > 0, \Delta_2 > 0$): $u \prec_{-\sigma} v$ ($\preceq_\sigma$-incomparable);
- **Strict Quadrant III** ($\Delta_1 < 0, \Delta_2 < 0$): $v \prec_{-\sigma} u$ ($\preceq_\sigma$-incomparable);
- **Closed Quadrant II** ($\Delta_1 \le 0, \Delta_2 \ge 0$): $v \preceq_\sigma u$ (**$\preceq_\sigma$-comparable!**);
- **Closed Quadrant IV** ($\Delta_1 \ge 0, \Delta_2 \le 0$): $u \preceq_\sigma v$ (**$\preceq_\sigma$-comparable!**).

At $t = 0$, $\Delta(0)$ lies in **strict Quadrant I** ($u \prec_{-\sigma} v$). At $t = \mathcal{T}$, $\Delta(\mathcal{T})$ lies in **strict Quadrant III** ($P(v) \prec_{-\sigma} P(u)$).

Expand the finitely many switching events of $u(t)$ and $v(t)$ in $[0, \mathcal{T}]$ (including every elementary single-unit flip inside any avalanche) into a finite chronological step sequence $k = 0, 1, \dots, K$, and let $k^* \ge 1$ be the **first** step at which $\Delta(k^*)$ leaves strict Quadrant I.
- At step $k^* - 1$, $\Delta_1(k^* - 1) > 0$ and $\Delta_2(k^* - 1) > 0$.
- By generic non-degeneracy, at step $k^*$ only **one** trajectory ($u$ or $v$) performs an elementary single-unit flip at field $U^*$, while the other trajectory is strictly stable at $U^*$.
- Because a single-unit flip alters **only one coordinate** of $\Delta$, either $\Delta_1$ changes while $\Delta_2(k^*) = \Delta_2(k^*-1) > 0$, or $\Delta_2$ changes while $\Delta_1(k^*) = \Delta_1(k^*-1) > 0$.
- Consequently, $\Delta(k^*)$ **cannot** jump directly into strict Quadrant III: it MUST land in **Closed Quadrant II** ($v(k^*) \preceq_\sigma u(k^*)$) or **Closed Quadrant IV** ($u(k^*) \preceq_\sigma v(k^*)$).
- Suppose without loss of generality that $u$ is the trajectory currently flipping (possibly mid-avalanche) at field $U^*$ while $v$ is strictly stable at $U^*$, and $v \preceq_\sigma u(k^*)$ (or $u(k^*) \preceq_\sigma v$). By **Lemma 1**, every remaining step of the avalanche of $u$ at fixed $U^*$ preserves this $\preceq_\sigma$ comparison! Thus upon completion of the avalanche at $U^*$, the two stable states are $\preceq_\sigma$-comparable.
- By **Corollary 1**, this $\preceq_\sigma$ comparability is preserved for the remainder of the cycle $[t^*, \mathcal{T}]$, forcing $P(u)$ and $P(v)$ to be $\preceq_\sigma$-comparable.

This contradicts $\Delta(\mathcal{T}) \in \text{strict Quadrant III}$ ($P(v) \prec_{-\sigma} P(u)$, which is $\preceq_\sigma$-incomparable). Hence $T = 1$. $\blacksquare$

---

## 3. Sharpness & Necessary Conditions (Why Every Hypothesis Matters)

Each structural assumption in Theorem 1a is sharp:
1. **$N = 2$ is sharp**: For $N = 3$ strictly symmetric ($C = C^T$) ordered 3-state hysterons, we have explicit positive-margin avalanche-free witnesses with $T = 2$, $T = 3$, and $T = 5$ (`witnesses/n3_superelastic_b0_symmetric_t5_robust.json`).
2. **Same-sign / reciprocal coupling ($C_{12} C_{21} \ge 0$) is sharp**: When $C_{12} > 0, C_{21} < 0$ (non-reciprocal) and non-monotone thresholds with avalanches are allowed, we already discovered a $T = 2$ counterexample at $N = 2, q = 4$ (`c12 = 1.600, c21 = -0.860`).
3. **Ordered linear-field single-unit transitions are sharp**: Unordered 4-state *togglerons* (Meulblok & van Hecke, NJP 2026) already achieve $T = 2$ at $N = 1$ because their isolated $N = 1$ unit violates ordered monotonicity.
4. **Refutation of the binary-encoding objection**: Encoding $N = 2$ ordered $q$-state units into $2(q - 1)$ binary bits yields $4, 6, 8, \dots$ constrained binary degrees of freedom, yet Theorem 1a guarantees **0** multiperiodic orbits under reciprocal coupling — whereas 4 unconstrained strictly symmetric binary hysterons yield 68 multiperiodic fundamental classes (Meulblok & van Hecke 2026). Thus internal multistability alone cannot bypass the geometric frustration threshold $N \ge 3$.
