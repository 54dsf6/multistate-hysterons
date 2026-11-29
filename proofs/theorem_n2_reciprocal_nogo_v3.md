# Theorem 1a (v3): Universal No-Go Theorem for $N = 2$ Same-Sign Ordered Multistate Hysterons

- **Version**: `v3.1` (2026-11-29; frozen with final polish items from `docs/audit_round3_T1a_v3_T3.md` §§2.2–2.3)
- **Model contract**: `MODEL_SPEC.md` (`v1.2`)
- **Regression tests**: `tests/test_audit_boundary_cases.py` (verifies both audit counterexamples that motivated the exact hypotheses below)
- **Changes from v2 → v3**:
  1. **P0-A (`Lemma 4a`)**: Removed the false claim of unique relaxation from arbitrary unstable states under $d_k < a_k$ alone; proved instead exact uniqueness, **partial-relaxation monotone-jump invariance**, and order preservation on the domain of **strictly stable** states $\mathcal{S}_{\text{stab}}(H(0))$, without adding threshold monotonicity.
  2. **P0-B (`Lemma 4b`)**: Split the boundary $C_{12}C_{21} = 0$ into (i) decoupled $C_{12} = C_{21} = 0$ (requires only `G-turn`) and (ii) unidirectional $C_{12} = 0, C_{21} \neq 0$ with explicit relative-generic boundary condition **`G-cross`** ($\Theta_1 \cap \Theta_2 = \emptyset$), eliminating simultaneous autonomous/downstream trigger ambiguity.
  3. **P0-C (`Nonzero same-sign branch`)**: Formalized triggering and relaxation via the **symbolic one-sided field $W = (U^*, \mathrm{dir}) = U^* + \mathrm{dir}\cdot 0^+$** and a **well-defined deterministic memoryless terminating one-sided relaxation rule**, so that the trigger flip itself is strictly enabled at $W$, Lemma 1 applies verbatim at $W$, termination + determinism precludes revisiting the trigger state without needing an external Lyapunov formula, and confluence is invoked only at identical stable states at identical driving phase.

---

## 1. Setup, Symbolic One-Sided Field, and Hypotheses

Fix finite totally ordered real state sets
$$S_1 = \{v_{1,0} < v_{1,1} < \dots < v_{1,q_1-1}\} \subset \mathbb{R}, \qquad S_2 = \{v_{2,0} < v_{2,1} < \dots < v_{2,q_2-1}\} \subset \mathbb{R},$$
with $\mathcal{S} = S_1 \times S_2$, linear local fields $h_1(U,s) = U + b_1 + C_{12} s_2$ and $h_2(U,s) = U + b_2 + C_{21} s_1$, and strict link hysteresis $d_{i,k} < a_{i,k}$ for all $i \in \{1,2\}$ and $0 \le k \le q_i - 2$ (threshold monotonicity is **not** assumed).

For each state $s = (v_{1,k_1}, v_{2,k_2}) \in \mathcal{S}$, define the set of **legal** state-unit-direction triples:
$$\mathcal{L} := \big\{ (s, i, \uparrow) : k_i < q_i - 1 \big\} \cup \big\{ (s, i, \downarrow) : k_i > 0 \big\},$$
with external switching threshold $U_i^{\uparrow}(s) := a_{i,k_i} - b_i - C_{i,3-i} s_{3-i}$ for $(s, i, \uparrow) \in \mathcal{L}$ and $U_i^{\downarrow}(s) := d_{i,k_i-1} - b_i - C_{i,3-i} s_{3-i}$ for $(s, i, \downarrow) \in \mathcal{L}$.

### Symbolic One-Sided Field Semantics
Let $U: [0, \mathcal{T}] \to \mathbb{R}$ be any continuous piecewise-monotone periodic scalar protocol ($U(0) = U(\mathcal{T})$) with turning points $0 = t_0 < t_1 < \dots < t_M = \mathcal{T}$.
At a trigger threshold $U^* \in \mathbb{R}$ on a sweep of direction $\mathrm{dir} \in \{+1, -1\}$, define the **symbolic one-sided field** $W = (U^*, \mathrm{dir})$ ordered lexicographically against $\mathbb{R}$ by:
- $r < (U^*, +1) \iff r \le U^*$, and $(U^*, +1) < r \iff U^* < r$;
- $r < (U^*, -1) \iff r < U^*$, and $(U^*, -1) < r \iff U^* \le r$.

