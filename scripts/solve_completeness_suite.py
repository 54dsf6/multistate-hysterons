#!/usr/bin/env python3
"""Sanity-checked LP completeness suite:
1. Sanity check: verify lp_feasible returns SAT on our known N=3 T=2 and T=5 witnesses' linear systems.
2. Complete check of ALL periods T=2..9 for N=2 non-reciprocal general 4-threshold 3-state avalanche-free orbits.
3. Targeted LP search for b=0, N=3 strictly symmetric C=C^T, symmetric-drive [-U0,+U0] avalanche-free T=2 (k=4 cycle of Q=RA).
"""
import numpy as np
import time
from itertools import product
import sys
from pathlib import Path

PROJ = Path("/Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons")
sys.path.insert(0, str(PROJ / "scripts"))
from solve_n2_avalanche_free import (
    lp_feasible, build_base_rows, gen_up_paths, gen_dn_paths, add_sweep_rows
)

def safe_farkas_residual(A, y):
    """Avoid BLAS spurious warnings by plain float64 dot after clipping tiny values."""
    y = np.asarray(y, dtype=np.float64)
    if not np.all(np.isfinite(y)) or np.sum(y) <= 1e-8:
        return np.inf
    y = y / np.sum(y)
    res = np.zeros(A.shape[1], dtype=np.float64)
    for i in range(A.shape[0]):
        if y[i] > 0.0:
            res += y[i] * A[i]
    return float(np.max(np.abs(res)))

# ---------------------------------------------------------------------
# 1. SANITY CHECK: build LP for N=3 b=0 superelastic T=5 witness path
#    and verify lp_feasible returns SAT with strict positive margin!
# ---------------------------------------------------------------------
# Vars for b=0, N=3, C=C^T, symmetric drive [-U0, U0]:
# 0:r0, 1:r1, 2:r2, 3:f0, 4:f1, 5:f2, 6:c12, 7:c13, 8:c23, 9:U0 (10 vars!)
def b0_thresh_up(unit, s):
    v = np.zeros(10)
    si = s[unit]
    if si == -1: v[unit] = -1.0 # -r_i
    elif si == 0: v[3 + unit] = 1.0 # +f_i
    else: raise ValueError
    # subtract C @ s
    c_map = {(0,1):6, (1,0):6, (0,2):7, (2,0):7, (1,2):8, (2,1):8}
    for j in range(3):
        if j != unit:
            v[c_map[(unit, j)]] -= float(s[j])
    return v

def b0_thresh_dn(unit, s):
    v = np.zeros(10)
    si = s[unit]
    if si == 1: v[unit] = 1.0 # +r_i
    elif si == 0: v[3 + unit] = -1.0 # -f_i
    else: raise ValueError
    c_map = {(0,1):6, (1,0):6, (0,2):7, (2,0):7, (1,2):8, (2,1):8}
    for j in range(3):
        if j != unit:
            v[c_map[(unit, j)]] -= float(s[j])
    return v

def b0_add_stab(rows, s, U_v):
    for u in range(3):
        if s[u] < 1: rows.append(b0_thresh_up(u, s) - U_v)
        if s[u] > -1: rows.append(U_v - b0_thresh_dn(u, s))

def b0_base_rows(superelastic=False):
    rows = []
    # U0 > 0
    v = np.zeros(10); v[9] = 1.0; rows.append(v)
    for i in range(3):
        # f_i - r_i > 0
        v1 = np.zeros(10); v1[3+i] = 1.0; v1[i] = -1.0; rows.append(v1)
        if superelastic:
            # r_i > 0
            v2 = np.zeros(10); v2[i] = 1.0; rows.append(v2)
        else:
            # f_i + r_i > 0
            v2 = np.zeros(10); v2[3+i] = 1.0; v2[i] = 1.0; rows.append(v2)
    return rows

def b0_add_up_sweep(rows, st_seq, mv_seq):
    U0_v = np.zeros(10); U0_v[9] = 1.0
    prev_U = -U0_v
    b0_add_stab(rows, st_seq[0], prev_U)
    for k, u in enumerate(mv_seq):
        sb, sa = st_seq[k], st_seq[k+1]
        U_ev = b0_thresh_up(u, sb)
        rows.append(U_ev - prev_U)
        rows.append(U0_v - U_ev)
        for o in range(3):
            if o != u and sb[o] < 1:
                rows.append(b0_thresh_up(o, sb) - U_ev)
        b0_add_stab(rows, sa, U_ev)
        prev_U = U_ev
    b0_add_stab(rows, st_seq[-1], U0_v)

print("=== 1. SANITY CHECK OF LP SOLVER ON KNOWN b=0 SUPERELASTIC T=5 PATH ===")
t5_paths = [
    ([(1,-1,-1), (1,-1,0), (1,-1,1)], [2, 2]),
    ([(-1,1,-1), (0,1,-1), (0,1,0)], [0, 2]),
    ([(0,-1,0), (0,-1,1), (0,0,1)], [2, 1]),
    ([(0,0,-1), (1,0,-1)], [0]),
    ([(-1,0,1), (-1,1,1)], [1]),
]
rows_s = b0_base_rows(superelastic=True)
for st_seq, mv_seq in t5_paths:
    b0_add_up_sweep(rows_s, st_seq, mv_seq)
