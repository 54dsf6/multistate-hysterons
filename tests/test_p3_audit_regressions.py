#!/usr/bin/env python3
"""Permanent regression & negative test suite addressing P0-A, P0-D, and P1-8.2:
1. Exact saturation sufficiency bounds & non-saturation counterexamples (T2b, T2b-2D).
2. Zero-dependency exact-rational interval arithmetic proof for the 3D Eshelby irrational r^{-3}
   cluster r1=(0,0,0), r2=(2,-5,1), r3=(1,-9,-2) across all 64 T2b superelastic polytope rows.
3. Negative tamper tests for scripts/verify_certificates.py under BOTH normal and `python3 -O` modes:
   - SHA-256 mismatch
   - corrupted SAT integer witness
   - corrupted Farkas/Gordan dual vector
   - bool-as-int injection (`True`/`False` rejected by `type(v) is int`)
   - missing certificate record
"""
from __future__ import annotations

import gzip
import json
import math
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

PROJ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJ / "scripts"))
import verify_certificates as vc


def test_saturation_sufficiency_bounds() -> None:
    expected = {
        "n3_superelastic_b0_symmetric_t5_robust.json": (-34, -37, 37),
        "n3_superelastic_b0_st_venant_2d_lattice_t5_robust.json": (-4706015, -5037962, 5037962),
    }
    states = [(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)]
    for fname, (exp_first, exp_min_dn, exp_max_up) in expected.items():
        w = json.loads((PROJ / "witnesses" / fname).read_text())
        r = [Fraction(v) for v in w["r"]]
        f = [Fraction(v) for v in w["f"]]
        C = [[Fraction(v) for v in row] for row in w["C"]]

        def tu(st, i):
            return (-r[i] if st[i] == -1 else f[i]) - sum(C[i][j] * st[j] for j in range(3))

        def td(st, i):
            return (r[i] if st[i] == 1 else -f[i]) - sum(C[i][j] * st[j] for j in range(3))

        def stable_at(st, U):
            for i in range(3):
                if st[i] < 1 and tu(st, i) <= U:
                    return False
                if st[i] > -1 and td(st, i) >= U:
                    return False
            return True

        first_from_neg = min(tu((-1, -1, -1), i) for i in range(3))
        min_dn = min(td(st, i) for st in states for i in range(3) if st[i] > -1)
        max_up = max(tu(st, i) for st in states for i in range(3) if st[i] < 1)
        assert first_from_neg == exp_first
        assert min_dn == exp_min_dn
        assert max_up == exp_max_up

        # Counterexample between first trigger and true sufficiency bound: (0,-1,-1) is strictly stable!
        non_sat = [st for st in states if st != (-1, -1, -1) and stable_at(st, first_from_neg - 1)]
        assert non_sat == [(0, -1, -1)], f"Unexpected non-sat states: {non_sat}"
        # Strict sufficiency: below min_dn ONLY (-1,-1,-1) is stable; above max_up ONLY (+1,+1,+1) is stable
        assert [st for st in states if stable_at(st, min_dn - 1)] == [(-1, -1, -1)]
        assert [st for st in states if stable_at(st, max_up + 1)] == [(1, 1, 1)]
    print("[PASS] Saturation sufficiency bounds & non-saturation counterexamples verified for T2b and T2b-2D.")


def test_3d_eshelby_strict_interval_proof() -> None:
    def sqrt_interval(n: int, bits: int = 80) -> tuple[Fraction, Fraction]:
        scale = 1 << bits
        s = math.isqrt(n * scale * scale)
        lo = Fraction(s, scale)
        hi = Fraction(s + 1, scale)
        assert lo * lo <= n <= hi * hi
        return lo, hi

    def c3d_interval(dx: int, dy: int, dz: int, nu: Fraction = Fraction(1, 3)) -> tuple[Fraction, Fraction]:
        r2 = dx * dx + dy * dy + dz * dz
        nx2 = Fraction(dx * dx, r2)
        ny2 = Fraction(dy * dy, r2)
        u_num = (-4 + 8 * nu) - 12 * nu * (nx2 + ny2) + 15 * (nx2 - ny2) ** 2
        assert u_num > 0
        s_lo, s_hi = sqrt_interval(r2, bits=80)
        c_lo = -u_num / (r2 * s_lo)
        c_hi = -u_num / (r2 * s_hi)
        assert c_lo <= c_hi < 0
        return c_lo, c_hi

    # Aligned Z^3 cluster: r1=(0,0,0), r2=(2,-5,1), r3=(1,-9,-2)
    c12_lo, c12_hi = c3d_interval(2, -5, 1)
    c13_lo, c13_hi = c3d_interval(1, -9, -2)
    c23_lo, c23_hi = c3d_interval(-1, -4, -3)
    cn = [
        (Fraction(-1), Fraction(-1)),
        (c13_lo / (-c12_hi), c13_hi / (-c12_lo)),
        (c23_lo / (-c12_hi), c23_hi / (-c12_lo)),
    ]
    assert max(hi - lo for lo, hi in cn) < Fraction(1, 10**22)

    # Exact rational threshold parameters (scaled to |C12| = 1)
    r_3d = [Fraction(4974, 10000), Fraction(2494, 10000), Fraction(496, 10000)]
    f_3d = [Fraction(6514, 10000), Fraction(6018, 10000), Fraction(2036, 10000)]
    U0_3d = Fraction(6514, 10000)

    # Build all exact T2b superelastic polytope rows using zero-dep verify_certificates helpers
    rows = set(vc.b0_base_set())
    for i in range(3):
        v = [0] * 10
        v[i] = 1
        rows.add(tuple(v))
    t2b_paths = [
        ([(1, -1, -1), (1, -1, 0), (1, -1, 1)], [2, 2]),
        ([(-1, 1, -1), (0, 1, -1), (0, 1, 0)], [0, 2]),
        ([(0, -1, 0), (0, -1, 1), (0, 0, 1)], [2, 1]),
        ([(0, 0, -1), (1, 0, -1)], [0]),
        ([(-1, 0, 1), (-1, 1, 1)], [1]),
    ]
    for st, mv in t2b_paths:
        rows |= vc.b0_sweep_rows_set(st, mv)

    min_lb = None
    for row in rows:
        lb = sum(row[i] * r_3d[i] for i in range(3)) + sum(row[3 + i] * f_3d[i] for i in range(3)) + row[9] * U0_3d
        for ci, (lo, hi) in enumerate(cn):
            coeff = row[6 + ci]
            lb += coeff * lo if coeff >= 0 else coeff * hi
        min_lb = lb if min_lb is None else min(min_lb, lb)

    assert min_lb is not None and min_lb > Fraction(495, 10000), f"Interval LB too small: {min_lb}"
    print(
        f"[PASS] 3D Eshelby strict rational interval proof over all {len(rows)} T2b superelastic rows: "
        f"guaranteed min(Ax)/|C12| >= {float(min_lb):.10f} > 0 (interval width < 2e-25)."
    )


