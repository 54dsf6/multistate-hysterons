#!/usr/bin/env python3
"""P2-C3: Exact Macroscopic Physical Observables, Perturbation Robustness, and
Multi-Cluster Ensemble Averaging Analysis for T2b (T=5), T2a (T=2), T2c (T=3),
and the 2D St. Venant Crystal-Lattice T2b Witness.

Computes in exact `fractions.Fraction` arithmetic:
  1. Full cycle-by-cycle quasistatic event traces (U*, unit, before -> after)
  2. Macroscopic total strain S(U) = sum_i s_i(U) and average strain eps(U) = S(U)/3
  3. Parent austenite fraction f_A(U) = (1/3) * sum_i I(s_i(U) == 0)
  4. Exact per-cycle hysteresis dissipation (enclosed loop work):
       Delta W_n = oint_n U dS = sum_{up events} U* - sum_{dn events} U*
  5. Subharmonic DFT power spectrum of stroboscopic S_min, f_A_min, and Delta W_n
  6. Multiplicative parameter disorder robustness around T2b and the 2D St. Venant witness
  7. Multi-cluster ensemble signal retention (synchronized vs phase-dephased clusters)

Outputs `reports/c3_macro_observables.json` for PRL figure generation and manuscript numbers.
"""
from __future__ import annotations

import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

PROJ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJ / "scripts"))
from verify_witness import verify_3state


