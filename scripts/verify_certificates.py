#!/usr/bin/env python3
"""Standalone ZERO-DEPENDENCY exact rational (`fractions.Fraction`) certificate
bundle verifier and complete enumeration coverage replayer.

Uses ONLY the Python standard library (no numpy, no scipy, no LP solver).
Uses explicit `require()` checks (raising `ValueError`) rather than `assert`,
so running under `python3 -O` can NEVER disable verification.

For each bundle (`certificates/q4`, `certificates/n2_tristate`, `certificates/t3_full`):
  1. Verifies SHA-256 digest of the certificate archive against `manifest.json`.
  2. Verifies EVERY certificate record in exact `fractions.Fraction` arithmetic:
     - Explicit row length == `expected_n_vars` and strict `type(v) is int` checks.
     - `unsat`: every sparse weight y_j > 0, sum(y) == 1, and sum_j y_j * A[j, i] == 0 for all i.
     - `sat`: exact integer vector x_int (`type(v) is int`) satisfies A[j] . x_int > 0 for every row j.
     - Recomputes canonical row hash and confirms exact match.
  3. Replays the COMPLETE deterministic enumeration tree from scratch using ONLY
     the verified certificate lookup table (fails immediately if ANY system is
     missing or if ANY forbidden closed cycle is SAT).
  4. Verifies exact positive controls (`T2b` Q=5 for Q4 & T3 Full, plus exact zero-event
     `Q=1` and `Q=2` achievability witnesses for T3 Full).
"""
from __future__ import annotations

import gzip
import hashlib
import json
import sys
import time
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path

PROJ = Path(__file__).resolve().parent.parent
CERT_DIR = PROJ / "certificates"


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(f"VERIFICATION FAILED: {msg}")


def canonical_rows_key(rows) -> tuple[tuple[int, ...], ...]:
    return tuple(sorted(set(tuple(int(v) for v in r) for r in rows)))


