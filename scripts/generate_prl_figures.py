#!/usr/bin/env python3
"""Generate publication-grade PRL double-column figures (vector PDF + 300 DPI PNG)
in `figures/` from exact verified data (`reports/c2_elastic_kernel_summary.json`,
`reports/c3_macro_observables.json`, `certificates/t3_full/manifest.json`).

Styled for Nature Physics / Physical Review Letters editorial aesthetics:
- Crisp Arial/Helvetica sans-serif + STIXSans math typography (TrueType PDF fonttype 42)
- Cohesive colorblind-safe Okabe-Ito / Tol palette with restrained surface tints
- White marker halos, subtle background guide grids, borderless soft-tinted badges,
  true zero-baseline encoding, high-resolution polytope contour, and zero overlaps.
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

# Cohesive PRL / Nature Physics colorblind-safe palette
NAVY = "#183153"
BLUE = "#0072B2"
SKY = "#56B4E9"
TEAL = "#009E73"
AMBER = "#E69F00"
VERM = "#D55E00"
PURPLE = "#B05A8D"
SLATE = "#4A5568"
MUTED = "#64748B"
GRID_COL = "#CBD5E1"
BORDER_COL = "#CBD5E0"
CARD_BG = "#F8FAFC"

mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "stixsans",
    "font.size": 8.0,
    "axes.titlesize": 8.2,
    "axes.titleweight": "bold",
    "axes.titlecolor": NAVY,
    "axes.labelsize": 7.9,
    "axes.labelcolor": "#1E293B",
    "xtick.labelsize": 7.0,
    "ytick.labelsize": 7.0,
    "xtick.color": "#334155",
    "ytick.color": "#334155",
    "legend.fontsize": 6.6,
    "axes.edgecolor": "#475569",
    "axes.linewidth": 0.72,
    "xtick.major.width": 0.65,
    "ytick.major.width": 0.65,
    "xtick.major.size": 2.8,
    "ytick.major.size": 2.8,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.05,
})


def style_ax(ax, grid: str | None = None):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if grid in ("x", "y", "both"):
        ax.grid(True, axis=grid, color=GRID_COL, lw=0.45, ls="--", alpha=0.45, zorder=0)


def panel_tag(ax, label: str, x: float = -0.18, y: float = 1.06):
    ax.text(x, y, label, transform=ax.transAxes, fontweight="bold", fontsize=9.2, color=NAVY)


def soft_legend(ax, *args, **kwargs):
    defaults = dict(frameon=True, facecolor="white", framealpha=0.94, edgecolor=BORDER_COL, fancybox=True)
    defaults.update(kwargs)
    leg = ax.legend(*args, **defaults)
    if leg.get_frame() is not None:
        leg.get_frame().set_linewidth(0.6)
    return leg


def save_fig(fig, stem: str):
    fig.savefig(FIG_DIR / f"{stem}.pdf")
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=300)
    plt.close(fig)
    print(f"Saved figures/{stem}.pdf and figures/{stem}.png")


# =====================================================================
# FIGURE 1: Model, T1a 2D Quadrant-Crossing Obstruction, Existence Map
# =====================================================================
def make_fig1():
    # Exact full-height layout: all 3 panels share identical y0=0.19, h=0.68 (0.0 pt drift),
    # and Panel (b) width equals its exact physical height (1.618 in x 1.618 in true 1:1 square).
    fw, fh = 7.60, 2.38
    fig = plt.figure(figsize=(fw, fh))
    y0, h = 0.19, 0.68
    w_sq = h * (fh / fw)  # exact 1:1 square width in figure coordinates (~0.2129)
    ax0 = fig.add_axes([0.075, y0, 0.238, h])
    ax1 = fig.add_axes([0.385, y0, w_sq, h])
    ax2 = fig.add_axes([0.625, y0, 0.365, h])

    # --- Panel (a): Ordered 3-state superelastic double-flag hysteron ---
    ax = ax0
    style_ax(ax)
    f_val, r_val = 2.0, 0.72
    # Subtle shaded double-flag hysteresis loops
    ax.add_patch(patches.Rectangle((-f_val, -1.0), f_val - r_val, 1.0,
                                   facecolor=BLUE, edgecolor="none", alpha=0.075, zorder=0))
    ax.add_patch(patches.Rectangle((r_val, 0.0), f_val - r_val, 1.0,
                                   facecolor=BLUE, edgecolor="none", alpha=0.075, zorder=0))
    # Stable branches with crisp rounded caps
    ax.plot([-3.0, -r_val], [-1, -1], color=NAVY, lw=2.1, solid_capstyle="round", zorder=3)
    ax.plot([-f_val, f_val], [0, 0], color=NAVY, lw=2.1, solid_capstyle="round", zorder=3)
    ax.plot([r_val, 3.0], [1, 1], color=NAVY, lw=2.1, solid_capstyle="round", zorder=3)
    # Endpoint open transition dots for visual clarity
    ax.scatter([-r_val, f_val, r_val, -f_val], [-1, 0, 1, 0], s=14,
               facecolor="white", edgecolor=[BLUE, BLUE, VERM, VERM], lw=0.95, zorder=4)
    # Directional switching arrows
    for (x0, y0_a, x1, y1_a, col) in [
        (-r_val, -0.96, -r_val, -0.04, BLUE),
        (f_val, 0.04, f_val, 0.96, BLUE),
        (r_val, 0.96, r_val, 0.04, VERM),
        (-f_val, -0.04, -f_val, -0.96, VERM),
    ]:
        ax.annotate("", xy=(x1, y1_a), xytext=(x0, y0_a),
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=1.35, mutation_scale=8.5, shrinkA=0, shrinkB=0),
                    zorder=3)
    ax.set_xticks([-f_val, -r_val, 0, r_val, f_val])
    ax.set_xticklabels([r"$-f_i$", r"$-r_i$", "0", r"$+r_i$", r"$+f_i$"])
    ax.set_yticks([-1, 0, 1])
    ax.set_yticklabels([r"$-1$", r"$0$ (A)", r"$+1$"])
    ax.set_xlim(-3.0, 3.0)
    ax.set_ylim(-1.35, 1.38)
    ax.axvline(0, color=GRID_COL, lw=0.75, ls="--", zorder=0)
    ax.text(-2.38, -1.24, r"$\mathrm{M}_-$", color=NAVY, fontsize=6.9, ha="center", fontweight="bold")
    ax.text(2.38, 1.12, r"$\mathrm{M}_+$", color=NAVY, fontsize=6.9, ha="center", fontweight="bold")
    ax.text(0.0, 0.24, r"Austenite ($r_i>0$)", color=TEAL, fontsize=6.3, ha="center", fontweight="bold",
            zorder=5, bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none", alpha=0.92))
    ax.text(2.48, 0.49, r"$U\!\uparrow$", color=BLUE, fontsize=6.6, ha="center", va="center", fontweight="bold")
    ax.text(1.36, 0.49, r"$U\!\downarrow$", color=VERM, fontsize=6.6, ha="center", va="center", fontweight="bold")
    ax.set_xlabel(r"Local field $h_i = U + b_i + {\sum}_j C_{ij} s_j$")
    ax.set_ylabel(r"Unit state $s_i$")
    ax.set_title("Ordered 3-state unit", pad=6)
    panel_tag(ax, "(a)", x=-0.22, y=1.07)

    # --- Panel (b): T1a 2D Quadrant-Crossing Obstruction (full-height 1:1 square) ---
    ax = ax1
    style_ax(ax)
    ax.add_patch(patches.Rectangle((-2.45, 0.0), 2.45, 2.45, facecolor=TEAL, alpha=0.10, zorder=0))
    ax.add_patch(patches.Rectangle((0.0, -2.45), 2.45, 2.45, facecolor=TEAL, alpha=0.10, zorder=0))
    ax.add_patch(patches.Rectangle((0.0, 0.0), 2.45, 2.45, facecolor=AMBER, alpha=0.09, zorder=0))
    ax.add_patch(patches.Rectangle((-2.45, -2.45), 2.45, 2.45, facecolor=VERM, alpha=0.09, zorder=0))
    ax.axhline(0, color="#94A3B8", lw=0.75, zorder=1)
    ax.axvline(0, color="#94A3B8", lw=0.75, zorder=1)
    # Forbidden diagonal jump
    ax.annotate("", xy=(-1.34, -1.34), xytext=(1.34, 1.34),
                arrowprops=dict(arrowstyle="-|>", color=VERM, lw=1.4, ls="--", mutation_scale=9.0), zorder=3)
    ax.text(0.06, -0.06, "Forbidden\n(1-unit flip)", color=VERM, fontsize=6.1, fontweight="bold",
            ha="center", va="center", zorder=6,
            bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="#FCA5A5", lw=0.55, alpha=0.95))
    # Allowed step into Q_IV trapped by barrier
    ax.annotate("", xy=(1.44, -0.58), xytext=(1.44, 1.44),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=9.0, shrinkA=3, shrinkB=2), zorder=4)
    ax.annotate("", xy=(0.74, -1.52), xytext=(1.44, -0.58),
                arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.3, ls=":", mutation_scale=8.5, shrinkA=3, shrinkB=2), zorder=4)
    ax.scatter([1.44], [1.44], color=NAVY, edgecolor="white", lw=0.7, s=34, zorder=5)
    ax.scatter([-1.44], [-1.44], color=VERM, edgecolor="white", lw=0.7, s=32, marker="s", zorder=5)
    ax.scatter([1.44], [-0.58], color=BLUE, edgecolor="white", lw=0.7, s=30, zorder=5)
    ax.text(1.22, 1.98, r"$Q_{\mathrm{I}}$: $u\!\ll_{-\sigma}\!v$", fontsize=6.5, ha="center", fontweight="bold", color="#9A5B00")
    ax.text(-1.26, -1.96, r"$Q_{\mathrm{III}}$:" + "\n" + r"$P(v)\!\ll_{-\sigma}\!P(u)$",
            fontsize=6.1, ha="center", va="center", fontweight="bold", color=VERM, linespacing=1.14)
    ax.text(-1.24, 1.48, r"$Q_{\mathrm{II}}$: $v \preceq_\sigma u$" + "\n(trapped)",
            fontsize=6.3, ha="center", color="#047857", fontweight="bold", linespacing=1.18)
    ax.text(1.24, -1.98, r"$Q_{\mathrm{IV}}$: $u \preceq_\sigma v$" + "\n(barrier)",
            fontsize=6.3, ha="center", color="#047857", fontweight="bold", linespacing=1.18)
    ax.set_xlim(-2.45, 2.45)
    ax.set_ylim(-2.45, 2.45)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel(r"$\Delta_1 = v_1 - u_1$")
    ax.set_ylabel(r"$\Delta_2 = -\sigma(v_2 - u_2)$")
    ax.set_title(r"$N=2$ obstruction", pad=6)
    panel_tag(ax, "(b)", x=-0.20, y=1.07)

    # --- Panel (c): Nature-style soft-tinted borderless Period-Existence Matrix ---
    ax = ax2
    ax.axis("off")
    rows = [
        "Binary $N=3$ (sym)",
        "Binary $N=4$ (sym)",
        "3-state $N=2$ (all*)",
        r"3-state $N=3$ ($b=0\,\dagger$)",
        r"3-state $N=3$ ($b\neq 0$)",
    ]
    cols = ["1", "2", "3", "4", "5", r"$\geq 6$"]
    grid = [
        ["A", "F", "F", "F", "F", "F"],
        ["A", "A", "A", "F", "F", "F"],
        ["A", "F", "F", "F", "F", "F"],
        ["A", "F", "A", "F", "A", "F"],
        ["A", "A", "A", "O", "A", "O"],
    ]
    n_r, n_c = len(rows), len(cols)
    cell_style = {
        "A": ("#DCFCE7", "#047857", r"$\checkmark$"),
        "F": ("#FEE2E2", "#C2410C", r"$\times$"),
        "O": ("#FEF3C7", "#B45309", "?"),
    }
    x0_c, w_cell = 0.42, 0.095
    y_top, h_cell = 0.78, 0.130
    # Two-tier column title hierarchy
    ax.text(x0_c + n_c * w_cell / 2.0, y_top + 0.160, r"Minimal period $T$",
            ha="center", va="bottom", fontsize=6.6, fontweight="bold", color=NAVY, transform=ax.transAxes)
    ax.text(x0_c + n_c * w_cell / 2.0, y_top + 0.095, "(fundamental / avalanche-free)",
            ha="center", va="bottom", fontsize=5.7, fontweight="normal", color=MUTED, transform=ax.transAxes)
    for j, c_lbl in enumerate(cols):
        cx = x0_c + (j + 0.5) * w_cell
        ax.text(cx, y_top + 0.018, c_lbl, ha="center", va="bottom", fontsize=6.7, fontweight="bold",
                color=NAVY, transform=ax.transAxes)
    # Soft editorial highlight band behind flagship row (i == 3)
    yc3 = y_top - 4 * h_cell
    ax.add_patch(patches.FancyBboxPatch(
        (0.01, yc3 + 0.004), x0_c + n_c * w_cell - 0.004, h_cell - 0.008,
        boxstyle="round,pad=0.005,rounding_size=0.018",
        facecolor="#ECFDF5", edgecolor="#6EE7B7", lw=0.65,
        transform=ax.transAxes, clip_on=False, zorder=0,
    ))
    for i, r_lbl in enumerate(rows):
        yc = y_top - (i + 1) * h_cell
        ax.text(x0_c - 0.024, yc + h_cell * 0.5, r_lbl, ha="right", va="center", fontsize=6.2,
                color=NAVY if i == 3 else "#334155", fontweight="bold" if i == 3 else "normal",
                transform=ax.transAxes)
        for j in range(n_c):
            fc, tc, sym = cell_style[grid[i][j]]
            rect = patches.FancyBboxPatch(
                (x0_c + j * w_cell + 0.007, yc + 0.013), w_cell - 0.014, h_cell - 0.026,
                boxstyle="round,pad=0.004,rounding_size=0.018",
                facecolor=fc, edgecolor=tc if i == 3 else "none", lw=0.55 if i == 3 else 0.0,
                transform=ax.transAxes, clip_on=False, zorder=1,
            )
            ax.add_patch(rect)
            ax.text(x0_c + (j + 0.5) * w_cell, yc + h_cell * 0.5, sym,
                    ha="center", va="center", fontsize=7.6, fontweight="bold",
                    color=tc, transform=ax.transAxes, zorder=2)
    # Legend pills + compact scope footnotes
    leg_y = y_top - n_r * h_cell - 0.072
    ax.text(0.03, leg_y, r"$\checkmark$ Allowed", fontsize=6.1, fontweight="bold", color="#047857", transform=ax.transAxes)
    ax.text(0.35, leg_y, r"$\times$ Forbidden", fontsize=6.1, fontweight="bold", color="#C2410C", transform=ax.transAxes)
    ax.text(0.70, leg_y, "? Open", fontsize=6.1, fontweight="bold", color="#B45309", transform=ax.transAxes)
    ax.text(0.02, leg_y - 0.095,
            "*Thm. 2 (any $q$, same-sign) & cert. (uniform $q=3$, any $C$)\n"
            "†Exact $b=0$, $C=C^T$, sym. single-sweep avalanche-free",
            fontsize=5.5, color=MUTED, va="top", linespacing=1.28, transform=ax.transAxes)
    ax.set_title("Period-existence map", pad=6)
    panel_tag(ax, "(c)", x=-0.02, y=1.07)

    # Strict render-time alignment gate: identical top & bottom y across all 3 panels
    fig.canvas.draw()
    b0, b1, b2 = ax0.get_position(), ax1.get_position(), ax2.get_position()
    assert abs(b0.y0 - b1.y0) < 1e-4 and abs(b0.y1 - b1.y1) < 1e-4, (b0, b1)
    assert abs(b0.y0 - b2.y0) < 1e-4 and abs(b0.y1 - b2.y1) < 1e-4, (b0, b2)

    save_fig(fig, "fig1_model_and_nogo")


# =====================================================================
# FIGURE 2: Macroscopic Hysteresis & Period-5 Observables (1x2)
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
    fig, axes = plt.subplots(1, 2, figsize=(7.45, 2.52), gridspec_kw={"width_ratios": [1.05, 1.08]})
    plt.subplots_adjust(wspace=0.33)

    t2b = c3_data["traces"]["n3_superelastic_b0_symmetric_t5_robust"]
    cyc_colors = [BLUE, TEAL, AMBER, PURPLE, VERM]

    # --- Panel (a): 5-cycle stacked macroscopic S(U) loops for T2b ---
    ax = axes[0]
    style_ax(ax, grid="x")
    offset_step = 3.75
    for idx, cyc in enumerate(t2b["cycles"]):
        off = (4 - idx) * offset_step
        col = cyc_colors[idx]
        # Faint zero-strain baseline guide for each cycle
        ax.hlines(off, -10.0, 10.0, color=GRID_COL, lw=0.45, ls=":", zorder=0)
        u_up, s_up = build_step_curve(t2b["U_min"], t2b["U_max"], cyc["S_lo"], cyc["up_events"], "S_after")
        u_dn, s_dn = build_step_curve(t2b["U_max"], t2b["U_min"], cyc["S_hi"], cyc["dn_events"], "S_after")
        ax.plot(u_up, [v + off for v in s_up], color=col, lw=1.55, zorder=3)
        ax.plot(u_dn, [v + off for v in s_dn], color=col, lw=1.45, ls="--", alpha=0.88, zorder=3)
        u_grid = np.linspace(t2b["U_min"], t2b["U_max"], 240)
        ax.fill_between(
            u_grid,
            np.interp(u_grid, u_up, [v + off for v in s_up]),
            np.interp(u_grid, u_dn[::-1], [v + off for v in s_dn[::-1]]),
            color=col, alpha=0.11, zorder=1,
        )
        # Uniform left-gutter cycle labels aligned cleanly outside [-10, +10]
        ax.text(-10.45, off, f"C{idx+1}", color=col, fontsize=6.6, fontweight="bold",
                ha="right", va="center", zorder=5)
        ax.text(9.85, off + cyc["S_hi"] + 0.24, rf"$\mathcal{{A}}_{idx+1}={int(cyc['loop_area_SdU'])}$",
                color=col, fontsize=6.2, ha="right", va="bottom", fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.06", fc="white", ec="none", alpha=0.85), zorder=5)
    ax.set_xlim(-12.3, 10.6)
    ax.set_xticks([-10, -5, 0, 5, 10])
    ax.set_ylim(-1.85, 4 * offset_step + 2.55)
    ax.set_yticks([])
    ax.set_xlabel(r"Driving field $U \in [-10, +10]$")
    ax.set_ylabel(r"Total strain $S(U)$ (offset $\Delta S = 3.75$)")
    ax.set_title(r"Superelastic $T=5$ ($b=0$): solid $U\!\uparrow$, dashed $U\!\downarrow$", fontsize=7.6, pad=5)
    panel_tag(ax, "(a)", x=-0.15, y=1.05)

    # --- Panel (b): Cycle-by-cycle observables over 2 super-periods (n=1..10) ---
    ax = axes[1]
    style_ax(ax, grid="y")
    ns = np.arange(1, 11)
    fA_seq = t2b["sequences"]["fA_cycle_avg"] * 2
    area_seq = t2b["sequences"]["loop_area_SdU"] * 2

    ax.axvspan(5.5, 10.5, color="#F1F5F9", alpha=0.85, zorder=0)
    ax.axvline(5.5, color=BORDER_COL, lw=0.75, ls="--", zorder=1)
    l1 = ax.plot(ns, [v * 100 for v in fA_seq], "o-", color=TEAL, lw=1.65, ms=4.8,
                 markeredgecolor="white", markeredgewidth=0.7, zorder=4,
                 label=r"Austenite $\langle f_A \rangle_n$")
    ax.set_xlabel("Drive cycle index $n$")
    ax.set_ylabel(r"Cycle-avg austenite $\langle f_A \rangle_n$ (%)", color=TEAL)
    ax.tick_params(axis="y", colors=TEAL)
    ax.set_xticks(ns)
    ax.set_yticks([10, 20, 30, 40, 50, 60])
    ax.set_xlim(0.5, 10.5)
    ax.set_ylim(5, 65)
    ax.text(3.0, 8.2, "Super-period 1", ha="center", va="bottom", fontsize=6.2, color=MUTED, fontweight="bold")
    ax.text(8.0, 8.2, "Super-period 2", ha="center", va="bottom", fontsize=6.2, color=MUTED, fontweight="bold")

    ax2 = ax.twinx()
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_color(VERM)
    ax2.spines["right"].set_linewidth(0.72)
    l2 = ax2.plot(ns, area_seq, "s--", color=VERM, lw=1.55, ms=4.5,
                  markeredgecolor="white", markeredgewidth=0.7, zorder=5,
                  label=r"Branch area $\mathcal{A}_n$")
    ax2.set_ylabel(r"Signed branch area $\mathcal{A}_n$", color=VERM)
    ax2.tick_params(axis="y", colors=VERM)
    ax2.set_yticks([0, 5, 10, 15])
    ax2.set_ylim(-1.8, 19.2)

    lines = l1 + l2
    soft_legend(ax, lines, [l.get_label() for l in lines], loc="upper center", ncol=2,
                fontsize=6.2, columnspacing=0.9, handlelength=1.6)
    ax.set_title(r"Period-5 modulation ($\mathcal{A}_n$: 13:1 contrast)", fontsize=7.6, pad=5)
    panel_tag(ax, "(b)", x=-0.18, y=1.05)

    save_fig(fig, "fig2_t2b_macro_hysteresis")


# =====================================================================
# FIGURE 3 (End Matter Fig. 4): T3 Full Spectrum & Search Extinction
# =====================================================================
def make_fig3():
    m_full = json.loads((PROJ / "certificates" / "t3_full" / "manifest.json").read_text())
    fig, axes = plt.subplots(1, 3, figsize=(7.55, 2.65), gridspec_kw={"width_ratios": [1.02, 1.22, 1.12]})
    plt.subplots_adjust(wspace=0.44)

    # --- Panel (a): Canonical simple-cycle prefix tree extinction at depth 8 ---
    ax = axes[0]
    style_ax(ax, grid="y")
    depths = [2, 3, 4, 5, 6, 7, 8]
    counts = [m_full["enumeration_counts"]["feasible_prefix_nodes_by_depth"].get(str(d), 0) for d in depths]
    ax.axvspan(7.5, 8.6, color=VERM, alpha=0.055, zorder=0)
    ax.axvline(7.5, color=VERM, lw=0.7, ls=":", alpha=0.65, zorder=1)
    ax.fill_between(depths[:-1], 0.45, counts[:-1], color=BLUE, alpha=0.06, zorder=1)
    ax.semilogy(depths[:-1], counts[:-1], "o-", color=BLUE, lw=1.75, ms=5.0,
                markeredgecolor="white", markeredgewidth=0.7, zorder=4, label="Feasible prefixes")
    ax.scatter([8], [0.85], marker="X", s=46, color=VERM, edgecolor="white", lw=0.55,
               zorder=5, label="Extinct (0 nodes)")
    lbl_offsets = {
        2: (2.02, 251 * 0.56, "center", "top"),
        3: (3.0, 3276 * 1.34, "center", "bottom"),
        4: (4.12, 1480 * 1.32, "left", "bottom"),
        5: (5.12, 716 * 1.34, "left", "bottom"),
        6: (6.15, 166 * 1.36, "left", "bottom"),
        7: (7.02, 10 * 1.55, "center", "bottom"),
    }
    for d, c in zip(depths[:-1], counts[:-1]):
        tx, ty, ha, va = lbl_offsets[d]
        ax.text(tx, ty, f"{c}", ha=ha, va=va, fontsize=6.2, fontweight="bold", color=NAVY)
    ax.text(8.02, 1.55, "0\n(floor)", ha="center", va="bottom", fontsize=6.0, fontweight="bold", color=VERM)
    ax.set_xlim(1.55, 8.6)
    ax.set_ylim(0.45, 18000)
    ax.set_xticks(depths)
    ax.set_xlabel("Prefix vertices $k$")
    ax.set_ylabel("LP-feasible prefixes (log)")
    ax.set_title(r"Tree extinction ($k \geq 8$)", pad=6)
    ax.legend(loc="lower left", frameon=False, fontsize=5.9, handlelength=1.4, handletextpad=0.35)
    panel_tag(ax, "(a)", x=-0.24, y=1.06)

    # --- Panel (b): Complete certified period spectrum (true zero baseline, no fake nonzero bars!) ---
    ax = axes[1]
    style_ax(ax)
    Ts = [1, 2, 3, 4, 5, 6, 7, 8]
    achievable = [1, 0, 1, 0, 1, 0, 0, 0]
    q_tags = {1: "Q=1,2\n→ P=1", 3: "Q=3\n(148*)", 5: "Q=5\n(26*)"}
    for t, a in zip(Ts, achievable):
        if a:
            rect = patches.FancyBboxPatch(
                (t - 0.28, 0.0), 0.56, 0.98,
                boxstyle="round,pad=0.0,rounding_size=0.08",
                facecolor=TEAL, edgecolor=NAVY, lw=0.75, alpha=0.88, zorder=3,
            )
            ax.add_patch(rect)
            ax.text(t, 1.04, q_tags[t], ha="center", va="bottom", fontsize=5.8,
                    color=NAVY, fontweight="bold", linespacing=1.15)
        else:
            # True zero-height baseline marker (no misleading nonzero bar)
            ax.scatter([t], [0.05], marker="x", s=24, color=VERM, lw=1.35, zorder=4)
            ax.text(t, 0.14, "0", ha="center", va="bottom", fontsize=6.4, color=VERM, fontweight="bold")
    ax.set_xticks(Ts)
    ax.set_xticklabels([str(t) for t in Ts[:-1]] + [r"$\geq 8$"])
    ax.set_xlim(0.15, 8.85)
    ax.set_yticks([])
    ax.set_ylim(0.0, 1.78)
    ax.set_xlabel(r"Minimal period $T$ ($b=0, C=C^T$)")
    ax.set_title(r"Exact spectrum $T \in \{1,3,5\}$", pad=6)
    cert_txt = (
        "60,971 exact rational systems:\n"
        "• 20,013 SAT int primal\n"
        "• 22,627 Farkas/Gordan\n"
        "• 18,331 opposite-row\n"
        "*feasible canonical Q-paths"
    )
    ax.text(0.98, 0.97, cert_txt, transform=ax.transAxes, ha="right", va="top", fontsize=5.4,
            color="#1E293B", linespacing=1.26,
            bbox=dict(boxstyle="round,pad=0.26", fc=CARD_BG, ec=BORDER_COL, lw=0.65))
    panel_tag(ax, "(b)", x=-0.16, y=1.06)

    # --- Panel (c): 5-state Q-orbit diagram with aspect-aware elliptical box trimming ---
    ax = axes[2]
    ax.axis("off")
    q_states = [
        r"$(+1,-1,-1)$",
        r"$(-1,+1,-1)$",
        r"$(0,-1,0)$",
        r"$(0,0,-1)$",
        r"$(-1,0,+1)$",
    ]
    edge_flips = [
        r"$s_3\!:\!-1\!\to\!+1$",
        r"$s_1\!\uparrow,\!s_3\!\uparrow$",
        r"$s_3\!\uparrow,\!s_2\!\uparrow$",
        r"$s_1\!:\!0\!\to\!+1$",
        r"$s_2\!:\!0\!\to\!+1$",
    ]
    Rx, Ry = 1.34, 1.24
    angles = [math.pi / 2 - 2 * math.pi * i / 5 for i in range(5)]
    coords = [(Rx * math.cos(a), Ry * math.sin(a)) for a in angles]
    # Elliptical box half-axes matching wide text pills so bottom arrow is balanced
    bx, by = 0.62, 0.25
    for i in range(5):
        x0, y0 = coords[i]
        x1, y1 = coords[(i + 1) % 5]
        dx, dy = x1 - x0, y1 - y0
        ux, uy = dx / math.hypot(dx, dy), dy / math.hypot(dx, dy)
        # Distance from node center to elliptical box boundary along edge direction
        d_trim = 1.0 / math.hypot(ux / bx, uy / by)
        sx, sy = x0 + (d_trim + 0.04) * ux, y0 + (d_trim + 0.04) * uy
        ex, ey = x1 - (d_trim + 0.04) * ux, y1 - (d_trim + 0.04) * uy
        ax.annotate("", xy=(ex, ey), xytext=(sx, sy),
                    arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.35, mutation_scale=8.5,
                                    connectionstyle="arc3,rad=0.13"), zorder=2)
        mx, my = 0.5 * (x0 + x1) * 1.33, 0.5 * (y0 + y1) * 1.33
        if i == 3:
            mx -= 0.14
        elif i == 2:
            my -= 0.14
        elif i == 0:
            mx += 0.15
            my -= 0.04
        ax.text(mx, my, edge_flips[i], ha="center", va="center", fontsize=6.2, color=SLATE, fontweight="bold")
    for i, ((x0, y0), lbl) in enumerate(zip(coords, q_states)):
        ax.text(x0, y0, lbl, ha="center", va="center", fontsize=6.2, fontweight="bold",
                color="#047857" if i == 0 else NAVY, zorder=4,
                bbox=dict(boxstyle="round,pad=0.22", fc="#ECFDF5" if i == 0 else CARD_BG,
                          ec=TEAL if i == 0 else "#94A3B8", lw=0.95 if i == 0 else 0.75))
    ax.text(0.0, 0.02, r"$Q = R \circ F_\uparrow$" + "\n" + r"$P = Q^2$" + "\n" + r"$s_a + s_b \leq 0$",
            ha="center", va="center", fontsize=6.6, color=NAVY, fontweight="bold", linespacing=1.35)
    ax.set_xlim(-2.08, 2.08)
    ax.set_ylim(-1.66, 1.66)
    ax.set_title(r"Half-cycle $Q$-orbit ($R=-I$)", pad=6)
    panel_tag(ax, "(c)", x=-0.14, y=1.06)

    save_fig(fig, "fig3_t3_full_spectrum")


# =====================================================================
# FIGURE 4 (Core Fig. 3): 2D St. Venant & 3D Eshelby Elastic Kernel Compatibility (1x2)
# =====================================================================
def make_fig4(c2_data):
    fig, axes = plt.subplots(1, 2, figsize=(7.25, 2.32), gridspec_kw={"width_ratios": [0.92, 1.36]})
    plt.subplots_adjust(wspace=0.34)

    # --- Panel (a): 2D St. Venant real-space lobe map + exact Z^2 crystal lattice cluster ---
    ax = axes[0]
    style_ax(ax)
    # Subtle Z^2 integer lattice dots
    gx, gy = np.meshgrid(np.arange(-5, 5), np.arange(-4, 5))
    ax.scatter(gx.ravel(), gy.ravel(), s=3.2, color=GRID_COL, alpha=0.55, zorder=0, linewidths=0)
    for k in range(4):
        a0 = k * np.pi / 2 - np.pi / 8
        a1 = k * np.pi / 2 + np.pi / 8
        t_seg = np.linspace(a0, a1, 80)
        r_lobe = 4.8 * np.cos(4 * t_seg)
        ax.fill(np.append(r_lobe * np.cos(t_seg), 0), np.append(r_lobe * np.sin(t_seg), 0),
                color=BLUE, alpha=0.14, edgecolor=BLUE, lw=0.4, zorder=1)
        b0 = k * np.pi / 2 + np.pi / 8
        b1 = k * np.pi / 2 + 3 * np.pi / 8
        t_seg2 = np.linspace(b0, b1, 80)
        r_lobe2 = -3.9 * np.cos(4 * t_seg2)
        ax.fill(np.append(r_lobe2 * np.cos(t_seg2), 0), np.append(r_lobe2 * np.sin(t_seg2), 0),
                color=VERM, alpha=0.10, edgecolor=VERM, lw=0.35, zorder=1)
    pts = [(0, 0), (-4, 1), (3, 1)]
    xs = [p[0] for p in pts] + [pts[0][0]]
    ys = [p[1] for p in pts] + [pts[0][1]]
    ax.plot(xs, ys, color=NAVY, lw=1.65, zorder=3)
    ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=44,
               color=[NAVY, BLUE, TEAL], edgecolor="white", lw=0.85, zorder=5)
    wbox = dict(boxstyle="round,pad=0.08", fc="white", ec="none", alpha=0.84)
    ax.text(0.0, -0.78, r"$\mathbf{r}_1=(0,0)$", ha="center", va="top", fontsize=6.3, fontweight="bold", color=NAVY, bbox=wbox, zorder=6)
    ax.text(-3.20, 1.85, r"$\mathbf{r}_2=(-4,1)$", ha="center", va="bottom", fontsize=6.3, fontweight="bold", color=BLUE, bbox=wbox, zorder=6)
    ax.text(2.65, 1.85, r"$\mathbf{r}_3=(3,1)$", ha="center", va="bottom", fontsize=6.3, fontweight="bold", color=TEAL, bbox=wbox, zorder=6)
    ax.text(-2.70, -0.45, r"$-\frac{161}{4913}$", fontsize=6.5, color=NAVY, ha="center", va="top", bbox=wbox, zorder=6)
    ax.text(2.30, -0.45, r"$-\frac{7}{250}$", fontsize=6.5, color=NAVY, ha="center", va="top", bbox=wbox, zorder=6)
    ax.text(-0.5, 1.50, r"$-\frac{1}{49}$", fontsize=6.5, color=NAVY, ha="center", va="bottom", bbox=wbox, zorder=6)
    ax.text(-3.35, -3.65, "AFM lobes\n($C_{ij}<0$)", fontsize=6.0, color=BLUE, ha="center", fontweight="bold")
    ax.text(2.85, -3.65, "FM twin\n($C_{ij}>0$)", fontsize=6.0, color=VERM, ha="center", fontweight="bold")
    ax.set_xlim(-5.2, 4.8)
    ax.set_ylim(-5.0, 4.8)
    ax.set_xticks([-4, -2, 0, 2, 4])
    ax.set_yticks([-4, -2, 0, 2, 4])
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel(r"Lattice $x / a_0$")
    ax.set_ylabel(r"Lattice $y / a_0$")
    ax.set_title(r"2D St. Venant $\cos(4\theta)/r^2$ on $\mathbb{Z}^2$", pad=5)
    panel_tag(ax, "(a)", x=-0.22, y=1.05)

    # --- Panel (b): High-resolution (200x160) superelastic T=5 feasible polytope slice + contour ---
    ax = axes[1]
    style_ax(ax, grid="both")
    A_sup, _ = load_t2b_polytope_rows(superelastic=True)
    # Stage 1: coarse 36x28 scan to locate polytope mask
    r13_c = np.linspace(0.42, 1.62, 36)
    r23_c = np.linspace(0.26, 1.06, 28)
    Z_c = np.zeros((len(r23_c), len(r13_c)))
    for iy, yv in enumerate(r23_c):
        for ix, xv in enumerate(r13_c):
            mg, _ = check_coupling_in_polytope(A_sup, -1.0, -xv, -yv)
            Z_c[iy, ix] = mg
    # Stage 2: fine 180x140 grid evaluated near/inside dilated coarse support
    r13 = np.linspace(0.42, 1.62, 180)
    r23 = np.linspace(0.26, 1.06, 140)
    Z = np.zeros((len(r23), len(r13)))
    dx_c = (r13_c[1] - r13_c[0]) * 1.6
    dy_c = (r23_c[1] - r23_c[0]) * 1.6
    pos_iy, pos_ix = np.where(Z_c > 0.0)
    pos_x = r13_c[pos_ix]
    pos_y = r23_c[pos_iy]
    for iy, yv in enumerate(r23):
        near_y = np.abs(pos_y - yv) <= dy_c
        if not np.any(near_y):
            continue
        px_sub = pos_x[near_y]
        for ix, xv in enumerate(r13):
            if np.any(np.abs(px_sub - xv) <= dx_c):
                mg, _ = check_coupling_in_polytope(A_sup, -1.0, -xv, -yv)
                Z[iy, ix] = max(0.0, mg * 100.0)

    Zm = np.ma.masked_where(Z <= 1e-4, Z)
    im = ax.pcolormesh(r13, r23, Zm, cmap="YlGnBu", shading="gouraud", vmin=0, vmax=10.5, zorder=2)
    # Crisp 0% polytope boundary + subtle iso-margin contours
    ax.contour(r13, r23, Z, levels=[0.05], colors=[NAVY], linewidths=0.85, zorder=3)
    ax.contour(r13, r23, Z, levels=[3.0, 6.0, 9.0], colors=["white"], linewidths=0.45, alpha=0.55, zorder=3)
    cbar = plt.colorbar(im, ax=ax, fraction=0.045, pad=0.028)
    cbar.set_label("Margin (% $|C_{12}|$)", fontsize=6.7, color="#1E293B")
    cbar.ax.tick_params(labelsize=6.3)
    cbar.outline.set_linewidth(0.6)
    cbar.outline.set_edgecolor("#64748B")

    ax.scatter([13/14], [9/14], s=66, marker="*", color=VERM, edgecolor="white", lw=0.55, zorder=6, label="Integer witness")
    c12_2d, c13_2d, c23_2d = 161/4913, 7/250, 1/49
    ax.scatter([c13_2d / c12_2d], [c23_2d / c12_2d], s=40, marker="o", color=AMBER, edgecolor=NAVY, lw=0.8, zorder=6, label="2D St. Venant (7.72%)")
    c3 = sorted([abs(v) for v in c2_data["eshelby_3d_best"]["C_raw"]], reverse=True)
    ax.scatter([c3[1] / c3[0]], [c3[2] / c3[0]], s=38, marker="D", color=PURPLE, edgecolor="white", lw=0.7, zorder=6, label="3D Eshelby (4.96%)")
    ax.set_xlim(0.42, 1.62)
    ax.set_ylim(0.26, 1.06)
    ax.set_xlabel(r"Coupling ratio $C_{13} / C_{12}$")
    ax.set_ylabel(r"Coupling ratio $C_{23} / C_{12}$")
    ax.set_title("Fixed $T=5$ superelastic feasible region", pad=5)
    # Placed in 100% open lower-right corner (zero polytope overlap!)
    soft_legend(ax, loc="lower right", fontsize=5.9, handletextpad=0.3, borderpad=0.35, labelspacing=0.28)
    panel_tag(ax, "(b)", x=-0.16, y=1.05)

    save_fig(fig, "fig4_elastic_kernel_realizability")


# =====================================================================
# SUPPLEMENTAL FIGURE S1: DFT Spectrum, Biased T=2 Loop, Disorder & Ensemble Scaling
# =====================================================================
def make_figS1(c3_data):
    fig, axes = plt.subplots(1, 3, figsize=(7.95, 2.58), gridspec_kw={"width_ratios": [1.0, 1.0, 1.18]})
    plt.subplots_adjust(wspace=0.38)

    t2b = c3_data["traces"]["n3_superelastic_b0_symmetric_t5_robust"]
    t2a = c3_data["traces"]["n3_ferroelastic_bnonzero_symdrive_t2_robust"]

    # --- Panel (a): Subharmonic DFT spectrum (<= f0/2 Nyquist) ---
    ax = axes[0]
    style_ax(ax, grid="y")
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

    ax.axvspan(0.50, 0.545, color="#F1F5F9", alpha=0.95, zorder=0)
    ax.axvline(0.50, color=MUTED, lw=0.8, ls=":", zorder=1)
    ax.vlines(freqs - 0.006, 0, amp_a_n, color=VERM, lw=2.0, zorder=3, label=r"$\mathcal{A}_n$")
    ax.vlines(freqs + 0.006, 0, amp_f_n, color=TEAL, lw=2.0, zorder=3, label=r"$\langle f_A \rangle_n$")
    ax.scatter([0.2 - 0.006, 0.4 - 0.006], [amp_a_n[20], amp_a_n[40]],
               color=VERM, edgecolor="white", lw=0.55, s=22, zorder=4)
    ax.scatter([0.2 + 0.006, 0.4 + 0.006], [amp_f_n[20], amp_f_n[40]],
               color=TEAL, edgecolor="white", lw=0.55, s=22, zorder=4)
    ax.annotate("Nyquist $f_0/2$\n(0 on steady\nodd orbit)", xy=(0.50, 0.05), xytext=(0.30, 0.50),
                ha="center", va="center", fontsize=5.4, color=SLATE,
                arrowprops=dict(arrowstyle="->", color=MUTED, lw=0.75, shrinkA=2, shrinkB=2))
    ax.text(0.20, 1.05, r"$f_0/5$", ha="center", va="bottom", fontsize=6.7, fontweight="bold", color=NAVY)
    ax.text(0.40, 1.05, r"$2f_0/5$", ha="center", va="bottom", fontsize=6.7, fontweight="bold", color=NAVY)
    ax.set_xlim(0.0, 0.545)
    ax.set_xticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax.set_ylim(0.0, 1.38)
    ax.set_yticks([0.0, 0.25, 0.50, 0.75, 1.00])
    ax.spines["left"].set_bounds(0.0, 1.05)
    ax.set_xlabel(r"Normalized frequency $f / f_0$")
    ax.set_ylabel("Norm. DFT amplitude")
    soft_legend(ax, loc="upper center", ncol=2, fontsize=5.8, columnspacing=0.8)
    ax.set_title("Subharmonic DFT (100 cycles)", fontsize=7.3, pad=5)
    panel_tag(ax, "(a)", x=-0.22, y=1.05)

    # --- Panel (b): Biased (b != 0, sym. drive) T=2 unlocked ---
    ax = axes[1]
    style_ax(ax, grid="both")
    ax.axhline(0, color=GRID_COL, lw=0.6, ls=":", zorder=0)
    t2a_cols = [BLUE, VERM]
    for idx, cyc in enumerate(t2a["cycles"]):
        col = t2a_cols[idx]
        u_up, s_up = build_step_curve(t2a["U_min"], t2a["U_max"], cyc["S_lo"], cyc["up_events"], "S_after")
        u_dn, s_dn = build_step_curve(t2a["U_max"], t2a["U_min"], cyc["S_hi"], cyc["dn_events"], "S_after")
        ax.plot(u_up, s_up, color=col, lw=1.6, zorder=3,
                label=rf"C{idx+1} ($\mathcal{{A}}_{idx+1}={int(cyc['loop_area_SdU'])}$)")
        ax.plot(u_dn, s_dn, color=col, lw=1.45, ls="--", alpha=0.86, zorder=3)
    ax.scatter([-130, -130], [-3, -2], color=[BLUE, VERM], edgecolor="white", lw=0.65, s=30, zorder=5)
    ax.annotate(r"$S_{\mathrm{lo}}=-3 \leftrightarrow -2$", xy=(-126, -2.5), xytext=(-86, -2.90),
                fontsize=6.1, fontweight="bold", color=NAVY,
                arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.75))
    ax.set_xlim(-138, 138)
    ax.set_ylim(-3.4, 1.6)
    ax.set_yticks([-3, -2, -1, 0, 1])
    ax.set_xlabel(r"Symmetric field $U \in [-130, +130]$")
    ax.set_ylabel(r"Total strain $S(U) = {\sum}_i s_i$")
    soft_legend(ax, loc="upper left", fontsize=5.8, handlelength=1.4)
    ax.set_title(r"Biased ($b\neq 0$, sym. drive): $T=2$", fontsize=7.3, pad=5)
    panel_tag(ax, "(b)", x=-0.22, y=1.05)

    # --- Panel (c): Disorder survival + ensemble scaling inset (zero legend/tail overlap!) ---
    ax = axes[2]
    style_ax(ax, grid="both")
    sigs = [d["sigma"] * 100 for d in c3_data["robustness_t2b"]]
    p_t2b = [d["survival_prob"] * 100 for d in c3_data["robustness_t2b"]]
    p_lat = [d["survival_prob"] * 100 for d in c3_data["robustness_st_venant_2d"]]
    sigs_sb = [d["sigma"] * 100 for d in c3_data["robustness_t2b_symmetry_breaking"]]
    p_t2b_sb = [d["survival_prob"] * 100 for d in c3_data["robustness_t2b_symmetry_breaking"]]
    p_lat_sb = [d["survival_prob"] * 100 for d in c3_data["robustness_st_venant_2d_symmetry_breaking"]]

    ax.plot(sigs, p_t2b, "o-", color=BLUE, lw=1.5, ms=3.5, mec="white", mew=0.55, zorder=4, label="Int. (10p sym)")
    ax.plot(sigs, p_lat, "s-", color=AMBER, lw=1.4, ms=3.3, mec="white", mew=0.55, zorder=4, label="2D (10p sym)")
    ax.plot(sigs_sb, p_t2b_sb, "o:", color=BLUE, lw=1.2, ms=3.0, mec="white", mew=0.5, alpha=0.88, zorder=3, label="Int. (23p SB)")
    ax.plot(sigs_sb, p_lat_sb, "s:", color=VERM, lw=1.2, ms=2.9, mec="white", mew=0.5, alpha=0.88, zorder=3, label="2D (23p SB)")
    ax.set_xlim(0, 15.6)
    ax.set_ylim(-4, 106)
    ax.set_xlabel(r"Parameter disorder $\sigma$ (%)")
    ax.set_ylabel(r"Observed $T=5$ survival (%)")
    ax.set_title(r"Disorder ($N_{\mathrm{trials}}=2000$)", fontsize=7.3, pad=5)
    # Positioned cleanly in the open white corridor between inset and decaying tails
    soft_legend(ax, loc="upper right", bbox_to_anchor=(0.99, 0.43),
                fontsize=5.1, handlelength=1.3, borderpad=0.25, labelspacing=0.22)
    panel_tag(ax, "(c)", x=-0.22, y=1.05)

    ins = ax.inset_axes([0.46, 0.54, 0.43, 0.42])
    ins.set_facecolor("white")
    ins.spines["top"].set_visible(False)
    ins.spines["left"].set_visible(False)
    ins.spines["right"].set_visible(True)
    ins.spines["right"].set_linewidth(0.6)
    ins.spines["bottom"].set_linewidth(0.6)
    ins.yaxis.tick_right()
    ins.yaxis.set_label_position("right")
    ens_rows = c3_data["ensemble_analysis_loop_area"]["rows"]
    Ms = [r["M"] for r in ens_rows]
    a0 = c3_data["ensemble_analysis_loop_area"]["single_cluster_f_over_5_amp"]
    ins.loglog(Ms, [r["sync_amp"] / a0 for r in ens_rows], "-", color=TEAL, lw=1.3, label="Sync")
    ins.loglog(Ms, [r["partial_25pct_amp"] / a0 for r in ens_rows], "--", color=BLUE, lw=1.2, label="25% aligned")
    ins.loglog(Ms, [r["dephased_rms_amp"] / a0 for r in ens_rows], "o-", color=VERM, lw=1.1,
               ms=2.3, mec="white", mew=0.4, label="Dephased")
    ins.set_ylim(0.008, 1.9)
    ins.set_xlabel(r"Clusters $M$", fontsize=5.3, labelpad=1)
    ins.set_ylabel(r"$\langle A_{f_0/5}\rangle_M/A_1$", fontsize=5.0, labelpad=2)
    ins.tick_params(labelsize=5.1)
    ins.legend(loc="lower left", fontsize=4.6, frameon=False, handlelength=0.85,
               handletextpad=0.22, borderpad=0.04, labelspacing=0.12)

    save_fig(fig, "figS1_dft_biased_disorder")


def main():
    c2_data = json.loads((PROJ / "reports" / "c2_elastic_kernel_summary.json").read_text())
    c3_data = json.loads((PROJ / "reports" / "c3_macro_observables.json").read_text())
    make_fig1()
    make_fig2(c3_data)
    make_fig3()
    make_fig4(c2_data)
    make_figS1(c3_data)
    print("All 4 PRL figures + Supplemental Fig. S1 generated successfully!")


if __name__ == "__main__":
    main()
