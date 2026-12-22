**NUCLIDE RESEARCH PUBLICATION** · December 2026

# Beyond Neural Scaling Limits and Runtime Shannon Entropy: Accessible Volume, Operational Metacognition, and Decoupled Closed-Loop Control

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com/research) · `nicholas@nuclide-research.com`

**[Download PDF (`paper.pdf`, 8 pp., 0.24 MB)](./paper.pdf)** · **[LaTeX Source (`paper.tex`)](./paper.tex)** · **[Web Reader](https://papers.nuclide-research.com/beyond-the-open-loop-scaling-frontier/)** · **[Companion Code (`zoe-metacog-gate`)](https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate)** · **[All Publications](../README.md)**

---

## Abstract

Scaling autoregressive neural networks on larger parameter counts, datasets, and pretraining compute confronts two structural limits: steep diminishing returns - where multiplying training compute by 10× reduces cross-entropy loss by only 10.87% (10^-0.050 ≈ 0.8913) - and an irreducible positive entropy floor (L_∞ > 0) arising from valid lexical paraphrases, underspecified user intent, and unobserved external facts that no single forward pass can resolve. While no algorithm can violate Shannon's source coding bound or drive open-loop pretraining loss L(N, D) to zero, practical deployments are governed by selective closed-loop risk: preventing an autonomous system from guessing blindly, citing non-corroborating sources, or executing disallowed actions under uncertainty. Standard runtime confidence gates rely on classical Shannon entropy H(p), which degrades on 50k-152k-token vocabularies because small residual probability mass diffused across 10^5 subword tail tokens inflates its divergent logarithmic kernel (-(1 + lnτ) → +∞); in an analytic worst-case uniform-tail witness at N = 100,001, Shannon entropy ranks a decisive 65% leader as 4.26× more uncertain (4.68 nats) than an exact 1/3, 1/3, 1/3 three-way tie (1.10 nats). This paper maps Operational Metacognition - a sub-millisecond state-feedback layer enforcing measurement ≠ evidence ≠ belief update ≠ action - to the structural limits of open-loop scaling. Expressing classical uncertainty measures as layer-cake integrals over superlevel Accessible Volume A_τ(p) motivates replacing Shannon's logarithmic kernel with 1-Lipschitz polynomial spectral roots M_k^1/k(p) = ‖_k (O(N^-3) tail-dust suppression at k = 4, with exact top-K truncated bounds), while active-subgraph heat diffusion (V_τ, t inside the unified operator) collapses surface paraphrases into semantic clusters without a secondary neural judge.

---

## Visual Overview

![Manuscript preview for Beyond Neural Scaling Limits and Runtime Shannon Entropy: Accessible Volume, Operational Metacognition, and Decoupled Closed-Loop Control](./preview.png)

---

## Directory Contents

* [`paper.pdf`](./paper.pdf) - Compiled manuscript (8 pages, 0.24 MB)
* [`paper.tex`](./paper.tex) - LaTeX manuscript source
* [`preview.png`](./preview.png) - Two-page manuscript and figure overview card

## Citation

```bibtex
@techreport{kloster2026_beyond_open_loop_scaling,
  title       = {Beyond Neural Scaling Limits and Runtime Shannon Entropy: Accessible Volume, Operational Metacognition, and Decoupled Closed-Loop Control},
  author      = {Kloster, Nicholas Michael},
  institution = {Nuclide Research},
  year        = {2026},
  month       = {dec},
  url         = {https://papers.nuclide-research.com/beyond-the-open-loop-scaling-frontier/}
}
```