At field $W$ (either a real field $U$ or a symbolic one-sided field $(U^*, \mathrm{dir})$):
- $(z, i, \uparrow) \in \mathcal{L}$ is **enabled at $W$** iff $U_i^{\uparrow}(z) < W$;
- $(z, i, \downarrow) \in \mathcal{L}$ is **enabled at $W$** iff $U_i^{\downarrow}(z) > W$.
Equivalently, for any finite threshold set, evaluation at $(U^*, \mathrm{dir})$ coincides identically with strict-inequality evaluation at the real representative field $U^* + \mathrm{dir}\cdot \varepsilon$ for every sufficiently small $\varepsilon > 0$ (strictly smaller than the minimum nonzero distance from $U^*$ to all other thresholds).

**Dynamics Hypothesis `(D)`**: At every symbolic event field $W = (U^*, \mathrm{dir})$, relaxation proceeds by elementary nearest-neighbor flips selected by a **well-defined, deterministic, memoryless, terminating one-sided relaxation rule** $\mathcal{R}(z, U^*, \mathrm{dir})$ (a single-valued function of the current unstable state $z$, event field $U^*$, and sweep direction $\mathrm{dir}$, choosing an enabled transition at $W$ and terminating in finitely many steps at a state with no enabled transitions at $W$).

### Explicit Genericity Conditions (Branch-Specific)
- **`(G-turn)`**: No turning-point value equals any legal switching threshold: $U(t_r) \neq U_i^{\alpha}(s)$ for all $r \in \{0, \dots, M\}$ and all $(s, i, \alpha) \in \mathcal{L}$.
- **`(G-sep)`** *(for $C_{12} C_{21} > 0$)*: All legal switching thresholds are pairwise distinct:
  $$U_i^{\alpha}(s) \neq U_{i'}^{\alpha'}(s') \qquad \forall\, (s, i, \alpha) \neq (s', i', \alpha') \in \mathcal{L}.$$
- **`(G-cross)`** *(for unidirectional $C_{12} = 0, C_{21} \neq 0$; symmetric for $C_{21}=0, C_{12}\neq 0$)*: Let $\Theta_1 := \{U_1^{\alpha}(s) : (s, 1, \alpha) \in \mathcal{L}\}$ (independent of $s_2$) and $\Theta_2 := \{U_2^{\beta}(s) : (s, 2, \beta) \in \mathcal{L}\}$ (ranging over all $s_1 \in S_1$ and all legal unit-2 transitions). Assume:
  $$\Theta_1 \cap \Theta_2 = \emptyset.$$

---

## 2. Main Theorem Statement

**Theorem 1a (v3).** *Let $N = 2$ ordered multistate hysterons satisfy `MODEL_SPEC.md` v1.1 and dynamics hypothesis `(D)` under a periodic piecewise-monotone scalar protocol $U: [0, \mathcal{T}] \to \mathbb{R}$, inducing the one-cycle Poincaré map $P: \mathcal{S}_{\mathrm{stab}}(U(0)) \to \mathcal{S}_{\mathrm{stab}}(U(0))$. Assume one of the three same-sign regimes holds:*
- **Branch A (Nonzero same-sign / reciprocal & weighted-reciprocal)**: $C_{12} C_{21} > 0$ and `(G-turn)` + `(G-sep)`;
- **Branch B (Unidirectional)**: $C_{12} = 0, C_{21} \neq 0$ (or vice versa) and `(G-turn)` + `(G-cross)`;
- **Branch C (Decoupled)**: $C_{12} = C_{21} = 0$ and `(G-turn)`.

*Then every periodic orbit of $P$ on $\mathcal{S}_{\mathrm{stab}}(U(0))$ has minimal period $T = 1$.*

*(Genericity remark: For fixed finite $S_1, S_2$ and independent threshold parameters $(a, d, b, C, U(t_r))$, `(G-turn)+(G-sep)` holds on an open dense full-measure subset of $\{C_{12}C_{21}>0\}$, and `(G-turn)+(G-cross)` holds on a relatively open dense, relatively full-measure subset of the boundary $\{C_{12}=0, C_{21}\neq 0\}$. For any constrained physical subfamily—e.g. symmetric thresholds $a_{i,1}=-d_{i,0}$ or $b_i=0$—genericity is not automatic and must be verified not to lie inside an excluded hyperplane.)*

---

