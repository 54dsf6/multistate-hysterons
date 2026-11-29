#!/usr/bin/env python3
"""P1-2 Target A investigation:
1. Fast exact-float Monte Carlo + perturbation scan over b=0, N=3, C=C^T, symmetric drive [-U0, +U0]
   to discover what Q-periods (especially Q=6, 7, 8, 9, 10, 12) occur in avalanche-free dynamics.
2. Search for zero-mean inhomogeneous bias (sum(b_i)=0, b != 0) + symmetric drive [-U0, +U0]
   + C=C^T robust avalanche-free T=2 (both purely superelastic r_i > 0 and general ferroelastic).
3. Exact incremental-LP DFS over the feasible Q-edge graph (using strictly lossless S3 x Z_k
   canonical minimum-vertex reduction: s0[0]<=s0[1]<=s0[2] and every vertex v in cycle satisfies
   sorted(v) >= s0 and v > s0) to probe/exhaust Q=5, 6, 7, 8!
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

PROJ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJ / "scripts"))
from export_farkas_certificates import (
    b0_base_set,
    b0_sweep_rows_set,
    canonical_rows_key,
    gen_up3,
    solve_and_certify,
)
from verify_witness import verify_3state


@lru_cache(maxsize=None)
def highs_sat(canon_rows: tuple[tuple[int, ...], ...], n_vars: int = 10):
    zero = (0,) * n_vars
    row_set = set(canon_rows)
    if zero in row_set:
        return False, None
    for r in canon_rows:
        if tuple(-v for v in r) in row_set:
            return False, None
    A = np.array(canon_rows, dtype=np.float64)
    m, n = A.shape
    res = linprog(np.zeros(n), A_ub=-A, b_ub=-np.ones(m), bounds=[(None, None)] * n, method="highs")
    if res.status == 0:
        return True, tuple(float(v) for v in res.x)
    assert res.status == 2, f"HiGHS status {res.status}: {res.message}"
    return False, None


def fast_sim_up_avalanche_free(s_start, b, r, f, C, U_min, U_max, tol=1e-9):
    s = list(s_start)
    for i in range(3):
        h = U_min + b[i] + C[i][0] * s[0] + C[i][1] * s[1] + C[i][2] * s[2]
        if s[i] == -1 and h >= -r[i] - tol:
            return None
        if s[i] == 0 and (h <= -f[i] + tol or h >= f[i] - tol):
            return None
        if s[i] == 1 and h <= r[i] + tol:
            return None
    cur_U = U_min
    for _ in range(7):
        cands = []
        for i in range(3):
            if s[i] < 1:
                a_th = -r[i] if s[i] == -1 else f[i]
                U_th = a_th - b[i] - (C[i][0] * s[0] + C[i][1] * s[1] + C[i][2] * s[2])
                cands.append((U_th, i))
        cands.sort()
        if not cands or cands[0][0] >= U_max - tol:
            for i in range(3):
                h = U_max + b[i] + C[i][0] * s[0] + C[i][1] * s[1] + C[i][2] * s[2]
                if s[i] == -1 and h >= -r[i] - tol:
                    return None
                if s[i] == 0 and (h <= -f[i] + tol or h >= f[i] - tol):
                    return None
                if s[i] == 1 and h <= r[i] + tol:
                    return None
            return tuple(s)
        if cands[0][0] <= cur_U + tol:
            return None
        if len(cands) > 1 and cands[1][0] - cands[0][0] <= tol:
            return None
        cur_U, best_u = cands[0]
        s[best_u] += 1
        for i in range(3):
            h = cur_U + b[i] + C[i][0] * s[0] + C[i][1] * s[1] + C[i][2] * s[2]
            if s[i] == -1 and h >= -r[i] - tol:
                return None
            if s[i] == 0 and (h <= -f[i] + tol or h >= f[i] - tol):
                return None
            if s[i] == 1 and h <= r[i] + tol:
                return None
    return None


def fast_sim_dn_avalanche_free(s_start, b, r, f, C, U_min, U_max, tol=1e-9):
    neg_s = tuple(-x for x in s_start)
    neg_b = (-b[0], -b[1], -b[2])
    end_neg = fast_sim_up_avalanche_free(neg_s, neg_b, r, f, C, -U_max, -U_min, tol=tol)
    if end_neg is None:
        return None
    return tuple(-x for x in end_neg)


def mc_scan_b0_q_periods(n_samples=100000, seed=42):
    t0 = time.time()
    rng = np.random.default_rng(seed)
    all_s3 = list(product((-1, 0, 1), repeat=3))
    q_period_counts = Counter()
    p_period_counts = Counter()
    max_L = 0
    examples = {}

    for trial in range(n_samples):
        f = rng.integers(3, 30, size=3)
        if trial % 2 == 0:
            r = np.array([rng.integers(1, int(fi)) for fi in f])
        else:
            r = np.array([rng.integers(-int(fi) + 1, int(fi)) for fi in f])
        if trial % 3 == 0:
            c = rng.integers(-30, 0, size=3)
        else:
            c = rng.integers(-30, 31, size=3)
        U0 = int(rng.integers(2, 35))
        C = [[0, int(c[0]), int(c[1])], [int(c[0]), 0, int(c[2])], [int(c[1]), int(c[2]), 0]]
        b = (0, 0, 0)
        r_t = (int(r[0]), int(r[1]), int(r[2]))
        f_t = (int(f[0]), int(f[1]), int(f[2]))

        Q_map = {}
        for s in all_s3:
            end = fast_sim_up_avalanche_free(s, b, r_t, f_t, C, -U0, U0)
            if end is not None:
                Q_map[s] = (-end[0], -end[1], -end[2])
        if len(Q_map) > max_L:
            max_L = len(Q_map)
        if len(Q_map) < 3:
            continue
        visited = set()
        for s0 in Q_map:
            if s0 in visited:
                continue
            chain = []
            idx = {}
            cur = s0
            while cur in Q_map and cur not in idx and cur not in visited:
                idx[cur] = len(chain)
                chain.append(cur)
                cur = Q_map[cur]
            if cur in idx:
                cyc = chain[idx[cur]:]
                k = len(cyc)
                T = k if k % 2 == 1 else k // 2
                q_period_counts[k] += 1
                p_period_counts[T] += 1
                if k >= 4 and k not in examples:
                    examples[k] = {
                        "k": k, "T": T, "r": list(r_t), "f": list(f_t), "C_off": [int(v) for v in c],
                        "U0": U0, "cycle": [list(x) for x in cyc], "n_stable_low": len(Q_map)
                    }
            visited.update(chain)

    print(f"[MC b=0 SCAN] {n_samples} trials in {time.time()-t0:.2f}s (max |L|={max_L}):", flush=True)
    print(f"  Q-periods found: {dict(sorted(q_period_counts.items()))}", flush=True)
    print(f"  P-periods found: {dict(sorted(p_period_counts.items()))}", flush=True)
    for k, ex in sorted(examples.items()):
        print(f"  Example Q={k} (T={ex['T']}): r={ex['r']}, f={ex['f']}, C={ex['C_off']}, U0={ex['U0']}, |L|={ex['n_stable_low']}", flush=True)
    return examples


def search_zeromean_bias_t2(n_samples=60000, seed=123):
    t0 = time.time()
    rng = np.random.default_rng(seed)
    all_s3 = list(product((-1, 0, 1), repeat=3))
    found_super = None
    found_ferro = None

    for trial in range(n_samples):
        if found_super is not None and found_ferro is not None:
            break
        f = rng.integers(4, 30, size=3)
        is_super = (found_super is None) and (trial % 2 == 0 or found_ferro is not None)
        if is_super:
            r = np.array([rng.integers(1, int(fi)) for fi in f])
        else:
            r = np.array([rng.integers(-int(fi) + 1, int(fi)) for fi in f])
        b0 = int(rng.integers(-20, 21))
        b1 = int(rng.integers(-20, 21))
        b2 = -(b0 + b1)
        if b0 == 0 and b1 == 0:
            continue
        b = (b0, b1, b2)
        c = rng.integers(-30, 0, size=3) if trial % 3 != 2 else rng.integers(-30, 31, size=3)
        U0 = int(rng.integers(3, 40))
        C = [[0, int(c[0]), int(c[1])], [int(c[0]), 0, int(c[2])], [int(c[1]), int(c[2]), 0]]
        r_t = (int(r[0]), int(r[1]), int(r[2]))
        f_t = (int(f[0]), int(f[1]), int(f[2]))

        P_map = {}
        for s in all_s3:
            hi = fast_sim_up_avalanche_free(s, b, r_t, f_t, C, -U0, U0)
            if hi is None:
                continue
            lo = fast_sim_dn_avalanche_free(hi, b, r_t, f_t, C, -U0, U0)
            if lo is not None:
                P_map[s] = lo

        for s0, s1 in P_map.items():
            if s1 != s0 and P_map.get(s1) == s0:
                cand = {
                    "id": "n3_superelastic_zeromean_b_symdrive_t2_robust" if all(v > 0 for v in r_t) else "n3_ferroelastic_zeromean_b_symdrive_t2_robust",
                    "model": "ferroelastic_3state",
                    "subclass": "superelastic_3state" if all(v > 0 for v in r_t) else "ferroelastic_3state",
                    "coupling_class": "strict_symmetric",
                    "zero_bias": False,
                    "zero_mean_bias": True,
                    "symmetric_drive": True,
                    "b": list(b),
                    "r": list(r_t),
                    "f": list(f_t),
                    "C": C,
                    "U_min": -U0,
                    "U_max": U0,
                    "initial_state": list(s0),
                    "expected_period": 2,
                }
                try:
                    res = verify_3state(cand, verbose=False)
                    if all(v > 0 for v in r_t) and found_super is None:
                        found_super = (cand, res)
                        print(f"  [FOUND ZERO-MEAN BIAS SUPERELASTIC T=2!] trial={trial}: b={b}, r={r_t}, f={f_t}, C_off={list(map(int,c))}, U0={U0}, res={res}", flush=True)
                    elif not all(v > 0 for v in r_t) and found_ferro is None:
                        found_ferro = (cand, res)
                        print(f"  [FOUND ZERO-MEAN BIAS FERROELASTIC T=2!] trial={trial}: b={b}, r={r_t}, f={f_t}, C_off={list(map(int,c))}, U0={U0}, res={res}", flush=True)
                except AssertionError:
                    pass
                break

    print(f"[ZERO-MEAN BIAS SCAN] Done in {time.time()-t0:.2f}s: superelastic={found_super is not None}, ferroelastic={found_ferro is not None}", flush=True)
    return found_super, found_ferro


def exact_lp_dfs_q_cycles(max_len=8, time_budget_sec=45.0):
    """Exact incremental-LP DFS over ALL avalanche-free Q-cycles up to length max_len
    using lossless (S3 x Z_k) canonical starting vertex s0:
      - s0[0] <= s0[1] <= s0[2]
      - every other vertex v in the cycle satisfies tuple(sorted(v)) >= s0 and v > s0
    """
    t0 = time.time()
    all_s3 = sorted(product((-1, 0, 1), repeat=3))
    base = b0_base_set()
    q_edges = {}
    q_adj = {s: set() for s in all_s3}

    for sa in all_s3:
        for st, mv in gen_up3(sa):
            sb = tuple(-x for x in st[-1])
            if sb == sa:
                continue
            rs = b0_sweep_rows_set(st, mv)
            if highs_sat(canonical_rows_key(base | rs))[0]:
                q_edges.setdefault((sa, sb), []).append((rs, (st, mv)))
                q_adj[sa].add(sb)

    # Precompute pairwise feasible consecutive 2-edge transitions (e1, e2) to accelerate DFS!
    # Actually just use highs_sat with lru_cache and check depth counts.
    canon_s0 = [s for s in all_s3 if s[0] <= s[1] <= s[2]]
    depth_nodes = Counter()
    closed_by_k = Counter()
    sat_by_k = Counter()
    first_sat_by_k = {}
    timed_out = False

    def dfs(s0, cur, path_states, path_edges, cur_rows):
        nonlocal timed_out
        if time.time() - t0 > time_budget_sec:
            timed_out = True
            return
        k = len(path_states)
        depth_nodes[k] += 1
        for nxt in sorted(q_adj[cur]):
            if nxt == s0:
                if k >= 3:
                    for rs, p_info in q_edges[(cur, s0)]:
                        closed_by_k[k] += 1
                        comb = cur_rows | rs
                        ok, x = highs_sat(canonical_rows_key(comb))
                        if ok:
                            sat_by_k[k] += 1
                            if k not in first_sat_by_k:
                                first_sat_by_k[k] = (list(path_states), list(path_edges) + [p_info], comb, x)
                                print(f"  *** [EXACT DFS] FOUND SAT Q={k} (T={k if k%2 else k//2})! states={path_states} ***", flush=True)
            elif k < max_len and nxt not in path_states:
                if nxt <= s0 or tuple(sorted(nxt)) < s0:
                    continue
                for rs, p_info in q_edges[(cur, nxt)]:
                    comb = cur_rows | rs
                    if highs_sat(canonical_rows_key(comb))[0]:
                        dfs(s0, nxt, path_states + [nxt], path_edges + [p_info], comb)
                        if timed_out:
                            return

    for s0 in canon_s0:
        if timed_out:
            break
        dfs(s0, s0, [s0], [], base)

    print(f"[EXACT LP DFS up to Q={max_len}] finished={not timed_out} in {time.time()-t0:.2f}s:", flush=True)
    print(f"  Feasible prefix nodes by depth: {dict(sorted(depth_nodes.items()))}", flush=True)
    print(f"  Closed cycles checked by k: {dict(sorted(closed_by_k.items()))}", flush=True)
    print(f"  SAT cycles by k: {dict(sorted(sat_by_k.items()))}", flush=True)
    return first_sat_by_k, not timed_out


def main():
    mc_examples = mc_scan_b0_q_periods(n_samples=100000, seed=42)
    found_super, found_ferro = search_zeromean_bias_t2(n_samples=60000, seed=123)
    first_sat_by_k, complete = exact_lp_dfs_q_cycles(max_len=8, time_budget_sec=60.0)

    if found_super:
        cand, res = found_super
        out = PROJ / "witnesses" / "n3_superelastic_zeromean_b_symdrive_t2_robust.json"
        out.write_text(json.dumps(cand, indent=2) + "\n", encoding="utf-8")
        print(f"Saved {out.name}: {res}", flush=True)

    for k in sorted(first_sat_by_k):
        if k in (4, 8) or k >= 6:
            states, paths, comb, _ = first_sat_by_k[k]
            rec = solve_and_certify(canonical_rows_key(comb), 10)
            x_i = rec["x_int"]
            T = k if k % 2 else k // 2
            cand = {
                "id": f"n3_ferroelastic_b0_symmetric_q{k}_t{T}_robust",
                "model": "ferroelastic_3state",
                "subclass": "superelastic_3state" if all(v > 0 for v in x_i[:3]) else "ferroelastic_3state",
                "coupling_class": "strict_symmetric",
                "zero_bias": True,
                "symmetric_drive": True,
                "b": [0, 0, 0],
                "r": x_i[:3],
                "f": x_i[3:6],
                "C": [[0, x_i[6], x_i[7]], [x_i[6], 0, x_i[8]], [x_i[7], x_i[8], 0]],
                "U_min": -x_i[9],
                "U_max": x_i[9],
                "initial_state": list(states[0]),
                "expected_period": T,
            }
            res = verify_3state(cand, verbose=False)
            print(f"  [VERIFIED EXACT Q={k} (T={T}) WITNESS]: r={cand['r']}, f={cand['f']}, C_off={x_i[6:9]}, U0={x_i[9]}, res={res}", flush=True)
            if k == 8:
                out = PROJ / "witnesses" / "n3_ferroelastic_b0_symmetric_t4_q8_robust.json"
                out.write_text(json.dumps(cand, indent=2) + "\n", encoding="utf-8")
                print(f"  *** SAVED FALSIFICATION WITNESS FOR T3 (Full) Q=8 (T=4): {out.name} ***", flush=True)


if __name__ == "__main__":
    main()
