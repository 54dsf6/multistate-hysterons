#!/usr/bin/env python3
"""Controlled-variable check (per docs/reaudit_T1a_v2.md §5 line 123):
1. Shift n3_tristate_symmetric_t2_robust.json to STRICTLY SYMMETRIC DRIVING [-130,+130]
   with b=[-50,-50,-70] (proving nonzero bias alone under symmetric [-U0,+U0] unlocks T=2).
2. Also search for a PURELY SUPERELASTIC (r_i > 0), zero-mean-bias or nonzero-bias,
   STRICTLY SYMMETRIC DRIVING [-U0,+U0], C=C^T, N=3, avalanche-free T=2 witness!
"""
import numpy as np
import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJ / "scripts"))
from verify_witness import verify_3state

# 1. Exact shifted ferroelastic b!=0, symmetric drive [-130, +130] T=2 witness
w_ferro_sym = {
    "id": "n3_ferroelastic_bnonzero_symdrive_t2_robust",
    "model": "ferroelastic_3state",
    "subclass": "ferroelastic_3state",
    "coupling_class": "strict_symmetric",
    "zero_bias": False,
    "symmetric_drive": True,
    "notes": "Exact field-shift of n3_tristate_symmetric_t2_robust to STRICTLY SYMMETRIC DRIVING [-130,+130], isolating nonzero bias b=[-50,-50,-70] as sufficient to unlock avalanche-free T=2 (impossible when b=0 under [-U0,+U0]).",
    "b": [-50, -50, -70],
    "r": [10, -11, 20],
    "f": [50, 30, 30],
    "C": [[0, -60, -80], [-60, 0, -80], [-80, -80, 0]],
    "U_min": -130,
    "U_max": 130,
    "initial_state": [-1, -1, -1],
    "expected_period": 2,
}
res_f = verify_3state(w_ferro_sym, verbose=False)
(PROJ / "witnesses" / "n3_ferroelastic_bnonzero_symdrive_t2_robust.json").write_text(json.dumps(w_ferro_sym, indent=2) + "\n")
print("[PASS] Saved ferroelastic b!=0 SYM-DRIVE [-130,+130] T=2:", res_f["min_post_event_margin"], res_f["macroscopic_S_period"])

# 2. Search for PURELY SUPERELASTIC (r_i > 0) + ZERO-MEAN-BIAS (sum(b)=0, purely inhomogeneous random field!)
#    + STRICTLY SYMMETRIC DRIVING [-U0,+U0] + C=C^T + N=3 avalanche-free T=2!
#    NOTE: sum(b) = 0 + symmetric drive [-U0,+U0] COMPLETELY isolates INHOMOGENEOUS random field
#          (no uniform bias shift AND no asymmetric drive center!)
try:
    from hysteron_tgraph_probe import get_tgraph_3state
except ImportError:
    print("Note: optional exploratory probe `hysteron_tgraph_probe` not installed; witness verification above succeeded.")
    sys.exit(0)

def find_sym_t2(tg):
    if tg is None: return None
    valid, lo, hi, s_up, s_dn, amb_up, amb_dn = tg
    nS = len(valid)
    crits = [abs(x) for m in range(nS) if valid[m] for x in (lo[m], hi[m]) if np.isfinite(x)]
    if not crits: return None
    crits = np.sort(np.unique(np.round(crits, 9)))
    u0s = [0.5 * (crits[k] + crits[k+1]) for k in range(len(crits) - 1) if crits[k+1] - crits[k] > 1e-6]
    u0s.append(crits[-1] + 0.5)
    for U0 in u0s:
        stab = [m for m in range(nS) if valid[m] and lo[m] < -U0 < hi[m]]
        if len(stab) < 2: continue
        nxt = {}; ok = True
        for m in stab:
            cur = m; stp = 0
            while hi[cur] < U0 and s_up[cur] != -1 and stp < nS + 2:
                if amb_up[cur]: ok = False; break
                cur = s_up[cur]; stp += 1
            if not ok or stp >= nS + 2: ok = False; break
            stp = 0
            while lo[cur] > -U0 and s_dn[cur] != -1 and stp < nS + 2:
                if amb_dn[cur]: ok = False; break
                cur = s_dn[cur]; stp += 1
            if not ok or stp >= nS + 2: ok = False; break
            nxt[m] = cur
        if not ok: continue
        for m in stab:
            vis = {}; cur = m; stp = 0
            while cur not in vis and cur in nxt:
                vis[cur] = stp; cur = nxt[cur]; stp += 1
            if cur in vis and stp - vis[cur] == 2:
                return U0, cur
    return None

rng = np.random.default_rng(20261130)
for k in range(4000):
    b = rng.uniform(-1.5, 1.5, 3)
    b = b - np.mean(b) # ZERO-MEAN INHOMOGENEOUS RANDOM FIELD (sum(b)=0)!
    r = rng.uniform(0.1, 1.5, 3)
    f = r + rng.uniform(0.1, 2.0, 3)
    A = rng.uniform(-4.0, 0.2, (3, 3))
    C = 0.5 * (A + A.T); np.fill_diagonal(C, 0.0)
    hit = find_sym_t2(get_tgraph_3state(b, r, f, C))
    if hit is None: continue
    U0, m0 = hit
    s0 = [((m0 // (3**i)) % 3) - 1 for i in range(3)]
    for sc in [10, 20, 50, 100]:
        b_i = [int(round(v * sc)) for v in b]
        b_i[2] = -(b_i[0] + b_i[1]) # exact sum(b_i) == 0!
        r_i = [int(round(v * sc)) for v in r]
        f_i = [int(round(v * sc)) for v in f]
        c_i = [int(round(C[0,1]*sc)), int(round(C[0,2]*sc)), int(round(C[1,2]*sc))]
        U0_i = int(round(U0 * sc))
        if any(x <= 0 for x in r_i): continue
        cand = {
            "id": "n3_superelastic_zeromean_randomfield_symdrive_t2_robust",
            "model": "ferroelastic_3state",
            "subclass": "superelastic_3state",
            "coupling_class": "strict_symmetric",
            "zero_bias": False,
            "zero_mean_bias": True,
            "symmetric_drive": True,
            "notes": "Controlled-variable witness: PURELY SUPERELASTIC (r_i>0), ZERO-MEAN inhomogeneous random field (sum(b_i)=0), STRICTLY SYMMETRIC DRIVING [-U0,+U0], C=C^T, N=3 -> avalanche-free T=2!",
            "b": b_i, "r": r_i, "f": f_i,
            "C": [[0, c_i[0], c_i[1]], [c_i[0], 0, c_i[2]], [c_i[1], c_i[2], 0]],
            "U_min": -U0_i, "U_max": U0_i,
            "initial_state": s0, "expected_period": 2,
        }
        try:
            res = verify_3state(cand, verbose=False)
            p = PROJ / "witnesses" / "n3_superelastic_zeromean_randomfield_symdrive_t2_robust.json"
            p.write_text(json.dumps(cand, indent=2) + "\n")
            print(f"[PASS] FOUND PURELY SUPERELASTIC ZERO-MEAN-RANDOM-FIELD (sum(b)=0) SYM-DRIVE T=2!")
            print(f"  b={b_i} (sum={sum(b_i)}), r={r_i}, f={f_i}, C_off={c_i}, U0={U0_i}")
            print(f"  {res}")
            sys.exit(0)
        except AssertionError:
            pass
print("No zero-mean superelastic sym-drive T=2 hit in 4000 trials (ferroelastic sym-drive T=2 already saved).")
