#!/usr/bin/env python3
"""Independent zero-dependency exact-rational (fractions.Fraction) witness verifier.

Strictly implements MODEL_SPEC.md Section 4.2 positive-margin acceptance rules for:
  - ferroelastic_3state (including superelastic_3state and zero_bias subclasses)
  - binary (including strict_symmetric and weighted_reciprocal C = D^{-1} J)

Usage:
  python3 scripts/verify_witness.py witnesses/*.json
"""
import json
import sys
from fractions import Fraction
from pathlib import Path


def frac(x):
    return Fraction(x) if not isinstance(x, str) else Fraction(x)


def verify_coupling(C, coupling_class, weights=None):
    N = len(C)
    for i in range(N):
        if C[i][i] != 0:
            raise AssertionError(f"Diagonal C[{i}][{i}] = {C[i][i]} != 0")
    if coupling_class == "strict_symmetric":
        for i in range(N):
            for j in range(N):
                if C[i][j] != C[j][i]:
                    raise AssertionError(f"Not strictly symmetric: C[{i}][{j}]={C[i][j]} != {C[j][i]}")
    elif coupling_class == "weighted_reciprocal":
        if weights is None or len(weights) != N:
            raise AssertionError("weighted_reciprocal requires positive diagonal weights alpha")
        D = [frac(a) for a in weights]
        for i, a in enumerate(D):
            if a <= 0:
                raise AssertionError(f"Weight alpha[{i}] = {a} <= 0")
        for i in range(N):
            for j in range(N):
                if D[i] * C[i][j] != D[j] * C[j][i]:
                    raise AssertionError(
                        f"Not D-symmetrizable: D[{i}]*C[{i}][{j}]={D[i]*C[i][j]} != D[{j}]*C[{j}][{i}]={D[j]*C[j][i]}"
                    )
    elif coupling_class == "non_reciprocal":
        pass
    else:
        raise AssertionError(f"Unknown coupling_class: {coupling_class}")


def verify_3state(w, verbose=True):
    N = len(w["b"])
    b = [frac(x) for x in w["b"]]
    r = [frac(x) for x in w["r"]]
    f = [frac(x) for x in w["f"]]
    C = [[frac(x) for x in row] for row in w["C"]]
    U_min = frac(w["U_min"])
    U_max = frac(w["U_max"])
    s_init = tuple(int(x) for x in w["initial_state"])
    expected_T = int(w["expected_period"])

    verify_coupling(C, w["coupling_class"], w.get("weights"))
    assert U_min < U_max, "U_min must be < U_max"
    for i in range(N):
        assert -f[i] < r[i] < f[i], f"Unit {i}: violated -f < r < f ({-f[i]}, {r[i]}, {f[i]})"
        if w.get("subclass") == "superelastic_3state":
            assert r[i] > 0, f"Superelastic subclass requires r[{i}] > 0, got {r[i]}"
    if w.get("zero_bias", False):
        assert all(x == 0 for x in b), f"zero_bias flag set but b={b}"
    if w.get("symmetric_drive", False):
        assert U_min == -U_max, f"symmetric_drive flag set but [{U_min}, {U_max}]"

    def margins(s, U):
        ms = []
        for i in range(N):
            off = b[i] + sum(C[i][j] * s[j] for j in range(N))
            if s[i] == -1:
                ms.append(((-r[i] - off) - U, f"h{i+1}:-1->0"))
            elif s[i] == 1:
                ms.append((U - (r[i] - off), f"h{i+1}:+1->0"))
            elif s[i] == 0:
                ms.append(((f[i] - off) - U, f"h{i+1}:0->+1"))
                ms.append((U - (-f[i] - off), f"h{i+1}:0->-1"))
            else:
                raise AssertionError(f"Invalid 3-state value {s[i]}")
        return ms

    def half_sweep(s_start, U_start, U_end, direction):
        s = list(s_start)
        U = U_start
        ep_m, ep_desc = min(margins(s, U), key=lambda x: x[0])
        assert ep_m > 0, f"Start endpoint unstable: s={tuple(s)} at U={U}, min_margin={ep_m} ({ep_desc})"
        events = []
        min_stab = ep_m
        min_gap = None
        while True:
            cands = []
            for i in range(N):
                off = b[i] + sum(C[i][j] * s[j] for j in range(N))
                if direction == +1:
                    if s[i] == -1: cands.append((-r[i] - off, i, 0))
                    elif s[i] == 0: cands.append((f[i] - off, i, 1))
                else:
                    if s[i] == 1: cands.append((r[i] - off, i, 0))
                    elif s[i] == 0: cands.append((-f[i] - off, i, -1))
            if not cands:
                break
            if direction == +1:
                cands.sort(key=lambda x: x[0])
                U_next, bi, bt = cands[0]
                if U_next >= U_end:
                    gap = U_next - U_end
                    assert gap > 0, f"Candidate threshold equals U_max={U_end}"
                    min_gap = gap if min_gap is None else min(min_gap, gap)
                    break
                assert U_next > U, f"Non-monotone threshold {U_next} <= {U}"
                if len(cands) > 1:
                    gap = cands[1][0] - U_next
                    assert gap > 0, f"Degenerate trigger tie at U={U_next}"
                    min_gap = gap if min_gap is None else min(min_gap, gap)
                min_gap = (U_end - U_next) if min_gap is None else min(min_gap, U_end - U_next)
            else:
                cands.sort(key=lambda x: x[0], reverse=True)
                U_next, bi, bt = cands[0]
                if U_next <= U_end:
                    gap = U_end - U_next
                    assert gap > 0, f"Candidate threshold equals U_min={U_end}"
                    min_gap = gap if min_gap is None else min(min_gap, gap)
                    break
                assert U_next < U, f"Non-monotone threshold {U_next} >= {U}"
                if len(cands) > 1:
                    gap = U_next - cands[1][0]
                    assert gap > 0, f"Degenerate trigger tie at U={U_next}"
                    min_gap = gap if min_gap is None else min(min_gap, gap)
                min_gap = (U_next - U_end) if min_gap is None else min(min_gap, U_next - U_end)

            U = U_next
            ov = s[bi]
            s[bi] = bt
            pm, pdesc = min(margins(s, U), key=lambda x: x[0])
            assert pm > 0, f"Non-positive post-event margin at U={U}, s={tuple(s)}: {pm} ({pdesc})"
            min_stab = min(min_stab, pm)
            events.append({"U": str(U), "unit": bi + 1, "from": ov, "to": bt, "state": list(s), "min_margin": str(pm)})

        end_m, end_desc = min(margins(s, U_end), key=lambda x: x[0])
        assert end_m > 0, f"End endpoint unstable: s={tuple(s)} at U={U_end}, min_margin={end_m} ({end_desc})"
        min_stab = min(min_stab, end_m)
        return tuple(s), events, min_stab, min_gap, end_m

    return _run_cycle_check(s_init, expected_T, U_min, U_max, half_sweep, verbose)


