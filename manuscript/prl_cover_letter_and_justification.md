# PRL Submission Cover Letter & 100-Word Justification Statement

*(Template prepared for PRL submission; replace bracketed placeholders `[Author Name]`, `[Affiliation]`, `[Email]`, and `[Archival DOI]` before submission.)*

---

## 1. PRL Justification Statement (Strict <= 100 Words; Exact Count: 95 Words)

Subharmonic memory in driven disordered solids and mechanical metamaterials is widely modeled using coupled binary hysterons, where strictly symmetric interactions require at least four units and cap avalanche-free periods at three. Real ferroelastic nanodomains and tristable buckled beams instead switch through an ordered intermediate state. We establish exact bounds for linearly coupled ordered multistate hysterons: two units remain strictly period-1 under generic same-sign interactions (even with deterministic avalanches) and non-reciprocal avalanche-free three-state sweeps, whereas three unbiased symmetric tristable units realize precisely odd periods $\{1, 3, 5\}$, attainable by purely superelastic clusters with couplings matching idealized ferroelastic kernels.

---

## 2. Cover Letter to the Editors of *Physical Review Letters*

Dear Editors of *Physical Review Letters*,

We submit our manuscript, **"Geometric Constraints and Exact Subharmonic Period Selection in Coupled Ordered Multistate Hysterons,"** for consideration as a Letter in *Physical Review Letters*.

Recent experimental and theoretical advances in mechanical memory have established sharp size and symmetry bounds on subharmonic ($T \ge 2$) limit cycles in networks of interacting binary hysterons under cyclic scalar driving. A natural open question, highlighted by Lindeman and Nagel (*New J. Phys.* 2025) and motivated by tristable ferroelastic nanodomains and newly demonstrated slit-snapping buckled beams (*Sci. Adv.* 2026), is how ordered internal multistability alters these minimal constraints and whether multistate networks can be distinguished from binary ones.

In this Letter, we provide an exact, self-contained resolution:
1. **Exact Odd-Only Period Spectrum at $N = 3$:** For strictly symmetric ($C = C^T$), unbiased ($b = 0$) networks of three ferroelastic three-state units under symmetric single-sweep driving, exact rational certification excludes all even periods—including non-self-dual partner pairs not forbidden by $\mathbb{Z}_2$ equivariance alone—and establishes the exact complete spectrum $T \in \{1, 3, 5\}$ for robust avalanche-free orbits.
2. **Purely Superelastic $T = 3, 5$ Realizations & Exact Six-Binary Embedding:** Explicit purely superelastic ($r_i > 0$) integer clusters realize both $T = 3$ and $T = 5$ (establishing the same exact spectrum $T \in \{1, 3, 5\}$ on the superelastic subclass and surpassing the four-unit strictly symmetric binary fundamental ceiling $T_{\max} = 3$ with three physical units), while the $T = 5$ cluster admits an exact block-symmetric six-binary embedding cleanly separating physical unit count ($N$) from internal binary degrees of freedom ($2N$).
3. **Two-Unit Dimensional Barrier & Idealized Elastic-Kernel Compatibility:** We prove a planar non-crossing no-go theorem forbidding $T \ge 2$ at $N = 2$ for arbitrary state multiplicities under generic same-sign, unidirectional, or decoupled interactions (with non-monotone thresholds and any fixed deterministic terminating relaxation rule; finite-trace core checked in Lean 4), complement it with exact rational exclusion of avalanche-free single-sweep $T \ge 2$ at uniformly spaced $N = 2, q = 3$ under arbitrary real directed linear couplings (including nonreciprocal ones), and demonstrate discrete clusters with couplings compatible with idealized 2D Saint-Venant and 3D Eshelby ferroelastic kernels (the latter verified via exact-rational interval arithmetic) showing robust survival under 23-parameter symmetry-breaking disorder.

We believe these exact bounds, symmetry-selection laws, and falsifiable readout signatures will appeal broadly to PRL's readership across soft condensed matter, mechanical metamaterials, ferroelastics/martensites, and nonlinear dynamics.

All exact rational certificate archives ($85{,}135$ linear systems across three bundles), Lean 4 proof modules (24 audited theorems, zero `sorry`), zero-dependency replay and negative-tamper test scripts, disorder CSV data, and witness JSON files are provided with this submission as Supplemental Material ancillary files (a permanent public archival repository and DOI will be minted upon publication). In accordance with APS editorial policy, we disclose that large language model agents assisted in hypothesis exploration, counterexample searches, script and certificate-pipeline engineering, Lean 4 formalization, and manuscript drafting; independent executable verification checks and exact certificate replay underpin all proofs, certificates, and tables, and the authors assume full responsibility for all content upon submission.

We confirm that this manuscript is original, has not been published elsewhere, and is not under consideration by any other journal.

Sincerely,

Taoxu Chen  
Beihang University, Beijing 100191, China  
Email: sy2501106@buaa.edu.cn  
ORCID: https://orcid.org/0009-0006-1577-8191  

---

## 3. Pre-Submission Checklist

- [x] Author name, affiliation, corresponding email, and ORCID filled in `manuscript/prl_main.tex`, `manuscript/supplemental.tex`, and `CITATION.cff`.
- [x] Zenodo archival DOI minted and embedded: `10.5281/zenodo.24764536` (`https://doi.org/10.5281/zenodo.24764536`).
- [ ] Complete final human-author review and sign-off on all proofs, certificates, and tables prior to any journal submission.
- [ ] Run final incremental arXiv literature check if submitting to a journal later.
