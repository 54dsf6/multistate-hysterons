#!/usr/bin/env python3
"""100% lossless exhaustive multi-core exact LP solver for ALL avalanche-free Q-cycles
of ALL lengths k >= 3 (no max_len cap!) under:
  b = (0, 0, 0), N = 3, C = C^T (strictly symmetric), symmetric drive [-U0, +U0],
  ferroelastic 3-state (-f_i < r_i < f_i), strict positive margin.

Symmetry reduction (100% lossless bijection/superset):
  For any simple cycle C, let m = min_{p in S3, v in C} p(v).
  Then m is sorted (m[0] <= m[1] <= m[2]). Picking p* in S3 and rotating p*(C)
  to start at s0 = m guarantees:
    1. s0[0] <= s0[1] <= s0[2]
    2. Every other vertex v in p*(C) satisfies tuple(sorted(v)) >= s0 and v > s0.

Exact pruning:
  1. Pairwise edge compatibility bitmask: edge e_new must be pairwise LP-compatible
     with EVERY edge already on the prefix path (subset of rows -> 100% exact!).
  2. Incremental full-prefix HiGHS LP check at every depth (subset of rows -> 100% exact!).
  3. Built-in positive control: verifies that T2b's canonical Q=5 cycle IS found!
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from itertools import product
from multiprocessing import Pool, cpu_count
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


def lp_sat_fast(row_set: frozenset[tuple[int, ...]], cache: dict) -> bool:
    key = tuple(sorted(row_set))
    val = cache.get(key)
    if val is not None:
        return val
    if (0,) * 10 in row_set:
        cache[key] = False
        return False
    for r in row_set:
        if tuple(-v for v in r) in row_set:
            cache[key] = False
            return False
    A = np.array(key, dtype=np.float64)
    m, n = A.shape
    res = linprog(np.zeros(n), A_ub=-A, b_ub=-np.ones(m), bounds=[(None, None)] * n, method="highs")
    if res.status == 0:
        cache[key] = True
        return True
    assert res.status == 2, f"HiGHS status {res.status}: {res.message}"
    cache[key] = False
    return False


G_BASE = None
G_EDGES = None       # list of (sa, sb, rs, (st, mv))
G_BY_SA = None       # dict sa -> list of edge_id
G_COMPAT = None      # list of int bitmask of pairwise-compatible edge_ids


def init_worker(base, edges, by_sa, compat):
    global G_BASE, G_EDGES, G_BY_SA, G_COMPAT
    G_BASE = base
    G_EDGES = edges
    G_BY_SA = by_sa
    G_COMPAT = compat


def worker_search_root_edge(args):
    """Run exhaustive all-depth DFS starting from a single first edge e0 = (s0 -> s1)."""
    s0, e0 = args
    lp_cache = {}
    depth_nodes = Counter()
    closed_by_k = Counter()
    sat_by_k = Counter()
    first_sat_by_k = {}

    _, s1, rs0, _ = G_EDGES[e0]
    visited_mask_init = {s0, s1}
    compat_mask0 = G_COMPAT[e0]
    rows0 = G_BASE | rs0

    def dfs(cur, path_states, path_eids, compat_mask, cur_rows):
        k = len(path_states)
        depth_nodes[k] += 1
        for eid in G_BY_SA.get(cur, ()):
            if not ((compat_mask >> eid) & 1):
                continue
            _, nxt, rs, _ = G_EDGES[eid]
            if nxt == s0:
                if k >= 3:
                    closed_by_k[k] += 1
                    comb = cur_rows | rs
                    if lp_sat_fast(comb, lp_cache):
                        sat_by_k[k] += 1
                        if k not in first_sat_by_k:
                            first_sat_by_k[k] = (list(path_states), list(path_eids) + [eid], comb)
            elif nxt not in path_states:
                if nxt <= s0 or tuple(sorted(nxt)) < s0:
                    continue
                comb = cur_rows | rs
                if lp_sat_fast(comb, lp_cache):
                    dfs(
                        nxt,
                        path_states + [nxt],
                        path_eids + [eid],
                        compat_mask & G_COMPAT[eid],
                        comb,
                    )

    dfs(s1, [s0, s1], [e0], compat_mask0, rows0)
    return s0, e0, dict(depth_nodes), dict(closed_by_k), dict(sat_by_k), first_sat_by_k, len(lp_cache)


def main():
    t0 = time.time()
    all_s3 = sorted(product((-1, 0, 1), repeat=3))
    base = b0_base_set()
    lp_cache = {}

    # Step 1: Enumerate all feasible single non-self-loop Q-edges
    edges = []
    by_sa = {s: [] for s in all_s3}
    for sa in all_s3:
        for st, mv in gen_up3(sa):
            sb = tuple(-x for x in st[-1])
            if sb == sa:
                continue
            rs = b0_sweep_rows_set(st, mv)
            if lp_sat_fast(base | rs, lp_cache):
                eid = len(edges)
                edges.append((sa, sb, rs, (st, mv)))
                by_sa[sa].append(eid)

    nE = len(edges)
    print(f"Step 1 ({time.time()-t0:.2f}s): {nE} feasible single Q-edges.", flush=True)

    # Step 2: Exact pairwise compatibility bitmask (subset pruning: base | rs_i | rs_j)
    # Note: we only need compatibility for pairs (i, j) where i != j and sa_i != sa_j and sb_i != sb_j
    # (two edges in a simple Q-cycle can NEVER share the same start vertex OR same end vertex!)
    t1 = time.time()
    compat = [0] * nE
    pair_sat = 0
    pair_tot = 0
    for i in range(nE):
        sai, sbi, rsi, _ = edges[i]
        for j in range(i + 1, nE):
            saj, sbj, rsj, _ = edges[j]
            if sai == saj or sbi == sbj:
                continue
            pair_tot += 1
            if lp_sat_fast(base | rsi | rsj, lp_cache):
                compat[i] |= (1 << j)
                compat[j] |= (1 << i)
                pair_sat += 1
    print(f"Step 2 ({time.time()-t1:.2f}s): pairwise edge compat {pair_sat}/{pair_tot} ({100*pair_sat/max(1,pair_tot):.1f}%).", flush=True)

    # Step 3: Build work items: all (s0, e0) where s0 is sorted and s1 > s0, sorted(s1) >= s0
    canon_s0 = [s for s in all_s3 if s[0] <= s[1] <= s[2]]
    tasks = []
    for s0 in canon_s0:
        for e0 in by_sa[s0]:
            s1 = edges[e0][1]
            if s1 > s0 and tuple(sorted(s1)) >= s0:
                tasks.append((s0, e0))
    print(f"Step 3: Dispatching {len(tasks)} root edges across {min(8, cpu_count())} cores (NO max_len cap!)...", flush=True)

    t2 = time.time()
    n_workers = min(8, cpu_count())
    with Pool(n_workers, initializer=init_worker, initargs=(base, edges, by_sa, compat)) as pool:
        results = pool.map(worker_search_root_edge, tasks)

    tot_depth = Counter()
    tot_closed = Counter()
    tot_sat = Counter()
    global_first_sat = {}
    tot_lp_unique = 0

    for s0, e0, d_nodes, c_by_k, s_by_k, first_k, n_lp in results:
        tot_depth.update(d_nodes)
        tot_closed.update(c_by_k)
        tot_sat.update(s_by_k)
        tot_lp_unique += n_lp
        for k, val in first_k.items():
            if k not in global_first_sat:
                global_first_sat[k] = val

    print(f"\n=== EXHAUSTIVE ALL-DEPTH Q-CYCLE SEARCH COMPLETE in {time.time()-t2:.2f}s (total {time.time()-t0:.2f}s)! ===", flush=True)
    print(f"  Feasible prefix nodes by depth: {dict(sorted(tot_depth.items()))}", flush=True)
    print(f"  Closed Q-cycles checked by k:   {dict(sorted(tot_closed.items()))}", flush=True)
    print(f"  SAT Q-cycles by k:              {dict(sorted(tot_sat.items()))}", flush=True)
    print(f"  Max feasible path depth ever reached: {max(tot_depth) if tot_depth else 0}", flush=True)

    # Verify exact integer witnesses for EVERY SAT period k found!
    for k in sorted(global_first_sat):
        states, eids, comb = global_first_sat[k]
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
        print(f"  [VERIFIED Q={k} (T={T})]: states={states}, r={cand['r']}, f={cand['f']}, C={x_i[6:9]}, U0={x_i[9]}, res={res}", flush=True)
        if T % 2 == 0:
            out = PROJ / "witnesses" / f"n3_ferroelastic_b0_symmetric_q{k}_t{T}_robust.json"
            out.write_text(json.dumps(cand, indent=2) + "\n", encoding="utf-8")
            print(f"  *** SAVED EVEN-PERIOD WITNESS: {out.name} ***", flush=True)

    # Check positive control: Q=5 MUST be SAT (T2b)!
    assert tot_sat.get(5, 0) > 0, "POSITIVE CONTROL FAILED: Q=5 (T2b) not found!"
    print("  [PASS] Positive control confirmed: Q=5 (T2b family) found in exhaustive search!", flush=True)


if __name__ == "__main__":
    main()