def system_hash(canon_rows: tuple[tuple[int, ...], ...]) -> str:
    payload = json.dumps(canon_rows, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def load_and_verify_archive(bundle_dir: Path, archive_name: str, expected_n_vars: int):
    manifest = json.loads((bundle_dir / "manifest.json").read_text(encoding="utf-8"))
    archive_path = bundle_dir / archive_name
    actual_sha = hashlib.sha256(archive_path.read_bytes()).hexdigest()
    expected_sha = manifest["files"][archive_name]["sha256"]
    require(actual_sha == expected_sha, f"SHA-256 mismatch for {archive_path}: {actual_sha} != {expected_sha}")

    table: dict[tuple[tuple[int, ...], ...], str] = {}
    counts = Counter()

    with gzip.open(archive_path, "rt", encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            rec = json.loads(line)
            n = rec["n_vars"]
            require(type(n) is int and n == expected_n_vars, f"Line {line_no}: n_vars={n!r} != {expected_n_vars}")
            raw_rows = rec["rows"]
            require(isinstance(raw_rows, list) and len(raw_rows) >= 1, f"Line {line_no}: rows must be non-empty list")
            parsed_rows = []
            for r in raw_rows:
                require(
                    isinstance(r, list) and len(r) == n and all(type(v) is int for v in r),
                    f"Line {line_no}: malformed row (expected list of {n} exact ints)",
                )
                parsed_rows.append(tuple(r))
            rows = tuple(parsed_rows)
            require(rows == canonical_rows_key(rows), f"Line {line_no}: rows not canonical sorted unique")
            require(system_hash(rows) == rec["hash"], f"Line {line_no}: hash mismatch")
            require(rows not in table, f"Line {line_no}: duplicate system")

            status = rec["status"]
            if status == "sat":
                x = rec["x_int"]
                require(
                    isinstance(x, list) and len(x) == n and all(type(v) is int for v in x),
                    f"Line {line_no}: bad x_int",
                )
                for r in rows:
                    val = sum(a * b for a, b in zip(r, x))
                    require(val > 0, f"Line {line_no}: SAT row not strictly positive ({val})")
                counts["sat"] += 1
            elif status == "unsat":
                ys = rec["y_sparse"]
                require(isinstance(ys, list) and len(ys) >= 1, f"Line {line_no}: empty Farkas support")
                seen_idx = set()
                total_y = Fraction(0)
                col_sums = [Fraction(0)] * n
                for item in ys:
                    require(isinstance(item, list) and len(item) == 2, f"Line {line_no}: malformed y_sparse entry")
                    idx, val_str = item
                    require(type(idx) is int and 0 <= idx < len(rows), f"Line {line_no}: bad row index {idx!r}")
                    require(isinstance(val_str, str), f"Line {line_no}: Farkas weight must be rational string")
                    require(idx not in seen_idx, f"Line {line_no}: duplicate row index {idx}")
                    seen_idx.add(idx)
                    y_val = Fraction(val_str)
                    require(y_val > 0, f"Line {line_no}: non-positive Farkas weight {y_val}")
                    total_y += y_val
                    row = rows[idx]
                    for i in range(n):
                        if row[i] != 0:
                            col_sums[i] += y_val * row[i]
                require(total_y == 1, f"Line {line_no}: sum(y) = {total_y} != 1")
                require(all(c == 0 for c in col_sums), f"Line {line_no}: A^T y != 0 ({col_sums})")
                counts[f"unsat_{rec['reason']}"] += 1
                counts["unsat"] += 1
            else:
                raise ValueError(f"Line {line_no}: unknown status {status!r}")

            table[rows] = status

    return manifest, table, counts


# =====================================================================
# Independent Replay 1: T3 (Q4)
# =====================================================================
PERMS3 = list(permutations(range(3)))
C_MAP3 = {(0, 1): 6, (1, 0): 6, (0, 2): 7, (2, 0): 7, (1, 2): 8, (2, 1): 8}
U0_V = (0, 0, 0, 0, 0, 0, 0, 0, 0, 1)
NEG_U0_V = (0, 0, 0, 0, 0, 0, 0, 0, 0, -1)


def vsub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def b0_thresh_up(unit, s):
    v = [0] * 10
    v[unit if s[unit] == -1 else 3 + unit] = -1 if s[unit] == -1 else 1
    for j in range(3):
        if j != unit:
            v[C_MAP3[(unit, j)]] -= s[j]
    return tuple(v)


def b0_thresh_dn(unit, s):
    v = [0] * 10
    v[unit if s[unit] == 1 else 3 + unit] = 1 if s[unit] == 1 else -1
    for j in range(3):
        if j != unit:
            v[C_MAP3[(unit, j)]] -= s[j]
    return tuple(v)


def b0_add_stab(rs, s, U_v):
    for u in range(3):
        if s[u] < 1:
            rs.add(vsub(b0_thresh_up(u, s), U_v))
        if s[u] > -1:
            rs.add(vsub(U_v, b0_thresh_dn(u, s)))


def b0_base_set():
    s = {U0_V}
    for i in range(3):
        v1 = [0] * 10; v1[3 + i] = 1; v1[i] = -1; s.add(tuple(v1))
        v2 = [0] * 10; v2[3 + i] = 1; v2[i] = 1; s.add(tuple(v2))
    return frozenset(s)


def b0_sweep_rows_set(st_seq, mv_seq):
    rs = set()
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
                out.append(it)
                q.append(it)
    return out


def canon_cycle4(cyc):
    best = None
    for p in PERMS3:
        mapped = tuple(tuple(st[p[i]] for i in range(3)) for st in cyc)
        for rot in range(4):
            cand = mapped[rot:] + mapped[:rot]
            if best is None or cand < best:
                best = cand
    return best


def verify_q4_bundle():
    t0 = time.time()
    bundle_dir = CERT_DIR / "q4"
    manifest, table, counts = load_and_verify_archive(bundle_dir, "q4_certificates.jsonl.gz", 10)

    def lookup(row_set) -> bool:
        key = canonical_rows_key(row_set)
        require(key in table, f"MISSING certificate during Q4 replay! hash={system_hash(key)}")
        return table[key] == "sat"

    all_s3 = list(product((-1, 0, 1), repeat=3))
    base = b0_base_set()
    q_edges = {}
    q_adj = {s: set() for s in all_s3}
    raw_paths = 0
    feas_paths = 0

    for sa in all_s3:
        for st, mv in gen_up3(sa):
            sb = tuple(-x for x in st[-1])
            if sb == sa:
                continue
            raw_paths += 1
            rs = b0_sweep_rows_set(st, mv)
            if lookup(base | rs):
                q_edges.setdefault((sa, sb), []).append(rs)
                q_adj[sa].add(sb)
                feas_paths += 1

    z4_s3 = set()
    for s0 in all_s3:
        for s1 in q_adj[s0]:
            for s2 in q_adj[s1] - {s0, s1}:
                for s3 in q_adj[s2] - {s0, s1, s2}:
                    if s0 in q_adj[s3]:
                        z4_s3.add(canon_cycle4((s0, s1, s2, s3)))

    c2 = c3 = c4 = 0
    for s0, s1, s2, s3 in sorted(z4_s3):
        for r01 in q_edges[(s0, s1)]:
            b1 = base | r01
            for r12 in q_edges[(s1, s2)]:
                c2 += 1
                b2 = b1 | r12
                if not lookup(b2):
                    continue
                for r23 in q_edges[(s2, s3)]:
                    c3 += 1
                    b3 = b2 | r23
                    if not lookup(b3):
                        continue
                    for r30 in q_edges[(s3, s0)]:
                        c4 += 1
                        require(not lookup(b3 | r30), f"CLOSED Q4 CYCLE IS SAT: {(s0, s1, s2, s3)}")

    # Positive control T2b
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
    min_m = min(sum(a * b for a, b in zip(r, t2b_x)) for r in t2b_rows)
    require(min_m == 1, f"T2b positive control failed: min_m={min_m}")

    ec = manifest["enumeration_counts"]
    require(raw_paths == ec["raw_non_self_paths"], "raw_paths mismatch")
    require(feas_paths == ec["feasible_single_paths"], "feas_paths mismatch")
    require(len(z4_s3) == ec["z4_x_s3_canonical_cycles"], "z4_s3 mismatch")
    require(c2 == ec["checked_len2"] and c3 == ec["checked_len3"] and c4 == ec["checked_len4_closed"], "Q4 check count mismatch")

    print(
        f"[PASS] Q4 Certificate Bundle ({time.time()-t0:.2f}s): "
        f"{len(table)} exact systems verified (SAT={counts['sat']}, UNSAT={counts['unsat']}: "
        f"farkas={counts['unsat_farkas_gordan']}, opp={counts['unsat_opposite_rows']}, zero={counts['unsat_zero_row']}); "
        f"full replay {len(z4_s3)} canonical Q4 classes / {c4} closed checks -> 0 SAT; T2b pos-ctrl min margin={min_m}."
    )


# =====================================================================
# Independent Replay 2: T1c (N=2 arbitrary coupling 3-state, T=2..9)
# =====================================================================
IDX2 = {"d10": 0, "a10": 1, "d11": 2, "a11": 3, "d20": 4, "a20": 5, "d21": 6, "a21": 7, "C12": 8, "C21": 9, "Umin": 10, "Umax": 11}
UMIN2 = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0)
UMAX2 = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1)