## 3. Proof of Branch A ($C_{12} C_{21} > 0$)

### Proposition 0 (Finite Hyperplanes & One-Sided Event Properties)
*For fixed $S_1, S_2$ and $C_{12} C_{21} > 0$:*
1. *For any distinct legal triples $(s, i, \alpha) \neq (s', i', \alpha') \in \mathcal{L}$, the equality $U_i^{\alpha}(s) = U_{i'}^{\alpha'}(s')$ is either impossible or defines a proper linear hyperplane in the independent threshold-coupling space $(a, d, b, C)$.*
2. *Under `(G-turn)` + `(G-sep)`, at any trigger event $W = (U^*, \mathrm{dir})$ initiated by a trajectory in state $x$:*
   - *(i) Any other trajectory currently in a distinct stable state $y \neq x$ is **strictly stable at exact $U^*$** (hence strictly stable at $W$).*
   - *(ii) The initial trigger flip $(x, i, \alpha)$ is uniquely and strictly enabled at $W$, and every subsequent elementary transition $(z, j, \beta)$ taken during the avalanche at $W$ satisfies $U_j^{\beta}(z) \neq U^*$ (hence is strictly enabled at exact $U^*$).*
   - *(iii) The terminal state $x_{\mathrm{end}}$ of the avalanche is **strictly stable at exact $U^*$**.*
   - *(iv) Along each monotone segment of $U(t)$, successive trigger fields advance strictly monotonically; because $\mathcal{L}$ is finite, each cycle contains only finitely many events.*

**Proof.**
(1) If $(i, s_i, \alpha) = (i', s'_{i'}, \alpha')$, then $s_{3-i} \neq s'_{3-i}$, so $U_i^{\alpha}(s) - U_i^{\alpha}(s') = -C_{i,3-i}(s_{3-i}-s'_{3-i}) \neq 0$ (impossible). Otherwise the two triples involve distinct independent threshold coordinates in $(a, d)$ (or opposite links $a_{i,k} - d_{i,k} = C_{i,3-i}(s_{3-i}-s'_{3-i})$ when $s_{3-i}\neq s'_{3-i}$, impossible when $s_{3-i}=s'_{3-i}$ since $d_{i,k}<a_{i,k}$), defining a proper linear hyperplane.

(2)(i) Because $y \neq x$, every legal triple $(y, j, \beta)$ is distinct from $(x, i, \alpha)$, so $U_j^{\beta}(y) \neq U^*$ by `(G-sep)`. Since $y$ was stable immediately before $U^*$, every stability margin of $y$ at $U^*$ is strictly positive, hence strictly positive at $W$.

(2)(ii) At $W = (U^*, \mathrm{dir})$, the trigger triple $(x, i, \alpha)$ has $U_i^{\alpha}(x) = U^*$ in direction $\mathrm{dir}$, so it is enabled at $W$ by definition of the lexicographic order; no other legal triple of $x$ equals $U^*$ by `(G-sep)`. After flipping $x \to x'$, any subsequent state $z$ visited in the avalanche at $W$ cannot revisit $x$: if $z = x$ were revisited at fixed $W$, determinism and memorylessness of $\mathcal{R}(\cdot, U^*, \mathrm{dir})$ would repeat the same sequence forever, contradicting finite termination `(D)`. Thus every subsequent triple $(z, j, \beta)$ is distinct from $(x, i, \alpha)$, so $U_j^{\beta}(z) \neq U^*$ by `(G-sep)`, hence enabled at $W \iff$ strictly enabled at exact $U^*$.

(2)(iii) The terminal state $x_{\mathrm{end}} \neq x$ has no enabled transition at $W$; by `(G-sep)` no legal threshold of $x_{\mathrm{end}}$ equals $U^*$, so every stability margin of $x_{\mathrm{end}}$ is strictly positive at exact $U^*$.

(2)(iv) Since $x_{\mathrm{end}}$ is strictly stable at $U^*$, the next trigger on the same monotone segment must occur strictly beyond $U^*$. Because thresholds come from the finite set $\{U_j^{\beta}(s) : (s,j,\beta)\in\mathcal{L}\}$, each monotone segment (and hence the full cycle) has finitely many events. $\square$

---

