#!/usr/bin/env python3
"""Fixed, 100% complete exhaustive LP enumeration of ALL avalanche-free Q 4-cycles
(s0 -> s1 -> s2 -> s3 -> s0, where Q(s) = -F_up(s)) for:
  b = (0, 0, 0), N = 3, C = C^T (strictly symmetric), symmetric drive [-U0, +U0],
  ferroelastic 3-state (-f_i < r_i < f_i).

CRITICAL FIX per docs/reaudit_T1a_v2.md §5:
  - REMOVED the invalid Z2 (s -> -s) quotient on Q-cycles in low-field stable set L!
    (Because R(s) = -s maps L to H, NOT L to L.)
  - Keeps ONLY exact bijective symmetries of (L, F_up, parameter domain):
    * Z4 cyclic time-shift of the 4-cycle (exact: same 4 inequalities)
    * S3 unit relabeling (exact: simultaneous permutation of (r, f, C) is a bijection of parameter domain)
"""
import numpy as np
import time
import json
from itertools import product, permutations
from multiprocessing import Pool, cpu_count
import sys
from pathlib import Path

PROJ = Path("/Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons")
sys.path.insert(0, str(PROJ / "scripts"))
from solve_n2_avalanche_free import lp_feasible
from verify_witness import verify_3state

PERMS = list(permutations(range(3)))
C_MAP = {(0,1):6, (1,0):6, (0,2):7, (2,0):7, (1,2):8, (2,1):8}
U0_V = (0,0,0,0,0,0,0,0,0,1)
NEG_U0_V = (0,0,0,0,0,0,0,0,0,-1)

def b0_thresh_up(unit, s):
    v = [0]*10
    si = s[unit]
    if si == -1: v[unit] = -1
    elif si == 0: v[3 + unit] = 1
    else: raise ValueError
    for j in range(3):
        if j != unit:
            v[C_MAP[(unit, j)]] -= s[j]
    return tuple(v)

def b0_thresh_dn(unit, s):
    v = [0]*10
    si = s[unit]
    if si == 1: v[unit] = 1
    elif si == 0: v[3 + unit] = -1
    else: raise ValueError
    for j in range(3):
        if j != unit:
            v[C_MAP[(unit, j)]] -= s[j]
    return tuple(v)

def vsub(a, b): return tuple(x - y for x, y in zip(a, b))
def vneg(a): return tuple(-x for x in a)

def b0_add_stab(row_set, s, U_v):
    for u in range(3):
        if s[u] < 1: row_set.add(vsub(b0_thresh_up(u, s), U_v))
        if s[u] > -1: row_set.add(vsub(U_v, b0_thresh_dn(u, s)))

def b0_base_set():
    s = {U0_V}
    for i in range(3):
        v1 = [0]*10; v1[3+i] = 1; v1[i] = -1; s.add(tuple(v1))
        v2 = [0]*10; v2[3+i] = 1; v2[i] = 1; s.add(tuple(v2))
    return s

def sweep_rows_set(st_seq, mv_seq):
    rs = set()
    prev_U = NEG_U0_V
    b0_add_stab(rs, st_seq[0], prev_U)
    for k, u in enumerate(mv_seq):
        sb, sa = st_seq[k], st_seq[k+1]
        U_ev = b0_thresh_up(u, sb)
        rs.add(vsub(U_ev, prev_U))
        rs.add(vsub(U0_V, U_ev))
        for o in range(3):
            if o != u and sb[o] < 1:
                rs.add(vsub(b0_thresh_up(o, sb), U_ev))
        b0_add_stab(rs, sa, U_ev)
        prev_U = U_ev
    b0_add_stab(rs, st_seq[-1], U0_V)
    return frozenset(rs)

def gen_up3(s_start):
    out = [([s_start], [])]
    q = [([s_start], [])]
    while q:
        st, mv = q.pop()
        c = st[-1]
        for u in range(3):
            if c[u] < 1:
                nx = tuple(c[i] + (1 if i == u else 0) for i in range(3))
                it = (st + [nx], mv + [u])
                out.append(it); q.append(it)
    return out