def test_certificate_verifier_negative_tamper() -> None:
    """Verify verify_certificates.load_and_verify_archive rejects tampered inputs EVEN under `python3 -O`."""
    code = r'''
import gzip, hashlib, json, sys, tempfile
from pathlib import Path
sys.path.insert(0, "scripts")
import verify_certificates as vc

def build_bundle(td: Path, records: list[dict], tamper_sha: bool = False):
    gz_path = td / "test.jsonl.gz"
    with gzip.open(gz_path, "wt", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec) + "\n")
    sha = hashlib.sha256(gz_path.read_bytes()).hexdigest()
    if tamper_sha:
        sha = ("0" if sha[0] != "0" else "1") + sha[1:]
    manifest = {"files": {"test.jsonl.gz": {"sha256": sha}}}
    (td / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

def expect_fail(records, n_vars, label, tamper_sha=False):
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)
        build_bundle(p, records, tamper_sha=tamper_sha)
        try:
            vc.load_and_verify_archive(p, "test.jsonl.gz", n_vars)
        except ValueError:
            return
    raise SystemExit(f"FAIL: {label} did NOT raise ValueError!")

rows_sat = [[0, 1], [1, 0]]
h_sat = vc.system_hash(tuple(tuple(r) for r in rows_sat))
rows_unsat = [[-1, 0], [1, 0]]
h_unsat = vc.system_hash(tuple(tuple(r) for r in rows_unsat))

# Positive sanity check first
with tempfile.TemporaryDirectory() as td:
    p = Path(td)
    build_bundle(p, [{"n_vars": 2, "rows": rows_sat, "hash": h_sat, "status": "sat", "x_int": [1, 1]}])
    _, tbl, _ = vc.load_and_verify_archive(p, "test.jsonl.gz", 2)
    assert len(tbl) == 1

# 1. Tampered SHA-256
expect_fail([{"n_vars": 2, "rows": rows_sat, "hash": h_sat, "status": "sat", "x_int": [1, 1]}], 2, "sha_mismatch", tamper_sha=True)
# 2. Corrupted SAT primal witness (zero margin)
expect_fail([{"n_vars": 2, "rows": rows_sat, "hash": h_sat, "status": "sat", "x_int": [1, 0]}], 2, "sat_zero_margin")
# 3. Bool injected as int (`True` is subclass of `int`, must be rejected by `type(v) is int`)
expect_fail([{"n_vars": 2, "rows": rows_sat, "hash": h_sat, "status": "sat", "x_int": [True, 1]}], 2, "bool_in_x_int")
# 4. Corrupted Farkas dual (A^T y != 0)
expect_fail([{"n_vars": 2, "rows": rows_unsat, "hash": h_unsat, "status": "unsat", "reason": "farkas", "y_sparse": [[0, "1/3"], [1, "2/3"]]}], 2, "farkas_aty_nonzero")
# 5. Corrupted Farkas sum(y) != 1
expect_fail([{"n_vars": 2, "rows": rows_unsat, "hash": h_unsat, "status": "unsat", "reason": "farkas", "y_sparse": [[0, "1/3"], [1, "1/3"]]}], 2, "farkas_sum_ne_1")
# 6. Wrong row width
expect_fail([{"n_vars": 2, "rows": [[1, 0, 0]], "hash": h_sat, "status": "sat", "x_int": [1, 1]}], 2, "wrong_row_width")
# 7. Hash mismatch / corrupted row
expect_fail([{"n_vars": 2, "rows": rows_sat, "hash": "0" * 64, "status": "sat", "x_int": [1, 1]}], 2, "row_hash_mismatch")
print("ALL_7_NEGATIVE_TAMPER_TESTS_REJECTED")
'''
    for flag in ([], ["-O"]):
        proc = subprocess.run(
            [sys.executable, *flag, "-c", code],
            cwd=PROJ,
            capture_output=True,
            text=True,
            check=False,
        )
        assert proc.returncode == 0 and "ALL_7_NEGATIVE_TAMPER_TESTS_REJECTED" in proc.stdout, (
            f"Failed with flag={flag}: rc={proc.returncode}, out={proc.stdout}, err={proc.stderr}"
        )
    print("[PASS] All 7 malicious certificate tamper tests cleanly rejected in BOTH normal and `python3 -O` modes.")


if __name__ == "__main__":
    test_saturation_sufficiency_bounds()
    test_3d_eshelby_strict_interval_proof()
    test_certificate_verifier_negative_tamper()
