#!/usr/bin/env python3
"""Generate 4 publication-grade PRL double-column figures (vector PDF + 300 DPI PNG)
in `figures/` from exact verified data (`reports/c2_elastic_kernel_summary.json`,
`reports/c3_macro_observables.json`, `certificates/t3_full/manifest.json`).

Polished per strict PRL production-editor visual quality audit (zero overlapping text,
zero clipped labels, aligned panel tags, readable >=6pt fonts).
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import matplotlib as mpl
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

PROJ = Path(__file__).resolve().parent.parent
FIG_DIR = PROJ / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(PROJ / "scripts"))
from analyze_elastic_kernel_c2 import check_coupling_in_polytope, load_t2b_polytope_rows

# PRL publication styling (colorblind-safe Okabe-Ito / Tol palette)
NAVY = "#1B365D"
BLUE = "#0072B2"
SKY = "#56B4E9"
TEAL = "#009E73"
AMBER = "#E69F00"
VERM = "#D55E00"
PURPLE = "#CC79A7"
SLATE = "#4A5568"
LIGHT_BG = "#F7F9FC"

mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Helvetica", "Arial"],
    "mathtext.fontset": "stixsans",
    "font.size": 8.0,
    "axes.titlesize": 8.3,
    "axes.labelsize": 8.0,
    "xtick.labelsize": 7.2,
    "ytick.labelsize": 7.2,
    "legend.fontsize": 6.8,
    "axes.linewidth": 0.75,
    "xtick.major.width": 0.7,
    "ytick.major.width": 0.7,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.05,
})


def style_ax(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def save_fig(fig, stem: str):
    fig.savefig(FIG_DIR / f"{stem}.pdf")
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=300)
    plt.close(fig)
    print(f"Saved figures/{stem}.pdf and figures/{stem}.png")


# =====================================================================
# FIGURE 1: Model, T1a 2D Quadrant-Crossing Obstruction, Threshold Map
# =====================================================================
def make_fig1():
    fig, axes = plt.subplots(1, 3, figsize=(7.5, 2.75), gridspec_kw={"width_ratios": [1.0, 1.0, 1.48]})
    plt.subplots_adjust(wspace=0.45)

    # --- Panel (a): Ordered 3-state superelastic double-flag hysteron ---
    ax = axes[0]
    style_ax(ax)
    f_val, r_val = 2.0, 0.7
    ax.plot([-3.0, -r_val], [-1, -1], color=NAVY, lw=2.0)
    ax.plot([-f_val, f_val], [0, 0], color=NAVY, lw=2.0)
    ax.plot([r_val, 3.0], [1, 1], color=NAVY, lw=2.0)
    ax.annotate("", xy=(-r_val, 0.0), xytext=(-r_val, -1.0),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4, shrinkA=1, shrinkB=2))
    ax.annotate("", xy=(f_val, 1.0), xytext=(f_val, 0.0),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4, shrinkA=1, shrinkB=2))
    ax.annotate("", xy=(r_val, 0.0), xytext=(r_val, 1.0),
                arrowprops=dict(arrowstyle="-|>", color=VERM, lw=1.4, shrinkA=1, shrinkB=2))
    ax.annotate("", xy=(-f_val, -1.0), xytext=(-f_val, 0.0),
                arrowprops=dict(arrowstyle="-|>", color=VERM, lw=1.4, shrinkA=1, shrinkB=2))
    ax.set_xticks([-f_val, -r_val, 0, r_val, f_val])
    ax.set_xticklabels([r"$-f_i$", r"$-r_i$", "0", r"$+r_i$", r"$+f_i$"])
    ax.set_yticks([-1, 0, 1])
    ax.set_yticklabels([r"$-1$", r"$0$ (A)", r"$+1$"])
    ax.set_xlim(-3.0, 3.0)
    ax.set_ylim(-1.35, 1.38)
    ax.axvline(0, color="#CBD5E0", lw=0.7, ls="--", zorder=0)
    ax.text(-2.35, -1.24, r"M$_-$", color=NAVY, fontsize=7.0, ha="center")
    ax.text(2.35, 1.12, r"M$_+$", color=NAVY, fontsize=7.0, ha="center")
    ax.text(0.0, 0.22, r"Austenite ($r_i>0$)", color=TEAL, fontsize=6.4, ha="center", fontweight="bold",
            zorder=4, bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none", alpha=0.92))
    ax.text(2.12, 0.48, r"$\uparrow$", color=BLUE, fontsize=8.5, fontweight="bold")
    ax.text(0.92, 0.48, r"$\downarrow$", color=VERM, fontsize=8.5, fontweight="bold")
    ax.set_xlabel(r"Local field $h_i = U + b_i + \sum_j C_{ij} s_j$")
    ax.set_ylabel(r"Unit state $s_i$")
    ax.set_title("Ordered 3-state unit", pad=6)
    ax.text(-0.24, 1.06, "(a)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)

    # --- Panel (b): T1a 2D Quadrant-Crossing Obstruction ---
    ax = axes[1]
    ax.axhline(0, color=SLATE, lw=0.8)
    ax.axvline(0, color=SLATE, lw=0.8)
    ax.add_patch(patches.Rectangle((-2.4, 0.0), 2.4, 2.4, facecolor=TEAL, alpha=0.14, zorder=0))
    ax.add_patch(patches.Rectangle((0.0, -2.4), 2.4, 2.4, facecolor=TEAL, alpha=0.14, zorder=0))
    ax.add_patch(patches.Rectangle((0.0, 0.0), 2.4, 2.4, facecolor=AMBER, alpha=0.10, zorder=0))
    ax.add_patch(patches.Rectangle((-2.4, -2.4), 2.4, 2.4, facecolor=VERM, alpha=0.10, zorder=0))
    ax.annotate("", xy=(-1.35, -1.35), xytext=(1.35, 1.35),
                arrowprops=dict(arrowstyle="-|>", color=VERM, lw=1.4, ls="--"))
    ax.text(0.18, -0.34, "Forbidden\n(single-unit flip)", color=VERM, fontsize=6.1,
            ha="center", va="center", bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.88))
    ax.scatter([1.4], [1.4], color=NAVY, s=26, zorder=5)
    ax.scatter([-1.4], [-1.4], color=VERM, s=26, marker="s", zorder=5)
    ax.annotate("", xy=(1.4, -0.55), xytext=(1.4, 1.4),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, shrinkA=3, shrinkB=2))
    ax.scatter([1.4], [-0.55], color=BLUE, s=24, zorder=5)
    ax.annotate("", xy=(0.75, -1.55), xytext=(1.4, -0.55),
                arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.3, ls=":", shrinkA=3, shrinkB=2))
    ax.text(1.22, 1.88, r"$Q_{\mathrm{I}}$: $u <_{-\sigma} v$", fontsize=6.5, ha="center", fontweight="bold", color="#9C5A00")
    ax.text(-1.20, -2.06, r"$Q_{\mathrm{III}}$: $P(v)<_{-\sigma}P(u)$", fontsize=5.7, ha="center", fontweight="bold", color=VERM)
    ax.text(-1.22, 1.45, r"$Q_{\mathrm{II}}$: $v \preceq_\sigma u$" + "\n(trapped)", fontsize=6.3, ha="center", color=TEAL, fontweight="bold")
    ax.text(1.22, -1.98, r"$Q_{\mathrm{IV}}$: $u \preceq_\sigma v$" + "\n(Lemma 1)", fontsize=6.3, ha="center", color=TEAL, fontweight="bold")
    ax.set_xlim(-2.4, 2.4)
    ax.set_ylim(-2.4, 2.4)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel(r"$\Delta_1 = v_1 - u_1$")
    ax.set_ylabel(r"$\Delta_2 = -\sigma(v_2 - u_2)$")
    ax.set_title(r"$N=2$ obstruction (T1a)", pad=6)
    style_ax(ax)
    ax.text(-0.20, 1.06, "(b)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)

    # --- Panel (c): Minimal threshold comparison (Binary vs Ordered 3-State) ---
    ax = axes[2]
    style_ax(ax)
    cats = [
        "Binary\n$N=3$\nsym",
        "Binary\n$N=4$\nsym",
        "3-state\n$N=2$\nall*",
        "3-state\n$N=3$\n$b=0$",
        "3-state\n$N=3$\n$b\\neq 0$",
    ]
    tmax = [1, 3, 1, 5, 2]
    colors = [SLATE, SKY, SLATE, BLUE, TEAL]
    x = np.arange(len(cats))
    bars = ax.bar(x, tmax, width=0.56, color=colors, edgecolor=NAVY, lw=0.7)
    ax.axhline(3, color=VERM, lw=1.0, ls="--", zorder=2)
    ax.annotate(
        "Binary $N=4$\nceiling ($T_{\\max}=3$)",
        xy=(1.92, 3.0), xytext=(0.05, 4.02),
        fontsize=6.0, fontweight="bold", color=VERM,
        arrowprops=dict(arrowstyle="->", color=VERM, lw=0.8, connectionstyle="arc3,rad=-0.12"),
    )

    labels = [r"$T=1$", r"$\{1,2,3\}$", r"$T=1$", r"$\{1,3,5\}$", r"$T=2$"]
    for rect, lbl in zip(bars, labels):
        h = rect.get_height()
        ax.text(rect.get_x() + rect.get_width() / 2.0, h + 0.14, lbl,
                ha="center", va="bottom", fontsize=6.4, fontweight="bold", color=NAVY)
    ax.set_xticks(x)
    ax.set_xticklabels(cats, fontsize=6.2)
    ax.set_ylim(0, 6.6)
    ax.set_yticks([0, 1, 2, 3, 4, 5, 6])
    ax.set_ylabel(r"Achievable fundamental $T_{\max}$")
    ax.set_title("Sym. avalanche-free ceiling", pad=6)
    ax.text(-0.22, 1.06, "(c)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)
    ax.text(0.03, 0.97, "*T1a (any $q$, same-sign)\n& T1c ($q=3$, any $C$)",
            transform=ax.transAxes, ha="left", va="top", fontsize=5.9, color=SLATE,
            bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="#CBD5E0", lw=0.5, alpha=0.92))

    save_fig(fig, "fig1_model_and_nogo")


# =====================================================================
# FIGURE 2: Macroscopic Hysteresis, Austenite Fraction, Dissipation & DFT
# =====================================================================
def build_step_curve(u_start, u_end, s_start_val, events, key_after):
    us = [u_start]
    ys = [s_start_val]
    cur_y = s_start_val
    for e in events:
        us.append(e["U"])
        ys.append(cur_y)
        us.append(e["U"])
        cur_y = e[key_after]
        ys.append(cur_y)
    us.append(u_end)
    ys.append(cur_y)
    return us, ys


def make_fig2(c3_data):
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 5.2))
    plt.subplots_adjust(hspace=0.40, wspace=0.36)

    t2b = c3_data["traces"]["n3_superelastic_b0_symmetric_t5_robust"]
    t2a = c3_data["traces"]["n3_ferroelastic_bnonzero_symdrive_t2_robust"]
    cyc_colors = [BLUE, TEAL, AMBER, PURPLE, VERM]

    # --- Panel (a): 5-cycle stacked macroscopic S(U) loops for T2b ---
    ax = axes[0, 0]
    style_ax(ax)
    offset_step = 3.7
    for idx, cyc in enumerate(t2b["cycles"]):
        off = (4 - idx) * offset_step
        col = cyc_colors[idx]
        u_up, s_up = build_step_curve(t2b["U_min"], t2b["U_max"], cyc["S_lo"], cyc["up_events"], "S_after")
        u_dn, s_dn = build_step_curve(t2b["U_max"], t2b["U_min"], cyc["S_hi"], cyc["dn_events"], "S_after")
        ax.plot(u_up, [v + off for v in s_up], color=col, lw=1.45)
        ax.plot(u_dn, [v + off for v in s_dn], color=col, lw=1.45, ls="--", alpha=0.85)
        ax.fill_between(
            np.linspace(t2b["U_min"], t2b["U_max"], 200),
            np.interp(np.linspace(t2b["U_min"], t2b["U_max"], 200), u_up, [v + off for v in s_up]),
            np.interp(np.linspace(t2b["U_min"], t2b["U_max"], 200), u_dn[::-1], [v + off for v in s_dn[::-1]]),
            color=col, alpha=0.10,
        )
        ax.text(-9.8, off + cyc["S_lo"] + 0.35, f"C{idx+1}", color=col, fontsize=6.6, fontweight="bold", va="bottom")
        ax.text(9.8, off + cyc["S_hi"] + 0.25, rf"$\mathcal{{A}}_{idx+1}={int(cyc['loop_area_SdU'])}$",
                color=col, fontsize=6.3, ha="right", va="bottom",
                bbox=dict(boxstyle="round,pad=0.08", fc="white", ec="none", alpha=0.85))
    ax.set_xlim(-10.5, 10.5)
    ax.set_ylim(-1.8, 4 * offset_step + 2.5)
    ax.set_yticks([])
    ax.set_xlabel(r"Driving field $U \in [-10, +10]$")
    ax.set_ylabel(r"Total strain $S(U) = \sum s_i$ (offset)")
    ax.set_title(r"T2b ($b=0$, superelastic, $T=5$): solid $\uparrow$, dashed $\downarrow$", fontsize=7.6, pad=5)
    ax.text(-0.16, 1.05, "(a)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)

    # --- Panel (b): Cycle-by-cycle observables over 2 super-periods (n=1..10) ---
    ax = axes[0, 1]
    style_ax(ax)
    ns = np.arange(1, 11)
    fA_seq = t2b["sequences"]["fA_cycle_avg"] * 2
    area_seq = t2b["sequences"]["loop_area_SdU"] * 2

    l1 = ax.plot(ns, [v * 100 for v in fA_seq], "o-", color=TEAL, lw=1.6, ms=4.4, label=r"Austenite $\langle f_A \rangle_n$")
    ax.set_xlabel("Drive cycle index $n$")
    ax.set_ylabel(r"Cycle-avg austenite $\langle f_A \rangle_n$ (%)", color=TEAL)
    ax.tick_params(axis="y", colors=TEAL)
    ax.set_xticks(ns)
    ax.set_xlim(0.5, 10.5)
    ax.set_ylim(8, 63)
    ax.axvspan(5.5, 10.5, color="#EDF2F7", alpha=0.60, zorder=0)
    ax.text(3.0, 10.2, "Super-period 1", ha="center", va="bottom", fontsize=6.3, color=SLATE)
    ax.text(8.0, 10.2, "Super-period 2", ha="center", va="bottom", fontsize=6.3, color=SLATE)

    ax2 = ax.twinx()
    ax2.spines["top"].set_visible(False)
    l2 = ax2.plot(ns, area_seq, "s--", color=VERM, lw=1.5, ms=4.2, label=r"Loop area $\mathcal{A}_n$")
    ax2.set_ylabel(r"Hysteresis loop area $\mathcal{A}_n$", color=VERM)
    ax2.tick_params(axis="y", colors=VERM)
    ax2.set_ylim(-1.2, 19.5)

    lines = l1 + l2
    ax.legend(lines, [l.get_label() for l in lines], loc="upper center", ncol=2,
              frameon=True, framealpha=0.95, fontsize=6.3, columnspacing=0.9, handlelength=1.6)
    ax.set_title(r"Period-5 modulation ($\mathcal{A}_n$: 13:1 contrast)", fontsize=7.6, pad=5)
    ax.text(-0.19, 1.05, "(b)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)

    # --- Panel (c): Subharmonic DFT spectrum ---
    ax = axes[1, 0]
    style_ax(ax)
    N_rep = 100
    a_sig = np.tile(t2b["sequences"]["loop_area_SdU"], N_rep // 5)
    f_sig = np.tile(t2b["sequences"]["fA_cycle_avg"], N_rep // 5)
    a_sig = a_sig - np.mean(a_sig)
    f_sig = f_sig - np.mean(f_sig)
    freqs = np.fft.rfftfreq(N_rep, d=1.0)
    amp_a = np.abs(np.fft.rfft(a_sig)) / (N_rep / 2.0)
    amp_f = np.abs(np.fft.rfft(f_sig)) / (N_rep / 2.0)
    amp_a_n = amp_a / np.max(amp_a)
    amp_f_n = amp_f / np.max(amp_f)

    ax.vlines(freqs - 0.006, 0, amp_a_n, color=VERM, lw=2.2, label=r"Loop area $\mathcal{A}_n$")
    ax.vlines(freqs + 0.006, 0, amp_f_n, color=TEAL, lw=2.2, label=r"Austenite $\langle f_A \rangle_n$")
    ax.scatter([0.2 - 0.006, 0.4 - 0.006], [amp_a_n[20], amp_a_n[40]], color=VERM, s=22, zorder=4)
    ax.scatter([0.2 + 0.006, 0.4 + 0.006], [amp_f_n[20], amp_f_n[40]], color=TEAL, s=22, zorder=4)
    ax.axvline(0.5, color=SLATE, lw=0.8, ls=":")
    ax.text(0.512, 0.50, "Even $f_0/2$\nforbidden\n($b=0$)", ha="left", va="center", fontsize=6.0, color=SLATE)
    ax.text(0.20, 1.05, r"$f_0/5$", ha="center", va="bottom", fontsize=7.2, fontweight="bold", color=NAVY)
    ax.text(0.40, 1.05, r"$2f_0/5$", ha="center", va="bottom", fontsize=7.2, fontweight="bold", color=NAVY)
    ax.set_xlim(0.0, 0.65)
    ax.set_ylim(0.0, 1.38)
    ax.set_yticks([0.0, 0.25, 0.50, 0.75, 1.00])
    ax.set_xlabel(r"Normalized frequency $f / f_0$")
    ax.set_ylabel("Norm. subharmonic amplitude")
    ax.legend(loc="upper center", ncol=2, frameon=True, framealpha=0.95, fontsize=6.4, columnspacing=0.9)
    ax.set_title("Subharmonic spectral signature", fontsize=7.6, pad=5)
    ax.text(-0.18, 1.05, "(c)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)

    # --- Panel (d): Contrast with T2a (b != 0 unlocks T=2 under symmetric drive [-130,+130]) ---
    ax = axes[1, 1]
    style_ax(ax)
    t2a_cols = [BLUE, VERM]
    for idx, cyc in enumerate(t2a["cycles"]):
        col = t2a_cols[idx]
        u_up, s_up = build_step_curve(t2a["U_min"], t2a["U_max"], cyc["S_lo"], cyc["up_events"], "S_after")
        u_dn, s_dn = build_step_curve(t2a["U_max"], t2a["U_min"], cyc["S_hi"], cyc["dn_events"], "S_after")
        ax.plot(u_up, s_up, color=col, lw=1.6, label=rf"Cycle {idx+1} ($\mathcal{{A}}_{idx+1}={int(cyc['loop_area_SdU'])}$)")
        ax.plot(u_dn, s_dn, color=col, lw=1.5, ls="--", alpha=0.85)
    ax.scatter([-130, -130], [-3, -2], color=[BLUE, VERM], s=30, zorder=5)
    ax.annotate(r"$S_{\mathrm{lo}}=-3 \leftrightarrow -2$", xy=(-130, -2.5), xytext=(-98, -2.85),
                fontsize=6.8, color=NAVY, arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.8))
    ax.set_xlim(-138, 138)
    ax.set_ylim(-3.4, 1.6)
    ax.set_yticks([-3, -2, -1, 0, 1])
    ax.set_xlabel(r"Symmetric driving field $U \in [-130, +130]$")
    ax.set_ylabel(r"Total strain $S(U) = \sum s_i$")
    ax.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=6.5)
    ax.set_title(r"T2a ($b\neq 0$, sym drive): $T=2$ unlocked", fontsize=7.6, pad=5)
    ax.text(-0.19, 1.05, "(d)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)

    save_fig(fig, "fig2_t2b_macro_hysteresis")


# =====================================================================
# FIGURE 3: T3 (Full) Certified Period Spectrum & Search Extinction
# =====================================================================
def make_fig3():
    m_full = json.loads((PROJ / "certificates" / "t3_full" / "manifest.json").read_text())
    fig, axes = plt.subplots(1, 3, figsize=(7.5, 2.70), gridspec_kw={"width_ratios": [1.0, 1.20, 1.08]})
    plt.subplots_adjust(wspace=0.46)

    # --- Panel (a): Canonical simple-cycle prefix tree extinction at depth 8 ---
    ax = axes[0]
    style_ax(ax)
    depths = [2, 3, 4, 5, 6, 7, 8]
    counts = [m_full["enumeration_counts"]["feasible_prefix_nodes_by_depth"].get(str(d), 0) for d in depths]
    ax.semilogy(depths[:-1], counts[:-1], "o-", color=BLUE, lw=1.7, ms=4.8, label="Feasible prefixes")
    ax.scatter([8], [0.8], marker="x", s=45, color=VERM, lw=1.8, zorder=5, label="Extinct (0 nodes)")
    for d, c in zip(depths[:-1], counts[:-1]):
        dy = 1.32 if d != 3 else 1.25
        ax.text(d, c * dy, f"{c}", ha="center", va="bottom", fontsize=6.3, color=NAVY)
    ax.text(8.0, 1.35, "0\n(exact)", ha="center", va="bottom", fontsize=6.4, fontweight="bold", color=VERM)
    ax.axvspan(7.5, 8.5, color=VERM, alpha=0.09)
    ax.set_xlim(1.6, 8.5)
    ax.set_ylim(0.5, 13000)
    ax.set_xticks(depths)
    ax.set_xlabel("Prefix vertices $k$")
    ax.set_ylabel("LP-feasible prefixes (log)")
    ax.set_title("Exact tree extinction ($k \\geq 8$)", pad=6)
    ax.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=6.2)
    ax.text(-0.24, 1.06, "(a)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)

    # --- Panel (b): Complete certified period spectrum T in {1,3,5} + certificate count ---
    ax = axes[1]
    style_ax(ax)
    Ts = [1, 2, 3, 4, 5, 6, 7, 8]
    achievable = [1, 0, 1, 0, 1, 0, 0, 0]
    col_b = [TEAL if a else "#E2E8F0" for a in achievable]
    ec_b = [NAVY if a else VERM for a in achievable]
    bars = ax.bar(Ts, [1.0 if a else 0.16 for a in achievable], width=0.60, color=col_b, edgecolor=ec_b, lw=0.9)
    q_tags = {1: "Q=1,2", 3: "Q=3\n(148)", 5: "Q=5\n(26)"}
    for t, rect, a in zip(Ts, bars, achievable):
        if a:
            ax.text(t, 1.04, q_tags[t], ha="center", va="bottom", fontsize=6.1, color=NAVY, fontweight="bold")
        else:
            ax.text(t, 0.23, "0", ha="center", va="bottom", fontsize=6.6, color=VERM, fontweight="bold")
    ax.set_xticks(Ts)
    ax.set_xticklabels([str(t) for t in Ts[:-1]] + [r"$\geq 8$"])
    ax.set_xlim(0.22, 8.75)
    ax.set_yticks([])
    ax.set_ylim(0, 1.72)
    ax.set_xlabel(r"Minimal period $T$ ($b=0, C=C^T$)")
    ax.set_title("Exact spectrum $T \\in \\{1,3,5\\}$", pad=6)
    cert_txt = (
        "60,971 exact rational systems:\n"
        "• 20,013 SAT int primal\n"
        "• 22,627 Farkas/Gordan\n"
        "• 18,331 opposite-row"
    )
    ax.text(0.98, 0.97, cert_txt, transform=ax.transAxes, ha="right", va="top", fontsize=5.8,
            bbox=dict(boxstyle="round,pad=0.25", fc=LIGHT_BG, ec=NAVY, lw=0.6))
    ax.text(-0.18, 1.06, "(b)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)

    # --- Panel (c): 5-state Q-orbit diagram of T2b showing s_a + s_b <= 0 ---
    ax = axes[2]
    ax.axis("off")
    q_states = [
        r"$(+1,-1,-1)$",
        r"$(-1,+1,-1)$",
        r"$(0,-1,0)$",
        r"$(0,0,-1)$",
        r"$(-1,0,+1)$",
    ]
    edge_flips = [r"$s_3:\!-1\!\to\!+1$", r"$s_1,s_3$", r"$s_3,s_2$", r"$s_1:\!0\!\to\!+1$", r"$s_2:\!0\!\to\!+1$"]
    R = 1.08
    angles = [math.pi / 2 - 2 * math.pi * i / 5 for i in range(5)]
    coords = [(R * math.cos(a), R * math.sin(a)) for a in angles]
    for i in range(5):
        x0, y0 = coords[i]
        x1, y1 = coords[(i + 1) % 5]
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy)
        sx, sy = x0 + 0.31 * dx / L, y0 + 0.31 * dy / L
        ex, ey = x1 - 0.31 * dx / L, y1 - 0.31 * dy / L
        ax.annotate("", xy=(ex, ey), xytext=(sx, sy),
                    arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.35, connectionstyle="arc3,rad=0.14"))
        mx, my = 0.5 * (x0 + x1) * 1.24, 0.5 * (y0 + y1) * 1.24
        ax.text(mx, my, edge_flips[i], ha="center", va="center", fontsize=6.0, color=SLATE)
    for i, ((x0, y0), lbl) in enumerate(zip(coords, q_states)):
        ax.text(x0, y0, lbl, ha="center", va="center", fontsize=6.0, fontweight="bold", color=NAVY,
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=TEAL if i == 0 else NAVY, lw=1.0))
    ax.text(0.0, 0.02, r"$Q = -F_\uparrow$" + "\n" + r"$P = Q^2$" + "\n" + r"$s_a + s_b \leq 0$",
            ha="center", va="center", fontsize=6.6, color=NAVY, fontweight="bold")
    ax.set_xlim(-1.70, 1.70)
    ax.set_ylim(-1.48, 1.50)
    ax.set_title(r"Half-cycle $Q$-orbit", pad=6)
    ax.text(-0.16, 1.06, "(c)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)

    save_fig(fig, "fig3_t3_full_spectrum")


# =====================================================================
# FIGURE 4: 2D St. Venant Elastic Kernel Realizability & Robustness
# =====================================================================
def make_fig4(c2_data, c3_data):
    fig, axes = plt.subplots(1, 3, figsize=(7.6, 2.75), gridspec_kw={"width_ratios": [1.05, 1.15, 1.15]})
    plt.subplots_adjust(wspace=0.58)

    # --- Panel (a): 2D St. Venant real-space lobe map + exact Z^2 crystal lattice cluster ---
    ax = axes[0]
    style_ax(ax)
    for k in range(4):
        a0 = k * np.pi / 2 - np.pi / 8
        a1 = k * np.pi / 2 + np.pi / 8
        t_seg = np.linspace(a0, a1, 60)
        r_lobe = 4.9 * np.cos(4 * t_seg)
        ax.fill(np.append(r_lobe * np.cos(t_seg), 0), np.append(r_lobe * np.sin(t_seg), 0),
                color=BLUE, alpha=0.14, zorder=0)
        b0 = k * np.pi / 2 + np.pi / 8
        b1 = k * np.pi / 2 + 3 * np.pi / 8
        t_seg2 = np.linspace(b0, b1, 60)
        r_lobe2 = -4.0 * np.cos(4 * t_seg2)
        ax.fill(np.append(r_lobe2 * np.cos(t_seg2), 0), np.append(r_lobe2 * np.sin(t_seg2), 0),
                color=VERM, alpha=0.10, zorder=0)
    pts = [(0, 0), (-4, 1), (3, 1)]
    xs = [p[0] for p in pts] + [pts[0][0]]
    ys = [p[1] for p in pts] + [pts[0][1]]
    ax.plot(xs, ys, color=NAVY, lw=1.6, zorder=3)
    ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=40, color=[NAVY, BLUE, TEAL], edgecolor="white", lw=0.7, zorder=5)
    ax.text(0.0, -0.75, r"$\mathbf{r}_1=(0,0)$", ha="center", va="top", fontsize=6.3, fontweight="bold", color=NAVY)
    ax.text(-3.7, 1.65, r"$\mathbf{r}_2=(-4,1)$", ha="center", va="bottom", fontsize=6.3, fontweight="bold", color=BLUE)
    ax.text(2.8, 1.65, r"$\mathbf{r}_3=(3,1)$", ha="center", va="bottom", fontsize=6.3, fontweight="bold", color=TEAL)
    # Cleanly separated edge coupling labels (below slanted edges, above top edge)
    ax.text(-2.35, -0.18, r"$-\frac{161}{4913}$", fontsize=6.0, color=NAVY, ha="center", va="top")
    ax.text(1.85, -0.18, r"$-\frac{7}{250}$", fontsize=6.0, color=NAVY, ha="center", va="top")
    ax.text(-0.5, 1.50, r"$-\frac{1}{49}$", fontsize=6.0, color=NAVY, ha="center", va="bottom")
    ax.text(-3.4, -4.1, "AFM lobes\n($C_{ij}<0$)", fontsize=6.0, color=BLUE, ha="center")
    ax.text(3.1, -4.1, "FM twin\n($C_{ij}>0$)", fontsize=6.0, color=VERM, ha="center")
    ax.set_xlim(-5.2, 4.8)
    ax.set_ylim(-5.1, 4.4)
    ax.set_aspect("equal", adjustable="datalim")
    ax.set_xlabel(r"Lattice $x / a_0$")
    ax.set_ylabel(r"Lattice $y / a_0$")
    ax.set_title(r"2D St. Venant $\cos(4\theta)/r^2$", pad=6)
    ax.text(-0.24, 1.06, "(a)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)

    # --- Panel (b): Exact T2b coupling-ratio polytope slice (C13/C12, C23/C12) ---
    ax = axes[1]
    style_ax(ax)
    A_sup, _ = load_t2b_polytope_rows(superelastic=True)
    r13 = np.linspace(0.42, 1.55, 70)
    r23 = np.linspace(0.28, 1.08, 55)
    Z = np.zeros((len(r23), len(r13)))
    for iy, yv in enumerate(r23):
        for ix, xv in enumerate(r13):
            mg, _ = check_coupling_in_polytope(A_sup, -1.0, -xv, -yv)
            Z[iy, ix] = mg * 100.0
    Zm = np.ma.masked_where(Z <= 1e-4, Z)
    im = ax.pcolormesh(r13, r23, Zm, cmap="YlGnBu", shading="auto", vmin=0, vmax=10.5)
    cbar = plt.colorbar(im, ax=ax, fraction=0.052, pad=0.03)
    cbar.set_label("Margin (% $|C_{12}|$)", fontsize=6.4)
    cbar.ax.tick_params(labelsize=6.2)

    ax.scatter([13/14], [9/14], s=52, marker="*", color=VERM, edgecolor="white", lw=0.5, zorder=6, label="T2b witness")
    c12_2d, c13_2d, c23_2d = 161/4913, 7/250, 1/49
    ax.scatter([c13_2d / c12_2d], [c23_2d / c12_2d], s=36, marker="o", color=AMBER, edgecolor=NAVY, lw=0.8, zorder=6, label="2D St. Venant")
    c3 = sorted([abs(v) for v in c2_data["eshelby_3d_best"]["C_raw"]], reverse=True)
    ax.scatter([c3[1] / c3[0]], [c3[2] / c3[0]], s=34, marker="D", color=PURPLE, edgecolor=NAVY, lw=0.7, zorder=6, label="3D Eshelby")
    ax.set_xlim(0.42, 1.55)
    ax.set_ylim(0.28, 1.08)
    ax.set_xlabel(r"Coupling ratio $C_{13} / C_{12}$")
    ax.set_ylabel(r"Coupling ratio $C_{23} / C_{12}$")
    ax.set_title("T2b $T=5$ polytope", pad=6)
    ax.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=5.9, handletextpad=0.3)
    ax.text(-0.25, 1.06, "(b)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)

    # --- Panel (c): Disorder robustness + multi-cluster ensemble retention inset ---
    ax = axes[2]
    style_ax(ax)
    sigs = [d["sigma"] * 100 for d in c3_data["robustness_t2b"]]
    p_t2b = [d["survival_prob"] * 100 for d in c3_data["robustness_t2b"]]
    p_lat = [d["survival_prob"] * 100 for d in c3_data["robustness_st_venant_2d"]]

    ax.plot(sigs, p_t2b, "o-", color=BLUE, lw=1.6, ms=3.6, label="T2b")
    ax.plot(sigs, p_lat, "s--", color=AMBER, lw=1.5, ms=3.4, label="2D St. Venant")
    ax.set_xlim(0, 15.5)
    ax.set_ylim(-4, 106)
    ax.set_xlabel(r"Parameter disorder $\sigma$ (%)")
    ax.set_ylabel(r"Exact $T=5$ survival (%)")
    ax.set_title("Disorder & ensemble", pad=6)
    ax.legend(loc="lower left", bbox_to_anchor=(0.01, 0.01), frameon=True, framealpha=0.92,
              fontsize=5.8, handlelength=1.35, borderpad=0.25)
    ax.text(-0.24, 1.06, "(c)", transform=ax.transAxes, fontweight="bold", fontsize=9.2)

    # Inset: y-axis moved to RIGHT so nothing touches main curves at sigma=3..5%
    ins = ax.inset_axes([0.46, 0.48, 0.43, 0.46])
    ins.spines["top"].set_visible(False)
    ins.spines["left"].set_visible(False)
    ins.spines["right"].set_visible(True)
    ins.yaxis.tick_right()
    ins.yaxis.set_label_position("right")
    ens_rows = c3_data["ensemble_analysis_loop_area"]["rows"]
    Ms = [r["M"] for r in ens_rows]
    a0 = c3_data["ensemble_analysis_loop_area"]["single_cluster_f_over_5_amp"]
    ins.loglog(Ms, [r["sync_amp"] / a0 for r in ens_rows], "-", color=TEAL, lw=1.3, label="Sync")
    ins.loglog(Ms, [r["partial_25pct_amp"] / a0 for r in ens_rows], "--", color=BLUE, lw=1.2, label="25% bias")
    ins.loglog(Ms, [r["dephased_rms_amp"] / a0 for r in ens_rows], "o-", color=VERM, lw=1.1, ms=2.4, label="Dephased")
    ins.set_xlabel(r"Clusters $M$", fontsize=5.8, labelpad=1)
    ins.set_ylabel(r"$A_{f_0/5}/A_1$", fontsize=5.8, labelpad=2)
    ins.tick_params(labelsize=5.7)
    ins.legend(loc="lower left", fontsize=5.5, frameon=False, handlelength=1.1, borderpad=0.1)

    save_fig(fig, "fig4_elastic_kernel_realizability")


def main():
    c2_data = json.loads((PROJ / "reports" / "c2_elastic_kernel_summary.json").read_text())
    c3_data = json.loads((PROJ / "reports" / "c3_macro_observables.json").read_text())
    make_fig1()
    make_fig2(c3_data)
    make_fig3()
    make_fig4(c2_data, c3_data)
    print("All 4 polished PRL figures generated successfully!")


if __name__ == "__main__":
    main()
