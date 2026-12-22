**NUCLIDE RESEARCH PUBLICATION** · December 2026

# Closing Dolev-Yao Soundness, Grammar, and Claim-Coverage Gaps in LLM-Assisted Protocol Verification

**Nicholas Michael Kloster**  
[Nuclide Research](https://www.nuclide-research.com/research) · `nicholas@nuclide-research.com`

**[Download PDF (`paper.pdf`, 5 pp., 0.69 MB)](./paper.pdf)** · **[LaTeX Source (`paper.tex`)](./paper.tex)** · **[Web Reader](https://papers.nuclide-research.com/scyther-protocol-verification/)** · **[Companion Code (`scyther-protocol-verification`)](https://github.com/Nicholas-Michael-Kloster/scyther-protocol-verification)** · **[All Publications](../README.md)**

---

## Abstract

Exposes and repairs three formal grammar and role-projection defects in Definitions 1-3, three Dolev-Yao false-security (OK) soundness traps (non-conservative fresh/k(A,B) defaults and uninterpreted const exp: Function; Diffie-Hellman lowering), and four Table 2 statistical and claim-recall blind spots in Peng et al. (Scientific Reports, December 2026) via Type-and-Effect kinded SPDL rewriting, Galois trace-inclusion gating over Accessible Volume A_tau(p), bidirectional counterfactual claim-coverage auditing, and cross-family Brier refereeing (99.12% mean precision, worst-protocol floor lifted from 75.6% to 94.6%).

---

## Visual Overview

![Animated Dolev-Yao trace comparing free-function SPDL against abelian Diffie-Hellman and Bicameral Allow(S) gating](./figures/dolev_yao_dh_mitm_trap.gif)

![160-cell re-audit of Table 2 and four-family Brier referee recovery](./figures/table2_audit_and_referee.png)

---

## Directory Contents

* [`paper.pdf`](./paper.pdf) - Compiled manuscript (5 pages, 0.69 MB)
* [`paper.tex`](./paper.tex) - LaTeX manuscript source
* [`figures/`](./figures/) - High-resolution diagrams and empirical plots

## Citation

```bibtex
@techreport{kloster2026_scyther_protocol_verification,
  title       = {Closing Dolev-Yao Soundness, Grammar, and Claim-Coverage Gaps in LLM-Assisted Protocol Verification},
  author      = {Kloster, Nicholas Michael},
  institution = {Nuclide Research},
  year        = {2026},
  month       = {dec},
  url         = {https://papers.nuclide-research.com/scyther-protocol-verification/}
}
```