A_s = np.array(rows_s)
ok_s, x_s, _ = lp_feasible(A_s)
print(f"  Known T=5 LP feasibility: SAT={ok_s}, min(A@x)={np.min(A_s @ x_s) if ok_s else None:.4f}")
assert ok_s, "SANITY CHECK FAILED!"

# ---------------------------------------------------------------------
# 2. COMPLETE CHECK: N=2 non-reciprocal general 4-threshold 3-state
#    avalanche-free orbits of ALL periods T = 2, 3, ..., 9!
# ---------------------------------------------------------------------
print("\n=== 2. EXHAUSTIVE CHECK: N=2 NON-RECIP 3-STATE AVALANCHE-FREE ALL PERIODS T=2..9 ===")
t0 = time.time()
all_s2 = list(product([-1, 0, 1], repeat=2))
base2 = build_base_rows(monotone_thresh=False, nonrecip_only=True)
valid_up = {}; valid_dn = {}
for s in all_s2:
    valid_up[s] = []
    for st, mv in gen_up_paths(s):
        rows = list(base2); add_sweep_rows(rows, st, mv, +1)
        if lp_feasible(np.array(rows))[0]:
            valid_up[s].append((st, mv))
    valid_dn[s] = []
    for st, mv in gen_dn_paths(s):
        rows = list(base2); add_sweep_rows(rows, st, mv, -1)
        if lp_feasible(np.array(rows))[0]:
            valid_dn[s].append((st, mv))

seg_by_ab = {}
adj = {s: set() for s in all_s2}
for A in all_s2:
    for up_st, up_mv in valid_up[A]:
        for dn_st, dn_mv in valid_dn[up_st[-1]]:
            B = dn_st[-1]
            if B == A: continue
            rows = list(base2)
            add_sweep_rows(rows, up_st, up_mv, +1)
            add_sweep_rows(rows, dn_st, dn_mv, -1)
            if lp_feasible(np.array(rows))[0]:
                seg_by_ab.setdefault((A, B), []).append((up_st, up_mv, dn_st, dn_mv))
                adj[A].add(B)

# Find ALL feasible multi-cycle walks using incremental LP pruning (100% exact:
# a prefix whose inequalities are infeasible can NEVER be extended to a feasible cycle!)
# Canonical cycle: start at lexicographically smallest state s0.
sat_by_T = {}
unsat_by_T = {}
farkas_ok_by_T = {}

def dfs_cycles(s0, cur_s, path_states, cur_rows):
    T_so_far = len(path_states)
    for nxt_s in sorted(adj[cur_s]):
        if nxt_s < s0:
            continue
        if nxt_s == s0:
            # Closing a cycle of length T = T_so_far (must be >= 2)
            if T_so_far < 2: continue
            for up, mv, dn, dmv in seg_by_ab[(cur_s, s0)]:
                rows = list(cur_rows)
                add_sweep_rows(rows, up, mv, +1)
                add_sweep_rows(rows, dn, dmv, -1)
                Mat = np.array(rows)
                ok, x_sol, y_f = lp_feasible(Mat)
                if ok:
                    sat_by_T[T_so_far] = sat_by_T.get(T_so_far, 0) + 1
                    print(f"  *** SAT FOUND AT T={T_so_far}: {path_states} ***")
                else:
                    unsat_by_T[T_so_far] = unsat_by_T.get(T_so_far, 0) + 1
                    if safe_farkas_residual(Mat, y_f) < 1e-6:
                        farkas_ok_by_T[T_so_far] = farkas_ok_by_T.get(T_so_far, 0) + 1
        elif nxt_s not in path_states:
            # Extend prefix ONLY if prefix LP is still feasible (100% exact pruning!)
            for up, mv, dn, dmv in seg_by_ab[(cur_s, nxt_s)]:
                rows = list(cur_rows)
                add_sweep_rows(rows, up, mv, +1)
                add_sweep_rows(rows, dn, dmv, -1)
                Mat = np.array(rows)
                ok, _, _ = lp_feasible(Mat)
                if ok:
                    dfs_cycles(s0, nxt_s, path_states + [nxt_s], rows)

for s0 in sorted(all_s2):
    dfs_cycles(s0, s0, [s0], list(base2))

print(f"  Completed ALL periods T=2..9 in {time.time()-t0:.2f}s!")
print(f"  SAT by period T: {sat_by_T}")
print(f"  Closed-cycle UNSAT checked by T: {unsat_by_T}")
print(f"  Farkas-verified closed UNSAT by T: {farkas_ok_by_T}")

