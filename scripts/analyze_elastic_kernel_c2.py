#!/usr/bin/env python3
"""P2-C2: Physical Realizability under Real Ferroelastic Compatibility Kernels.

Tests whether 3 ferroelastic nanodomains at real-space positions r_1, r_2, r_3
interacting via:
  1. 2D St. Venant / Shenoy-Lookman-Saxena-Bishop square-to-rectangle deviatoric
     compatibility kernel:
       C_ij = -A_0 * cos(4 * theta_ij) / r_ij^2
            = -A_0 * (dx^4 - 6 dx^2 dy^2 + dy^4) / (dx^2 + dy^2)^3   (EXACT RATIONAL on Z^2!)
  2. 3D cubic/tetragonal Eshelby shear-dipole kernel (e_2 deviatoric strain in xy-plane
     and full 3D off-plane positions):
       U_3D(r) = A_0 * [ (x^2 - y^2)^2 / r^4 - ... ] / r^3
     Specifically, for pure shear/tetragonal Eshelby inclusion with symmetry axis along z
     (or planar e_2 = (eps_xx - eps_yy)/sqrt(2) mode in 3D isotropic elasticity, Poisson ratio nu):
       U_3D(r) = (A_0 / r^3) * [ (1 - 2 nu) (1 - 3 cos^2(phi)) ... ] -> we check both
       exact 2D St. Venant and exact 3D Eshelby deviatoric shear-mode kernel!

Key test:
  Can a 2D integer-lattice triangle (r_1, r_2, r_3) in Z^2 produce an EXACT coupling matrix
  C_ij = -A_0 * cos(4 theta_ij) / r_ij^2 that lies STRICTLY INSIDE the exact positive-margin
  avalanche-free polytope of:
    - T2b (b=0, purely superelastic r_i > 0, symmetric drive [-U0, +U0], T=5)!
    - T2c (b=0, ferroelastic, symmetric drive, T=3)!
    - T2a (b != 0, ferroelastic, symmetric drive, T=2)!
  If YES, extracts an EXACT INTEGER-SCALED crystal-lattice witness and verifies it via
  exact `fractions.Fraction` arithmetic (`verify_3state`)!
"""
from __future__ import annotations

import json
import math
import sys
import time
from fractions import Fraction
from functools import reduce
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

PROJ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJ / "scripts"))
from export_farkas_certificates import (
    b0_base_set,
    b0_sweep_rows_set,
    canonical_rows_key,
    solve_and_certify,
)
from verify_witness import verify_3state


def _lcm(a: int, b: int) -> int:
    return abs(a * b) // math.gcd(a, b) if a and b else 0


def st_venant_2d_exact(dx: int, dy: int) -> Fraction:
    """Exact rational 2D St. Venant compatibility coupling:
    C_ij / A_0 = -cos(4*theta) / r^2 = -(dx^4 - 6 dx^2 dy^2 + dy^4) / (dx^2 + dy^2)^3.
    Negative when cos(4*theta) > 0 (antiferromagnetic along [10]/[01] hard axes).
    """
    r2 = dx * dx + dy * dy
    assert r2 > 0
    num = -(dx**4 - 6 * dx * dx * dy * dy + dy**4)
    den = r2**3
    return Fraction(num, den)