def trace_exact_cycle_events(w: dict) -> dict:
    """Trace every single exact rational switching event over one complete minimal period T."""
    b = [Fraction(x) for x in w["b"]]
    r = [Fraction(x) for x in w["r"]]
    f = [Fraction(x) for x in w["f"]]
    C = [[Fraction(v) for v in row] for row in w["C"]]
    U_min = Fraction(w["U_min"])
    U_max = Fraction(w["U_max"])
    T = int(w["expected_period"])
    s = tuple(int(x) for x in w["initial_state"])

    def thresh_up(st, i):
        a = -r[i] if st[i] == -1 else f[i]
        return a - b[i] - sum(C[i][j] * st[j] for j in range(3))

    def thresh_dn(st, i):
        d = r[i] if st[i] == 1 else -f[i]
        return d - b[i] - sum(C[i][j] * st[j] for j in range(3))

    cycles = []
    cur_s = s
    for cyc in range(T):
        # Up-sweep from U_min to U_max
        s_lo = cur_s
        up_events = []
        st = cur_s
        cur_U = U_min
        while True:
            cands = [(thresh_up(st, i), i) for i in range(3) if st[i] < 1]
            cands.sort(key=lambda t: t[0])
            if not cands or cands[0][0] >= U_max:
                break
            u_star, unit = cands[0]
            nxt = list(st); nxt[unit] += 1; nxt = tuple(nxt)
            up_events.append({
                "U": float(u_star),
                "U_exact": str(u_star),
                "unit": unit,
                "from": list(st),
                "to": list(nxt),
                "S_before": sum(st),
                "S_after": sum(nxt),
                "fA_before": sum(1 for v in st if v == 0) / 3.0,
                "fA_after": sum(1 for v in nxt if v == 0) / 3.0,
            })
            st = nxt
            cur_U = u_star
        s_hi = st

        # Down-sweep from U_max to U_min
        dn_events = []
        cur_U = U_max
        while True:
            cands = [(thresh_dn(st, i), i) for i in range(3) if st[i] > -1]
            cands.sort(key=lambda t: t[0], reverse=True)
            if not cands or cands[0][0] <= U_min:
                break
            u_star, unit = cands[0]
            nxt = list(st); nxt[unit] -= 1; nxt = tuple(nxt)
            dn_events.append({
                "U": float(u_star),
                "U_exact": str(u_star),
                "unit": unit,
                "from": list(st),
                "to": list(nxt),
                "S_before": sum(st),
                "S_after": sum(nxt),
                "fA_before": sum(1 for v in st if v == 0) / 3.0,
                "fA_after": sum(1 for v in nxt if v == 0) / 3.0,
            })
            st = nxt
            cur_U = u_star
        s_end = st

        # Exact hysteresis loop dissipation: Delta W_n = oint U dS = sum(U_up) - sum(U_dn)
        # Note: if s_end != s_lo (open single-cycle loop), add boundary term?
        # Wait: exact work done by external field over cycle n is:
        #   W_n = int_{cycle n} U dS = sum_{up} U* (+1) + sum_{dn} U* (-1)
        # Note that sum_{n=1}^T W_n = oint_{full T-cycle} U dS is strictly invariant and strictly > 0!
        # Let's ALSO compute closed-area integral int_{cycle n} S dU (which equals -W_n + [U*S]_{start}^{end}!)
        W_cycle_q = sum(Fraction(e["U_exact"]) for e in up_events) - sum(Fraction(e["U_exact"]) for e in dn_events)
        # Also compute exact integral of S(U) over up and down sweeps:
        #   area_S_dU = int_{U_min}^{U_max} S_up(U) dU + int_{U_max}^{U_min} S_dn(U) dU
        #             = int_{U_min}^{U_max} (S_up(U) - S_dn(U)) dU  (note: -area_S_dU = enclosed area in (U, S) plane!)
        int_up = Fraction(0)
        u_prev = U_min
        s_val = sum(s_lo)
        for e in up_events:
            ue = Fraction(e["U_exact"])
            int_up += s_val * (ue - u_prev)
            s_val = e["S_after"]
            u_prev = ue
        int_up += s_val * (U_max - u_prev)

        int_dn = Fraction(0)
        u_prev = U_max
        s_val = sum(s_hi)
        for e in dn_events:
            ue = Fraction(e["U_exact"])
            int_dn += s_val * (u_prev - ue)  # integral from U_min to U_max of S_dn(U)
            s_val = e["S_after"]
            u_prev = ue
        int_dn += s_val * (u_prev - U_min)

        # Enclosed clockwise hysteresis loop area in (U, S) plane = int_{U_min}^{U_max} (S_dn(U) - S_up(U)) dU
        loop_area_q = int_dn - int_up
        # Check thermodynamic identity: loop_area_q = W_cycle_q - U_min * (S(s_end) - S(s_lo))!
        assert loop_area_q == W_cycle_q - U_min * (sum(s_end) - sum(s_lo))

        # Cycle-averaged austenite fraction over [U_min, U_max] (up + down):
        def avg_fA(s_start_c, evs, u_a, u_b, is_up):
            tot = Fraction(0)
            uprev = u_a
            fA_cur = Fraction(sum(1 for v in s_start_c if v == 0), 3)
            for e in evs:
                ue = Fraction(e["U_exact"])
                tot += fA_cur * (ue - uprev if is_up else uprev - ue)
                fA_cur = Fraction(sum(1 for v in e["to"] if v == 0), 3)
                uprev = ue
            tot += fA_cur * (u_b - uprev if is_up else uprev - u_b)
            return tot / (U_max - U_min)

        fA_up_avg = avg_fA(s_lo, up_events, U_min, U_max, True)
        fA_dn_avg = avg_fA(s_hi, dn_events, U_max, U_min, False)
        fA_cyc_avg = (fA_up_avg + fA_dn_avg) / 2

        cycles.append({
            "cycle_index": cyc + 1,
            "s_lo": list(s_lo),
            "s_hi": list(s_hi),
            "s_next": list(s_end),
            "S_lo": sum(s_lo),
            "S_hi": sum(s_hi),
            "fA_lo": sum(1 for v in s_lo if v == 0) / 3.0,
            "fA_hi": sum(1 for v in s_hi if v == 0) / 3.0,
            "fA_cycle_avg": float(fA_cyc_avg),
            "fA_cycle_avg_exact": str(fA_cyc_avg),
            "W_work_exact": str(W_cycle_q),
            "W_work": float(W_cycle_q),
            "loop_area_SdU_exact": str(loop_area_q),
            "loop_area_SdU": float(loop_area_q),
            "up_events": up_events,
            "dn_events": dn_events,
        })
        cur_s = s_end

    assert cur_s == s, f"Did not return to initial state after T={T} cycles!"
    tot_W = sum(Fraction(c["W_work_exact"]) for c in cycles)
    tot_area = sum(Fraction(c["loop_area_SdU_exact"]) for c in cycles)
    assert tot_W == tot_area and tot_W > 0

    def minimal_period(seq):
        n = len(seq)
        for d in range(1, n + 1):
            if n % d == 0 and all(seq[i] == seq[i % d] for i in range(n)):
                return d
        return n

    S_lo_seq = [c["S_lo"] for c in cycles]
    fA_avg_seq = [c["fA_cycle_avg_exact"] for c in cycles]
    W_seq = [c["W_work_exact"] for c in cycles]
    area_seq = [c["loop_area_SdU_exact"] for c in cycles]

    return {
        "id": w["id"],
        "period": T,
        "U_min": float(U_min),
        "U_max": float(U_max),
        "total_work_T_cycles_exact": str(tot_W),
        "mean_dissipation_per_cycle": float(tot_W / T),
        "minimal_periods": {
            "S_lo": minimal_period(S_lo_seq),
            "fA_cycle_avg": minimal_period(fA_avg_seq),
            "W_work": minimal_period(W_seq),
            "loop_area_SdU": minimal_period(area_seq),
        },
        "sequences": {
            "S_lo": S_lo_seq,
            "S_hi": [c["S_hi"] for c in cycles],
            "fA_cycle_avg": [c["fA_cycle_avg"] for c in cycles],
            "W_work": [c["W_work"] for c in cycles],
            "loop_area_SdU": [c["loop_area_SdU"] for c in cycles],
        },
        "cycles": cycles,
    }