def verify_binary(w, verbose=True):
    N = len(w["u_minus"])
    um = [frac(x) for x in w["u_minus"]]
    up = [frac(x) for x in w["u_plus"]]
    C = [[frac(x) for x in row] for row in w["C"]]
    U_min = frac(w["U_min"])
    U_max = frac(w["U_max"])
    s_init = tuple(int(x) for x in w["initial_state"])
    expected_T = int(w["expected_period"])

    verify_coupling(C, w["coupling_class"], w.get("weights"))
    assert U_min < U_max, "U_min must be < U_max"
    for i in range(N):
        assert um[i] < up[i], f"Unit {i}: u_minus >= u_plus"

    def margins(s, U):
        ms = []
        for i in range(N):
            cs = sum(C[i][j] * s[j] for j in range(N))
            if s[i] == 0:
                ms.append(((up[i] - cs) - U, f"h{i+1}:0->1"))
            elif s[i] == 1:
                ms.append((U - (um[i] - cs), f"h{i+1}:1->0"))
            else:
                raise AssertionError(f"Invalid binary state {s[i]}")
        return ms

    def half_sweep(s_start, U_start, U_end, direction):
        s = list(s_start)
        U = U_start
        ep_m, ep_desc = min(margins(s, U), key=lambda x: x[0])
        assert ep_m > 0, f"Start endpoint unstable: s={tuple(s)} at U={U}, min_margin={ep_m} ({ep_desc})"
        events = []
        min_stab = ep_m
        min_gap = None
        while True:
            cands = []
            for i in range(N):
                cs = sum(C[i][j] * s[j] for j in range(N))
                if direction == +1 and s[i] == 0:
                    cands.append((up[i] - cs, i, 1))
                elif direction == -1 and s[i] == 1:
                    cands.append((um[i] - cs, i, 0))
            if not cands:
                break
            if direction == +1:
                cands.sort(key=lambda x: x[0])
                U_next, bi, bt = cands[0]
                if U_next >= U_end:
                    gap = U_next - U_end
                    assert gap > 0, f"Candidate threshold equals U_max={U_end}"
                    min_gap = gap if min_gap is None else min(min_gap, gap)
                    break
                assert U_next > U, f"Non-monotone threshold {U_next} <= {U}"
                if len(cands) > 1:
                    gap = cands[1][0] - U_next
                    assert gap > 0, f"Degenerate trigger tie at U={U_next}"
                    min_gap = gap if min_gap is None else min(min_gap, gap)
                min_gap = (U_end - U_next) if min_gap is None else min(min_gap, U_end - U_next)
            else:
                cands.sort(key=lambda x: x[0], reverse=True)
                U_next, bi, bt = cands[0]
                if U_next <= U_end:
                    gap = U_end - U_next
                    assert gap > 0, f"Candidate threshold equals U_min={U_end}"
                    min_gap = gap if min_gap is None else min(min_gap, gap)
                    break
                assert U_next < U, f"Non-monotone threshold {U_next} >= {U}"
                if len(cands) > 1:
                    gap = U_next - cands[1][0]
                    assert gap > 0, f"Degenerate trigger tie at U={U_next}"
                    min_gap = gap if min_gap is None else min(min_gap, gap)
                min_gap = (U_next - U_end) if min_gap is None else min(min_gap, U_next - U_end)

            U = U_next
            ov = s[bi]
            s[bi] = bt
            pm, pdesc = min(margins(s, U), key=lambda x: x[0])
            assert pm > 0, f"Non-positive post-event margin at U={U}, s={tuple(s)}: {pm} ({pdesc})"
            min_stab = min(min_stab, pm)
            events.append({"U": str(U), "unit": bi + 1, "from": ov, "to": bt, "state": list(s), "min_margin": str(pm)})

        end_m, end_desc = min(margins(s, U_end), key=lambda x: x[0])
        assert end_m > 0, f"End endpoint unstable: s={tuple(s)} at U={U_end}, min_margin={end_m} ({end_desc})"
        min_stab = min(min_stab, end_m)
        return tuple(s), events, min_stab, min_gap, end_m

    return _run_cycle_check(s_init, expected_T, U_min, U_max, half_sweep, verbose)


