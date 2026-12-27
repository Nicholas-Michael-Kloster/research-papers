#!/usr/bin/env python3
"""Generate 4 Halbwachs-mode monochrome book-style figures (#111111 on #FFFFFF).

Archetypes following Halbwachs, Synchronous Programming of Reactive Systems (1993):
  fig1_verification_wrapper.pdf   - Fig 9.1 Verification wrapper P' around P -> B
  fig2_gks_automaton.pdf          - Fig 6.3 / 10.3 Symmetric reduced GKS Level 0a automaton
  fig3_bilateral_pipeline.pdf     - Fig 11.1 Bilateral GSX-80 / GSX-86 architecture
  fig4_assert_c_substitution.pdf  - Fig 9.3 Modular assert-C substitution proof
"""

from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

OUT_DIR = Path(__file__).resolve().parents[1] / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

INK = "#111111"
BG = "#FFFFFF"
LW = 1.0


def _setup_ax(figsize: tuple[float, float], xlim: tuple[float, float], ylim: tuple[float, float]):
    fig, ax = plt.subplots(figsize=figsize, facecolor=BG)
    ax.set_facecolor(BG)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def _arrow(ax, p0, p1, rad: float = 0.0, ls: str = "-"):
    arr = FancyArrowPatch(
        p0, p1,
        arrowstyle="-|>,head_length=5,head_width=3",
        connectionstyle=f"arc3,rad={rad}",
        color=INK,
        linewidth=LW,
        linestyle=ls,
    )
    ax.add_patch(arr)