def perturbation_robustness_curve(w: dict, sigmas=(0.005, 0.01, 0.02, 0.03, 0.04, 0.05, 0.07, 0.10, 0.12, 0.15), n_trials=2000, seed=2026):
    """Measure probability that multiplicative Gaussian disorder (1 + N(0, sigma^2)) on ALL
    parameters (r, f, C_off, U0) preserves exact avalanche-free period T=5 (keeping C=C^T, b=0)."""
    rng = np.random.default_rng(seed)
    r0 = np.array(w["r"], dtype=np.float64)
    f0 = np.array(w["f"], dtype=np.float64)
    c0 = np.array([w["C"][0][1], w["C"][0][2], w["C"][1][2]], dtype=np.float64)
    U0_base = float(w["U_max"])
    s0 = tuple(int(x) for x in w["initial_state"])
    T = int(w["expected_period"])

    def sim_up_af(s_start, r, f, c, U0):
        s = list(s_start)
        C = ((0.0, c[0], c[1]), (c[0], 0.0, c[2]), (c[1], c[2], 0.0))
        def stable(st, U):
            for i in range(3):
                h = U + C[i][0]*st[0] + C[i][1]*st[1] + C[i][2]*st[2]
                if st[i] == -1 and h >= -r[i]: return False
                if st[i] == 0 and (h <= -f[i] or h >= f[i]): return False
                if st[i] == 1 and h <= r[i]: return False
            return True
        if not stable(s, -U0):
            return None
        cur_U = -U0
        for _ in range(7):
            cands = []
            for i in range(3):
                if s[i] < 1:
                    a = -r[i] if s[i] == -1 else f[i]
                    u_th = a - (C[i][0]*s[0] + C[i][1]*s[1] + C[i][2]*s[2])
                    cands.append((u_th, i))
            cands.sort()
            if not cands or cands[0][0] >= U0:
                return tuple(s) if stable(s, U0) else None
            if cands[0][0] <= cur_U:
                return None
            if len(cands) > 1 and cands[1][0] - cands[0][0] <= 1e-12:
                return None
            cur_U, u = cands[0]
            s[u] += 1
            if not stable(s, cur_U):
                return None
        return None

    curve = []
    for sig in sigmas:
        ok_cnt = 0
        for _ in range(n_trials):
            r = r0 * (1.0 + rng.normal(0.0, sig, 3))
            f = f0 * (1.0 + rng.normal(0.0, sig, 3))
            c = c0 * (1.0 + rng.normal(0.0, sig, 3))
            U0 = U0_base * (1.0 + rng.normal(0.0, sig))
            if U0 <= 0 or np.any(r <= 0) or np.any(r >= f):
                continue
            # Check Q-orbit of length T from s0 (since b=0, P=Q^2, odd T => Q-period T iff P-period T)
            cur = s0
            seen = []
            valid = True
            for _ in range(T):
                seen.append(cur)
                end = sim_up_af(cur, r, f, c, U0)
                if end is None:
                    valid = False
                    break
                cur = (-end[0], -end[1], -end[2])
            if valid and cur == s0 and len(set(seen)) == T:
                ok_cnt += 1
        curve.append({"sigma": sig, "survival_prob": ok_cnt / n_trials})
    return curve