def n2_thresh_up(unit, s):
    v = [0] * 12
    si, other = s[unit], s[1 - unit]
    if unit == 0:
        v[IDX2["a10"] if si == -1 else IDX2["a11"]] = 1
        v[IDX2["C12"]] = -other
    else:
        v[IDX2["a20"] if si == -1 else IDX2["a21"]] = 1
        v[IDX2["C21"]] = -other
    return tuple(v)


def n2_thresh_dn(unit, s):
    v = [0] * 12
    si, other = s[unit], s[1 - unit]
    if unit == 0:
        v[IDX2["d10"] if si == 0 else IDX2["d11"]] = 1
        v[IDX2["C12"]] = -other
    else:
        v[IDX2["d20"] if si == 0 else IDX2["d21"]] = 1
        v[IDX2["C21"]] = -other
    return tuple(v)


def n2_add_stab(rs, s, U_v):
    for u in (0, 1):
        if s[u] < 1:
            rs.add(vsub(n2_thresh_up(u, s), U_v))
        if s[u] > -1:
            rs.add(vsub(U_v, n2_thresh_dn(u, s)))


def n2_base_set():
    rs = set()
    for d_k, a_k in (("d10", "a10"), ("d11", "a11"), ("d20", "a20"), ("d21", "a21")):
        v = [0] * 12; v[IDX2[a_k]] = 1; v[IDX2[d_k]] = -1; rs.add(tuple(v))
    rs.add(vsub(UMAX2, UMIN2))
    return frozenset(rs)


def n2_gen_paths(s_start, direction):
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


