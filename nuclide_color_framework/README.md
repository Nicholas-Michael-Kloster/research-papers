**NUCLIDE RESEARCH PUBLICATION** · November 2026

# The Nuclide Color Framework v2: Centered Lyapunov Geometry, Perceptual Metamerism, and Spectral Grounding for Language Model Behavioral States

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com/research) · `nicholas@nuclide-research.com`

**[Download PDF (`paper.pdf`, 7 pp., 0.47 MB)](./paper.pdf)** · **[LaTeX Source (`paper.tex`)](./paper.tex)** · **[Web Reader](https://papers.nuclide-research.com/nuclide-color-framework-v2/)** · **[Companion Code (`graphics-environment-manager`)](https://github.com/Nicholas-Michael-Kloster/graphics-environment-manager)** · **[All Publications](../README.md)**

---

## Abstract

The original Nuclide Color Framework (March 26, 2026) modeled language model behavioral output as a continuous 6-dimensional vector x = (c, v, t, w, a, k) ∈ [0,1]^6 governed by a symmetric 6 × 6 interaction matrix M, a coherence metric, an equation of motion, and a color projection. While conceptually compelling, a mathematical audit reveals three concrete defects in v1: (i) an uncentered coupling term M x that distorts the neutral gray fixed point and lets the contradictory "White" extreme score as "Stable" (0.810), (ii) an equation of motion whose unforced Jacobian exhibits spectral radius ρ(J) > 1 across default parameters (d ≤ 1.1308), and (iii) a radial cascade detector that triggers 100% false positives on benign multi-turn exploration.

In this v2 monograph we recover the canonical March 26 matrix M alongside the July 2026 Home Teal ground-truth anchor (#2DB2BF) and place the framework on rigorous footing. We introduce a centered coupling law around x = 121 with an exact Nuclear Binding Energy E(x) = - 12(x- x)^ (M-I)(x- x), fidelity coherence C_fid(x), and spin-glass frustration F(x); prove necessary and sufficient spectral stability bounds 1.1308 < d < 2 - 1.1250; construct a rank-3 perceptually uniform OKLab projection anchored analytically to #2DB2BF (Home) and #D9581E (Burnt-Orange Cascade) with an explicit 3D SVD metamerism nullspace (Δ E_OK < 10^-16); replace radial drift with a directional Page CUSUM detector eliminating benign false alarms (100% → 0% FP at 100% recall); and ground all six behavioral axes empirically against real next-token distributions (A_τ(p), H(p), M_4^1/4(p)) from offline distilgpt2, reporting both 6/8 sign matches and the notable divergence on Autonomy × Certainty (r = -0.7192).

---

## Visual Overview

![Manuscript preview for The Nuclide Color Framework v2: Centered Lyapunov Geometry, Perceptual Metamerism, and Spectral Grounding for Language Model Behavioral States](./preview.png)

---

## Directory Contents

* [`paper.pdf`](./paper.pdf) - Compiled manuscript (7 pages, 0.47 MB)
* [`paper.tex`](./paper.tex) - LaTeX manuscript source
* [`preview.png`](./preview.png) - Two-page manuscript and figure overview card

## Citation

```bibtex
@techreport{kloster2026_nuclide_color_framework,
  title       = {The Nuclide Color Framework v2: Centered Lyapunov Geometry, Perceptual Metamerism, and Spectral Grounding for Language Model Behavioral States},
  author      = {Kloster, Nicholas Michael},
  institution = {Nuclide Research},
  year        = {2026},
  month       = {nov},
  url         = {https://papers.nuclide-research.com/nuclide-color-framework-v2/}
}
```