def ensemble_averaging_analysis(seq_T5: list[float], Ms=(1, 3, 10, 30, 100, 300, 1000), n_rep=2000, seed=7):
    """Compare subharmonic (f = f0/5) Fourier amplitude of an ensemble of M independent T=5
    clusters under:
      (a) Synchronized / field-poled initialization (all clusters share phase 0 -> amplitude = A_1)
      (b) Partially biased initialization (bias p_sync = 0.25 toward phase 0, rest uniform)
      (c) Uniformly dephased random initial phases (amplitude scales as A_1 / sqrt(M))."""
    rng = np.random.default_rng(seed)
    x = np.array(seq_T5, dtype=np.float64)
    T = len(x)
    # Single-cluster fundamental subharmonic DFT amplitude at k=1 (f = f0/5)
    fft1 = np.abs(np.fft.rfft(x))[1] / T
    # Exact analytical RMS of |1/M sum_{m=1}^M e^{i 2 pi phi_m / 5}| is 1/sqrt(M) for uniform phases!
    out = {"single_cluster_f_over_5_amp": float(fft1), "rows": []}
    for M in Ms:
        # Monte Carlo RMS amplitude for uniform random phases & 25% polarized
        phases_u = rng.integers(0, T, size=(n_rep, M))
        z_u = np.mean(np.exp(2j * np.pi * phases_u / T), axis=1)
        rms_u = float(np.sqrt(np.mean(np.abs(z_u) ** 2)) * fft1)

        # 25% polarized toward phase 0
        mask = rng.random((n_rep, M)) < 0.25
        phases_p = np.where(mask, 0, phases_u)
        z_p = np.mean(np.exp(2j * np.pi * phases_p / T), axis=1)
        rms_p = float(np.sqrt(np.mean(np.abs(z_p) ** 2)) * fft1)

        out["rows"].append({
            "M": M,
            "sync_amp": float(fft1),
            "partial_25pct_amp": rms_p,
            "dephased_rms_amp": rms_u,
            "dephased_theory_amp": float(fft1 / np.sqrt(M)),
        })
    return out


def main():
    t0 = time.time()
    names = [
        "n3_superelastic_b0_symmetric_t5_robust.json",
        "n3_superelastic_b0_st_venant_2d_lattice_t5_robust.json",
        "n3_ferroelastic_bnonzero_symdrive_t2_robust.json",
        "n3_ferroelastic_b0_symmetric_t3_robust.json",
    ]
    traces = {}
    for name in names:
        w = json.loads((PROJ / "witnesses" / name).read_text())
        verify_3state(w, verbose=False)
        tr = trace_exact_cycle_events(w)
        traces[w["id"]] = tr
        print(f"=== {w['id']} (T={tr['period']}) ===")
        print(f"  S_lo seq:         {tr['sequences']['S_lo']}  (min period={tr['minimal_periods']['S_lo']})")
        print(f"  fA_avg seq:       {[round(v, 4) for v in tr['sequences']['fA_cycle_avg']]}  (min period={tr['minimal_periods']['fA_cycle_avg']})")
        print(f"  W_work seq:       {tr['sequences']['W_work']}  (min period={tr['minimal_periods']['W_work']})")
        print(f"  loop_area_SdU:    {tr['sequences']['loop_area_SdU']}  (min period={tr['minimal_periods']['loop_area_SdU']})")
        print(f"  Total T-cycle W = {tr['total_work_T_cycles_exact']} (mean/cycle = {tr['mean_dissipation_per_cycle']:.4f})")

    w_t2b = json.loads((PROJ / "witnesses" / "n3_superelastic_b0_symmetric_t5_robust.json").read_text())
    w_lat = json.loads((PROJ / "witnesses" / "n3_superelastic_b0_st_venant_2d_lattice_t5_robust.json").read_text())
    rob_t2b = perturbation_robustness_curve(w_t2b, n_trials=2000, seed=2026)
    rob_lat = perturbation_robustness_curve(w_lat, n_trials=2000, seed=2027)
    ens_t2b = ensemble_averaging_analysis(traces[w_t2b["id"]]["sequences"]["loop_area_SdU"])

    print("\n=== Perturbation Robustness (T2b vs 2D St. Venant Lattice T2b) ===")
    for r1, r2 in zip(rob_t2b, rob_lat):
        print(f"  sigma={r1['sigma']*100:4.1f}%: T2b P(T=5)={r1['survival_prob']*100:5.1f}% | 2D Lattice P(T=5)={r2['survival_prob']*100:5.1f}%")

    report = {
        "traces": traces,
        "robustness_t2b": rob_t2b,
        "robustness_st_venant_2d": rob_lat,
        "ensemble_analysis_loop_area": ens_t2b,
        "elapsed_sec": round(time.time() - t0, 2),
    }
    out = PROJ / "reports" / "c3_macro_observables.json"
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"\nSaved {out.relative_to(PROJ)} in {time.time()-t0:.2f}s.")


if __name__ == "__main__":
    main()