def canon_cycle4_NO_Z2(cyc):
    """Exact canonical representative under Z4 cyclic shift x S3 unit relabeling ONLY (NO Z2!)."""
    best = None
    for p in PERMS:
        mapped = tuple(tuple(st[p[i]] for i in range(3)) for st in cyc)
        for rot in range(4):
            cand = mapped[rot:] + mapped[:rot]
            if best is None or cand < best:
                best = cand
    return best

def lp_check_set(row_set):
    if (0,)*10 in row_set:
        return False, None, None
    for r in row_set:
        if vneg(r) in row_set:
            return False, None, None
    A = np.array(list(row_set), dtype=np.float64)
    return lp_feasible(A)

G_BASE = None
G_Q_EDGES = None

def init_worker(base, q_edges):
    global G_BASE, G_Q_EDGES
    G_BASE = base
    G_Q_EDGES = q_edges

def worker_check_cycles(cycle_batch):
    sat_list = []
    checked_2 = 0
    checked_3 = 0
    checked_4 = 0
    for s0, s1, s2, s3 in cycle_batch:
        e01 = G_Q_EDGES[(s0, s1)]
        e12 = G_Q_EDGES[(s1, s2)]
        e23 = G_Q_EDGES[(s2, s3)]
        e30 = G_Q_EDGES[(s3, s0)]
        for r01, p01 in e01:
            b1 = G_BASE | r01
            for r12, p12 in e12:
                checked_2 += 1
                b2 = b1 | r12
                if not lp_check_set(b2)[0]:
                    continue
                for r23, p23 in e23:
                    checked_3 += 1
                    b3 = b2 | r23
                    if not lp_check_set(b3)[0]:
                        continue
                    for r30, p30 in e30:
                        checked_4 += 1
                        b4 = b3 | r30
                        ok, x4, _ = lp_check_set(b4)
                        if ok:
                            sat_list.append((s0, s1, s2, s3, p01, p12, p23, p30, x4.tolist()))
    return checked_2, checked_3, checked_4, sat_list


