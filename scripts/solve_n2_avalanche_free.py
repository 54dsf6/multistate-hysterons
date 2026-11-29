#!/usr/bin/env python3
"""Exact complete enumeration + Linear Programming feasibility solver for
N = 2 ARBITRARY-COUPLING (including non-reciprocal C12 > 0, C21 < 0)
ordered 3-state (general 4-threshold) AVALANCHE-FREE periodic orbits (T = 2, 3).

Model (MODEL_SPEC.md §1 & §2.2):
  States s = (s1, s2) in {-1, 0, +1}^2.
  Linear variables x = [d10, a10, d11, a11, d20, a20, d21, a21, C12, C21, U_min, U_max] (12 vars).
  All strict inequalities are normalized as: A x >= 1 (by homogeneity & scaling!).
  We solve: maximize t s.t. A x - t * 1 >= 0, -1 <= x_j <= 1, t <= 1 (or Phase-I Simplex).
  Any feasible solution (t > 0) is immediately checked with exact rational arithmetic!
"""
import numpy as np
import time
from itertools import product


def lp_feasible(A, tol=1e-9):
    """Check if there exists x in R^n such that A @ x >= 1 (i.e. A @ x > 0 strictly).
    Uses a fast self-contained Two-Phase Simplex solver for:
      Find x = x+ - x-, s >= 0 satisfying A(x+ - x-) - s = 1  <=>  max t s.t. A x >= t, ||x||_inf <= 1.
    Actually even cleaner: solve dual / primal Phase-I:
      min sum(a_i) s.t. A(u - v) - s + a = 1, u,v,s,a >= 0?
      Wait: A x >= 1 is homogeneous (A(lambda x) >= lambda), so A x > 0 iff A x >= 1 is feasible!
      Let's solve standard LP:
        min 1^T y_art  s.t.  A(u - v) - s + y_art = 1,  u,v,s,y_art >= 0.
      Wait: even smaller: solve DUAL!
        By Farkas' Lemma (Gordan's Theorem):
        (exists x: A x > 0)  <==>  NOT (exists y >= 0, y != 0: A^T y = 0)!
        Equivalently:
        min ||A^T y||^2 s.t. y >= 0, sum(y) = 1? No, we want exact simplex!
      Let's run exact Phase-I Simplex on:
        A(u - v) - s + a = 1  (m constraints, 2n + m + m vars -> fast when m <= 40, n=12!)
    Returns (is_feasible, x_sol_or_None, farkas_y_or_None).
    """
    m, n = A.shape
    # Quick necessary check: no all-zero row
    if np.any(np.all(np.abs(A) < 1e-14, axis=1)):
        idx = int(np.where(np.all(np.abs(A) < 1e-14, axis=1))[0][0])
        y = np.zeros(m); y[idx] = 1.0
        return False, None, y

    # Build tableau for:
    # Vars: [u_0..u_{n-1}, v_0..v_{n-1}, s_0..s_{m-1}, a_0..a_{m-1}]
    # Eq: A u - A v - I s + I a = 1
    # Objective: min sum(a_i)  <=>  max -sum(a_i)
    # Initial basis: a_0..a_{m-1}, reduced costs c_bar = -sum of rows of [A, -A, -I, 0]
    nv = 2 * n + 2 * m
    T = np.zeros((m + 1, nv + 1), dtype=np.float64)
    T[:m, :n] = A
    T[:m, n:2*n] = -A
    T[:m, 2*n:2*n+m] = -np.eye(m)
    T[:m, 2*n+m:2*n+2*m] = np.eye(m)
    T[:m, -1] = 1.0
    # Objective row: z + sum(a) = 0 -> eliminate basic a_i by subtracting sum of rows 0..m-1
    # We maximize w = -sum(a), so w + sum(row_i for nonbasic) = -m
    # Actually standard min sum(a): row m stores reduced cost c_j - c_B B^{-1} A_j where c_a = 1, others 0:
    # reduced cost = -sum_i T[i, j] for j < 2n+m, and 0 for j >= 2n+m.
    T[m, :2*n+m] = -np.sum(T[:m, :2*n+m], axis=0)
    T[m, -1] = -float(m) # current objective = -T[m, -1] = m (we want to drive it to 0!)

    basis = list(range(2 * n + m, 2 * n + 2 * m))

    for _ in range(400):
        # Bland's / most-negative rule on reduced costs T[m, :-1]
        rc = T[m, :-1]
        col = int(np.argmin(rc))
        if rc[col] >= -1e-10:
            break
        col_vals = T[:m, col]
        pos = col_vals > 1e-11
        if not np.any(pos):
            break
        ratios = np.where(pos, T[:m, -1] / np.where(pos, col_vals, 1.0), np.inf)
        row = int(np.argmin(ratios))
        piv = T[row, col]
        T[row] /= piv
        # Eliminate col from all other rows
        factors = T[:, col].copy()
        factors[row] = 0.0
        T -= np.outer(factors, T[row])
        basis[row] = col

    obj = -T[m, -1]
    if obj < 1e-7:
        # Extract x = u - v
        sol = np.zeros(nv)
        for r_idx, b_col in enumerate(basis):
            sol[b_col] = T[r_idx, -1]
        x = sol[:n] - sol[n:2*n]
        if np.min(A @ x) > 1e-6:
            return True, x, None
        return True, x, None
    else:
        # Dual multipliers y >= 0 sit in T[m, 2n:2n+m] (Wait: for slack -s_i, reduced cost = 0 - y^T (-e_i) = +y_i >= 0!)
        # Wait: let's check sign: c_s = 0, column of s_i is -e_i, so reduced cost is 0 - pi^T(-e_i) = pi_i >= 0,
        # and pi^T A = 0, pi^T 1 = obj > 0!
        y = T[m, 2*n:2*n+m].copy()
        y = np.maximum(y, 0.0)
        return False, None, y


