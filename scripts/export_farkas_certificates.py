#!/usr/bin/env python3
"""Export persistent exact rational Farkas/Gordan UNSAT certificates and exact
rational SAT witnesses for:
  1. T3 (Q4): b=0, N=3, C=C^T, symmetric drive [-U0, +U0], ferroelastic 3-state,
     avalanche-free Q 4-cycles (T=2).
  2. T1c (N=2 3-state): N=2, ARBITRARY coupling (C12, C21 in R), general 4-threshold
     3-state S_i={-1,0,+1}, avalanche-free orbits of ALL periods T=2..9.

Uses SciPy HiGHS to find candidate primal/dual vectors, then reconstructs and
verifies EVERY single decision in exact Python `fractions.Fraction` arithmetic
(never trusts float64). Outputs self-contained `.jsonl.gz` bundles + `manifest.json`
with SHA-256 digests into `certificates/q4/` and `certificates/n2_tristate/`.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import math
import time
from collections import Counter
from fractions import Fraction
from functools import reduce
from itertools import permutations, product
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

PROJ = Path(__file__).resolve().parent.parent
CERT_DIR = PROJ / "certificates"


def _lcm(a: int, b: int) -> int:
    return abs(a * b) // math.gcd(a, b) if a and b else 0


def canonical_rows_key(rows: list[tuple[int, ...]] | set[tuple[int, ...]]) -> tuple[tuple[int, ...], ...]:
    return tuple(sorted(set(tuple(int(v) for v in r) for r in rows)))


def system_hash(canon_rows: tuple[tuple[int, ...], ...]) -> str:
    payload = json.dumps(canon_rows, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def rational_reconstruct_nullspace(A_sub: list[tuple[int, ...]]) -> list[Fraction] | None:
    """Exact Gaussian elimination over Q to find a positive nullspace vector y > 0
    for A_sub^T y = 0 when A_sub has a 1D kernel (typical for simplex basis Farkas)."""
    k = len(A_sub)
    if k == 0:
        return None
    n = len(A_sub[0])
    # Build n x k matrix M = A_sub^T
    M = [[Fraction(A_sub[j][i]) for j in range(k)] for i in range(n)]
    pivots = []
    r = 0
    for c in range(k):
        piv = None
        for i in range(r, n):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        val = M[r][c]
        M[r] = [x / val for x in M[r]]
        for i in range(n):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [M[i][j] - f * M[r][j] for j in range(k)]
        pivots.append(c)
        r += 1
    free_cols = [c for c in range(k) if c not in pivots]
    if len(free_cols) != 1:
        return None
    fc = free_cols[0]
    y = [Fraction(0)] * k
    y[fc] = Fraction(1)
    for row_idx, pc in enumerate(pivots):
        y[pc] = -M[row_idx][fc]
    if all(v > 0 for v in y):
        s = sum(y)
        return [v / s for v in y]
    if all(v < 0 for v in y):
        y = [-v for v in y]
        s = sum(y)
        return [v / s for v in y]
    return None


def solve_and_certify(canon_rows: tuple[tuple[int, ...], ...], n_vars: int) -> dict:
    """Certify A x > 0 (SAT with exact integer x) or A^T y = 0, y >= 0, sum(y) = 1
    (UNSAT with exact rational sparse y). Raises AssertionError on any failure."""
    h = system_hash(canon_rows)
    row_to_idx = {r: idx for idx, r in enumerate(canon_rows)}

    # 1. Exact trivial UNSAT: zero row
    zero = (0,) * n_vars
    if zero in row_to_idx:
        idx = row_to_idx[zero]
        return {
            "hash": h,
            "status": "unsat",
            "reason": "zero_row",
            "n_vars": n_vars,
            "rows": [list(r) for r in canon_rows],
            "y_sparse": [[idx, "1"]],
        }

    # 2. Exact trivial UNSAT: opposite pair r and -r
    for idx, r in enumerate(canon_rows):
        neg = tuple(-v for v in r)
        if neg in row_to_idx:
            j = row_to_idx[neg]
            pair = sorted([idx, j])
            return {
                "hash": h,
                "status": "unsat",
                "reason": "opposite_rows",
                "n_vars": n_vars,
                "rows": [list(rr) for rr in canon_rows],
                "y_sparse": [[pair[0], "1/2"], [pair[1], "1/2"]],
            }

    # 3. HiGHS primal feasibility: A x >= 1
    A = np.array(canon_rows, dtype=np.float64)
    m, n = A.shape
    assert n == n_vars
    res = linprog(
        np.zeros(n),
        A_ub=-A,
        b_ub=-np.ones(m),
        bounds=[(None, None)] * n,
        method="highs",
    )
    if res.status == 0:
        for max_den in (1000, 100000, 10000000, 10**12):
            x_q = [Fraction(float(v)).limit_denominator(max_den) for v in res.x]
            if all(sum(r[i] * x_q[i] for i in range(n)) > 0 for r in canon_rows):
                den_lcm = reduce(_lcm, [v.denominator for v in x_q], 1)
                x_int = [int(v * den_lcm) for v in x_q]
                g = reduce(math.gcd, [abs(v) for v in x_int if v != 0], 0)
                if g > 1:
                    x_int = [v // g for v in x_int]
                assert all(sum(r[i] * x_int[i] for i in range(n)) > 0 for r in canon_rows)
                return {
                    "hash": h,
                    "status": "sat",
                    "reason": "exact_primal_int",
                    "n_vars": n_vars,
                    "rows": [list(r) for r in canon_rows],
                    "x_int": x_int,
                }
        raise AssertionError(f"Failed rational primal reconstruction for {h}")

    assert res.status == 2, f"Unexpected HiGHS primal status {res.status}: {res.message}"

    # 4. HiGHS dual Farkas/Gordan: A^T y = 0, sum(y) = 1, y >= 0
    A_eq = np.vstack([A.T, np.ones(m)])
    b_eq = np.zeros(n + 1)
    b_eq[-1] = 1.0
    # Minimize L1 / prefer basic sparse vertex via slight deterministic cost or zero cost
    dual = linprog(
        np.zeros(m),
        A_eq=A_eq,
        b_eq=b_eq,
        bounds=[(0.0, None)] * m,
        method="highs",
    )
    assert dual.status == 0, f"Unexpected HiGHS dual status {dual.status}: {dual.message}"

    # Try limit_denominator first, then exact rational nullspace on support
    ys_exact: list[tuple[int, Fraction]] | None = None
    for thresh in (1e-9, 1e-11, 1e-7):
        supp = [j for j, v in enumerate(dual.x) if v > thresh]
        for max_den in (10000, 1000000, 10**9):
            cand = [(j, Fraction(float(dual.x[j])).limit_denominator(max_den)) for j in supp]
            cand = [(j, v) for j, v in cand if v > 0]
            if not cand:
                continue
            if all(sum(canon_rows[j][i] * v for j, v in cand) == 0 for i in range(n)):
                tot = sum(v for _, v in cand)
                ys_exact = [(j, v / tot) for j, v in cand]
                break
        if ys_exact is not None:
            break
        # Fallback: exact rational nullspace on support rows
        if 1 <= len(supp) <= n + 1:
            null_y = rational_reconstruct_nullspace([canon_rows[j] for j in supp])
            if null_y is not None:
                ys_exact = list(zip(supp, null_y))
                break

    assert ys_exact is not None, f"Failed exact Farkas reconstruction for {h}"
    # Final independent exact check
    assert all(v > 0 for _, v in ys_exact)
    assert sum(v for _, v in ys_exact) == 1
    for i in range(n):
        assert sum(canon_rows[j][i] * v for j, v in ys_exact) == 0

    return {
        "hash": h,
        "status": "unsat",
        "reason": "farkas_gordan",
        "n_vars": n_vars,
        "rows": [list(r) for r in canon_rows],
        "y_sparse": [[j, f"{v.numerator}/{v.denominator}" if v.denominator != 1 else str(v.numerator)] for j, v in ys_exact],
    }


# =====================================================================
# 1. T3 (Q4) EXPORTER: b=0, N=3, C=C^T, symmetric drive [-U0, +U0]
# =====================================================================
PERMS3 = list(permutations(range(3)))
C_MAP3 = {(0, 1): 6, (1, 0): 6, (0, 2): 7, (2, 0): 7, (1, 2): 8, (2, 1): 8}
U0_V = (0, 0, 0, 0, 0, 0, 0, 0, 0, 1)
NEG_U0_V = (0, 0, 0, 0, 0, 0, 0, 0, 0, -1)


def vsub(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(x - y for x, y in zip(a, b))


def b0_thresh_up(unit: int, s: tuple[int, int, int]) -> tuple[int, ...]:
    v = [0] * 10
    si = s[unit]
    if si == -1:
        v[unit] = -1
    elif si == 0:
        v[3 + unit] = 1
    else:
        raise ValueError
    for j in range(3):
        if j != unit:
            v[C_MAP3[(unit, j)]] -= s[j]
    return tuple(v)


def b0_thresh_dn(unit: int, s: tuple[int, int, int]) -> tuple[int, ...]:
    v = [0] * 10
    si = s[unit]
    if si == 1:
        v[unit] = 1
    elif si == 0:
        v[3 + unit] = -1
    else:
        raise ValueError
    for j in range(3):
        if j != unit:
            v[C_MAP3[(unit, j)]] -= s[j]
    return tuple(v)


def b0_add_stab(row_set: set[tuple[int, ...]], s: tuple[int, int, int], U_v: tuple[int, ...]) -> None:
    for u in range(3):
        if s[u] < 1:
            row_set.add(vsub(b0_thresh_up(u, s), U_v))
        if s[u] > -1:
            row_set.add(vsub(U_v, b0_thresh_dn(u, s)))


def b0_base_set() -> frozenset[tuple[int, ...]]:
    s = {U0_V}
    for i in range(3):
        v1 = [0] * 10; v1[3 + i] = 1; v1[i] = -1; s.add(tuple(v1))
        v2 = [0] * 10; v2[3 + i] = 1; v2[i] = 1; s.add(tuple(v2))
    return frozenset(s)


def b0_sweep_rows_set(st_seq: list[tuple[int, int, int]], mv_seq: list[int]) -> frozenset[tuple[int, ...]]:
    rs: set[tuple[int, ...]] = set()
    prev_U = NEG_U0_V
    b0_add_stab(rs, st_seq[0], prev_U)
    for k, u in enumerate(mv_seq):
        sb, sa = st_seq[k], st_seq[k + 1]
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


def gen_up3(s_start: tuple[int, int, int]):
    out = [([s_start], [])]
    q = [([s_start], [])]
    while q:
        st, mv = q.pop()
        c = st[-1]
        for u in range(3):
            if c[u] < 1:
                nx = tuple(c[i] + (1 if i == u else 0) for i in range(3))
                it = (st + [nx], mv + [u])
                out.append(it)
                q.append(it)
    return out


def canon_cycle_k_NO_Z2(cyc: tuple[tuple[int, int, int], ...]) -> tuple[tuple[int, int, int], ...]:
    k = len(cyc)
    best = None
    for p in PERMS3:
        mapped = tuple(tuple(st[p[i]] for i in range(3)) for st in cyc)
        for rot in range(k):
            cand = mapped[rot:] + mapped[:rot]
            if best is None or cand < best:
                best = cand
    return best


def export_q4_bundle() -> dict:
    t0 = time.time()
    out_dir = CERT_DIR / "q4"
    out_dir.mkdir(parents=True, exist_ok=True)
    cert_cache: dict[tuple[tuple[int, ...], ...], dict] = {}
    stats = Counter()

    def check(row_set: frozenset[tuple[int, ...]]) -> bool:
        key = canonical_rows_key(row_set)
        rec = cert_cache.get(key)
        if rec is None:
            rec = solve_and_certify(key, 10)
            cert_cache[key] = rec
            stats[f"unique_{rec['status']}_{rec['reason']}"] += 1
        else:
            stats["cache_hits"] += 1
        return rec["status"] == "sat"

    all_s3 = list(product((-1, 0, 1), repeat=3))
    base = b0_base_set()
    q_edges: dict[tuple[tuple[int, int, int], tuple[int, int, int]], list] = {}
    q_adj = {s: set() for s in all_s3}

    for sa in all_s3:
        for st, mv in gen_up3(sa):
            sb = tuple(-x for x in st[-1])
            if sb == sa:
                continue
            stats["raw_non_self_paths"] += 1
            rs = b0_sweep_rows_set(st, mv)
            if check(base | rs):
                q_edges.setdefault((sa, sb), []).append((rs, (st, mv)))
                q_adj[sa].add(sb)
                stats["feasible_single_paths"] += 1

    z4_only = set()
    z4_s3 = set()
    for s0 in all_s3:
        for s1 in q_adj[s0]:
            for s2 in q_adj[s1] - {s0, s1}:
                for s3 in q_adj[s2] - {s0, s1, s2}:
                    if s0 in q_adj[s3]:
                        cyc = (s0, s1, s2, s3)
                        z4_only.add(min(cyc[r:] + cyc[:r] for r in range(4)))
                        z4_s3.add(canon_cycle_k_NO_Z2(cyc))

    sat_closed = 0
    for s0, s1, s2, s3 in sorted(z4_s3):
        for r01, _ in q_edges[(s0, s1)]:
            b1 = base | r01
            for r12, _ in q_edges[(s1, s2)]:
                stats["checked_len2"] += 1
                b2 = b1 | r12
                if not check(b2):
                    continue
                for r23, _ in q_edges[(s2, s3)]:
                    stats["checked_len3"] += 1
                    b3 = b2 | r23
                    if not check(b3):
                        continue
                    for r30, _ in q_edges[(s3, s0)]:
                        stats["checked_len4_closed"] += 1
                        b4 = b3 | r30
                        if check(b4):
                            sat_closed += 1

    assert sat_closed == 0, f"Unexpected SAT Q4 cycle found: {sat_closed}"

    # Positive control: T2b Q=5 witness
    t2b_x = [7, 1, 1, 10, 9, 4, -14, -13, -9, 10]
    t2b_paths = [
        ([(1, -1, -1), (1, -1, 0), (1, -1, 1)], [2, 2]),
        ([(-1, 1, -1), (0, 1, -1), (0, 1, 0)], [0, 2]),
        ([(0, -1, 0), (0, -1, 1), (0, 0, 1)], [2, 1]),
        ([(0, 0, -1), (1, 0, -1)], [0]),
        ([(-1, 0, 1), (-1, 1, 1)], [1]),
    ]
    t2b_rows = set(base)
    for st, mv in t2b_paths:
        t2b_rows |= b0_sweep_rows_set(st, mv)
    t2b_min_margin = min(sum(r[i] * t2b_x[i] for i in range(10)) for r in t2b_rows)
    assert t2b_min_margin == 1, f"Expected T2b min margin 1, got {t2b_min_margin}"

    # Write deterministic gzipped JSONL sorted by hash
    cert_path = out_dir / "q4_certificates.jsonl.gz"
    records = sorted(cert_cache.values(), key=lambda rec: rec["hash"])
    with open(cert_path, "wb") as raw_f:
        with gzip.GzipFile(filename="", mode="wb", compresslevel=6, fileobj=raw_f, mtime=0) as gz:
            for rec in records:
                gz.write((json.dumps(rec, separators=(",", ":")) + "\n").encode("utf-8"))

    cert_sha256 = hashlib.sha256(cert_path.read_bytes()).hexdigest()
    manifest = {
        "bundle": "T3_Q4_b0_N3_strict_symmetric_symdrive_avalanche_free",
        "version": "1.0",
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "model_contract": "MODEL_SPEC.md v1.2",
        "parameter_vector": ["r0", "r1", "r2", "f0", "f1", "f2", "C12", "C13", "C23", "U0"],
        "domain_constraints": "U0 > 0, -f_i < r_i < f_i (ferroelastic_3state), b=(0,0,0), C=C^T, drive=[-U0,+U0], strict positive-margin avalanche-free",
        "symmetries_quotiented": ["Z4 cyclic shift", "S3 unit relabeling (NO Z2 quotient)"],
        "enumeration_counts": {
            "raw_non_self_paths": stats["raw_non_self_paths"],
            "feasible_single_paths": stats["feasible_single_paths"],
            "feasible_q_edge_pairs": len(q_edges),
            "z4_distinct_cycles": len(z4_only),
            "z4_x_s3_canonical_cycles": len(z4_s3),
            "checked_len2": stats["checked_len2"],
            "checked_len3": stats["checked_len3"],
            "checked_len4_closed": stats["checked_len4_closed"],
            "sat_closed_q4": sat_closed,
        },
        "certificate_counts": {
            "total_unique_systems": len(records),
            "sat_exact_primal_int": stats["unique_sat_exact_primal_int"],
            "unsat_farkas_gordan": stats["unique_unsat_farkas_gordan"],
            "unsat_zero_row": stats["unique_unsat_zero_row"],
            "unsat_opposite_rows": stats["unique_unsat_opposite_rows"],
            "cache_hits": stats["cache_hits"],
        },
        "positive_control_T2b_Q5": {
            "x_int": t2b_x,
            "n_rows": len(t2b_rows),
            "min_row_margin": t2b_min_margin,
        },
        "files": {
            "q4_certificates.jsonl.gz": {
                "sha256": cert_sha256,
                "size_bytes": cert_path.stat().st_size,
            }
        },
        "elapsed_sec": round(time.time() - t0, 2),
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


# =====================================================================
# 2. T1c EXPORTER: N=2 ARBITRARY coupling, 3-state (4-threshold), T=2..9
# =====================================================================
# Variables (12):
# 0:d10, 1:a10, 2:d11, 3:a11, 4:d20, 5:a20, 6:d21, 7:a21, 8:C12, 9:C21, 10:Umin, 11:Umax
IDX2 = {"d10": 0, "a10": 1, "d11": 2, "a11": 3, "d20": 4, "a20": 5, "d21": 6, "a21": 7, "C12": 8, "C21": 9, "Umin": 10, "Umax": 11}
UMIN2 = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0)
UMAX2 = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1)


def n2_thresh_up(unit: int, s: tuple[int, int]) -> tuple[int, ...]:
    v = [0] * 12
    si = s[unit]
    other = s[1 - unit]
    if unit == 0:
        v[IDX2["a10"] if si == -1 else IDX2["a11"]] = 1
        v[IDX2["C12"]] = -other
    else:
        v[IDX2["a20"] if si == -1 else IDX2["a21"]] = 1
        v[IDX2["C21"]] = -other
    return tuple(v)


def n2_thresh_dn(unit: int, s: tuple[int, int]) -> tuple[int, ...]:
    v = [0] * 12
    si = s[unit]
    other = s[1 - unit]
    if unit == 0:
        v[IDX2["d10"] if si == 0 else IDX2["d11"]] = 1
        v[IDX2["C12"]] = -other
    else:
        v[IDX2["d20"] if si == 0 else IDX2["d21"]] = 1
        v[IDX2["C21"]] = -other
    return tuple(v)


def n2_add_stab(rs: set[tuple[int, ...]], s: tuple[int, int], U_v: tuple[int, ...]) -> None:
    for u in (0, 1):
        if s[u] < 1:
            rs.add(vsub(n2_thresh_up(u, s), U_v))
        if s[u] > -1:
            rs.add(vsub(U_v, n2_thresh_dn(u, s)))


def n2_base_set() -> frozenset[tuple[int, ...]]:
    """General 4-threshold 3-state (only link hysteresis d_{i,k} < a_{i,k} and Umin < Umax).
    NO sign restriction on C12, C21: covers ALL couplings (reciprocal, unidirectional, decoupled, non-reciprocal) directly!"""
    rs: set[tuple[int, ...]] = set()
    for d_k, a_k in (("d10", "a10"), ("d11", "a11"), ("d20", "a20"), ("d21", "a21")):
        v = [0] * 12; v[IDX2[a_k]] = 1; v[IDX2[d_k]] = -1; rs.add(tuple(v))
    rs.add(vsub(UMAX2, UMIN2))
    return frozenset(rs)


def n2_gen_paths(s_start: tuple[int, int], direction: int):
    out = [([s_start], [])]
    q = [([s_start], [])]
    while q:
        st, mv = q.pop()
        cur = st[-1]
        for u in (0, 1):
            if (direction == 1 and cur[u] < 1) or (direction == -1 and cur[u] > -1):
                nxt = (cur[0] + (direction if u == 0 else 0), cur[1] + (direction if u == 1 else 0))
                it = (st + [nxt], mv + [u])
                out.append(it)
                q.append(it)
    return out


def n2_sweep_rows_set(st_seq: list[tuple[int, int]], mv_seq: list[int], direction: int) -> frozenset[tuple[int, ...]]:
    rs: set[tuple[int, ...]] = set()
    prev_U = UMIN2 if direction == 1 else UMAX2
    n2_add_stab(rs, st_seq[0], prev_U)
    for k, u in enumerate(mv_seq):
        sb, sa = st_seq[k], st_seq[k + 1]
        other = 1 - u
        if direction == 1:
            U_ev = n2_thresh_up(u, sb)
            rs.add(vsub(U_ev, prev_U))
            rs.add(vsub(UMAX2, U_ev))
            if sb[other] < 1:
                rs.add(vsub(n2_thresh_up(other, sb), U_ev))
        else:
            U_ev = n2_thresh_dn(u, sb)
            rs.add(vsub(prev_U, U_ev))
            rs.add(vsub(U_ev, UMIN2))
            if sb[other] > -1:
                rs.add(vsub(U_ev, n2_thresh_dn(other, sb)))
        n2_add_stab(rs, sa, U_ev)
        prev_U = U_ev
    end_U = UMAX2 if direction == 1 else UMIN2
    n2_add_stab(rs, st_seq[-1], end_U)
    return frozenset(rs)


def export_n2_tristate_bundle() -> dict:
    t0 = time.time()
    out_dir = CERT_DIR / "n2_tristate"
    out_dir.mkdir(parents=True, exist_ok=True)
    cert_cache: dict[tuple[tuple[int, ...], ...], dict] = {}
    stats = Counter()

    def check(row_set: frozenset[tuple[int, ...]]) -> bool:
        key = canonical_rows_key(row_set)
        rec = cert_cache.get(key)
        if rec is None:
            rec = solve_and_certify(key, 12)
            cert_cache[key] = rec
            stats[f"unique_{rec['status']}_{rec['reason']}"] += 1
        else:
            stats["cache_hits"] += 1
        return rec["status"] == "sat"

    all_s2 = sorted(product((-1, 0, 1), repeat=2))
    base = n2_base_set()

    valid_up = {}
    valid_dn = {}
    for s in all_s2:
        valid_up[s] = []
        for st, mv in n2_gen_paths(s, +1):
            rs = n2_sweep_rows_set(st, mv, +1)
            if check(base | rs):
                valid_up[s].append((rs, st, mv))
        valid_dn[s] = []
        for st, mv in n2_gen_paths(s, -1):
            rs = n2_sweep_rows_set(st, mv, -1)
            if check(base | rs):
                valid_dn[s].append((rs, st, mv))

    seg_by_ab: dict[tuple[tuple[int, int], tuple[int, int]], list] = {}
    adj = {s: set() for s in all_s2}
    for A in all_s2:
        for r_up, up_st, up_mv in valid_up[A]:
            A_hi = up_st[-1]
            for r_dn, dn_st, dn_mv in valid_dn[A_hi]:
                B = dn_st[-1]
                if B == A:
                    continue
                r_seg = r_up | r_dn
                if check(base | r_seg):
                    seg_by_ab.setdefault((A, B), []).append((r_seg, up_st, up_mv, dn_st, dn_mv))
                    adj[A].add(B)
                    stats["feasible_1cycle_segments"] += 1

    sat_by_T = Counter()
    closed_by_T = Counter()

    def dfs(s0, cur, path_states, cur_rows):
        T_len = len(path_states)
        for nxt in sorted(adj[cur]):
            if nxt < s0:
                continue
            if nxt == s0:
                if T_len < 2:
                    continue
                for r_seg, *_ in seg_by_ab[(cur, s0)]:
                    closed_by_T[T_len] += 1
                    if check(cur_rows | r_seg):
                        sat_by_T[T_len] += 1
            elif nxt not in path_states:
                for r_seg, *_ in seg_by_ab[(cur, nxt)]:
                    nxt_rows = cur_rows | r_seg
                    stats[f"prefix_checked_len_{T_len+1}"] += 1
                    if check(nxt_rows):
                        dfs(s0, nxt, path_states + [nxt], nxt_rows)

    for s0 in all_s2:
        dfs(s0, s0, [s0], base)

    assert sum(sat_by_T.values()) == 0, f"Unexpected SAT N=2 3-state orbit: {sat_by_T}"

    cert_path = out_dir / "n2_tristate_certificates.jsonl.gz"
    records = sorted(cert_cache.values(), key=lambda rec: rec["hash"])
    with open(cert_path, "wb") as raw_f:
        with gzip.GzipFile(filename="", mode="wb", compresslevel=6, fileobj=raw_f, mtime=0) as gz:
            for rec in records:
                gz.write((json.dumps(rec, separators=(",", ":")) + "\n").encode("utf-8"))

    cert_sha256 = hashlib.sha256(cert_path.read_bytes()).hexdigest()
    manifest = {
        "bundle": "T1c_N2_arbitrary_coupling_3state_4threshold_avalanche_free_all_T2_to_9",
        "version": "1.0",
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "model_contract": "MODEL_SPEC.md v1.2",
        "parameter_vector": ["d10", "a10", "d11", "a11", "d20", "a20", "d21", "a21", "C12", "C21", "Umin", "Umax"],
        "domain_constraints": "S_i={-1,0,+1}, d_{i,k} < a_{i,k}, Umin < Umax, ARBITRARY C12, C21 in R (unrestricted sign; no reliance on T1a), arbitrary biases absorbed into thresholds, strict positive-margin avalanche-free",
        "symmetries_quotiented": ["Z_T cyclic shift (canonical min starting state s0)"],
        "enumeration_counts": {
            "feasible_1cycle_pairs": len(seg_by_ab),
            "feasible_1cycle_segments": stats["feasible_1cycle_segments"],
            "closed_cycles_checked_by_T": {str(k): int(v) for k, v in sorted(closed_by_T.items())},
            "sat_cycles_by_T": {str(k): int(v) for k, v in sorted(sat_by_T.items())},
            "total_sat": int(sum(sat_by_T.values())),
        },
        "certificate_counts": {
            "total_unique_systems": len(records),
            "sat_exact_primal_int": stats["unique_sat_exact_primal_int"],
            "unsat_farkas_gordan": stats["unique_unsat_farkas_gordan"],
            "unsat_zero_row": stats["unique_unsat_zero_row"],
            "unsat_opposite_rows": stats["unique_unsat_opposite_rows"],
            "cache_hits": stats["cache_hits"],
        },
        "files": {
            "n2_tristate_certificates.jsonl.gz": {
                "sha256": cert_sha256,
                "size_bytes": cert_path.stat().st_size,
            }
        },
        "elapsed_sec": round(time.time() - t0, 2),
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    print("Exporting T3 (Q4) exact rational Farkas certificate bundle...", flush=True)
    m_q4 = export_q4_bundle()
    print(json.dumps(m_q4, indent=2), flush=True)

    print("\nExporting T1c (N=2 arbitrary-coupling 3-state, all T=2..9) exact rational Farkas certificate bundle...", flush=True)
    m_n2 = export_n2_tristate_bundle()
    print(json.dumps(m_n2, indent=2), flush=True)


if __name__ == "__main__":
    main()
