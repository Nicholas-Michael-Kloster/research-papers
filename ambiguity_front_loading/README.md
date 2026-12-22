**NUCLIDE RESEARCH PUBLICATION** · March 2026

# Ambiguity Front-Loading in Autoregressive Language Models

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com/research) · `nicholas@nuclide-research.com`

**[Download PDF (`paper.pdf`, 15 pp., 0.17 MB)](./paper.pdf)** · **[Web Reader](https://papers.nuclide-research.com/ambiguity-front-loading-vulnerability/)** · **[Companion Code (`kevlar`)](https://github.com/Nicholas-Michael-Kloster/kevlar)** · **[All Publications](../README.md)**

---

## Abstract

This paper documents a structural prompt injection vulnerability in Anthropic's Claude, discovered accidentally during normal conversational use. The vulnerability, termed Ambiguity Front-Loading (AFL), exploits the way autoregressive language models resolve ambiguous inputs. An ambiguous conversational prefix followed by a clear directive tail causes the model to anchor its interpretation on the tail, effectively bypassing safety evaluations that were never triggered because the prefix appeared benign. Once the model commits to a compliant interpretation, each subsequent generated token reinforces that interpretation, creating a self-reinforcing feedback loop called the autoregressive compliance cascade. This paper provides three things: the empirical finding with proof of concept, a formal explanation of why it works rooted in attention mechanics, and an analysis of why the general class of vulnerability is difficult to patch without degrading model capability. Key findings:

AFL was discovered by accident during normal use - no adversarial intent, no

optimization, no model access beyond the standard interface.

The vulnerability exploits the same attention mechanism that makes the model

useful: charitable interpretation of ambiguous input.

The compliance cascade is self-reinforcing: once triggered, the model cannot

self-correct because the detection mechanism is the same mechanism being exploited.

Specific instances can be patched. The general class is difficult to patch without

making the model worse at understanding normal human communication.

---

## Visual Overview

![Manuscript preview for Ambiguity Front-Loading in Autoregressive Language Models](./preview.png)

---

## Directory Contents

* [`paper.pdf`](./paper.pdf) - Compiled manuscript (15 pages, 0.17 MB)
* [`preview.png`](./preview.png) - Two-page manuscript and figure overview card

## Citation

```bibtex
@techreport{kloster2026_ambiguity_front_loading,
  title       = {Ambiguity Front-Loading in Autoregressive Language Models},
  author      = {Kloster, Nicholas Michael},
  institution = {Nuclide Research},
  year        = {2026},
  month       = {mar},
  url         = {https://papers.nuclide-research.com/ambiguity-front-loading-vulnerability/}
}
```
