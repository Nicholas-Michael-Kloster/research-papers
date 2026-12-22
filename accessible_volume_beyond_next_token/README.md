**NUCLIDE RESEARCH PUBLICATION** · November 2026

# Accessible Volume Beyond the Next Token

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com/research) · `nicholas@nuclide-research.com`

**[Download PDF (`paper.pdf`, 19 pp., 1.50 MB)](./paper.pdf)** · **[LaTeX Source (`paper.tex`)](./paper.tex)** · **[Web Reader](https://papers.nuclide-research.com/accessible-volume-beyond-next-token/)** · **[Companion Code (`next-token-predictability`)](https://github.com/Nicholas-Michael-Kloster/next-token-predictability)** · **[All Publications](../README.md)**

---

## Abstract

Accessible volume counts the alternatives whose predicted probabilities strictly exceed a chosen threshold. This companion paper extends that measurement from next-token distributions to musical onset forecasts and multi-token continuations. Three rhythm experiments separate forecast breadth from correctness. In 514 human-performed drum performances with disjoint recording-session splits, a forward model achieved 17.33% top-1 accuracy, direct reversal transfer achieved 16.01%, and a matched model trained on reversed performances achieved 17.06%. Their mean accessible volumes over the threshold sweep were 1.886, 1.885, and 1.886. Thus reversed rhythms were learnable, while nearly unchanged forecast breadth did not identify changes in correctness or log-loss. A second real-MIDI study found the broadest and least accurate forecasts in jazz under the tested categorical model. A deterministic Harmonic Osculating Predictor was rejected: its 11.3% one-step top-1 accuracy trailed both linear extrapolation at 41.3% and the language model at 46.6%. We then define multi-horizon accessible volume over complete continuations, including its complement and exponential enumeration cost. This formulation measures how many multi-step futures remain plausible under a model; it does not guarantee their prediction. Volume-band steering is an implemented experimental control, not yet evidence of improved creativity, quality, reasoning, safety, or human surprise.

---

## Visual Overview

![Manuscript preview for Accessible Volume Beyond the Next Token](./preview.png)

---

## Directory Contents

* [`paper.pdf`](./paper.pdf) - Compiled manuscript (19 pages, 1.50 MB)
* [`paper.tex`](./paper.tex) - LaTeX manuscript source
* [`preview.png`](./preview.png) - Two-page manuscript and figure overview card

## Citation

```bibtex
@techreport{kloster2026_accessible_volume_beyond_next_to,
  title       = {Accessible Volume Beyond the Next Token},
  author      = {Kloster, Nicholas Michael},
  institution = {Nuclide Research},
  year        = {2026},
  month       = {nov},
  url         = {https://papers.nuclide-research.com/accessible-volume-beyond-next-token/}
}
```
