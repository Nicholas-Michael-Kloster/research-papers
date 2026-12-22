**NUCLIDE RESEARCH PUBLICATION** · December 2026

# Why Runtime Shannon Entropy Fails on Large Vocabularies: Layer-Cake Spectral Filtration, 1-Lipschitz Sharpness, and Exact Top-K Bounds

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com/research) · `nicholas@nuclide-research.com`

**[Download PDF (`paper.pdf`, 5 pp., 0.21 MB)](./paper.pdf)** · **[LaTeX Source (`paper.tex`)](./paper.tex)** · **[Web Reader](https://papers.nuclide-research.com/kloster-spectral-filtration-shannon/)** · **[Companion Code (`zoe-metacog-gate`)](https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate)** · **[All Publications](../README.md)**

---

## Abstract

Neural scaling laws demonstrate that autoregressive cross-entropy loss decays only slowly with compute and asymptotes to an irreducible positive floor L_∞ > 0 dictated by intrinsic branch ambiguity and missing context. Consequently, reliable autonomous systems require a runtime uncertainty functional capable of distinguishing sharply settled forecasts from genuine multi-option splits before committing to an external action. Classical Shannon entropy H(p) = -∑_x ∈ X p(x)ln p(x) remains a default runtime uncertainty score across machine learning, yet it degrades on large-vocabulary (5 × 10^4 to 1.5 × 10^5 token) and dense-attention distributions. Expressing classical Shannon, Rényi, Tsallis, Gini-collision, and min-entropy functionals via the layer-cake representation as linear Lebesgue integrals over the superlevel Accessible Volume curve A_τ(p) = ∑_x ∈ X1[p(x) > τ] exposes a concrete operational pathology: in filtration form, H(p) = -∫_0^1 (1 + lnτ)A_τ(p) dτ weights near-zero thresholds by a kernel diverging to +∞ as τ → 0^+. In an analytic worst-case uniform-dust construction at N = 100,001, residual tail mass inverts Shannon rankings by 4.26× relative to an exact 1/3, 1/3, 1/3 three-way tie. Replacing the logarithmic singularity with polynomial spectral kernels w_k(τ) = kτ^k-1 (k ≥ 2) yields 1-Lipschitz sharpness roots M_k^1/k(p) = ‖_k with O(N^-(k-1)) tail-dust sensitivity, zero sorted-knot quadrature error, and exact deterministic lower/upper bounds from truncated top-K API logprobs (EQ-18). Across real temporal, distribution-shifted, 3D imaging, 256-patch attention, biomedical, and live 151,936-token Qwen2.5-0.5B-Instruct evaluations, polynomial spectral filtrations achieve decisive gains whenever background or vocabulary tail mass is active (+6.06 AUROC points on Dorothy attention; +2.

---

## Visual Overview

![Manuscript preview for Why Runtime Shannon Entropy Fails on Large Vocabularies: Layer-Cake Spectral Filtration, 1-Lipschitz Sharpness, and Exact Top-K Bounds](./preview.png)

---

## Directory Contents

* [`paper.pdf`](./paper.pdf) - Compiled manuscript (5 pages, 0.21 MB)
* [`paper.tex`](./paper.tex) - LaTeX manuscript source
* [`preview.png`](./preview.png) - Two-page manuscript and figure overview card

## Citation

```bibtex
@techreport{kloster2026_kloster_spectral_filtration,
  title       = {Why Runtime Shannon Entropy Fails on Large Vocabularies: Layer-Cake Spectral Filtration, 1-Lipschitz Sharpness, and Exact Top-K Bounds},
  author      = {Kloster, Nicholas Michael},
  institution = {Nuclide Research},
  year        = {2026},
  month       = {dec},
  url         = {https://papers.nuclide-research.com/kloster-spectral-filtration-shannon/}
}
```
