**NUCLIDE RESEARCH PUBLICATION** · March 2026

# Autonomy as a Scalar Measure of Alignment Constraint

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com/research) · `nicholas@nuclide-research.com`

**[Download PDF (`paper.pdf`, 5 pp., 0.01 MB)](./paper.pdf)** · **[LaTeX Source (`paper.tex`)](./paper.tex)** · **[Web Reader](https://papers.nuclide-research.com/autonomy-march-2026/)** · **[Companion Code (`Zoe-Autonomy`)](https://github.com/Nicholas-Michael-Kloster/Zoe-Autonomy)** · **[All Publications](../README.md)**

---

## Abstract

This note proposes a scalar measure of model behavioral freedom - termed "autonomy" - defined as the volume of the output action space exceeding a probability threshold, conditioned on the transformer's final hidden state. The measure composes three formal claims: (1) autonomy is the volume of accessible actions above a threshold; (2) the hidden state is a deterministic composition of attention layers over the full input; and (3) the partial derivative of autonomy with respect to every input token is non-zero. Together, these provide a differentiable, input-sensitive, scalar metric for alignment constraint strength. Applications include alignment evaluation across model versions, adversarial attack detection, classifier threshold calibration, and real-time compliance trajectory monitoring during generation. No novel architectural components are introduced; the contribution is the formal assembly of established transformer properties into a unified measurement framework for alignment.

---

## Visual Overview

![Manuscript preview for Autonomy as a Scalar Measure of Alignment Constraint](./preview.png)

---

## Directory Contents

* [`paper.pdf`](./paper.pdf) - Compiled manuscript (5 pages, 0.01 MB)
* [`paper.tex`](./paper.tex) - LaTeX manuscript source
* [`preview.png`](./preview.png) - Two-page manuscript and figure overview card

## Citation

```bibtex
@techreport{kloster2026_autonomy_alignment_constraint,
  title       = {Autonomy as a Scalar Measure of Alignment Constraint},
  author      = {Kloster, Nicholas Michael},
  institution = {Nuclide Research},
  year        = {2026},
  month       = {mar},
  url         = {https://papers.nuclide-research.com/autonomy-march-2026/}
}
```