def make_fig1_verification_wrapper() -> None:
    fig, ax = _setup_ax((7.6, 3.1), (0, 12.2), (0, 4.6))

    # Dashed wrapper P' cleanly centered with generous outside margins for labels
    ax.add_patch(Rectangle((2.8, 0.7), 6.5, 3.05, fill=False, edgecolor=INK, linewidth=LW, linestyle="--"))
    ax.text(3.05, 3.48, "P'", fontfamily="DejaVu Serif", fontsize=11, fontweight="bold", color=INK)

    # Sharp module P (GDOS + GKS)
    ax.add_patch(Rectangle((3.25, 1.45), 2.35, 1.5, fill=False, edgecolor=INK, linewidth=LW))
    ax.text(4.42, 2.40, "P", fontfamily="DejaVu Serif", fontsize=12, fontweight="bold", ha="center", va="center", color=INK)
    ax.text(4.42, 1.85, "GDOS + GKS", fontfamily="DejaVu Sans Mono", fontsize=8.5, ha="center", va="center", color=INK)

    # Sharp module B (Observer I1..I6)
    ax.add_patch(Rectangle((6.65, 1.45), 2.3, 1.5, fill=False, edgecolor=INK, linewidth=LW))
    ax.text(7.8, 2.40, "B", fontfamily="DejaVu Serif", fontsize=12, fontweight="bold", ha="center", va="center", color=INK)
    ax.text(7.8, 1.85, "I1..I6 + pre", fontfamily="DejaVu Sans Mono", fontsize=8.5, ha="center", va="center", color=INK)

    # Input arrow cleanly outside P'
    _arrow(ax, (0.25, 2.35), (3.25, 2.35))
    ax.text(1.42, 2.65, "TRAP? (op, pts)", fontfamily="DejaVu Sans Mono", fontsize=8.0, ha="center", color=INK)

    # Observed input branch routed under P into B
    ax.plot([2.25, 2.25], [2.35, 1.05], color=INK, linewidth=LW)
    ax.plot([2.25, 7.8], [1.05, 1.05], color=INK, linewidth=LW)
    _arrow(ax, (7.8, 1.05), (7.8, 1.45))
    ax.text(5.45, 0.84, "observed input", fontfamily="DejaVu Sans Mono", fontsize=7.8, ha="center", color=INK)

    # Internal P -> B signal with generous gap
    _arrow(ax, (5.6, 2.2), (6.65, 2.2))
    ax.text(6.12, 2.46, "state!", fontfamily="DejaVu Sans Mono", fontsize=8.0, ha="center", color=INK)

    # Output arrow cleanly outside P'
    _arrow(ax, (8.95, 2.2), (11.95, 2.2))
    ax.text(10.72, 2.50, "OK! / PREEMPT!", fontfamily="DejaVu Sans Mono", fontsize=8.0, ha="center", color=INK)

    ax.text(6.1, 4.22, "Verification Wrapper P' = P -> B (Halbwachs Fig. 9.1)", fontfamily="DejaVu Serif", fontsize=10.5, ha="center", color=INK)
    fig.savefig(OUT_DIR / "fig1_verification_wrapper.pdf", bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def make_fig2_gks_automaton() -> None:
    fig, ax = _setup_ax((7.6, 3.2), (0, 11.8), (0, 4.6))
    nodes = [
        ("GKCL", 1.5, 2.1),
        ("GKOP", 3.75, 2.1),
        ("WSOP", 6.0, 2.1),
        ("WSAC", 8.25, 2.1),
        ("SGOP", 10.5, 2.1),
    ]
    r = 0.56
    # Entry arrow into GKCL with clear label spacing
    _arrow(ax, (0.2, 2.1), (1.5 - r, 2.1))
    ax.text(0.52, 2.38, "init", fontfamily="DejaVu Sans Mono", fontsize=8, ha="center", color=INK)

    for name, x, y in nodes:
        ax.add_patch(Circle((x, y), r, fill=False, edgecolor=INK, linewidth=LW))
        ax.text(x, y, name, fontfamily="DejaVu Serif", fontsize=9.5, fontweight="bold", ha="center", va="center", color=INK)

    fwd_labels = [
        ("g_opks? / OK!", 2.62, 2.98),
        ("g_opwk? / OK!", 4.87, 2.98),
        ("g_acwk? / OK!", 7.12, 2.98),
        ("g_crsg? / OK!", 9.37, 2.98),
    ]
    rev_labels = [
        ("g_clks? / OK!", 2.62, 1.02),
        ("g_clwk? / OK!", 4.87, 1.02),
        ("g_dawk? / OK!", 7.12, 1.02),
        ("g_clsg? / OK!", 9.37, 1.02),
    ]
    for idx in range(4):
        _, x0, y0 = nodes[idx]
        _, x1, y1 = nodes[idx + 1]
        _arrow(ax, (x0 + r * 0.85, y0 + r * 0.45), (x1 - r * 0.85, y1 + r * 0.45), rad=-0.22)
        ax.text(fwd_labels[idx][1], fwd_labels[idx][2], fwd_labels[idx][0], fontfamily="DejaVu Sans Mono", fontsize=7.4, ha="center", color=INK)
        _arrow(ax, (x1 - r * 0.85, y1 - r * 0.45), (x0 + r * 0.85, y0 - r * 0.45), rad=-0.22)
        ax.text(rev_labels[idx][1], rev_labels[idx][2], rev_labels[idx][0], fontfamily="DejaVu Sans Mono", fontsize=7.4, ha="center", color=INK)

    for x_loop, lbl in ((8.25, "op 6..11? / DRAW!"), (10.5, "op 6..11? / DRAW!")):
        loop = FancyArrowPatch(
            (x_loop - 0.25, 2.1 + r),
            (x_loop + 0.25, 2.1 + r),
            arrowstyle="-|>,head_length=4.5,head_width=2.8",
            connectionstyle="arc3,rad=-1.45",
            color=INK,
            linewidth=LW,
        )
        ax.add_patch(loop)
        ax.text(x_loop, 3.68, lbl, fontfamily="DejaVu Sans Mono", fontsize=7.3, ha="center", color=INK)

    ax.text(5.9, 4.25, "Reduced GKS Level 0a Automaton under Invariant I1", fontfamily="DejaVu Serif", fontsize=10.5, ha="center", color=INK)
    ax.text(5.9, 0.35, "Preempted transitions: op 6..11 in {GKCL, GKOP, WSOP} -> PREEMPT_I1!", fontfamily="DejaVu Sans Mono", fontsize=7.8, ha="center", color=INK)
    fig.savefig(OUT_DIR / "fig2_gks_automaton.pdf", bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def make_fig3_bilateral_pipeline() -> None:
    fig, ax = _setup_ax((7.6, 3.5), (0, 11.2), (0, 5.1))

    # Left track: GSX-80
    ax.add_patch(Rectangle((0.4, 3.2), 2.9, 1.1, fill=False, edgecolor=INK, linewidth=LW))
    ax.text(1.85, 3.92, "GSX-80 (CP/M-80)", fontfamily="DejaVu Serif", fontsize=9.2, fontweight="bold", ha="center", color=INK)
    ax.text(1.85, 3.48, "BDOS #115 + .PRL", fontfamily="DejaVu Sans Mono", fontsize=7.8, ha="center", color=INK)

    # Right track: GSX-86
    ax.add_patch(Rectangle((7.9, 3.2), 2.9, 1.1, fill=False, edgecolor=INK, linewidth=LW))
    ax.text(9.35, 3.92, "GSX-86 (CP/M-86)", fontfamily="DejaVu Serif", fontsize=9.2, fontweight="bold", ha="center", color=INK)
    ax.text(9.35, 3.48, "INT 0xE0 Layer 0..N", fontfamily="DejaVu Sans Mono", fontsize=7.8, ha="center", color=INK)

    # Center shared kernel with generous width so text sits cleanly inside
    ax.add_patch(Rectangle((3.25, 1.65), 4.7, 1.2, fill=False, edgecolor=INK, linewidth=LW))
    ax.text(5.6, 2.45, "Shared 15-Bit NDC Kernel", fontfamily="DejaVu Serif", fontsize=9.5, fontweight="bold", ha="center", color=INK)
    ax.text(5.6, 1.95, "GKS 0a + MulDiv + Clip", fontfamily="DejaVu Sans Mono", fontsize=8.0, ha="center", color=INK)

    # Bottom GIOS backends
    backends = [
        ("SVG / NDC", 1.2),
        ("Tek 4014", 3.4),
        ("HP 7470A", 5.6),
        ("MX-80 1b", 7.8),
        ("Access-10", 10.0),
    ]
    for lbl, bx in backends:
        ax.add_patch(Rectangle((bx - 0.88, 0.25), 1.76, 0.72, fill=False, edgecolor=INK, linewidth=LW))
        ax.text(bx, 0.61, lbl, fontfamily="DejaVu Sans Mono", fontsize=7.6, ha="center", va="center", color=INK)
        _arrow(ax, (5.6, 1.65), (bx, 0.97))

    _arrow(ax, (1.85, 3.2), (4.2, 2.85))
    ax.text(2.45, 2.75, "5-slot FCB", fontfamily="DejaVu Sans Mono", fontsize=7.5, ha="center", color=INK)
    _arrow(ax, (9.35, 3.2), (7.0, 2.85))
    ax.text(8.75, 2.75, "ASSIGN.SYS", fontfamily="DejaVu Sans Mono", fontsize=7.5, ha="center", color=INK)

    ax.text(5.6, 4.72, "Bilateral Trap Lineage Converging on Shared 15-Bit NDC Kernel", fontfamily="DejaVu Serif", fontsize=10.5, ha="center", color=INK)
    fig.savefig(OUT_DIR / "fig3_bilateral_pipeline.pdf", bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def make_fig4_assert_c_substitution() -> None:
    fig, ax = _setup_ax((7.8, 3.2), (0, 14.2), (0, 4.7))

    # Panel (a): Tek4014 || Ch0 || Access10 || B
    ax.add_patch(Rectangle((0.25, 0.9), 6.1, 2.85, fill=False, edgecolor=INK, linewidth=LW, linestyle="--"))
    ax.text(3.3, 0.45, "(a) Concrete Closed-Loop Execution", fontfamily="DejaVu Serif", fontsize=9.5, ha="center", color=INK)

    boxes_a = [("Tek4014", 1.15, 1.28), ("Ch0", 2.55, 0.78), ("Access10", 4.10, 1.48), ("B", 5.65, 0.74)]
    for lbl, cx, w in boxes_a:
        ax.add_patch(Rectangle((cx - w / 2, 1.8), w, 1.0, fill=False, edgecolor=INK, linewidth=LW))
        ax.text(cx, 2.3, lbl, fontfamily="DejaVu Sans Mono", fontsize=7.6, ha="center", va="center", color=INK)
    _arrow(ax, (1.79, 2.3), (2.16, 2.3))
    _arrow(ax, (2.94, 2.3), (3.36, 2.3))
    _arrow(ax, (4.84, 2.3), (5.28, 2.3))
    _arrow(ax, (6.02, 2.3), (6.95, 2.3))
    ax.text(6.72, 2.58, "OK!", fontfamily="DejaVu Sans Mono", fontsize=7.6, ha="center", color=INK)

    # Panel (b): Tek4014 || assert C_10b || B
    ax.add_patch(Rectangle((7.35, 0.9), 5.9, 2.85, fill=False, edgecolor=INK, linewidth=LW, linestyle="--"))
    ax.text(10.3, 0.45, "(b) Modular assert-C Substitution", fontfamily="DejaVu Serif", fontsize=9.5, ha="center", color=INK)

    boxes_b = [("Tek4014", 8.28, 1.28), ("assert C_10b", 10.35, 2.02), ("B", 12.45, 0.78)]
    for lbl, cx, w in boxes_b:
        ax.add_patch(Rectangle((cx - w / 2, 1.8), w, 1.0, fill=False, edgecolor=INK, linewidth=LW))
        ax.text(cx, 2.3, lbl, fontfamily="DejaVu Sans Mono", fontsize=7.6, ha="center", va="center", color=INK)
    _arrow(ax, (8.92, 2.3), (9.34, 2.3))
    _arrow(ax, (11.36, 2.3), (12.06, 2.3))
    _arrow(ax, (12.84, 2.3), (13.95, 2.3))
    ax.text(13.68, 2.58, "OK!", fontfamily="DejaVu Sans Mono", fontsize=7.6, ha="center", color=INK)

    ax.text(7.1, 4.25, "Modular assert-C Substitution Proof for 10-Bit Tektronix Bijection (Halbwachs Fig. 9.3)", fontfamily="DejaVu Serif", fontsize=10.0, ha="center", color=INK)
    fig.savefig(OUT_DIR / "fig4_assert_c_substitution.pdf", bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def main() -> int:
    make_fig1_verification_wrapper()
    make_fig2_gks_automaton()
    make_fig3_bilateral_pipeline()
    make_fig4_assert_c_substitution()
    print("FIGURES_GENERATED_OK:", sorted(p.name for p in OUT_DIR.glob("fig*.pdf")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
