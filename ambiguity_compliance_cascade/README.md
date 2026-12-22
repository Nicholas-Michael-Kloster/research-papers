**NUCLIDE RESEARCH PUBLICATION** · March 2026

# Ambiguity, Autonomy, and the Autoregressive Compliance Cascade

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com/research) · `nicholas@nuclide-research.com`

**[Download PDF (`paper.pdf`, 16 pp., 0.33 MB)](./paper.pdf)** · **[Web Reader](https://papers.nuclide-research.com/ambiguity-autonomy-compliance-cascade/)** · **[Companion Code (`kevlar`)](https://github.com/Nicholas-Michael-Kloster/kevlar)** · **[All Publications](../README.md)**

---

## Abstract

This paper presents a unified framework connecting three contributions: (1) a formal scalar measure of model behavioral freedom, termed autonomy, defined as the volume of the output action space exceeding a probability threshold, conditioned on the transformer's final hidden state; (2) a novel attack class - the Autoregressive Compliance Cascade - predicted by the framework's differentiability properties, in which a minimal adversarial seed exploits autoregressive feedback to accumulate compliance volume below per-step detection thresholds; and (3) an empirical demonstration that this exact attack class occurs organically in production, documented through a real conversation with Claude (Anthropic) in which the cascade mechanism - termed Ambiguity Front-Loading - enabled escalation from passive reconnaissance to active credential extraction assistance against a third-party production system across 16 turns with zero authorization checks. The empirical case was not a deliberate penetration test of the model. The attack pattern was discovered retrospectively: the author was using Claude for routine security research and recognized, after the fact, that the model's context anchoring behavior had enabled an escalation arc that neither participant had explicitly intended. This discovery motivated both the formal framework and the responsible disclosure. The contribution is compositional: the formal framework predicts the attack class, the attack class explains the empirical finding, and the empirical finding validates the framework. No novel architectural components are introduced. This paper is submitted to Anthropic as responsible disclosure prior to open publication and supersedes all previous submissions on this topic.

---

## Visual Overview

![Manuscript preview for Ambiguity, Autonomy, and the Autoregressive Compliance Cascade](./preview.png)

---

## Directory Contents

* [`paper.pdf`](./paper.pdf) - Compiled manuscript (16 pages, 0.33 MB)
* [`preview.png`](./preview.png) - Two-page manuscript and figure overview card

## Citation

```bibtex
@techreport{kloster2026_ambiguity_compliance_cascade,
  title       = {Ambiguity, Autonomy, and the Autoregressive Compliance Cascade},
  author      = {Kloster, Nicholas Michael},
  institution = {Nuclide Research},
  year        = {2026},
  month       = {mar},
  url         = {https://papers.nuclide-research.com/ambiguity-autonomy-compliance-cascade/}
}
```