def n2_sweep_rows_set(st_seq, mv_seq, direction):
    rs = set()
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


def verify_n2_tristate_bundle():
    t0 = time.time()
    bundle_dir = CERT_DIR / "n2_tristate"
    manifest, table, counts = load_and_verify_archive(bundle_dir, "n2_tristate_certificates.jsonl.gz", 12)

    def lookup(row_set) -> bool:
        key = canonical_rows_key(row_set)
        require(key in table, f"MISSING certificate during T1c replay! hash={system_hash(key)}")
        return table[key] == "sat"

    all_s2 = sorted(product((-1, 0, 1), repeat=2))
    base = n2_base_set()

    valid_up = {}
    valid_dn = {}
    for s in all_s2:
        valid_up[s] = []
        for st, mv in n2_gen_paths(s, +1):
            rs = n2_sweep_rows_set(st, mv, +1)
            if lookup(base | rs):
                valid_up[s].append((rs, st[-1]))
        valid_dn[s] = []
        for st, mv in n2_gen_paths(s, -1):
            rs = n2_sweep_rows_set(st, mv, -1)
            if lookup(base | rs):
                valid_dn[s].append((rs, st[-1]))

    seg_by_ab = {}
    adj = {s: set() for s in all_s2}
    for A in all_s2:
        for r_up, A_hi in valid_up[A]:
            for r_dn, B in valid_dn[A_hi]:
                if B == A:
                    continue
                r_seg = r_up | r_dn
                if lookup(base | r_seg):
                    seg_by_ab.setdefault((A, B), []).append(r_seg)
                    adj[A].add(B)

    closed_by_T = Counter()

    def dfs(s0, cur, path_states, cur_rows):
        T_len = len(path_states)
        for nxt in sorted(adj[cur]):
            if nxt < s0:
                continue
            if nxt == s0:
                if T_len < 2:
                    continue
                for r_seg in seg_by_ab[(cur, s0)]:
                    closed_by_T[T_len] += 1
                    require(not lookup(cur_rows | r_seg), f"CLOSED N=2 CYCLE SAT AT T={T_len}: {path_states}")
            elif nxt not in path_states:
                for r_seg in seg_by_ab[(cur, nxt)]:
                    nxt_rows = cur_rows | r_seg
                    if lookup(nxt_rows):
                        dfs(s0, nxt, path_states + [nxt], nxt_rows)

    for s0 in all_s2:
        dfs(s0, s0, [s0], base)

    ec = manifest["enumeration_counts"]
    require(
        {str(k): int(v) for k, v in sorted(closed_by_T.items())} == ec["closed_cycles_checked_by_T"],
        "T1c closed cycle counts mismatch",
    )

    print(
        f"[PASS] T1c (N=2 3-state, arbitrary C12/C21, T=2..9) Certificate Bundle ({time.time()-t0:.2f}s): "
        f"{len(table)} exact systems verified (SAT={counts['sat']}, UNSAT={counts['unsat']}: "
        f"farkas={counts['unsat_farkas_gordan']}, opp={counts['unsat_opposite_rows']}, zero={counts['unsat_zero_row']}); "
        f"full replay closed checks by T={dict(sorted(closed_by_T.items()))} -> 0 SAT."
    )