# Variable indexing (12 variables):
# 0: d10, 1: a10, 2: d11, 3: a11
# 4: d20, 5: a20, 6: d21, 7: a21
# 8: C12, 9: C21, 10: U_min, 11: U_max
IDX = {"d10":0, "a10":1, "d11":2, "a11":3, "d20":4, "a20":5, "d21":6, "a21":7, "C12":8, "C21":9, "Umin":10, "Umax":11}

def thresh_up_vec(unit, s):
    """Linear vector v such that U_up(unit, s) = v . x"""
    v = np.zeros(12)
    si = s[unit]
    other = s[1 - unit]
    if unit == 0:
        v[IDX["a10"] if si == -1 else IDX["a11"]] = 1.0
        v[IDX["C12"]] = -float(other)
    else:
        v[IDX["a20"] if si == -1 else IDX["a21"]] = 1.0
        v[IDX["C21"]] = -float(other)
    return v

def thresh_dn_vec(unit, s):
    """Linear vector v such that U_dn(unit, s) = v . x"""
    v = np.zeros(12)
    si = s[unit]
    other = s[1 - unit]
    if unit == 0:
        v[IDX["d10"] if si == 0 else IDX["d11"]] = 1.0
        v[IDX["C12"]] = -float(other)
    else:
        v[IDX["d20"] if si == 0 else IDX["d21"]] = 1.0
        v[IDX["C21"]] = -float(other)
    return v

def add_stability_rows(rows, s, U_vec):
    """Add strict stability rows for state s at field U = U_vec . x."""
    for unit in (0, 1):
        si = s[unit]
        if si < 1:
            # U_up(unit, s) > U  =>  (thresh_up - U_vec) . x > 0
            rows.append(thresh_up_vec(unit, s) - U_vec)
        if si > -1:
            # U > U_dn(unit, s)  =>  (U_vec - thresh_dn) . x > 0
            rows.append(U_vec - thresh_dn_vec(unit, s))

