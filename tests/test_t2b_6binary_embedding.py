#!/usr/bin/env python3
"""Exact integer (`fractions.Fraction`) independent verification of the 6-binary
strictly symmetric hysteron embedding of the T2b (N=3, purely superelastic, T=5) witness,
per `docs/novelty_reaudit_p1_3.md` §4.2.

Mapping: s_i = x_i + y_i - 1, legal states (x_i, y_i) in {(0,0)->-1, (1,0)->0, (1,1)->+1}.
Intra-pair coupling = 0; inter-pair block coupling K_{2i+a, 2j+b} = C_{ij} (strictly symmetric!).
Thresholds for b = 0, r_i > 0:
  a_{x,i} = -r_i + sum_j C_{ij},   d_{x,i} = -f_i + sum_j C_{ij}
  a_{y,i} = +f_i + sum_j C_{ij},   d_{y,i} = +r_i + sum_j C_{ij}
Verifies in exact Fraction arithmetic:
  - K = K^T strictly symmetric, d_m < a_m for all 6 binary units;
  - 16 elementary single-bit events over 5 cycles, 0 avalanches, unique triggers,
    strictly interior monotonic event fields, strict positive margins at every step & endpoint;
  - Illegal (0,1) pair state NEVER occurs;
  - Projected 3-state orbit matches T2b identically with minimal period T = 5!
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

PROJ = Path(__file__).resolve().parent.parent


def verify_t2b_6binary_embedding() -> None:
    w = json.loads((PROJ / "witnesses" / "n3_superelastic_b0_symmetric_t5_robust.json").read_text())
    r = [Fraction(v) for v in w["r"]]
    f = [Fraction(v) for v in w["f"]]
    C = [[Fraction(v) for v in row] for row in w["C"]]
    U_min = Fraction(w["U_min"])
    U_max = Fraction(w["U_max"])

    # Build 6x6 block-symmetric coupling matrix K (zero intra-pair)
    K = [[Fraction(0)] * 6 for _ in range(6)]
    for p in range(6):
        for q in range(6):
            if p // 2 != q // 2:
                K[p][q] = C[p // 2][q // 2]
    for p in range(6):
        assert K[p][p] == 0
        for q in range(6):
            assert K[p][q] == K[q][p]

    a = []
    d = []
    for i in range(3):
        c_sum = sum(C[i][j] for j in range(3))
        a.extend([-r[i] + c_sum, f[i] + c_sum])
        d.extend([-f[i] + c_sum, r[i] + c_sum])
    for m in range(6):
        assert d[m] < a[m]

    assert [int(v) for v in a] == [-34, -17, -24, -14, -23, -18]
    assert [int(v) for v in d] == [-37, -20, -32, -22, -26, -21]

    def thresh_up(z, m):
        return a[m] - sum(K[m][q] * z[q] for q in range(6))

    def thresh_dn(z, m):
        return d[m] - sum(K[m][q] * z[q] for q in range(6))

    def min_margin(z, U):
        ms = []
        for m in range(6):
            if z[m] == 0:
                ms.append(thresh_up(z, m) - U)
            else:
                ms.append(U - thresh_dn(z, m))
        return min(ms)

    def proj_3state(z):
        # Verify no illegal (0, 1) pair
        for i in range(3):
            assert not (z[2 * i] == 0 and z[2 * i + 1] == 1), f"Illegal (0,1) state in {z}"
        return tuple(z[2 * i] + z[2 * i + 1] - 1 for i in range(3))

    # Initial state (1, -1, -1) -> (1, 1, 0, 0, 0, 0)
    z0 = (1, 1, 0, 0, 0, 0)
    assert proj_3state(z0) == tuple(w["initial_state"])

    z = z0
    visited_z = []
    visited_s = []
    total_events = 0
    min_stab = None
    min_ep = None
    min_gap = None

    for _ in range(5):
        visited_z.append(z)
        visited_s.append(proj_3state(z))
        em_lo = min_margin(z, U_min)
        assert em_lo > 0
        min_ep = em_lo if min_ep is None else min(min_ep, em_lo)

        # Up-sweep
        cur_U = U_min
        while True:
            cands = sorted((thresh_up(z, m), m) for m in range(6) if z[m] == 0)
            if not cands or cands[0][0] > U_max:
                break
            assert cands[0][0] < U_max and cands[0][0] > cur_U
            if len(cands) > 1:
                gap = cands[1][0] - cands[0][0]
                assert gap > 0
                min_gap = gap if min_gap is None else min(min_gap, gap)
            cur_U, unit = cands[0]
            zn = list(z); zn[unit] = 1; z = tuple(zn)
            proj_3state(z)
            pm = min_margin(z, cur_U)
            assert pm > 0, f"Avalanche at U={cur_U}, z={z}, pm={pm}"
            min_stab = pm if min_stab is None else min(min_stab, pm)
            total_events += 1

        em_hi = min_margin(z, U_max)
        assert em_hi > 0
        min_ep = min(min_ep, em_hi)

        # Down-sweep
        cur_U = U_max
        while True:
            cands = sorted(((thresh_dn(z, m), m) for m in range(6) if z[m] == 1), reverse=True)
            if not cands or cands[0][0] < U_min:
                break
            assert cands[0][0] > U_min and cands[0][0] < cur_U
            if len(cands) > 1:
                gap = cands[0][0] - cands[1][0]
                assert gap > 0
                min_gap = gap if min_gap is None else min(min_gap, gap)
            cur_U, unit = cands[0]
            zn = list(z); zn[unit] = 0; z = tuple(zn)
            proj_3state(z)
            pm = min_margin(z, cur_U)
            assert pm > 0, f"Avalanche at U={cur_U}, z={z}, pm={pm}"
            min_stab = min(min_stab, pm)
            total_events += 1

    assert z == z0, f"Expected return to {z0}, got {z}"
    assert len(set(visited_z)) == 5 and len(set(visited_s)) == 5
    assert total_events == 16
    assert visited_s == [(1, -1, -1), (0, -1, 0), (-1, 0, 1), (-1, 1, -1), (0, 0, -1)]
    print(
        f"[PASS] Exact 6-binary strictly symmetric embedding of T2b verified: "
        f"T=5, events={total_events}, 0 avalanches, no illegal (0,1), "
        f"min_stab={min_stab}, min_ep={min_ep}, min_gap={min_gap}."
    )


if __name__ == "__main__":
    verify_t2b_6binary_embedding()
