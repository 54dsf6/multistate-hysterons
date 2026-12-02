# Mock PRL Peer Review Package & Forensic Consistency Synthesis (P3)

- **Date**: `2026-11-29`
- **Immutable Review Packet**: `manuscript/prl_main.tex`, `manuscript/supplemental.tex`, `manuscript/references.bib` (initial REVTeX 4.2 compilation; plus rendered `page-1.png`..`page-7.png` for isolated visual layout audit)
- **Protocol**: 3 mutually blind isolated `research` subagents (no shared ledger, no access to internal project audits or each other's reports) + 1 isolated PDF visual typography inspector + post-review forensic synthesis.
- **Reviewer Postures**:
  - **Reviewer 1** (`cc86e2a5`, Soft Matter / Hysterons / Metamaterials & Observables): **Major Revision** (promising for PRL)
  - **Reviewer 2** (`d109d33f`, Mathematical Dynamical Systems / Order Theory / Certification): **Major Revision** (promising for PRL)
  - **Reviewer 3** (`6c4a4efe`, Ferroelasticity / Continuum Elasticity / Thermodynamics / Clarity): **Major Revision** (promising for PRL)
  - **Visual Layout Inspector** (`b1968c28`, Typography & Print Layout): **MINOR_FIXES**

---

## 1. Cross-Review Consensus & Blocking Concerns

### Consensus Blocking Concern 1 — Open-Cycle Thermodynamics: Loop Area vs. Work vs. Calorimetric Dissipation (R1-M1 & R3-M1)
- **Independent consensus**: Both R1 and R3 independently derived from Eq. (2) that on open sub-cycles ($s_{\mathrm{lo}}^{(n+1)} \neq s_{\mathrm{lo}}^{(n)}$), stored internal potential energy changes by $\Delta E_{\mathrm{int}}^{(n)} \neq 0$, separating:
  1. Geometric stress-strain loop area (DMA): $\mathcal{A}_n = (13, 10, 5, 5, 1)$ ($13:1$ contrast) for T2b;
  2. External mechanical work: $W_n = (13, 0, 15, 5, 1)$ for T2b;
  3. True irreversible calorimetric heat dissipated: $Q_{\mathrm{diss},n} = W_n - \Delta E_{\mathrm{int}}^{(n)} = \mathcal{A}_n - \Delta\Phi_{\mathrm{lo}}^{(n)} = \sum_{\text{flips in } n} (-\Delta\Phi_{\mathrm{flip}}) = (6.0, 7.0, 7.0, 8.5, 5.5)$ ($1.55\times$ contrast, sum $34$) for T2b, and $(31, 35.5, 29.5)$ (sum $96$) for T2c.
- **Action**: Implement exact `Fraction` computation of $Q_{\mathrm{diss},n}$ in `scripts/analyze_macro_observables_c3.py`, revise main text and SM Sec. S7 to separate DMA loop area ($13:1$) from calorimetric heat release ($1.55\times$), and state the exact First-Law identity.

### Consensus Blocking Concern 2 — 3D Eshelby Interaction-Energy Sign Typo & Unstated Continuum Assumptions (R1-M3, R2-m2, & R3-M2)
- **Independent consensus**: All three referees independently caught the sign typo in SM Sec. S6.2 line 351: linear elasticity gives $U_{\mathrm{3D}}(\mathbf{r}) = +P_{ab} P_{cd} \partial_b \partial_d G_{ac}(\mathbf{r})$ so $C_{ij}^{\mathrm{3D}} = -U_{\mathrm{3D}}$ yields Eq. (S17) consistently. R1 and R3 also flagged the need to explicitly state the far-field point-dipole, isotropic-matrix, equal-dipole-weight ($\alpha_1=\alpha_2=\alpha_3$), neglected interfacial-energy, isolated-cluster, and athermal quasistatic assumptions, define the normalized stability margin, and contrast natural martensites with programmable mechanical metamaterials.
- **Action**: Fix sign in S6.2 with Eshelby/Siems citation, define normalized margin and 3D witness parameters (aligned to $|C_{13}| > |C_{23}|$), and add a candid physical-regime paragraph in main text and S6.

### Blocking Concern 3 — Self-Contained Linear Inequalities & Enumeration Rules in SM Sec. S4 (R2-M1)
- **Finding**: SM Sec. S4 invoked Gordan's alternative without writing out the explicit 10-parameter vector, the homogeneous linear inequalities $Ax > 0$ for $L$-event and $L=0$ half-sweeps, the 804-path / 106-path multiedge branching, or the T1c cycle-enumeration specification.
- **Action**: Expand SM Sec. S4 with complete self-contained inequalities, necessity/sufficiency summary, multiedge prefix-tree specification, and T1c enumeration rules.

### Blocking Concern 4 — Inverted Description of Smith's `(O+)` Condition (R2-M2)
- **Finding**: Main text line 111 erroneously described `(O+)` as "the strong order-reversing condition"; in Smith (1998) and Kulenovic et al. (2011), `(O+)` is the inverse *order-preserving* condition on the dual order ($T(x) \le_{NE} T(y) \implies x \le_{NE} y$), forbidding all $T \ge 2$, whereas `(O-)` is order-reversing and permits $T = 2$.
- **Action**: Correct main text wording and distinguish global `(O+)` from Lemma S2.4's strictly weaker no-strict-reversal property for many-to-one nonsmooth hysteron maps.

### Blocking Concern 5 — Scope Boundaries, Symmetry-Breaking Disorder, & PRL Broad-Readership Polish (R1-M2 & R3-M3)
- **Findings**:
  1. Explicitly label the $N=3$ ceiling ($T_{\max}=5$) as zero-bias, inversion-symmetric, symmetric-drive, avalanche-free (in text & Fig. 1c), note unrestricted-$b$ $N=3$ ceiling is $\ge 5$ (open), and note $T_{\max}^{\mathrm{bin}}(N=6, C=C^T) \ge 5$;
  2. Scope experimental signature (ii) strictly to the avalanche-free regime;
  3. Add a full symmetry-breaking disorder test (additive $b_i \neq 0$, drive offset, threshold asymmetry, and slight $C_{ij} \neq C_{ji}$) in C3/Fig. 4c/SM S7;
  4. Replace opaque internal code names (`T1a/T1c/T2a/T2b/T2c/T3 Full/Q4/C2`) in main text and figure captions with descriptive physical names (keep archive-ID lookup table in SM), repair broken `Lemma 1/3/4a` cross-references to `Lemma S2.2/S2.4/S2.5`, and tighten the Abstract to PRL norms.

---

## 2. Post-Review Forensic Consistency Findings & Non-Blocking Upgrades

1. **Confirmed Rounding Mismatch (R1-m1 / R2-m3 / R3-m1)**: `reports/c3_macro_observables.json` records `0.9505` (`1901/2000`) at $\sigma = 2\%$ for T2b; main text wrote `95.0%` while SM Table S3 wrote `95.1%`. Fix both to `95.1%`.
2. **Confirmed Symbol Collision (R1-m2 / R2-m1 / R3-m5)**: $\mathcal{L}$ overloaded for legal triples (S1–S2) and low-field stable set (main text, S4–S5). Rename legal triples to $\mathcal{E}$ across S1–S2.
3. **Confirmed Strict-Order Precision (R2-M3 / R3-m6)**: Introduce componentwise strict $\ll_{-\sigma}$ ($u_1 < v_1 \wedge \sigma u_2 > \sigma v_2$) in Eq. (S11), Lemma S2.4, main text, and Fig. 1(b).
4. **Confirmed Margin-Label Ambiguity in SM Table S2 (R3-m2)**: `min_stab` in `verify_witness.py` equals `min(post_event_stab, endpoint_stab)` (`152303` for T2b-2D, `2` for B1), whereas `prl_main.tex` called the first entry "minimum post-event stability margin". Separate or explicitly define all three margins in Table S2.
5. **Confirmed Indexing & Definition Polish (R1-m4 / R2-m4,m5,m6 / R3-m3,m4,m7,m8)**: 1-based $K_{(i,\alpha),(j,\beta)} = C_{ij}$ for 6-binary embedding; explicit uniform-$U$ integral definition of $\langle f_A \rangle_n$; equivariance condition on $\mathcal{R}$ for $P = Q^2$ with avalanches; Lean 4 theorem-interface bridge table in SM S3; "at least" for boundary flip Lyapunov descent at exact $U^*$; physical saturation-reset initialization protocol and basin of attraction for T2b (R1-M4).
6. **Visual Typography & Print Layout Fixes (`b1968c28`)**: Split Eq. (2) and Eq. (5) onto 2 lines (`aligned`) so equation tags never wrap; move Fig. 4 earlier in `prl_main.tex` so it lands on Page 6 with main text instead of References Page 7; deduplicate `arXiv:2306.07177` in `references.bib`; refine minor print-scale label overlaps in Figs. 1(b), 2(a), 3(a,c), and 4(a,c).