def main():
    t0 = time.time()
    all_s3 = list(product([-1, 0, 1], repeat=3))
    base = b0_base_set()

    q_edges = {}
    q_adj = {s: set() for s in all_s3}
    n_paths = 0
    for sa in all_s3:
        for st, mv in gen_up3(sa):
            sb = tuple(-x for x in st[-1])
            if sb == sa: continue
            rs = sweep_rows_set(st, mv)
            if lp_check_set(base | rs)[0]:
                q_edges.setdefault((sa, sb), []).append((rs, (st, mv)))
                q_adj[sa].add(sb)
                n_paths += 1
    print(f"Step 1 ({time.time()-t0:.2f}s): {len(q_edges)} Q-edge pairs, {n_paths} feasible single paths.")

    # Count raw Z4-only cycles AND exact (Z4 x S3) canonical cycles (NO Z2!)
    z4_only = set()
    z4_s3 = set()
    for s0 in all_s3:
        for s1 in q_adj[s0]:
            if s1 == s0: continue
            for s2 in q_adj[s1]:
                if s2 == s0 or s2 == s1: continue
                for s3 in q_adj[s2]:
                    if s3 == s0 or s3 == s1 or s3 == s2: continue
                    if s0 in q_adj[s3]:
                        cyc = (s0, s1, s2, s3)
                        z4_only.add(min(cyc[r:] + cyc[:r] for r in range(4)))
                        z4_s3.add(canon_cycle4_NO_Z2(cyc))

    canon_list = sorted(z4_s3)
    print(f"Step 2 ({time.time()-t0:.2f}s): {len(z4_only)} Z4-distinct cycles -> {len(canon_list)} exact (Z4 x S3) canonical Q 4-cycles (NO Z2!).")

    n_workers = min(8, cpu_count())
    chunks = [canon_list[i::n_workers] for i in range(n_workers)]
    t1 = time.time()
    with Pool(n_workers, initializer=init_worker, initargs=(base, q_edges)) as pool:
        results = pool.map(worker_check_cycles, chunks)

    tot2 = sum(r[0] for r in results)
    tot3 = sum(r[1] for r in results)
    tot4 = sum(r[2] for r in results)
    all_sat = [item for r in results for item in r[3]]

    print(f"Step 3 ({time.time()-t1:.2f}s, {n_workers} cores):")
    print(f"  Total len-2 checked={tot2}, len-3 checked={tot3}, closed Q 4-cycles checked={tot4}")
    print(f"  TOTAL SAT Q 4-CYCLES (NO Z2 QUOTIENT) = {len(all_sat)}")

    if all_sat:
        print("\n*** IMPORTANT FALSIFICATION! FOUND FEASIBLE b=0, N=3 STRICTLY SYMMETRIC, SYM-DRIVE T=2 (Q 4-CYCLE)! ***")
        super_hits = 0
        verified = False
        for item in all_sat:
            s0, s1, s2, s3, p01, p12, p23, p30, x4 = item
            rs_all = base | sweep_rows_set(*p01) | sweep_rows_set(*p12) | sweep_rows_set(*p23) | sweep_rows_set(*p30)
            rs_sup = set(rs_all)
            for ri in range(3):
                v = [0]*10; v[ri] = 1; rs_sup.add(tuple(v))
            oks, xs, _ = lp_check_set(rs_sup)
            if oks:
                super_hits += 1
                if super_hits == 1:
                    print(f"  [PURELY SUPERELASTIC (r>0) b=0 T=2 EXISTS!] Q-cycle: {s0}->{s1}->{s2}->{s3}")
                    print(f"    r={np.round(xs[:3],4)}, f={np.round(xs[3:6],4)}, C_off={np.round(xs[6:9],4)}, U0={xs[9]:.4f}")
            if not verified:
                x = np.array(x4)
                print(f"  First SAT Q-cycle: {s0} -> {s1} -> {s2} -> {s3} -> {s0}")
                print(f"    P=Q^2 T=2 orbit: {s0} <-> {s2}")
                for sc in [10, 50, 100, 1000]:
                    r_i = [int(round(v * sc)) for v in x[:3]]
                    f_i = [int(round(v * sc)) for v in x[3:6]]
                    c_i = [int(round(v * sc)) for v in x[6:9]]
                    U0_i = int(round(x[9] * sc))
                    cand = {
                        "id": "n3_ferroelastic_b0_symmetric_t2_robust",
                        "model": "ferroelastic_3state",
                        "subclass": "ferroelastic_3state",
                        "coupling_class": "strict_symmetric",
                        "zero_bias": True,
                        "symmetric_drive": True,
                        "b": [0, 0, 0], "r": r_i, "f": f_i,
                        "C": [[0, c_i[0], c_i[1]], [c_i[0], 0, c_i[2]], [c_i[1], c_i[2], 0]],
                        "U_min": -U0_i, "U_max": U0_i,
                        "initial_state": list(s0), "expected_period": 2,
                    }
                    try:
                        res = verify_3state(cand, verbose=False)
                        print(f"    EXACT FRACTION WITNESS VERIFIED (scale={sc}): r={r_i}, f={f_i}, C_off={c_i}, U0={U0_i}")
                        print(f"      {res}")
                        (PROJ / "witnesses" / "n3_ferroelastic_b0_symmetric_t2_robust.json").write_text(json.dumps(cand, indent=2) + "\n")
                        verified = True
                        break
                    except AssertionError:
                        pass
        print(f"  Total ferroelastic SAT={len(all_sat)}, superelastic SAT={super_hits}")
    else:
        print("\n>>> CONFIRMED WITHOUT Z2 QUOTIENT: ZERO AVALANCHE-FREE Q 4-CYCLES EXIST! <<<")

if __name__ == "__main__":
    main()
