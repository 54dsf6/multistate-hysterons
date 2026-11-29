#!/usr/bin/env python3
"""Exact LP + all-critical-U0 transition-graph search for:
  N=3, C=C^T, ZERO-MEAN inhomogeneous bias (sum(b_i)=0, b != 0),
  STRICTLY SYMMETRIC drive [-U0, +U0], avalanche-free T=2!
Tests both:
  (A) general ferroelastic (-f_i < r_i < f_i)
  (B) purely superelastic (0 < r_i < f_i)
"""
from __future__ import annotations

import json
import sys
import time
from itertools import product
from pathlib import Path

import numpy as np

PROJ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJ / "scripts"))
from verify_witness import verify_3state

ALL_S3 = list(product((-1, 0, 1), repeat=3))
S_TO_IDX = {s: i for i, s in enumerate(ALL_S3)}


def build_tgraph_3state(b, r, f, C):
    """Build exact avalanche-free transition graph (valid, lo, hi, s_up, s_dn, amb_up, amb_dn)."""
    nS = 27
    valid = [False] * nS
    lo = [-np.inf] * nS
    hi = [np.inf] * nS
    s_up = [-1] * nS
    s_dn = [-1] * nS
    amb_up = [False] * nS
    amb_dn = [False] * nS

    for idx, s in enumerate(ALL_S3):
        up_list = []
        dn_list = []
        for i in range(3):
            cs = C[i][0] * s[0] + C[i][1] * s[1] + C[i][2] * s[2] + b[i]
            if s[i] < 1:
                a_th = -r[i] if s[i] == -1 else f[i]
                up_list.append((a_th - cs, i))
            if s[i] > -1:
                d_th = r[i] if s[i] == 1 else -f[i]
                dn_list.append((d_th - cs, i))
        up_list.sort()
        dn_list.sort(reverse=True)
        u_hi = up_list[0][0] if up_list else np.inf
        u_lo = dn_list[0][0] if dn_list else -np.inf
        if u_lo < u_hi - 1e-8:
            valid[idx] = True
            lo[idx] = u_lo
            hi[idx] = u_hi
            if up_list:
                if len(up_list) > 1 and up_list[1][0] - up_list[0][0] < 1e-7:
                    amb_up[idx] = True
                else:
                    u_star, unit = up_list[0]
                    nxt = list(s); nxt[unit] += 1
                    nidx = S_TO_IDX[tuple(nxt)]
                    s_up[idx] = nidx
            if dn_list:
                if len(dn_list) > 1 and dn_list[0][0] - dn_list[1][0] < 1e-7:
                    amb_dn[idx] = True
                else:
                    u_star, unit = dn_list[0]
                    nxt = list(s); nxt[unit] -= 1
                    nidx = S_TO_IDX[tuple(nxt)]
                    s_dn[idx] = nidx

    # Mark avalanche transitions as ambiguous (only allow strictly avalanche-free transitions!)
    for idx in range(nS):
        if not valid[idx]:
            continue
        if s_up[idx] != -1 and not amb_up[idx]:
            ni = s_up[idx]
            u_star = hi[idx]
            if not valid[ni] or not (lo[ni] < u_star - 1e-7 and u_star < hi[ni] - 1e-7):
                amb_up[idx] = True
        if s_dn[idx] != -1 and not amb_dn[idx]:
            ni = s_dn[idx]
            u_star = lo[idx]
            if not valid[ni] or not (lo[ni] < u_star - 1e-7 and u_star < hi[ni] - 1e-7):
                amb_dn[idx] = True
    return valid, lo, hi, s_up, s_dn, amb_up, amb_dn


def find_sym_t2(tg):
    valid, lo, hi, s_up, s_dn, amb_up, amb_dn = tg
    nS = 27
    crits = [abs(x) for m in range(nS) if valid[m] for x in (lo[m], hi[m]) if np.isfinite(x)]
    if not crits:
        return None
    crits = np.sort(np.unique(np.round(crits, 7)))
    u0s = [0.5 * (crits[k] + crits[k + 1]) for k in range(len(crits) - 1) if crits[k + 1] - crits[k] > 1e-5]
    u0s.append(crits[-1] + 0.5)
    for U0 in u0s:
        stab = [m for m in range(nS) if valid[m] and lo[m] < -U0 - 1e-6 and -U0 < hi[m] - 1e-6]
        if len(stab) < 2:
            continue
        nxt = {}
        for m in stab:
            cur = m; ok = True; stp = 0
            while hi[cur] < U0 and s_up[cur] != -1 and stp < 8:
                if amb_up[cur]:
                    ok = False; break
                cur = s_up[cur]; stp += 1
            if not ok or not (lo[cur] < U0 - 1e-6 and U0 < hi[cur] - 1e-6):
                continue
            stp = 0
            while lo[cur] > -U0 and s_dn[cur] != -1 and stp < 8:
                if amb_dn[cur]:
                    ok = False; break
                cur = s_dn[cur]; stp += 1
            if not ok or not (lo[cur] < -U0 - 1e-6 and -U0 < hi[cur] - 1e-6):
                continue
            nxt[m] = cur
        for m, m1 in nxt.items():
            if m1 != m and nxt.get(m1) == m:
                return U0, m
    return None


