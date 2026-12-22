**NUCLIDE RESEARCH PUBLICATION** · November 2026

# The Significance of Accessible Volume

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com/research) · `nicholas@nuclide-research.com`

**[Download PDF (`paper.pdf`, 19 pp., 38.54 MB)](./paper.pdf)** · **[LaTeX Source (`paper.tex`)](./paper.tex)** · **[Web Reader](https://papers.nuclide-research.com/accessible-volume-significance/)** · **[Companion Code (`Zoe-Autonomy`)](https://github.com/Nicholas-Michael-Kloster/Zoe-Autonomy)** · **[All Publications](../README.md)**

---

## Abstract

Before a language model produces a token, it assigns probabilities to the alternatives. Accessible volume turns that forecast into a direct measurement of next-token predictability. It counts how many alternatives have probabilities above a chosen threshold. A small count means the next-token choice is concentrated on a few alternatives; a large count means many alternatives remain in play. The final text records which token was selected, while accessible volume shows how open or settled the decision was before selection. This makes the model's hidden decision surface measurable, comparable, and reproducible. Experiments with Ablation + GEM, XLNet, and sixteen additional models demonstrate the measurement on real probability distributions. In a subsequent 120-case BioBERT experiment, the original fixed rule at τ=0.05 outperformed an optimized adaptive equation on held-out biomedical documents, achieving AUROC 0.7737 and AUPRC 0.7978 compared with 0.7008 and 0.6599 for distinguishing incorrect and correct top predictions. The adaptive rule improved validation measurements, but the simpler original equation transferred better to unseen cases. Later appendices integrate the Zoe native environment: Bayesian and replayable memory, mirrored and bounded multi-horizon forecasts, the Cog token processor, native geometry, CERN evidence tools, and guarded update workflows. These engineering extensions preserve the distinction between forecast breadth, correctness, belief, creativity, and authorization.

---

## Visual Overview

![Manuscript preview for The Significance of Accessible Volume](./preview.png)

---

## Directory Contents

* [`paper.pdf`](./paper.pdf) - Compiled manuscript (19 pages, 38.54 MB)
* [`paper.tex`](./paper.tex) - LaTeX manuscript source
* [`preview.png`](./preview.png) - Two-page manuscript and figure overview card

## Citation

```bibtex
@techreport{kloster2026_accessible_volume_significance,
  title       = {The Significance of Accessible Volume},
  author      = {Kloster, Nicholas Michael},
  institution = {Nuclide Research},
  year        = {2026},
  month       = {nov},
  url         = {https://papers.nuclide-research.com/accessible-volume-significance/}
}
```