def _run_cycle_check(s_init, expected_T, U_min, U_max, half_sweep, verbose):
    s = s_init
    visited = [s]
    upper_states = []
    min_stab = None
    min_gap = None
    min_ep = None
    total_events = 0

    for cyc in range(1, expected_T + 1):
        s_mid, ev_u, m1, g1, ep1 = half_sweep(s, U_min, U_max, +1)
        s_end, ev_d, m2, g2, ep2 = half_sweep(s_mid, U_max, U_min, -1)
        upper_states.append(s_mid)
        total_events += len(ev_u) + len(ev_d)
        for v in (m1, m2):
            min_stab = v if min_stab is None else min(min_stab, v)
        for v in (g1, g2):
            if v is not None:
                min_gap = v if min_gap is None else min(min_gap, v)
        for v in (ep1, ep2):
            min_ep = v if min_ep is None else min(min_ep, v)
        s = s_end
        if cyc < expected_T:
            assert s not in visited, f"Minimal period < {expected_T}: revisited {s} at cycle {cyc}"
            visited.append(s)
        else:
            assert s == visited[0], f"Orbit failed to close at cycle {expected_T}: ended at {s} != {visited[0]}"

    # Check minimal period of macroscopic total strain S = sum(s_i) at U_min and U_max
    S_lo = [sum(st) for st in visited]
    S_hi = [sum(st) for st in upper_states]

    def seq_period(seq):
        L = len(seq)
        for p in range(1, L + 1):
            if L % p == 0 and all(seq[i] == seq[i % p] for i in range(L)):
                return p
        return L

    return {
        "period": expected_T,
        "total_events": total_events,
        "min_post_event_margin": str(min_stab),
        "min_endpoint_margin": str(min_ep),
        "min_competitor_gap": str(min_gap),
        "lower_endpoint_states": [list(st) for st in visited],
        "upper_endpoint_states": [list(st) for st in upper_states],
        "macroscopic_S_min": S_lo,
        "macroscopic_S_max": S_hi,
        "macroscopic_S_period": max(seq_period(S_lo), seq_period(S_hi)),
    }


def main():
    paths = sys.argv[1:]
    if not paths:
        print("Usage: verify_witness.py <witness1.json> [...]")
        sys.exit(2)
    all_ok = True
    for p in paths:
        w = json.loads(Path(p).read_text())
        expect_fail = w.get("expect_strict_failure", False)
        try:
            if w["model"] == "ferroelastic_3state":
                res = verify_3state(w)
            elif w["model"] == "binary":
                res = verify_binary(w)
            else:
                raise AssertionError(f"Unsupported model: {w['model']}")
            if expect_fail:
                print(f"[UNEXPECTED PASS] {p}: expected strict failure!")
                all_ok = False
            else:
                print(
                    f"[PASS] {Path(p).name}: T={res['period']}, events={res['total_events']}, "
                    f"min_stab={res['min_post_event_margin']}, min_ep={res['min_endpoint_margin']}, "
                    f"min_gap={res['min_competitor_gap']}, macro_S_T={res['macroscopic_S_period']}"
                )
        except AssertionError as e:
            if expect_fail:
                print(f"[EXPECTED REJECT] {Path(p).name}: correctly rejected ({e})")
            else:
                print(f"[FAIL] {Path(p).name}: {e}")
                all_ok = False
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