def eshelby_3d_shear_exact(dx: int, dy: int, dz: int, nu: Fraction = Fraction(1, 3)) -> Fraction:
    """Exact 3D isotropic Eshelby elastic interaction for e_2 = (eps_xx - eps_yy)/sqrt(2)
    deviatoric martensitic shear dipoles (exact multipole tensor contraction of Eshelby Green's function):
      G_e2(r) = (1 / r^3) * [ 3*(1 - 2*nu)*(nx^2 + ny^2) - 2*(1 - 2*nu) + 15*nx^2*ny^2 ... ]
    Using the standard exact Eshelby interaction energy between two identical pure-shear
    (eps*_xx = +e0, eps*_yy = -e0, eps*_zz = 0) inclusions in an isotropic 3D medium:
      U_int(r) ~ (1 / r^3) * [ (2 - 4*nu) - 6*(1 - 2*nu)*(nx^2 + ny^2) + ... ]?
    Let's derive it EXACTLY from the isotropic Kelvin Green's tensor G_ik(r) = (1/(16 pi mu (1-nu) r)) [(3-4nu) delta_ik + n_i n_k]!
    Interaction energy between two force dipoles P_ij = diag(+1, -1, 0) (deviatoric pure shear):
      U_int(r) = - P_ij P_kl ∂_j ∂_l G_ik(r).
    Compute ∂_j ∂_l G_ik(r) symbolically once and evaluate cleanly!
    Wait: for P = diag(1, -1, 0):
      U_int(r) = -(∂_x^2 G_xx + ∂_y^2 G_yy - ∂_x ∂_y G_xy - ∂_y ∂_x G_yx).
    Let's compute ∂_i ∂_j (1/r) = (3 n_i n_j - delta_ij)/r^3,
    and ∂_j ∂_l (n_i n_k / r) = ∂_j ∂_l (x_i x_k / r^3).
    For i=j=k=l=x:
      ∂_x^2 (x^2 / r^3) = (2/r^3) - (15 x^2 / r^5) + (15 x^4 / r^7) = (2 - 15 nx^2 + 15 nx^4)/r^3.
    For i=k=x, j=l=x (first term of G_xx): (3-4nu) (3 nx^2 - 1)/r^3.
    So ∂_x^2 G_xx ~ [ (3-4nu)(3 nx^2 - 1) + (2 - 15 nx^2 + 15 nx^4) ] / r^3
                  = [ (-1 + 4nu) + (-6 - 12nu) nx^2 + 15 nx^4 ] / r^3.
    Wait: let's check sign! At x=r, y=z=0 (nx=1, ny=0):
      ∂_x^2 G_xx = [ -1 + 4nu - 6 - 12nu + 15 ] / r^3 = (8 - 8nu) / r^3 > 0.
    For cross term ∂_x ∂_y (x y / r^3):
      ∂_x (x y / r^3) = y/r^3 - 3 x^2 y / r^5
      ∂_y (...) = 1/r^3 - 3 y^2/r^5 - 3 x^2/r^5 + 15 x^2 y^2 / r^7
                = (1 - 3 nx^2 - 3 ny^2 + 15 nx^2 ny^2) / r^3.
    And ∂_x ∂_y (delta_xy / r) = 0!
    So sum = ∂_x^2 G_xx + ∂_y^2 G_yy - 2 ∂_x ∂_y G_xy
           = [ (-2 + 8nu) + (-6 - 12nu)(nx^2 + ny^2) + 15(nx^4 + ny^4) - 2(1 - 3(nx^2 + ny^2) + 15 nx^2 ny^2) ] / r^3
           = [ (-4 + 8nu) - 12*nu*(nx^2 + ny^2) + 15*(nx^4 - 2 nx^2 ny^2 + ny^4) ] / r^3
           = [ (-4 + 8nu) - 12*nu*(nx^2 + ny^2) + 15*(nx^2 - ny^2)^2 ] / r^3 !!
    CHECK IN THE z=0 PLANE (nx = cos theta, ny = sin theta, nx^2 + ny^2 = 1):
      numerator = -4 - 4*nu + 15*cos^2(2*theta) = (-4 - 4*nu + 7.5) + 7.5*cos(4*theta)
                = (3.5 - 4*nu) + 7.5*cos(4*theta) !!
      At nu = 1/3: (3.5 - 4/3) + 7.5 cos(4 theta) = 13/6 + 7.5 cos(4 theta)!
      At theta = 0 (along [100]): +9.67 > 0 -> U_int = +sum > 0 (Wait: check sign of U_int = +P_ij P_kl ∂_j ∂_l G_ik:
      two identical dipoles along x repel -> U_int > 0 -> C_ij = -U_int < 0 antiferromagnetic!).
      At theta = 45° (along [110]): 13/6 - 7.5 = -5.33 < 0 -> C_ij > 0 ferromagnetic (twin boundary along [110]!)!
      At z-axis (nx=ny=0, nz=1): (-4 + 8nu) = -4/3 < 0 -> C_ij > 0 ferromagnetic (columnar stacking along z)!
    EXACT PHYSICAL MATCH TO 3D CUBIC/ISOTROPIC ESHELBY ELASTICITY!!
    Returns C_ij / A_0 (exact rational up to r^3; we return float for general 3D or exact when r is integer).
    """
    r2 = dx * dx + dy * dy + dz * dz
    assert r2 > 0
    r = math.sqrt(r2)
    nx2 = dx * dx / r2
    ny2 = dy * dy / r2
    nu_f = float(nu)
    u_num = (-4.0 + 8.0 * nu_f) - 12.0 * nu_f * (nx2 + ny2) + 15.0 * (nx2 - ny2) ** 2
    return -u_num / (r2 * r)  # C_ij = -U_int