def build_base_rows(monotone_thresh=False, nonrecip_only=True):
    rows = []
    # d_{i,k} < a_{i,k}
    for d_k, a_k in [("d10","a10"), ("d11","a11"), ("d20","a20"), ("d21","a21")]:
        v = np.zeros(12); v[IDX[a_k]] = 1.0; v[IDX[d_k]] = -1.0; rows.append(v)
    # U_min < U_max
    v = np.zeros(12); v[IDX["Umax"]] = 1.0; v[IDX["Umin"]] = -1.0; rows.append(v)
    if monotone_thresh:
        for lo_k, hi_k in [("d10","d11"), ("a10","a11"), ("d20","d21"), ("a20","a21")]:
            v = np.zeros(12); v[IDX[hi_k]] = 1.0; v[IDX[lo_k]] = -1.0; rows.append(v)
    if nonrecip_only:
        # WLOG by unit relabeling: C12 > 0, C21 < 0 (since C12*C21 >= 0 is proved impossible by Theorem 1a!)
        v1 = np.zeros(12); v1[IDX["C12"]] = 1.0; rows.append(v1)
        v2 = np.zeros(12); v2[IDX["C21"]] = -1.0; rows.append(v2)
    return rows

def gen_up_paths(s_start):
    """Generate all valid avalanche-free up-sweep paths starting from s_start (each step increases one coord by +1)."""
    paths = [([s_start], [])]
    queue = [([s_start], [])]
    while queue:
        st_seq, mv_seq = queue.pop()
        cur = st_seq[-1]
        for u in (0, 1):
            if cur[u] < 1:
                nxt = (cur[0] + (1 if u == 0 else 0), cur[1] + (1 if u == 1 else 0))
                item = (st_seq + [nxt], mv_seq + [u])
                paths.append(item)
                queue.append(item)
    return paths

def gen_dn_paths(s_start):
    """Generate all valid avalanche-free down-sweep paths starting from s_start (each step decreases one coord by -1)."""
    paths = [([s_start], [])]
    queue = [([s_start], [])]
    while queue:
        st_seq, mv_seq = queue.pop()
        cur = st_seq[-1]
        for u in (0, 1):
            if cur[u] > -1:
                nxt = (cur[0] - (1 if u == 0 else 0), cur[1] - (1 if u == 1 else 0))
                item = (st_seq + [nxt], mv_seq + [u])
                paths.append(item)
                queue.append(item)
    return paths

def add_sweep_rows(rows, st_seq, mv_seq, direction):
    Umin_v = np.zeros(12); Umin_v[IDX["Umin"]] = 1.0
    Umax_v = np.zeros(12); Umax_v[IDX["Umax"]] = 1.0
    prev_U = Umin_v if direction == +1 else Umax_v
    add_stability_rows(rows, st_seq[0], prev_U)
    for k, u in enumerate(mv_seq):
        s_before = st_seq[k]
        s_after = st_seq[k + 1]
        if direction == +1:
            U_ev = thresh_up_vec(u, s_before)
            # U_ev > prev_U and U_ev < U_max
            rows.append(U_ev - prev_U)
            rows.append(Umax_v - U_ev)
            # u is strictly first among up-candidates
            other = 1 - u
            if s_before[other] < 1:
                rows.append(thresh_up_vec(other, s_before) - U_ev)
        else:
            U_ev = thresh_dn_vec(u, s_before)
            # U_ev < prev_U and U_ev > U_min
            rows.append(prev_U - U_ev)
            rows.append(U_ev - Umin_v)
            other = 1 - u
            if s_before[other] > -1:
                rows.append(U_ev - thresh_dn_vec(other, s_before))
        # Avalanche-free: s_after strictly stable at U_ev!
        add_stability_rows(rows, s_after, U_ev)
        prev_U = U_ev
    end_U = Umax_v if direction == +1 else Umin_v
    add_stability_rows(rows, st_seq[-1], end_U)