def main():
    t0 = time.time()
    rng = np.random.default_rng(20261129)
    found_super = None
    found_ferro = None

    for k in range(25000):
        if found_super is not None and found_ferro is not None:
            break
        want_super = (found_super is None) and (k % 2 == 0 or found_ferro is not None)
        b = rng.uniform(-2.0, 2.0, 3)
        b = b - np.mean(b)  # EXACT zero-mean inhomogeneous random field
        f = rng.uniform(0.8, 3.0, 3)
        if want_super:
            r = rng.uniform(0.1, 0.9, 3) * f
        else:
            r = rng.uniform(-0.8, 0.9, 3) * f
        c = rng.uniform(-4.5, 0.2, 3) if k % 3 != 2 else rng.uniform(-4.0, 4.0, 3)
        C = [[0.0, float(c[0]), float(c[1])], [float(c[0]), 0.0, float(c[2])], [float(c[1]), float(c[2]), 0.0]]
        hit = find_sym_t2(build_tgraph_3state(b, r, f, C))
        if hit is None:
            continue
        U0, m0 = hit
        s0 = list(ALL_S3[m0])
        for sc in (10, 20, 50, 100, 200):
            b_i = [int(round(v * sc)) for v in b]
            b_i[2] = -(b_i[0] + b_i[1])
            if b_i == [0, 0, 0]:
                continue
            r_i = [int(round(v * sc)) for v in r]
            f_i = [int(round(v * sc)) for v in f]
            c_i = [int(round(v * sc)) for v in c]
            U0_i = int(round(U0 * sc))
            if U0_i <= 0 or any(abs(r_i[i]) >= f_i[i] for i in range(3)):
                continue
            if want_super and any(x <= 0 for x in r_i):
                continue
            is_sup = all(x > 0 for x in r_i)
            cand = {
                "id": "n3_superelastic_zeromean_b_symdrive_t2_robust" if is_sup else "n3_ferroelastic_zeromean_b_symdrive_t2_robust",
                "model": "ferroelastic_3state",
                "subclass": "superelastic_3state" if is_sup else "ferroelastic_3state",
                "coupling_class": "strict_symmetric",
                "zero_bias": False,
                "zero_mean_bias": True,
                "symmetric_drive": True,
                "notes": (
                    f"Controlled-variable witness: {'PURELY SUPERELASTIC (r_i>0)' if is_sup else 'ferroelastic'}, "
                    "ZERO-MEAN inhomogeneous random field (sum(b_i)=0, b!=0), STRICTLY SYMMETRIC drive [-U0,+U0], "
                    "C=C^T, N=3 -> avalanche-free T=2."
                ),
                "b": b_i,
                "r": r_i,
                "f": f_i,
                "C": [[0, c_i[0], c_i[1]], [c_i[0], 0, c_i[2]], [c_i[1], c_i[2], 0]],
                "U_min": -U0_i,
                "U_max": U0_i,
                "initial_state": s0,
                "expected_period": 2,
            }
            try:
                res = verify_3state(cand, verbose=False)
                if is_sup and found_super is None:
                    found_super = (cand, res)
                    out = PROJ / "witnesses" / "n3_superelastic_zeromean_b_symdrive_t2_robust.json"
                    out.write_text(json.dumps(cand, indent=2) + "\n", encoding="utf-8")
                    print(f"[PASS] FOUND PURELY SUPERELASTIC ZERO-MEAN BIAS (sum(b)=0) SYM-DRIVE T=2 at trial={k} ({time.time()-t0:.2f}s)!", flush=True)
                    print(f"  b={b_i} (sum={sum(b_i)}), r={r_i}, f={f_i}, C_off={c_i}, U0={U0_i}", flush=True)
                    print(f"  res={res}", flush=True)
                elif not is_sup and found_ferro is None:
                    found_ferro = (cand, res)
                    print(f"[PASS] FOUND FERROELASTIC ZERO-MEAN BIAS (sum(b)=0) SYM-DRIVE T=2 at trial={k} ({time.time()-t0:.2f}s)!", flush=True)
                    print(f"  b={b_i} (sum={sum(b_i)}), r={r_i}, f={f_i}, C_off={c_i}, U0={U0_i}", flush=True)
                    print(f"  res={res}", flush=True)
                break
            except AssertionError:
                pass

    print(f"Done in {time.time()-t0:.2f}s: found_super={found_super is not None}, found_ferro={found_ferro is not None}")


if __name__ == "__main__":
    main()