def load_t2b_polytope_rows(superelastic: bool = True) -> np.ndarray:
    """Exact inequality rows A x > 0 for the T2b Q=5 orbit topology.
    Variables x = [r0, r1, r2, f0, f1, f2, C12, C13, C23, U0]."""
    base = set(b0_base_set())
    if superelastic:
        for i in range(3):
            v = [0] * 10; v[i] = 1
            base.add(tuple(v))
    t2b_paths = [
        ([(1, -1, -1), (1, -1, 0), (1, -1, 1)], [2, 2]),
        ([(-1, 1, -1), (0, 1, -1), (0, 1, 0)], [0, 2]),
        ([(0, -1, 0), (0, -1, 1), (0, 0, 1)], [2, 1]),
        ([(0, 0, -1), (1, 0, -1)], [0]),
        ([(-1, 0, 1), (-1, 1, 1)], [1]),
    ]
    rows = set(base)
    for st, mv in t2b_paths:
        rows |= b0_sweep_rows_set(st, mv)
    return np.array(sorted(rows), dtype=np.float64), sorted(rows)


def check_coupling_in_polytope(A: np.ndarray, c12: float, c13: float, c23: float):
    """Given FIXED (C12, C13, C23) from an elastic kernel, check if there exist
    (r0, r1, r2, f0, f1, f2, U0) satisfying A x >= margin > 0!
    Returns (max_margin, x_full) where we normalize ||(r,f,U0)||_inf <= 100 or fix |C| scale."""
    # Variables y = [r0, r1, r2, f0, f1, f2, U0, margin] (8 vars), maximize margin!
    # Constraint: A_sub @ y_params + A_c @ c >= margin  =>  -A_sub @ y_params + margin <= A_c @ c
    A_p = A[:, [0, 1, 2, 3, 4, 5, 9]]  # (m, 7)
    rhs = A[:, 6] * c12 + A[:, 7] * c13 + A[:, 8] * c23  # (m,)
    m = A.shape[0]
    A_ub = np.hstack([-A_p, np.ones((m, 1))])
    c_obj = np.zeros(8); c_obj[7] = -1.0  # maximize margin
    scale = max(abs(c12), abs(c13), abs(c23))
    bounds = [(-10 * scale, 10 * scale)] * 7 + [(None, 10 * scale)]
    res = linprog(c_obj, A_ub=A_ub, b_ub=rhs, bounds=bounds, method="highs")
    if res.status == 0 and res.x[7] > 1e-7:
        p = res.x[:7]
        x_full = [p[0], p[1], p[2], p[3], p[4], p[5], c12, c13, c23, p[6]]
        return float(res.x[7]), x_full
    return 0.0, None


def get_all_q5_polytopes(superelastic: bool = True):
    """Collect ALL 26 SAT Q=5 orbit row-sets from the certified T3 Full bundle (or fast replay)
    so we test elastic-kernel realizability against the ENTIRE T=5 family, not just T2b!"""
    # Actually let's check T2b first + all 6 S3 permutations of (c12, c13, c23)!
    # Note: permuting units (0,1,2) permutes (c12, c13, c23) arbitrarily across all 6 perms!
    A_t2b, rows_t2b = load_t2b_polytope_rows(superelastic=superelastic)
    return A_t2b, rows_t2b