### Lemma 1 (Stable Barrier Invariance at Field $W$)
*Let $\sigma \in \{+1, -1\}$ satisfy $\sigma C_{12} > 0, \sigma C_{21} > 0$. Define*
$$(x_1, x_2) \preceq_\sigma (y_1, y_2) \iff x_1 \le y_1 \ \wedge\ \sigma x_2 \le \sigma y_2, \qquad (x_1, x_2) \preceq_{-\sigma} (y_1, y_2) \iff x_1 \le y_1 \ \wedge\ \sigma x_2 \ge \sigma y_2.$$
*Let $W = (U^*, \mathrm{dir})$ be any symbolic event field (or any real field $U$), and let $y = (y_1, y_2)$ be strictly stable at $W$.*
1. *If $z \preceq_\sigma y$, then every elementary transition $z \to z'$ enabled at $W$ satisfies $z' \preceq_\sigma y$.*
2. *Dually, if $y \preceq_\sigma z$, then every elementary transition $z \to z'$ enabled at $W$ satisfies $y \preceq_\sigma z'$.*

**Proof.** Represent $W = (U^*, \mathrm{dir})$ by the real field $U_\varepsilon := U^* + \mathrm{dir}\cdot\varepsilon$ with $\varepsilon > 0$ smaller than the minimum positive distance from $U^*$ to all thresholds $\neq U^*$ (so a transition is enabled at $W$ iff it is strictly enabled at $U_\varepsilon$, and $y$ is strictly stable at $U_\varepsilon$). We prove (1); (2) is dual. Let $z \preceq_\sigma y$ ($z_1 \le y_1, \sigma z_2 \le \sigma y_2$).
- If unit 1 flips upward from $z_1 = y_1 = v_{1,k}$: $h_1(U_\varepsilon, z) - h_1(U_\varepsilon, y) = (\sigma C_{12})\cdot\sigma(z_2 - y_2) \le 0$, so $h_1(U_\varepsilon, z) \le h_1(U_\varepsilon, y) < a_{1,k}$ (strict stability of $y$ at $U_\varepsilon$), impossible.
- If unit 2 flips in the direction increasing $\sigma s_2$ from $z_2 = y_2 = v_{2,\ell}$: $\sigma(h_2(U_\varepsilon, z) - h_2(U_\varepsilon, y)) = (\sigma C_{21})(z_1 - y_1) \le 0$. For $\sigma=+1$, $h_2(U_\varepsilon, z) \le h_2(U_\varepsilon, y) < a_{2,\ell}$; for $\sigma=-1$, $h_2(U_\varepsilon, z) \ge h_2(U_\varepsilon, y) > d_{2,\ell-1}$; impossible in both cases.

By finite induction on the avalanche steps at $W$, the entire relaxation trajectory from $z$ stays $\preceq_\sigma y$ (resp. $\succeq_\sigma y$). $\square$

### Corollary 1 (Monotonicity of Flow and Poincaré Map $P$)
*Under Branch A, if $x(t_0), y(t_0) \in \mathcal{S}_{\mathrm{stab}}(U(t_0))$ satisfy $x(t_0) \preceq_\sigma y(t_0)$, then $x(t) \preceq_\sigma y(t)$ for all $t \ge t_0$. In particular, $P: \mathcal{S}_{\mathrm{stab}}(U(0)) \to \mathcal{S}_{\mathrm{stab}}(U(0))$ is $\preceq_\sigma$-monotone.*

**Proof.** By Proposition 0(2)(iv), there are finitely many event times in $[t_0, t]$. Between events both states are constant. If at some non-event time $t_1$ both trajectories occupy the same stable state $x(t_1) = y(t_1)$, deterministic memoryless evolution `(D)` implies confluence $x(\tau) = y(\tau)$ for all $\tau \ge t_1$. Otherwise $x \neq y$ at the next event time $t^*$, so by Proposition 0(2)(i) exactly one trajectory (say $x$) triggers at $W = (U^*, \mathrm{dir})$ while $y$ is strictly stable at $W$. Applying Lemma 1 at $W$ yields $x(t^{*+}) \preceq_\sigma y(t^*)$ (and symmetrically if $y$ triggers). Induction over the finitely many events concludes the proof. $\square$

### Lemmas 2 & 3 (Antichain Duality & 2D Quadrant-Crossing Obstruction)
*Under Branch A, every periodic orbit $O \subseteq \mathcal{S}_{\mathrm{stab}}(U(0))$ of $P$ has minimal period $T = 1$.*