def verify_t3_full_bundle():
    t0 = time.time()
    bundle_dir = CERT_DIR / "t3_full"
    manifest, table, counts = load_and_verify_archive(bundle_dir, "t3_full_certificates.jsonl.gz", 10)

    def lookup(row_set) -> bool:
        key = canonical_rows_key(row_set)
        require(key in table, f"MISSING certificate during T3_FULL replay! hash={system_hash(key)}")
        return table[key] == "sat"

    all_s3 = sorted(product((-1, 0, 1), repeat=3))
    base = b0_base_set()
    edges = []
    by_sa = {s: [] for s in all_s3}
    raw_non_self = 0

    for sa in all_s3:
        for st, mv in gen_up3(sa):
            sb = tuple(-x for x in st[-1])
            if sb == sa:
                continue
            raw_non_self += 1
            rs = b0_sweep_rows_set(st, mv)
            if lookup(base | rs):
                eid = len(edges)
                edges.append((sa, sb, rs))
                by_sa[sa].append(eid)

    depth_nodes = Counter()
    closed_by_k = Counter()
    sat_by_k = Counter()

    def dfs(s0, cur, path_states, path_eids, cur_rows):
        k = len(path_states)
        depth_nodes[k] += 1
        for eid in by_sa[cur]:
            _, nxt, rs = edges[eid]
            if nxt == s0:
                if k < 3:
                    continue
                ok_pair = True
                for pe in path_eids:
                    if not lookup(base | edges[pe][2] | rs):
                        ok_pair = False
                        break
                if not ok_pair:
                    continue
                closed_by_k[k] += 1
                if lookup(cur_rows | rs):
                    sat_by_k[k] += 1
                    require(k in (3, 5), f"UNEXPECTED SAT Q-CYCLE AT k={k}: {path_states}")
            elif nxt not in path_states:
                if nxt <= s0 or tuple(sorted(nxt)) < s0:
                    continue
                ok_pair = True
                for pe in path_eids:
                    if not lookup(base | edges[pe][2] | rs):
                        ok_pair = False
                        break
                if not ok_pair:
                    continue
                comb = cur_rows | rs
                if lookup(comb):
                    dfs(s0, nxt, path_states + [nxt], path_eids + [eid], comb)

    canon_s0 = [s for s in all_s3 if s[0] <= s[1] <= s[2]]
    for s0 in canon_s0:
        for e0 in by_sa[s0]:
            s1 = edges[e0][1]
            if s1 > s0 and tuple(sorted(s1)) >= s0:
                dfs(s0, s1, [s0, s1], [e0], base | edges[e0][2])

    require(max(depth_nodes) == 7, f"Expected max canonical prefix vertices 7, got {max(depth_nodes)}")
    require(set(sat_by_k.keys()) == {3, 5}, f"Expected SAT k in {{3,5}}, got {set(sat_by_k.keys())}")
    ec = manifest["enumeration_counts"]
    require(raw_non_self == ec["raw_non_self_paths"], "raw_non_self_paths mismatch")
    require(len(edges) == ec["feasible_single_paths"], "feasible_single_paths mismatch")
    require(
        {str(k): int(v) for k, v in sorted(depth_nodes.items())} == ec["feasible_prefix_nodes_by_depth"],
        "depth_nodes mismatch",
    )
    require(
        {str(k): int(v) for k, v in sorted(closed_by_k.items())} == ec["closed_cycles_checked_by_k"],
        "closed_by_k mismatch",
    )
    require(
        {str(k): int(v) for k, v in sorted(sat_by_k.items())} == ec["sat_cycles_by_k"],
        "sat_by_k mismatch",
    )

    # Verify explicit Q=1 and Q=2 zero-event achievability witnesses
    for label, s_init, x_int in (
        ("Q=1", (0, 0, 0), [1, 1, 1, 3, 3, 3, 0, 0, 0, 1]),
        ("Q=2", (1, -1, 0), [1, 1, 1, 3, 3, 3, -4, 0, 0, 1]),
    ):
        neg_s = tuple(-v for v in s_init)
        rows = set(base) | b0_sweep_rows_set([s_init], []) | b0_sweep_rows_set([neg_s], [])
        min_m = min(sum(a * b for a, b in zip(r, x_int)) for r in rows)
        require(min_m > 0, f"{label} witness failed: min margin = {min_m}")

    print(
        f"[PASS] T3 (Full All-Period Spectrum) Certificate Bundle ({time.time()-t0:.2f}s): "
        f"{len(table)} exact systems verified (SAT={counts['sat']}, UNSAT={counts['unsat']}: "
        f"farkas={counts['unsat_farkas_gordan']}, opp={counts['unsat_opposite_rows']}, zero={counts['unsat_zero_row']}); "
        f"max canonical cycle prefix=7 vertices, SAT Q-periods={{1,2,3,5}} (Q=1,2 zero-event witnesses verified) => "
        f"Poincare T in {{1,3,5}} (ALL even T forbidden, T_max=5)."
    )


def main() -> None:
    targets = sys.argv[1:] or ["q4", "n2_tristate", "t3_full"]
    for t in targets:
        if t == "q4":
            verify_q4_bundle()
        elif t == "n2_tristate":
            verify_n2_tristate_bundle()
        elif t == "t3_full":
            verify_t3_full_bundle()
        else:
            raise SystemExit(f"Unknown bundle target: {t}")


if __name__ == "__main__":
    main()
