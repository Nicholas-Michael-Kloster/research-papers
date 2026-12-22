**NUCLIDE RESEARCH PUBLICATION** · December 2026

# Decoupled Accessible Volume and Bandpass Variational Slating for Calibrated Recommendation Feeds

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com/research) · `nicholas@nuclide-research.com`

**[Download PDF (`paper.pdf`, 9 pp., 0.28 MB)](./paper.pdf)** · **[LaTeX Source (`paper.tex`)](./paper.tex)** · **[Web Reader](https://papers.nuclide-research.com/accessible-volume-bandpass-slating/)** · **[Companion Code (`Zoe-Swellmark-Suite`)](https://github.com/Nicholas-Michael-Kloster/Zoe-Swellmark-Suite)** · **[All Publications](../README.md)**

---

## Abstract

Personalized short-video and content feeds face a structural tension between filter-bubble monopoly (greedy top-K or low-temperature ranking concentrating exposure on a single dominant cluster) and long-tail noise leakage (dense stochastic policies such as softmax assigning nonzero exposure to irrelevant candidates). A tempting machine-learning remedy is to smooth the threshold count of relevant items - the Accessible Volume A_τ(q_u) = |v ∈ X: q_u,v > τ| - via a differentiable sigmoid surrogate A^_τ,T and penalize deviations from a target feed size directly inside the recommender's training loss. We prove that coupling smooth volume penalties into the relevance estimator fails under both standard training paradigms: under translation-invariant pairwise ranking losses it collapses via trivial per-user bias shifts without altering item orderings, and under pointwise proper scoring rules it systematically distorts probability calibration. Enforcing the Operational Metacognition separation principle - keeping relevance estimation, pool telemetry, and slate action distinct - we instead use Accessible Volume and its continuous layer-cake integral K_ψ(q_u) as read-only diagnostics to govern a closed-form Capped-Tsallis Bandpass slate policy p_u^* ∈ Δ^N. We prove an elementary feasibility lower bound showing that any static exposure cap τ_max forces at least max(0, 1 - τ_max A_τ_0(q_u)) probability mass onto sub-threshold items in thin candidate pools. Across a 600-user, 120,000-pair heterogeneous Monte Carlo benchmark, Accessible-Volume-gated bandpass slating preserves baseline calibration (ECE = 0.0100 versus 0.0388 for coupled smooth-volume training), eliminates sub-threshold tail leakage across all cohorts (0.00% versus 69.90% for static caps on thin pools), reduces viral single-item monopoly six-fold relative to uncapped 1.5-entmax (14.26% versus 86.32%), and solves 200-item slates in 0.31 ms.

---

## Visual Overview

![Manuscript preview for Decoupled Accessible Volume and Bandpass Variational Slating for Calibrated Recommendation Feeds](./preview.png)

---

## Directory Contents

* [`paper.pdf`](./paper.pdf) - Compiled manuscript (9 pages, 0.28 MB)
* [`paper.tex`](./paper.tex) - LaTeX manuscript source
* [`preview.png`](./preview.png) - Two-page manuscript and figure overview card

## Citation

```bibtex
@techreport{kloster2026_accessible_volume_bandpass_slati,
  title       = {Decoupled Accessible Volume and Bandpass Variational Slating for Calibrated Recommendation Feeds},
  author      = {Kloster, Nicholas Michael},
  institution = {Nuclide Research},
  year        = {2026},
  month       = {dec},
  url         = {https://papers.nuclide-research.com/accessible-volume-bandpass-slating/}
}
```