**Proof.**
1. By Corollary 1, $P|_O$ is a $\preceq_\sigma$-monotone bijection of the finite set $O$. If $x^{(a)} \prec_\sigma x^{(b)}$ for $a \neq b$ ($d = (b-a)\bmod T \ge 1$), iterating $P^d$ gives $x^{(a)} \prec_\sigma P^d(x^{(a)}) \preceq_\sigma \dots \preceq_\sigma P^{Td}(x^{(a)}) = x^{(a)}$, contradicting antisymmetry. Hence $O$ is a $\preceq_\sigma$-antichain.
2. Since $N=2$ and $S_1, S_2$ are totally ordered, two distinct elements are $\preceq_\sigma$-incomparable iff they are strictly comparable under $\preceq_{-\sigma}$ (both coordinates strictly different with opposite $\sigma$-weighted signs). Thus $O$ is a finite $\preceq_{-\sigma}$-chain.
3. Suppose for contradiction $T \ge 2$. Since $P|_O$ is a $T$-cycle on a finite totally ordered set, it cannot preserve $\preceq_{-\sigma}$; hence there exist $u, v \in O$ with $u \prec_{-\sigma} v$ and $P(v) \prec_{-\sigma} P(u)$. Since $P(u) \neq P(v)$, confluence guarantees $u(t) \neq v(t)$ at every stable phase $t \in [0, \mathcal{T}]$.
4. Expand the finitely many events of $u(t)$ and $v(t)$ in $[0, \mathcal{T}]$ into chronological elementary single-unit flips $k = 0, \dots, K$, and set $\Delta(k) := (v_1(k)-u_1(k),\, -\sigma(v_2(k)-u_2(k)))$. At $k=0$, $\Delta(0)$ lies in strict Quadrant I ($\Delta_1 > 0, \Delta_2 > 0$); at $k=K$, $\Delta(K)$ lies in strict Quadrant III ($\Delta_1 < 0, \Delta_2 < 0$).
5. Let $k^* \ge 1$ be the first step where $\Delta(k^*)$ leaves strict Quadrant I. By Proposition 0(2)(i), at the event $W = (U^*, \mathrm{dir})$ containing step $k^*$, one trajectory (say $u$) flips a single coordinate while $v$ is strictly stable at $W$. Because only one coordinate of $\Delta$ changes at $k^*$, $\Delta(k^*)$ cannot enter strict Quadrant III directly; it must land in Closed Quadrant II ($v \preceq_\sigma u(k^*)$) or Closed Quadrant IV ($u(k^*) \preceq_\sigma v$).
6. By **Lemma 1** applied at $W$, every remaining step of the avalanche of $u$ at $W$ preserves this $\preceq_\sigma$ comparability against the stable barrier $v$. By **Corollary 1**, $\preceq_\sigma$ comparability persists to $t = \mathcal{T}$, contradicting $P(v) \prec_{-\sigma} P(u)$ ($\preceq_\sigma$-incomparable). Hence $T = 1$. $\square$

---

## 4. Proof of Branches B & C ($C_{12} C_{21} = 0$)

### Lemma 4a (1D Ordered $q$-State Hysteron Under Monotone Jumps & Partial Relaxation)
*Consider a single ordered $q$-state hysteron $s \in S = \{v_0 < \dots < v_{q-1}\}$ with strict link hysteresis $d_k < a_k$ ($0 \le k \le q-2$; non-monotone thresholds permitted).*
1. *(Direction lock after first step)* *At any fixed real field $H \notin \{a_k, d_k\}$, any sequence of enabled elementary transitions from any $s \in S$ moves monotonically in the direction of its first step (since $H > a_k > d_k$ forbids reversing after an up-step, and $H < d_k < a_k$ forbids reversing after a down-step) and terminates finitely.* *(Note: from an arbitrary unstable state, the initial direction may be non-unique; see `tests/test_audit_boundary_cases.py`.)*
2. *(Unique monotone relaxation from a strictly stable state)* *Suppose $s = v_k$ is **strictly stable** at $H_0$, and $H_1 > H_0$ with $H_1 \notin \{a_j, d_j\}$. Then downward transitions are strictly disabled at $(s, H_1)$ ($H_1 > H_0 > d_{k-1}$ when $k > 0$), so every enabled relaxation from $s$ at $H_1$ is strictly upward and terminates at the **unique** strictly stable state*
   $$R_{H_1}^{\uparrow}(v_k) := v_{m^*}, \qquad m^* := \min\big(\{m \ge k : m = q-1 \text{ or } H_1 < a_m\}\big).$$
   *Dually, if $H_1 < H_0$ ($H_1 \notin \{a_j, d_j\}$), every relaxation from $s$ terminates at the unique strictly stable state $R_{H_1}^{\downarrow}(v_k) := v_{m_*}$ with $m_* := \max(\{m \le k : m = 0 \text{ or } H_1 > d_{m-1}\})$.*