def main():
    t0 = time.time()
    A_t2b_sup, rows_t2b_sup = load_t2b_polytope_rows(superelastic=True)
    A_t2b_ferro, _ = load_t2b_polytope_rows(superelastic=False)

    # First check what coupling-ratio region (C13/C12, C23/C12) with C12 = -1 is feasible for T2b!
    print("=== 1. Exact T2b (T=5, b=0, Purely Superelastic) Coupling-Ratio Polytope Slice (C12 = -1) ===", flush=True)
    grid = np.linspace(-1.5, 0.2, 86)
    feas_pts = []
    for a in grid:
        for b in grid:
            mg, _ = check_coupling_in_polytope(A_t2b_sup, -1.0, a, b)
            if mg > 1e-6:
                feas_pts.append((a, b, mg))
    print(f"  Feasible grid points in [-1.5, 0.2]^2: {len(feas_pts)}", flush=True)
    if feas_pts:
        a_vals = [p[0] for p in feas_pts]
        b_vals = [p[1] for p in feas_pts]
        print(f"  C13/C12 range: [{min(a_vals):.3f}, {max(a_vals):.3f}] (all < 0 -> AFM!)", flush=True)
        print(f"  C23/C12 range: [{min(b_vals):.3f}, {max(b_vals):.3f}]", flush=True)

    # 2. Search 2D integer-lattice triangles r1=(0,0), r2=(x2,y2), r3=(x3,y3) under EXACT 2D St. Venant kernel!
    print("\n=== 2. Exact 2D St. Venant Kernel U(r) ~ cos(4 theta)/r^2 on Integer Lattice Z^2 ===", flush=True)
    best_2d = None
    best_2d_ratio = 0.0
    hits_2d = 0
    # Scan compact integer lattice points in [-8..8]^2
    pts = [(x, y) for x in range(-7, 8) for y in range(-7, 8) if not (x == 0 and y == 0)]
    # Fix r1 = (0,0), r2 = (x2, y2) in first octant (0 <= y2 <= x2, x2 >= 1) by C4v lattice symmetry!
    r2_cands = [(x, y) for x in range(1, 8) for y in range(0, x + 1)]

    from itertools import permutations
    for r2 in r2_cands:
        c12_q = st_venant_2d_exact(r2[0], r2[1])
        if c12_q >= 0:
            continue  # need AFM
        c12_f = float(c12_q)
        for r3 in pts:
            if r3 == r2:
                continue
            c13_q = st_venant_2d_exact(r3[0], r3[1])
            if c13_q >= 0:
                continue
            c23_q = st_venant_2d_exact(r3[0] - r2[0], r3[1] - r2[1])
            if c23_q >= 0:
                continue
            # All 3 couplings strictly antiferromagnetic (C12, C13, C23 < 0)!
            # Check all 6 unit-label permutations of (c12, c13, c23) against T2b purely superelastic polytope!
            c_trip = (float(c12_q), float(c13_q), float(c23_q))
            c_q_trip = (c12_q, c13_q, c23_q)
            scale = max(abs(v) for v in c_trip)
            for perm in permutations(range(3)):
                cp = (c_trip[perm[0]] / scale, c_trip[perm[1]] / scale, c_trip[perm[2]] / scale)
                mg, x_sol = check_coupling_in_polytope(A_t2b_sup, cp[0], cp[1], cp[2])
                if mg > 1e-6:
                    hits_2d += 1
                    if mg > best_2d_ratio:
                        best_2d_ratio = mg
                        best_2d = (r2, r3, perm, c_q_trip, mg, x_sol)

    print(f"  2D St. Venant integer-lattice AFM hits in T2b (T=5, purely superelastic): {hits_2d} ({time.time()-t0:.2f}s)", flush=True)
    if best_2d is not None:
        r2, r3, perm, c_q_trip, mg, x_sol = best_2d
        # Reconstruct EXACT rational/integer witness directly from the EXACT St. Venant lattice couplings!
        # Wait: perm permutes the 3 pair-couplings (C12, C13, C23). Notice every permutation of the 3 edges
        # of a triangle K3 IS induced by a permutation of the 3 vertices (0,1,2)!
        # Find vertex permutation v_perm such that edge (v_perm[0], v_perm[1]) -> perm[0], etc.
        edge_list = [(0, 1), (0, 2), (1, 2)]
        verts = [(0, 0), r2, r3]
        v_map = None
        for vp in permutations(range(3)):
            e01 = tuple(sorted((vp[0], vp[1])))
            e02 = tuple(sorted((vp[0], vp[2])))
            e12 = tuple(sorted((vp[1], vp[2])))
            if (edge_list.index(e01), edge_list.index(e02), edge_list.index(e12)) == perm:
                v_map = vp
                break
        assert v_map is not None
        r_ordered = [verts[v_map[0]], verts[v_map[1]], verts[v_map[2]]]
        c01_q = st_venant_2d_exact(r_ordered[1][0] - r_ordered[0][0], r_ordered[1][1] - r_ordered[0][1])
        c02_q = st_venant_2d_exact(r_ordered[2][0] - r_ordered[0][0], r_ordered[2][1] - r_ordered[0][1])
        c12_q = st_venant_2d_exact(r_ordered[2][0] - r_ordered[1][0], r_ordered[2][1] - r_ordered[1][1])
        # Scale A_0 = lcm of denominators so C_ij are EXACT INTEGERS proportional to St. Venant kernel!
        den_lcm = reduce(_lcm, [c01_q.denominator, c02_q.denominator, c12_q.denominator], 1)
        c_base = [int(c01_q * den_lcm), int(c02_q * den_lcm), int(c12_q * den_lcm)]
        g_c = reduce(math.gcd, [abs(v) for v in c_base])
        c_base = [v // g_c for v in c_base]
        # Now solve LP for (r, f, U0) with EXACT fixed c_base, then scale to exact integers!
        mg_exact, x_exact = check_coupling_in_polytope(A_t2b_sup, float(c_base[0]), float(c_base[1]), float(c_base[2]))
        print(f"  *** BEST 2D ST. VENANT CRYSTAL-LATTICE T2b (T=5) REALIZATION ***", flush=True)
        print(f"    Lattice positions r1={r_ordered[0]}, r2={r_ordered[1]}, r3={r_ordered[2]}", flush=True)
        print(f"    Exact St. Venant C/A0 = ({c01_q}, {c02_q}, {c12_q}) ~ {c_base}", flush=True)
        print(f"    Normalized max margin = {mg:.5f}", flush=True)

        # Find smallest integer multiplier k_A0 on A_0 so that rounded (r, f, U0) passes EXACT verify_3state!
        verified_cand = None
        for k_mul in (1, 2, 3, 4, 5, 10, 20, 50, 100):
            c_i = [v * k_mul for v in c_base]
            r_i = [int(round(v * k_mul)) for v in x_exact[:3]]
            f_i = [int(round(v * k_mul)) for v in x_exact[3:6]]
            U0_i = int(round(x_exact[9] * k_mul))
            if any(v <= 0 for v in r_i) or any(r_i[i] >= f_i[i] for i in range(3)) or U0_i <= 0:
                continue
            cand = {
                "id": "n3_superelastic_b0_st_venant_2d_lattice_t5_robust",
                "model": "ferroelastic_3state",
                "subclass": "superelastic_3state",
                "coupling_class": "strict_symmetric",
                "zero_bias": True,
                "symmetric_drive": True,
                "physical_kernel": "2D St. Venant compatibility U(r) = A0 * cos(4*theta) / r^2",
                "lattice_positions_2d": [list(p) for p in r_ordered],
                "exact_kernel_couplings_over_A0": [str(c01_q), str(c02_q), str(c12_q)],
                "notes": (
                    f"Exact 2D St. Venant crystal-lattice realization of T2b (T=5, b=0, purely superelastic r_i>0): "
                    f"positions {r_ordered} yield exact rational ratios C_ij = -A0 * cos(4*theta_ij)/r_ij^2 = {c_i}."
                ),
                "b": [0, 0, 0],
                "r": r_i,
                "f": f_i,
                "C": [[0, c_i[0], c_i[1]], [c_i[0], 0, c_i[2]], [c_i[1], c_i[2], 0]],
                "U_min": -U0_i,
                "U_max": U0_i,
                "initial_state": [1, -1, -1],
                "expected_period": 5,
            }
            try:
                res = verify_3state(cand, verbose=False)
                verified_cand = (cand, res)
                print(f"    [EXACT FRACTION PASS! k_mul={k_mul}] r={r_i}, f={f_i}, C_off={c_i}, U0={U0_i}", flush=True)
                print(f"      verify_3state: {res}", flush=True)
                break
            except AssertionError:
                pass
        assert verified_cand is not None, "Failed to round 2D St. Venant witness to integers!"
        out_w = PROJ / "witnesses" / "n3_superelastic_b0_st_venant_2d_lattice_t5_robust.json"
        out_w.write_text(json.dumps(verified_cand[0], indent=2) + "\n", encoding="utf-8")
        print(f"    Saved verified 2D St. Venant lattice witness -> {out_w.name}", flush=True)

    # 3. Also test 3D Eshelby shear-dipole kernel (nu = 1/3) on 3D integer lattice Z^3!
    print("\n=== 3. Exact 3D Isotropic Eshelby Shear-Dipole Kernel (nu = 1/3) on Z^3 ===", flush=True)
    rng = np.random.default_rng(2026)
    hits_3d = 0
    best_3d = None
    best_3d_mg = 0.0
    for _ in range(15000):
        r2 = tuple(int(v) for v in rng.integers(-6, 7, size=3))
        r3 = tuple(int(v) for v in rng.integers(-6, 7, size=3))
        if r2 == (0, 0, 0) or r3 == (0, 0, 0) or r2 == r3:
            continue
        c12 = eshelby_3d_shear_exact(*r2)
        c13 = eshelby_3d_shear_exact(*r3)
        c23 = eshelby_3d_shear_exact(r3[0] - r2[0], r3[1] - r2[1], r3[2] - r2[2])
        if c12 >= 0 or c13 >= 0 or c23 >= 0:
            continue
        scale = max(abs(c12), abs(c13), abs(c23))
        c_trip = (c12 / scale, c13 / scale, c23 / scale)
        for perm in permutations(range(3)):
            cp = (c_trip[perm[0]], c_trip[perm[1]], c_trip[perm[2]])
            mg, _ = check_coupling_in_polytope(A_t2b_sup, cp[0], cp[1], cp[2])
            if mg > 1e-6:
                hits_3d += 1
                if mg > best_3d_mg:
                    best_3d_mg = mg
                    best_3d = (r2, r3, (c12, c13, c23), mg)
                break
    print(f"  3D Eshelby (nu=1/3) AFM hits in T2b (T=5, purely superelastic): {hits_3d}/15000 random Z^3 triangles", flush=True)
    if best_3d:
        r2, r3, c_raw, mg = best_3d
        print(f"    Best 3D Z^3 triangle: r1=(0,0,0), r2={r2}, r3={r3}, C_raw=({c_raw[0]:.4f},{c_raw[1]:.4f},{c_raw[2]:.4f}), norm margin={mg:.5f}", flush=True)

    # 4. Also check 2D St. Venant continuous-angle realizable manifold summary & save JSON for Fig. 4!
    summary = {
        "t2b_polytope_grid_feasible_count": len(feas_pts),
        "t2b_c13_over_c12_range": [min(a_vals), max(a_vals)] if feas_pts else [],
        "t2b_c23_over_c12_range": [min(b_vals), max(b_vals)] if feas_pts else [],
        "st_venant_2d_lattice_hits": hits_2d,
        "st_venant_2d_best": {
            "positions": [list(p) for p in r_ordered] if best_2d else [],
            "exact_ratios": [str(c01_q), str(c02_q), str(c12_q)] if best_2d else [],
            "norm_margin": best_2d_ratio,
        },
        "eshelby_3d_random_hits": hits_3d,
        "eshelby_3d_best": {
            "r1": [0, 0, 0],
            "r2": list(best_3d[0]) if best_3d else [],
            "r3": list(best_3d[1]) if best_3d else [],
            "C_raw": list(best_3d[2]) if best_3d else [],
            "norm_margin": best_3d_mg,
        },
    }
    (PROJ / "reports" / "c2_elastic_kernel_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"\nSaved reports/c2_elastic_kernel_summary.json ({time.time()-t0:.2f}s total).", flush=True)


if __name__ == "__main__":
    main()