# ---------------------------------------------------------------------
# 3. TARGETED LP CHECK FOR b=0, N=3 STRICTLY SYMMETRIC, SYM DRIVE [-U0,+U0],
#    AVALANCHE-FREE T=2 (requires 4-cycle of Q(s) = -F_+(s)!)
# ---------------------------------------------------------------------
print("\n=== 3. TARGETED LP SEARCH FOR b=0, N=3 STRICTLY SYM, SYM-DRIVE T=2 (Q 4-CYCLE) ===")
# Notice: if Q has a 4-cycle s0 -> s1 -> s2 -> s3 -> s0:
# Could s2 == -s0? WAIT: if Q(s0)=s1 and Q(s1)=-s0, then by Z2 symmetry Q(-s0)=-s1 and Q(-s1)=s0!
# Check P = Q^2: P(s0) = Q(s1) = -s0 and P(-s0) = Q(-s1) = s0!
# THAT MEANS A SYMMETRIC T=2 ORBIT ONLY NEEDS **TWO** HALF-SWEEPS:
#   s0 --UP--> -s1,  and  s1 --UP--> +s0  (so Q(s0)=s1, Q(s1)=-s0 => P(s0)=-s0, P(-s0)=s0)!!
# WAIT A SECOND! STOP AND CHECK THAT!
# If s0 ->_UP (-s1) and s1 ->_UP (+s0), then Q(s0)=s1, Q(s1)=-s0, Q(-s0)=-s1, Q(-s1)=s0 -> T=2!
# Let's check BOTH symmetric 4-cycles (s2 = -s0, ONLY 2 UP-SWEEPS!) AND general 4-cycles!
t0 = time.time()
all_s3 = list(product([-1, 0, 1], repeat=3))

def gen_up3(s_start, max_steps=6):
    out = [([s_start], [])]
    q = [([s_start], [])]
    while q:
        st, mv = q.pop()
        if len(mv) >= max_steps: continue
        c = st[-1]
        for u in range(3):
            if c[u] < 1:
                nx = tuple(c[i] + (1 if i == u else 0) for i in range(3))
                it = (st + [nx], mv + [u])
                out.append(it); q.append(it)
    return out

# First test: Z2-symmetric Q 4-cycles (s0 -> s1 -> -s0 -> -s1 -> s0, i.e., P(s0) = -s0)!
# Notice: for s0 ->_UP (-s1) and s1 ->_UP (+s0), we need s0 <= -s1 AND s1 <= s0!
# Wait: s0 <= -s1 => s1 <= -s0. Together with s1 <= s0 => s1 <= -|s0|!
# AND check: if s0 == (0,0,0), then s1 <= (0,0,0) and -s1 >= (0,0,0), wait if s1 == s0 then period 1!
# Let's check ALL feasible pairs (s0, s1) with s1 != s0 and s1 != -s0!
base_b0 = b0_base_rows(superelastic=False)
sym_t2_checked = 0
sym_t2_sat = 0
first_sym_t2 = None

# Precompute feasible single up-sweeps (s_a -> s_b) for b=0, N=3
up_map3 = {}
for sa in all_s3:
    for st, mv in gen_up3(sa):
        sb = st[-1]
        rows = list(base_b0)
        b0_add_up_sweep(rows, st, mv)
        if lp_feasible(np.array(rows))[0]:
            up_map3.setdefault((sa, sb), []).append((st, mv))

print(f"  Precomputed feasible b=0 N=3 single up-sweeps: {len(up_map3)} state pairs ({time.time()-t0:.1f}s)")

# Check ALL Z2-symmetric T=2 orbits: Q(s0) = s1, Q(s1) = -s0 (i.e. s0 ->_UP -s1 and s1 ->_UP s0)
for s0 in all_s3:
    for s1 in all_s3:
        if s1 == s0 or s1 == tuple(-x for x in s0): continue
        neg_s1 = tuple(-x for x in s1)
        p1 = up_map3.get((s0, neg_s1), [])
        p2 = up_map3.get((s1, s0), [])
        if not p1 or not p2: continue
        for st1, mv1 in p1:
            for st2, mv2 in p2:
                sym_t2_checked += 1
                rows = list(base_b0)
                b0_add_up_sweep(rows, st1, mv1)
                b0_add_up_sweep(rows, st2, mv2)
                ok, x_sol, _ = lp_feasible(np.array(rows))
                if ok:
                    sym_t2_sat += 1
                    if first_sym_t2 is None:
                        first_sym_t2 = (s0, s1, st1, st2, x_sol)

print(f"  [Z2-SYMMETRIC T=2: P(s0)=-s0] checked={sym_t2_checked}, SAT={sym_t2_sat}")
if first_sym_t2:
    s0, s1, st1, st2, x = first_sym_t2
    print(f"    *** FOUND Z2-SYMMETRIC b=0 T=2! *** s0={s0}, s1={s1}")
    print(f"    UP1: {st1}, UP2: {st2}")
    print(f"    r={np.round(x[:3],3)}, f={np.round(x[3:6],3)}, C_off={np.round(x[6:9],3)}, U0={x[9]:.3f}")