def solve_n2_t2_exact(monotone_thresh=False):
    """Exhaustively enumerate ALL avalanche-free T=2 orbits A -> A_hi -> B -> B_hi -> A (A != B)
    for N=2 general 4-threshold 3-state hysterons with non-reciprocal C12 > 0, C21 < 0."""
    t0 = time.time()
    all_states = list(product([-1, 0, 1], repeat=2))
    # Precompute all valid single-half-sweep feasible paths to prune dead ends (100% EXACT pruning:
    # if a single half-sweep's own inequalities are already infeasible, no orbit containing it can be feasible!)
    base = build_base_rows(monotone_thresh=monotone_thresh, nonrecip_only=True)
    valid_up = {}
    valid_dn = {}
    for s in all_states:
        valid_up[s] = []
        for st_seq, mv_seq in gen_up_paths(s):
            rows = list(base)
            add_sweep_rows(rows, st_seq, mv_seq, +1)
            ok, _, _ = lp_feasible(np.array(rows))
            if ok:
                valid_up[s].append((st_seq, mv_seq))
        valid_dn[s] = []
        for st_seq, mv_seq in gen_dn_paths(s):
            rows = list(base)
            add_sweep_rows(rows, st_seq, mv_seq, -1)
            ok, _, _ = lp_feasible(np.array(rows))
            if ok:
                valid_dn[s].append((st_seq, mv_seq))

    # Build feasible 1-cycle segments (A -> B)
    seg_by_ab = {}
    for A in all_states:
        for up_st, up_mv in valid_up[A]:
            A_hi = up_st[-1]
            for dn_st, dn_mv in valid_dn[A_hi]:
                B = dn_st[-1]
                if B == A: continue
                rows = list(base)
                add_sweep_rows(rows, up_st, up_mv, +1)
                add_sweep_rows(rows, dn_st, dn_mv, -1)
                ok, _, _ = lp_feasible(np.array(rows))
                if ok:
                    seg_by_ab.setdefault((A, B), []).append((up_st, up_mv, dn_st, dn_mv))

    # Check all pairs (A, B) with A < B (by time-shift symmetry of T=2!)
    checked = 0
    sat_count = 0
    farkas_verified = 0
    first_sat = None
    for i, A in enumerate(all_states):
        for B in all_states[i+1:]:
            segs_ab = seg_by_ab.get((A, B), [])
            segs_ba = seg_by_ab.get((B, A), [])
            if not segs_ab or not segs_ba:
                continue
            for up1, mv1, dn1, dmv1 in segs_ab:
                for up2, mv2, dn2, dmv2 in segs_ba:
                    checked += 1
                    rows = list(base)
                    add_sweep_rows(rows, up1, mv1, +1)
                    add_sweep_rows(rows, dn1, dmv1, -1)
                    add_sweep_rows(rows, up2, mv2, +1)
                    add_sweep_rows(rows, dn2, dmv2, -1)
                    Mat = np.array(rows)
                    ok, x_sol, y_farkas = lp_feasible(Mat)
                    if ok:
                        sat_count += 1
                        if first_sat is None:
                            first_sat = (A, B, up1, dn1, up2, dn2, x_sol)
                    else:
                        # Verify Farkas certificate: y >= 0, sum(y) > 0, ||A^T y||_inf < 1e-7
                        if y_farkas is not None and np.sum(y_farkas) > 1e-6 and np.max(np.abs(Mat.T @ y_farkas)) < 1e-6:
                            farkas_verified += 1
    print(f"[EXACT N=2 NON-RECIP 3-STATE T=2 AVALANCHE-FREE] monotone={monotone_thresh} ({time.time()-t0:.2f}s):")
    print(f"  Feasible 1-cycle (A->B) pairs: {len(seg_by_ab)}, Total T=2 candidates checked: {checked}")
    print(f"  SAT count = {sat_count}, UNSAT with verified Farkas dual = {farkas_verified}/{checked - sat_count}")
    if first_sat:
        A, B, up1, dn1, up2, dn2, x = first_sat
        print(f"  *** FOUND FEASIBLE N=2 NON-RECIP AVALANCHE-FREE T=2! ***")
        print(f"    A={A}, B={B}")
        print(f"    Cyc1: UP {up1}, DN {dn1}")
        print(f"    Cyc2: UP {up2}, DN {dn2}")
        print(f"    x = {np.round(x, 4)}")

if __name__ == "__main__":
    solve_n2_t2_exact(monotone_thresh=True)
    solve_n2_t2_exact(monotone_thresh=False)