3. *(Partial-relaxation monotone-jump invariance)* *Let $s = v_k$ be strictly stable at $H_0$, and let $H_0 < H_1 < \dots < H_m$ with $H_j \notin \{a_\ell, d_\ell\}$. Suppose that at each intermediate field $H_1, \dots, H_{m-1}$ the unit performs any number (zero, partial, or full) of enabled elementary steps, and at $H_m$ it relaxes completely to stability. Then the resulting state is ALWAYS identically $R_{H_m}^{\uparrow}(v_k)$! (Dual for $H_0 > H_1 > \dots > H_m$.)*
4. *(Order preservation & 1D $T = 1$)* *Let $H: [0, \mathcal{T}] \to \mathbb{R}$ be any periodic piecewise-monotone scalar signal with finitely many jump discontinuities, avoiding threshold coincidences at turning points and at all pre-jump and post-jump one-sided limits $H(t_j^-), H(t_j^+)$. On the domain $\mathcal{S}_{\mathrm{stab}}(H(0))$ of strictly stable starting states, both continuous monotone sweeps and jump relaxations preserve $x \le y$. Hence $P_{1\mathrm{D}}: \mathcal{S}_{\mathrm{stab}}(H(0)) \to \mathcal{S}_{\mathrm{stab}}(H(0))$ is order-preserving on a finite totally ordered set, so every periodic orbit has minimal period $T = 1$.*

**Proof.**
(1) and (2) follow immediately from $d_j < a_j$ and the strict stability of $v_k$ at $H_0$.
(3) By induction on $j = 1, \dots, m$: suppose at entry to $H_j$ the state $v_\ell$ satisfies $k \le \ell \le m^*$ and $d_{\ell-1} < H_j$ (when $\ell > 0$). For $j=1$, $\ell = k$ and $d_{k-1} < H_0 < H_1$. At $H_j$, downward flips are disabled since $H_j > d_{\ell-1}$ (and after any upward step across link $r$, $H_j > a_r > d_r$ keeps downward flips disabled); upward flips cannot pass $m^*$ because $H_j \le H_m < a_{m^*}$ (if $m^* < q-1$). Thus after any partial relaxation at $H_j$, the state $v_{\ell'}$ satisfies $k \le \ell' \le m^*$ and $d_{\ell'-1} < H_j < H_{j+1}$. At $j = m$, full relaxation continues upward from $v_\ell$ until the first link with $a_r > H_m$, which is $v_{m^*} = R_{H_m}^{\uparrow}(v_k)$ because every $r \in [\ell, m^*-1] \subseteq [k, m^*-1]$ satisfies $a_r < H_m$. The decreasing case is exact dual.
(4) Let $x = v_k \le y = v_\ell$ both be strictly stable at $H_0$.
- Under an upward jump $H(t_j^-) \to H(t_j^+) > H(t_j^-)$ (both avoiding $\{a_r, d_r\}$): $R_{H(t_j^+)}^{\uparrow}(v_k) = v_{m^*(k)} \le v_{m^*(\ell)} = R_{H(t_j^+)}^{\uparrow}(v_\ell)$ because $m^*(k) = \min\{m \ge k : \dots\} \le \min\{m \ge \ell : \dots\} = m^*(\ell)$ whenever $k \le \ell$. Dually for a downward jump.
- Along a continuous increasing segment $[H_0, H_1]$ ($H_0, H_1 \notin \{a_r, d_r\}$), let $U_1^* < \dots < U_p^*$ be the finitely many distinct thresholds encountered in $(H_0, H_1)$, and choose a real $\varepsilon > 0$ strictly smaller than half the minimum spacing among $\{H_0, U_1^*, \dots, U_p^*, H_1\} \cup \{a_r, d_r\}$. Then the symbolic one-sided event fields $(U_j^*, +1)$ are represented identically by the strictly increasing sequence of threshold-avoiding real fields $H_0 < U_1^* + \varepsilon < \dots < U_p^* + \varepsilon < H_1$. Applying part (3) to this sequence shows that the final state at $H_1$ starting from $v_k$ is identically $R_{H_1}^{\uparrow}(v_k)$, which is order-preserving in $k$ (exact dual for continuous decreasing segments).
Therefore $P_{1\mathrm{D}}$ is order-preserving on the finite totally ordered set $\mathcal{S}_{\mathrm{stab}}(H(0))$. Any order-preserving bijection of a finite totally ordered orbit $O \subseteq \mathcal{S}_{\mathrm{stab}}(H(0))$ is the identity, so $T = 1$. $\square$

---

### Lemma 4b (Branch B: Unidirectional $C_{12} = 0, C_{21} \neq 0$, and Branch C: Decoupled $C_{12} = C_{21} = 0$)
1. *(Branch C: Decoupled $C_{12} = C_{21} = 0$ + `(G-turn)`)*: Under `MODEL_SPEC.md` v1.2 §4.1, even if both units trigger simultaneously at a shared threshold $U^*$, their enabled sets at $W = (U^*, \mathrm{dir})$ are completely independent ($h_1 = U + b_1$ does not depend on $s_2$, and $h_2 = U + b_2$ does not depend on $s_1$). Any interleaving chosen by $\mathcal{R}(z, U^*, \mathrm{dir})$ executes the independent 1D monotone relaxations of unit 1 and unit 2 (each moving monotonically in one direction for at most $q_i - 1$ steps per monotone sweep, guaranteeing finite event count), producing the exact Cartesian product of the two 1D outcomes. Applying Lemma 4a(4) independently to unit 1 and unit 2 gives $s_1(t + \mathcal{T}) = s_1(t)$ and $s_2(t + \mathcal{T}) = s_2(t)$, hence $T = 1$. (No `G-cross` is required.)
2. *(Branch B: Unidirectional $C_{12} = 0, C_{21} \neq 0$ + `(G-turn)` + `(G-cross)`)*:
   - Because $C_{12} = 0$, unit 1's local field $h_1(U, s) = U + b_1$ is independent of $s_2$, and its switching thresholds belong to $\Theta_1$. On any periodic orbit of $P$, Lemma 4a(4) implies $s_1(t)$ has period 1: $s_1(t + \mathcal{T}) = s_1(t)$ for all $t$.
   - By `(G-cross)` ($\Theta_1 \cap \Theta_2 = \emptyset$), whenever unit 1 triggers at any $U^* \in \Theta_1$, NO state of unit 2 has a threshold at $U^*$ (before, during, or after unit 1's cascade!). Hence at the symbolic event field $W = (U^*, \mathrm{dir})$, unit 2 is strictly stable at $H_0 = U^* + b_2 + C_{21} s_1^{\text{before}}$ before unit 1 moves.
   - At fixed $W$, unit 1 executes a monotone 1D cascade $v_{1,k_0} \to v_{1,k_1} \to \dots \to v_{1,k_m}$ (by Lemma 4a(2)), causing unit 2's effective field $H_j := U^* + b_2 + C_{21} v_{1,k_j}$ to vary **strictly monotonically** ($H_0 < H_1 < \dots < H_m$ if $C_{21} \Delta s_1 > 0$, or $H_0 > H_1 > \dots > H_m$ if $C_{21} \Delta s_1 < 0$), with every $H_j$ avoiding all unit-2 thresholds by `(G-cross)`.
   - By **Lemma 4a(3)** (partial-relaxation monotone-jump invariance), regardless of how the deterministic one-sided scheduler $\mathcal{R}(z, U^*, \mathrm{dir})$ interleaves unit-1 and unit-2 steps at $W$, unit 2 ALWAYS terminates at the **exact same unique state** $R_{H_m}(s_2^{\text{before}})$!
   - Between unit-1 jumps, $s_1(t)$ is constant and unit 2 evolves under the continuous segment $U(t) + b_2 + C_{21} s_1$. Hence on any periodic orbit, unit 2 is driven by the autonomous periodic piecewise-monotone signal with jumps $H_2(t) := U(t) + b_2 + C_{21} s_1(t)$ satisfying Lemma 4a(4). Thus $s_2(t + \mathcal{T}) = s_2(t)$, proving $T = 1$. $\square$

Combining **Section 3 (Branch A)** and **Section 4 (Branches B & C)** completes the proof of **Theorem 1a (v3)**. $\blacksquare$
